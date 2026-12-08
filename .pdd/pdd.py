#!/usr/bin/env python3
"""pdd — deterministic helpers for the Product Driven Development toolkit.

Standard library only. Copy this file into a product repository (the `init`
skill does this as `.pdd/pdd.py`) so CI can run it without the plugin.

Commands
  index    List every document with type, status, title and description; for
           PRDs, how many IDs are verified (tests or evidence) and pending.
  check    Static checks (no LLM). Exit code 1 when something fails.
  history  The versions of a document, read from git, and the text of any one.

Document history lives in git: every version is a commit with a clear message.

Run `python3 pdd.py <command> --help` for options.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import posixpath
import re
import shlex
import subprocess
import sys

VERSION = "0.8.0"  # same as plugins/pdd/.claude-plugin/plugin.json

# --------------------------------------------------------------------------
# Minimal YAML subset (frontmatter and pdd.config.yaml)
# Supports: nested maps, block lists of scalars or maps, inline lists [a, b],
# quoted scalars, trailing comments. Everything is read as strings.
# --------------------------------------------------------------------------

_KEY = re.compile(r"^([A-Za-z0-9_.\-]+):(?:\s+(.*))?$")


def _strip_comment(value: str) -> str:
    value = value.strip()
    if not value or value.startswith("#"):
        return ""
    if value[0] in "\"'":
        quote = value[0]
        i = 1
        while i < len(value):
            if value[i] == "\\" and quote == '"':
                i += 2
                continue
            if quote == "'" and value[i] == "'" and value[i + 1: i + 2] == "'":
                i += 2
                continue
            if value[i] == quote:
                return value[: i + 1]
            i += 1
        return value
    if value[0] == "[":
        depth, quote = 0, None
        for i, ch in enumerate(value):
            if quote:
                if ch == quote:
                    quote = None
            elif ch in "\"'":
                quote = ch
            elif ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
                if depth == 0:
                    return value[: i + 1]
        return value
    m = re.search(r"\s#", value)
    return value[: m.start()].rstrip() if m else value


def _split_inline(inner: str) -> list:
    items, buf, quote = [], "", None
    for ch in inner:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf += ch
        elif ch == ",":
            items.append(buf)
            buf = ""
        else:
            buf += ch
    if buf.strip():
        items.append(buf)
    return [_scalar(x) for x in items if x.strip()]


def _scalar(raw: str):
    raw = _strip_comment(raw)
    if raw == "" or raw == "~" or raw == "null":
        return None
    if raw.startswith("[") and raw.endswith("]"):
        return _split_inline(raw[1:-1])
    if raw.startswith('"') and raw.endswith('"') and len(raw) >= 2:
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return raw[1:-1]
    if raw.startswith("'") and raw.endswith("'") and len(raw) >= 2:
        return raw[1:-1].replace("''", "'")
    return raw


def parse_yaml(text: str):
    toks = []
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if "\t" in line[: len(line) - len(line.lstrip())]:
            raise ValueError(f"tab in indentation: {stripped!r}; indent with spaces")
        toks.append([len(line) - len(line.lstrip(" ")), stripped])
    if not toks:
        return {}
    value, _ = _parse_block(toks, 0, toks[0][0])
    return value


def _is_item(content: str) -> bool:
    return content == "-" or content.startswith("- ")


def _parse_block(toks, i, indent):
    if _is_item(toks[i][1]):
        return _parse_list(toks, i, indent)
    return _parse_map(toks, i, indent)


def _parse_list(toks, i, indent):
    out = []
    while i < len(toks) and toks[i][0] == indent and _is_item(toks[i][1]):
        rest = toks[i][1][1:].strip()
        if not rest:
            if i + 1 < len(toks) and toks[i + 1][0] > indent:
                value, i = _parse_block(toks, i + 1, toks[i + 1][0])
            else:
                value, i = None, i + 1
            out.append(value)
        elif _KEY.match(rest) and not rest.startswith(("'", '"')):
            toks[i] = [indent + 2, rest]
            value, i = _parse_map(toks, i, indent + 2)
            out.append(value)
        else:
            out.append(_scalar(rest))
            i += 1
    return out, i


def _parse_map(toks, i, indent):
    out = {}
    while i < len(toks) and toks[i][0] == indent and not _is_item(toks[i][1]):
        m = _KEY.match(toks[i][1])
        if not m:
            raise ValueError(f"cannot parse line: {toks[i][1]!r}")
        key, rest = m.group(1), m.group(2)
        i += 1
        rest_clean = _strip_comment(rest or "")
        if rest_clean in ("|", ">", "|-", ">-", "|+", ">+"):
            raise ValueError(f"block scalars are not supported (key {key!r}); write the value on one line")
        if rest_clean:
            out[key] = _scalar(rest_clean)
            if i < len(toks) and toks[i][0] > indent:
                raise ValueError(f"value of {key!r} continues on the next line; write it on one line")
        elif i < len(toks) and toks[i][0] > indent:
            out[key], i = _parse_block(toks, i, toks[i][0])
        elif i < len(toks) and toks[i][0] == indent and _is_item(toks[i][1]):
            out[key], i = _parse_list(toks, i, indent)
        else:
            out[key] = None
    return out, i


# --------------------------------------------------------------------------
# Repository model
# --------------------------------------------------------------------------

ID_RE = r"(?:REQ|ERR)-[A-Z][A-Z0-9]*-\d{3,}"
AUTOMATED = {"automated", "automatizado", "automatizada", "automático", "automatico", "automatizado(a)", "auto"}
MANUAL = {"manual"}
METRIC = {"metric", "métrica", "metrica", "métrico", "metrico"}
CODE_EXT = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".rb", ".go", ".java", ".kt", ".kts",
            ".cs", ".php", ".rs", ".swift", ".scala", ".ex", ".exs", ".clj", ".dart", ".vue", ".svelte",
            ".sql", ".feature"}
FILE_EXT = CODE_EXT | {".md", ".json", ".yaml", ".yml", ".txt", ".html", ".css", ".proto", ".graphql", ".avsc"}
TEST_RE = re.compile(r"(^|/)(tests?|__tests__|specs?|e2e)(/|$)|\.(test|spec)\.|_test\.|_spec\.|(^|/)test_")
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", ".next", "target", "vendor", "__pycache__"}
VERSIONED_TYPES = ("prd", "system-doc", "design")


def split_frontmatter(text: str):
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {"_invalid": "frontmatter is not closed with ---"}, text
    after = text.find("\n", end + 4)
    body = text[after + 1:] if after != -1 else ""
    try:
        fm = parse_yaml(text[4:end])
    except ValueError as exc:
        fm = {"_invalid": str(exc)}
    return (fm if isinstance(fm, dict) else {}), body


def norm_path(value) -> str:
    """Repository-relative path in POSIX form: `./docs/`, `docs\\prd` and `docs/prd/` all normalize."""
    text = str(value or "").strip().replace("\\", "/")
    if not text:
        return ""
    return posixpath.normpath(text).lstrip("/") if text not in (".", "./") else ""


def ids_in(text: str) -> set:
    return set(re.findall(ID_RE, text))


class Repo:
    def __init__(self, root: str):
        self.root = os.path.abspath(root)
        cfg_path = os.path.join(self.root, "pdd.config.yaml")
        self.config = {}
        self.config_error = ""
        self.has_config = os.path.exists(cfg_path)
        if self.has_config:
            with open(cfg_path, encoding="utf-8-sig") as fh:
                try:
                    self.config = parse_yaml(fh.read()) or {}
                except ValueError as exc:
                    self.config_error = str(exc)
        paths = self.config.get("paths") if isinstance(self.config.get("paths"), dict) else {}
        self.docs_dir = norm_path(paths.get("docs")) or "docs"
        self.archive_dir = norm_path(paths.get("archive")) or f"{self.docs_dir}/archive"
        self.draft_dir = norm_path(paths.get("customer_draft")) or f"{self.docs_dir}/customer/draft"
        self.published_dir = norm_path(paths.get("customer_published")) or f"{self.docs_dir}/customer/published"
        self.contracts_dir = norm_path(paths.get("contracts")) or "contracts"
        self.shared_dir = norm_path(paths.get("shared_docs"))
        self._files = None
        self._docs = None

    # -- files
    def rel(self, path: str) -> str:
        return os.path.relpath(path, self.root).replace(os.sep, "/")

    def exists(self, rel: str) -> bool:
        return os.path.exists(os.path.join(self.root, rel))

    def read(self, rel: str) -> str:
        with open(os.path.join(self.root, rel), encoding="utf-8-sig", errors="replace") as fh:
            return fh.read()

    def walk(self, top: str = "", exclude: str = ""):
        out = []
        start = os.path.join(self.root, top) if top else self.root
        if os.path.isfile(start):
            return [self.rel(start)]
        for d, dirs, names in os.walk(start):
            dirs[:] = [x for x in dirs if x not in SKIP_DIRS
                       and not (exclude and self.in_dir(self.rel(os.path.join(d, x)), exclude))]
            for n in names:
                full = os.path.join(d, n)
                if os.path.isfile(full):
                    out.append(self.rel(full))
        return sorted(out)

    def files(self) -> list:
        if self._files is None:
            self._files = [f for f in self.walk() if not f.startswith(".pdd/")]
        return self._files

    def in_dir(self, rel: str, directory: str) -> bool:
        return bool(directory) and (rel == directory or rel.startswith(directory + "/"))

    # -- documents
    def docs(self) -> list:
        if self._docs is None:
            out = []
            sources = [(self.docs_dir, False)] + ([(self.shared_dir, True)] if self.shared_dir else [])
            for top, shared in sources:
                if not self.exists(top):
                    continue
                for rel in self.walk(top, exclude="" if shared else self.shared_dir):
                    if not rel.endswith(".md"):
                        continue
                    fm, body = split_frontmatter(self.read(rel))
                    archived = self.in_dir(rel, self.archive_dir) or (shared and "/archive/" in f"/{rel}")
                    out.append({"path": rel, "fm": fm, "body": body, "archived": archived, "shared": shared})
            self._docs = out
        return self._docs

    def doc_type(self, doc) -> str:
        return str(doc["fm"].get("type") or "unknown")

    def doc_status(self, doc) -> str:
        if self.in_dir(doc["path"], self.published_dir):
            return "published"
        if self.in_dir(doc["path"], self.draft_dir):
            return "draft"
        return str(doc["fm"].get("status") or "")

    def prds(self, include_obsolete=False, include_shared=True) -> list:
        out = []
        for d in self.docs():
            if self.doc_type(d) != "prd" or d["archived"]:
                continue
            if not include_shared and d["shared"]:
                continue
            if not include_obsolete and str(d["fm"].get("status")) == "obsolete":
                continue
            out.append(d)
        return out

    # -- code and tests
    def service_paths(self):
        code, tests = [], []
        for s in self.config.get("services") or []:
            if isinstance(s, dict):
                if s.get("code"):
                    code.append(norm_path(s["code"]))
                if s.get("tests"):
                    tests.append(norm_path(s["tests"]))
        return code, tests

    def classify(self, rel: str) -> str:
        """'test', 'code' or '' for a repository-relative path."""
        code_dirs, test_dirs = self.service_paths()
        if self.in_dir(rel, self.docs_dir) or self.in_dir(rel, self.shared_dir):
            return ""
        if os.path.splitext(rel)[1] not in CODE_EXT:
            return ""
        if (test_dirs and any(self.in_dir(rel, t) for t in test_dirs)) or TEST_RE.search(rel):
            return "test"
        if not code_dirs or any(self.in_dir(rel, c) for c in code_dirs):
            return "code"
        return ""

    def code_and_test_files(self):
        code, tests = [], []
        for rel in self.files():
            kind = self.classify(rel)
            if kind == "test":
                tests.append(rel)
            elif kind == "code":
                code.append(rel)
        return code, tests

    def test_ids(self) -> set:
        ids = set()
        for t in self.code_and_test_files()[1]:
            ids |= ids_in(self.read(t))
        return ids


def verification_kind(cells: list):
    """Kind from the last cell of a row; None when the cell is not a known kind."""
    last = cells[-1] if cells else ""
    last = re.sub(r"\(.*?\)", "", last).strip(" *_`").lower()
    if last.startswith(("manual",)):
        return "manual"
    if last.startswith(("metric", "métric", "métrica", "métrico")):
        return "metric"
    if last in AUTOMATED or last.startswith(("automat", "auto")):
        return "automated"
    return None


def prd_rows(doc) -> list:
    """(ID, kind or None) for every table row whose first cell is an ID, in order."""
    rows = []
    for line in doc["body"].split("\n"):
        m = re.match(rf"^\|\s*({ID_RE})\s*\|(.*)$", line.strip())
        if m:
            cells = [c.strip() for c in m.group(2).split("|") if c.strip()]
            rows.append((m.group(1), verification_kind(cells)))
    return rows


def prd_items(doc) -> dict:
    """ID -> verification kind (automated | manual | metric), from the first row of each ID.

    REQ and ERR rows end with a verification cell; an unknown or missing value counts as
    automated (`pdd check` warns about it on REQ rows)."""
    items = {}
    for i, kind in prd_rows(doc):
        items.setdefault(i, kind or "automated")
    return items


def as_list(value) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def row_texts(body: str) -> dict:
    """ID -> its table row with whitespace normalized (first row of each ID)."""
    out = {}
    for line in body.split("\n"):
        m = re.match(rf"^\|\s*({ID_RE})\s*\|", line.strip())
        if m:
            out.setdefault(m.group(1), re.sub(r"\s+", " ", line.strip()))
    return out


def evidence_ids(fm: dict) -> set:
    """IDs with recorded evidence (manual or metric verification).

    Reads `evidence` and, from older files, `manual_verification` inside `history`."""
    entries = list(as_list(fm.get("evidence")))
    for e in as_list(fm.get("history")):
        if isinstance(e, dict):
            entries += as_list(e.get("manual_verification"))
    return {str(m.get("id")) for m in entries if isinstance(m, dict) and m.get("id") and m.get("evidence")}


def verification(items: dict, test_ids: set, evidence: set) -> tuple:
    """(verified, pending) ID lists: automated IDs need a test, manual and metric IDs need evidence."""
    verified, pending = [], []
    for i, kind in sorted(items.items()):
        ok = i in test_ids if kind == "automated" else i in evidence
        (verified if ok else pending).append(i)
    return verified, pending


def semver(version) -> tuple:
    out = []
    for part in str(version).split(".")[:3]:
        m = re.match(r"\d+", part)
        out.append(int(m.group()) if m else 0)
    return tuple(out + [0] * (3 - len(out)))


def mermaid_after(body: str, pos: int) -> str:
    m = re.compile(r"```mermaid\n(.*?)```", re.S).search(body, pos)
    return m.group(1) if m else ""


def section_after(body: str, pos: int) -> str:
    nxt = re.search(r"\n#{1,6} ", body[pos:])
    return body[pos: pos + nxt.start()] if nxt else body[pos:]


def state_names(block: str) -> set:
    names = set()
    for line in block.split("\n"):
        line = line.strip()
        m = re.match(r"^(\[\*\]|[A-Za-z_][\w]*)\s*-->\s*(\[\*\]|[A-Za-z_][\w]*)", line)
        if m:
            names |= {x for x in m.groups() if x != "[*]"}
        m = re.match(r"^state\s+\"[^\"]*\"\s+as\s+([A-Za-z_]\w*)", line)
        if m:
            names.add(m.group(1))
    return names


def entity_names(block: str) -> set:
    names = set()
    for line in block.split("\n"):
        line = line.strip()
        m = re.match(r"^([A-Za-z_][\w]*)\s*\{\s*$", line)
        if m:
            names.add(m.group(1))
        m = re.match(r"^([A-Za-z_][\w]*)\s+[|}o.]{1,2}[-.]{2}[|{o.]{1,2}\s+([A-Za-z_][\w]*)", line)
        if m:
            names |= set(m.groups())
    return names - {"erDiagram"}


TLDS = {"com", "org", "net", "io", "dev", "app", "co", "ai", "br", "me", "info", "biz", "us", "uk", "eu"}


def event_names(text: str) -> set:
    """Event names written in backticks as `domain.event_name`."""
    out = set()
    for token in re.findall(r"`([^`\s]+)`", text):
        m = re.fullmatch(r"([a-z][a-z0-9_]*)\.([a-z][a-z0-9_]+)", token)
        if m and f".{m.group(2)}" not in FILE_EXT and m.group(2) not in TLDS:
            out.add(token)
    return out


# --------------------------------------------------------------------------
# index
# --------------------------------------------------------------------------

HEADER = {
    "en": ["# Product documents",
           "PRD: what the customer perceives (REQ and ERR). System doc: how the system is organized and what care each part needs.",
           "ADR: why we chose something. Design: how a change in progress will be built; archived once it ships.",
           "Customer artifacts: draft (imagined) or published. Archive: history, never valid for the present.",
           "When documents disagree: PRD over artifacts, system docs and designs; accepted ADR over system doc. Each requirement is pending until it has a test (manual and metric ones: recorded evidence); then it is verified. Earlier versions and why they changed: `pdd history <file>`."],
    "pt": ["# Documentos do produto",
           "PRD: o que o cliente percebe (REQ e ERR). System doc: como o sistema é organizado e quais cuidados exige.",
           "ADR: por que escolhemos algo. Design: como uma mudança em andamento será feita; arquivado depois de entregue.",
           "Artefatos de cliente: rascunho (imaginado) ou publicado. Arquivo: histórico, não vale para o presente.",
           "Quando documentos divergem: PRD vale sobre artefatos, system docs e designs; ADR aceita vale sobre system doc. Cada requisito fica pendente até ter um teste (manuais e de métrica: evidência registrada); então fica verificado. Versões anteriores e por que mudaram: `pdd history <arquivo>`."],
    "es": ["# Documentos del producto",
           "PRD: lo que el cliente percibe (REQ y ERR). System doc: cómo se organiza el sistema y qué cuidados exige.",
           "ADR: por qué elegimos algo. Design: cómo se construirá un cambio en curso; se archiva al entregarse.",
           "Artefactos de cliente: borrador (imaginado) o publicado. Archivo: historial, nunca vale para el presente.",
           "Cuando los documentos difieren: el PRD prevalece sobre artefactos, system docs y designs; un ADR aceptado sobre el system doc. Cada requisito queda pendiente hasta tener una prueba (manuales y de métrica: evidencia registrada); entonces queda verificado. Versiones anteriores y por qué cambiaron: `pdd history <archivo>`."],
}
ORDER = ["prd", "system-doc", "adr", "design", "customer-artifact"]
GROUP = {"en": {"prd": "PRDs", "system-doc": "System docs", "adr": "ADRs", "design": "Designs",
                "customer-artifact": "Customer artifacts", "archive": "Archive"},
         "pt": {"prd": "PRDs", "system-doc": "System docs", "adr": "ADRs", "design": "Designs",
                "customer-artifact": "Artefatos de cliente", "archive": "Arquivo"},
         "es": {"prd": "PRDs", "system-doc": "System docs", "adr": "ADRs", "design": "Designs",
                "customer-artifact": "Artefactos de cliente", "archive": "Archivo"}}
NO_DESC = {"en": "(no description)", "pt": "(sem descrição)", "es": "(sin descripción)"}


def lang_of(repo: Repo) -> str:
    lang = str(repo.config.get("language", "en")).lower()[:2]
    return lang if lang in HEADER else "en"


def _int(value) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def doc_commits(repo: Repo, rel: str) -> list:
    """Commits that changed a document, oldest first, following renames:
    dicts with commit, date, subject, message, path (at that commit), text and version."""
    try:
        out = _git(repo, "log", "--follow", "--relative", "--name-only", "--date=short",
                   "--format=%x1e%H%x1f%ad%x1f%s%x1f%B%x1f", "--", rel)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    commits = []
    for rec in out.split("\x1e"):
        parts = rec.split("\x1f")
        if len(parts) < 5:
            continue
        paths = [x for x in parts[4].split("\n") if x.strip()]
        path = paths[-1].strip() if paths else rel
        try:
            text = _git(repo, "show", f"{parts[0]}:./{path}")
        except subprocess.CalledProcessError:
            text = ""
        fm, _ = split_frontmatter(text)
        commits.append({"commit": parts[0], "date": parts[1], "subject": parts[2], "message": parts[3],
                        "path": path, "text": text, "version": str(fm.get("version") or "")})
    return list(reversed(commits))


def trailer(message: str, key: str) -> str:
    found = re.findall(rf"^{re.escape(key)}:\s*(.+?)\s*$", message, re.M | re.I)
    return found[-1] if found else ""


def prd_stats(repo: Repo) -> list:
    """Per local PRD, from the commits that changed it:

    - versions: distinct versions committed
    - changed: IDs whose row changed (or was removed) after it was first committed
    - gaps: commits marked `PDD-Origin: lean`, i.e. cases found after approval
    - cases / impossible / blocking / minor: the latest `PDD-Review:` trailer"""
    out = []
    for d in repo.prds(include_shared=False):
        commits = doc_commits(repo, d["path"])
        first, changed, versions = {}, set(), []
        for c in commits:
            if c["version"] and c["version"] not in versions:
                versions.append(c["version"])
            rows = row_texts(split_frontmatter(c["text"])[1])
            for i, row in rows.items():
                if i in first and first[i] != row:
                    changed.add(i)
                first.setdefault(i, row)
            changed |= {i for i in first if i not in rows}
        reviews = [(c["version"], trailer(c["message"], "PDD-Review")) for c in commits]
        reviews = [(v, t) for v, t in reviews if t]
        numbers = dict(re.findall(r"(\w+)\s*=\s*(\d+)", reviews[-1][1])) if reviews else {}
        out.append({
            "path": d["path"],
            "ids": len(prd_items(d)),
            "versions": len(versions),
            "changed": len(changed),
            "listed": len(first),
            "gaps": sum(1 for c in commits if trailer(c["message"], "PDD-Origin").lower() == "lean"),
            "review_version": reviews[-1][0] if reviews else "",
            "cases": _int(numbers.get("cases")),
            "impossible": _int(numbers.get("impossible")),
            "blocking": _int(numbers.get("blocking")),
            "minor": _int(numbers.get("minor")),
        })
    return out


def print_stats(stats: list):
    print("\n## PRD stats\n")
    print("| PRD | IDs | Versions | IDs changed later | Gaps after approval | Last review: cases written | Alerts (blocking/minor) |")
    print("|---|---|---|---|---|---|---|")
    for s in stats:
        changed = f"{s['changed']} of {s['listed']}" if s["listed"] else "0"
        if s["review_version"]:
            cases = f"{s['cases'] - s['impossible']} of {s['cases']} (v{s['review_version']})"
            alerts = f"{s['blocking']}/{s['minor']}"
        else:
            cases, alerts = "no PDD-Review trailer", "-"
        print(f"| {s['path']} | {s['ids']} | {s['versions']} | {changed} | {s['gaps']} | {cases} | {alerts} |")


def cmd_index(repo: Repo, args) -> int:
    lang = lang_of(repo)
    docs = [d for d in repo.docs() if args.archive or not d["archived"]]
    test_ids = repo.test_ids()
    rows = []
    for d in docs:
        title = d["fm"].get("title")
        if not title:
            m = re.search(r"^# (.+)$", d["body"], re.M)
            title = m.group(1).strip() if m else os.path.basename(d["path"])
        group = "archive" if d["archived"] else repo.doc_type(d)
        status = repo.doc_status(d)
        row = {"path": d["path"], "group": group, "status": status, "title": str(title),
               "description": str(d["fm"].get("description") or ""), "shared": d["shared"]}
        if group == "prd" and not d["shared"]:
            verified, pending = verification(prd_items(d), test_ids, evidence_ids(d["fm"]))
            row["verified"], row["pending"] = verified, pending
            row["status"] = f"{status} · v{d['fm'].get('version', '?')} · {len(verified)} verified, {len(pending)} pending"
        rows.append(row)
    if args.json:
        data = {"documents": rows, "stats": prd_stats(repo)} if args.stats else rows
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    print("\n".join(HEADER[lang]))
    groups = ORDER + sorted({r["group"] for r in rows} - set(ORDER) - {"archive"}) + ["archive"]
    for g in groups:
        sel = [r for r in rows if r["group"] == g]
        if not sel:
            continue
        print(f"\n## {GROUP[lang].get(g, g)}")
        for r in sel:
            mark = " · shared" if r["shared"] else ""
            print(f"- {r['path']} · {r['status']}{mark}\n  {r['title']}\n  {r['description'] or NO_DESC[lang]}")
    if args.stats:
        print_stats(prd_stats(repo))
    return 0


# --------------------------------------------------------------------------
# check
# --------------------------------------------------------------------------

class Report:
    def __init__(self):
        self.ok, self.info, self.warn, self.fail = [], [], [], []

    def print(self):
        for title, items, mark in (("OK", self.ok, "✓"), ("Info", self.info, "·"),
                                   ("Warnings", self.warn, "!"), ("Failures", self.fail, "✗")):
            if items:
                print(f"\n{title}")
                for x in items:
                    print(f"  {mark} {x}")
        print(f"\nResult: {'FAIL' if self.fail else 'OK'} · {len(self.fail)} failures · {len(self.warn)} warnings")


def _git(repo: Repo, *args) -> str:
    return subprocess.run(["git", "-C", repo.root, *args], capture_output=True, text=True, check=True).stdout


def _comparable(fm: dict) -> dict:
    """Frontmatter without the fields that change without a new version."""
    return {k: v for k, v in fm.items() if k not in ("version", "evidence", "debt", "history")}


SOURCE_PATH_RE = re.compile(r"(?<![\w/.:-])((?:[\w.-]+/)+[\w.-]+\.[A-Za-z0-9]+)(?=$|[\s`:,;)\]])")

ID_ERE = "(REQ|ERR)-[A-Z][A-Z0-9]*-[0-9]{3,}"


def test_ids_at(repo: Repo, rev: str) -> set:
    """IDs cited in test files at a commit."""
    done = subprocess.run(["git", "-C", repo.root, "grep", "-I", "-o", "-E", ID_ERE, rev, "--"],
                          capture_output=True, text=True)
    if done.returncode not in (0, 1):
        raise subprocess.CalledProcessError(done.returncode, "git grep", done.stdout, done.stderr)
    ids = set()
    for line in done.stdout.splitlines():
        parts = line.split(":")
        if len(parts) >= 3 and repo.classify(parts[1]) == "test":
            ids |= ids_in(parts[-1])
    return ids


def _placeholder(value: str) -> bool:
    return "{" in value or "<" in value


def _template_placeholder(value) -> bool:
    return bool(re.search(r"\{[^{}]+\}", str(value or "")))


def _git_lines(repo: Repo, *args) -> list:
    """NUL-separated git output, split."""
    return [x for x in _git(repo, *args).split("\0") if x]


def _merge_base(repo: Repo, base: str) -> str:
    try:
        return _git(repo, "merge-base", base, "HEAD").strip() or base
    except (subprocess.CalledProcessError, FileNotFoundError):
        return base


def changed_files(repo: Repo, base: str, *paths) -> list:
    """(status, old path, new path) changed in the working tree since the merge base with `base`,
    relative to the repository root.

    Raises CalledProcessError or FileNotFoundError when git cannot compare."""
    _git(repo, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
    out = _git_lines(repo, "diff", "--relative", "--name-status", "-M", "-z", _merge_base(repo, base), "--", *paths)
    result, i = [], 0
    while i < len(out):
        status = out[i]
        if status[:1] in "RC":
            result.append((status[:1], out[i + 1], out[i + 2]))
            i += 3
        else:
            result.append((status[:1], out[i + 1], out[i + 1]))
            i += 2
    return result


def run_checks(repo: Repo, today: str, base=None) -> Report:
    r = Report()
    docs = repo.docs()
    live = [d for d in docs if not d["archived"]]
    local_live = [d for d in live if not d["shared"]]

    if not repo.has_config:
        r.fail.append(f"pdd.config.yaml not found in {repo.root}; run from the repository root or pass --root")
    if repo.config_error:
        r.fail.append(f"pdd.config.yaml: {repo.config_error}")
    if repo.has_config and not [d for d in docs if not d["shared"]]:
        r.fail.append(f"no documents found under {repo.docs_dir}/ (check paths.docs in pdd.config.yaml)")

    # 1. frontmatter parseable and description present
    for d in docs:
        if d["fm"].get("_invalid"):
            r.fail.append(f"{d['path']}: invalid frontmatter ({d['fm']['_invalid']})")
    missing = [d["path"] for d in docs if not d["shared"] and not d["fm"].get("_invalid")
               and not d["fm"].get("description")]
    if missing:
        r.fail.append(f"description missing: {', '.join(missing)}")
    elif docs:
        r.ok.append(f"description present in {len([d for d in docs if not d['shared']])} documents")
    for d in local_live:
        for key in ("title", "description"):
            if _template_placeholder(d["fm"].get(key)):
                msg = f"{d['path']}: unfilled template placeholder in {key}"
                (r.warn if repo.doc_status(d) == "draft" else r.fail).append(msg)

    # 2. PRD prefixes (from each PRD's frontmatter), defined and retired IDs.
    # `prds` in pdd.config.yaml is optional (older setups): when present it must agree with the files.
    registered = {}
    for p in repo.config.get("prds") or []:
        if isinstance(p, dict) and p.get("file"):
            registered[norm_path(p["file"])] = str(p.get("prefix") or "")
    for f in registered:
        if not repo.exists(f):
            r.fail.append(f"pdd.config.yaml lists {f} in prds, which does not exist (the prds list is optional: "
                          f"remove the entry or the whole list)")
    defined, owner, items_of, prefixes = set(), {}, {}, {}
    for d in repo.prds():
        items = prd_items(d)
        items_of[d["path"]] = items
        seen = set()
        for i, kind in prd_rows(d):
            if i in seen:
                r.fail.append(f"{d['path']}: {i} starts more than one table row; keep one row per ID "
                              f"and cite it elsewhere outside the first column")
            elif kind is None and i.startswith("REQ-") and not d["shared"]:
                r.warn.append(f"{d['path']}: {i} has no known verification (automated, manual or metric); "
                              f"treated as automated")
            seen.add(i)
        prefix = str(d["fm"].get("prefix") or registered.get(d["path"]) or "")
        if not d["shared"]:
            if not prefix or _template_placeholder(prefix):
                r.fail.append(f"{d['path']}: `prefix` missing in the frontmatter")
                prefix = ""
            elif registered.get(d["path"]) and registered[d["path"]] != prefix:
                r.fail.append(f"{d['path']}: prefix {prefix} differs from pdd.config.yaml ({registered[d['path']]})")
        if prefix:
            if prefix in prefixes:
                r.fail.append(f"prefix {prefix} used by {prefixes[prefix]} and {d['path']}")
            prefixes[prefix] = d["path"]
            wrong = sorted(i for i in items if i.split("-")[1] != prefix)
            if wrong:
                r.fail.append(f"{d['path']}: IDs with another prefix: {', '.join(wrong)}")
        for i in items:
            if i in defined:
                r.fail.append(f"{i} defined twice ({owner[i]} and {d['path']})")
            defined.add(i)
            owner[i] = d["path"]
    retired = {}
    for d in repo.prds(include_obsolete=True):
        if str(d["fm"].get("status")) == "obsolete":
            for i in prd_items(d):
                if i not in defined:
                    retired[i] = d["path"]

    # 3. cited IDs exist and are not retired
    code, tests = repo.code_and_test_files()
    test_ids = set()
    for t in tests:
        test_ids |= ids_in(repo.read(t))
    cited = {}
    for d in local_live:
        if repo.doc_type(d) == "prd":
            continue
        text = d["body"] + " " + " ".join(str(x) for x in as_list(d["fm"].get("covers")))
        for i in ids_in(text):
            cited.setdefault(i, []).append(d["path"])
    for f in code + tests:
        for i in ids_in(repo.read(f)):
            cited.setdefault(i, []).append(f)
    problems = False
    for i, where in sorted(cited.items()):
        if i in defined:
            continue
        problems = True
        if i in retired:
            r.fail.append(f"{i} is retired ({retired[i]} is obsolete; see its split_into or reason) but still cited: "
                          f"{', '.join(sorted(where)[:3])}")
        else:
            r.fail.append(f"{i} cited but not defined in any PRD: {', '.join(sorted(where)[:3])}")
    if not problems:
        r.ok.append("every cited ID exists in an active PRD")

    # 3b. code locations cited as the source of a requirement still exist (a warning: code moves)
    for d in repo.prds(include_shared=False):
        missing = []
        for line in d["body"].split("\n"):
            m = re.match(rf"^\|\s*({ID_RE})\s*\|(.*)$", line.strip())
            if not m:
                continue
            cells = [c.strip() for c in m.group(2).split("|")]
            for cell in cells[:-1]:
                for path in SOURCE_PATH_RE.findall(cell):
                    if not repo.exists(norm_path(path)):
                        missing.append(f"{m.group(1)} → {path}")
        if missing:
            r.warn.append(f"{d['path']}: source not found (moved or renamed?): {'; '.join(missing)}")

    # 4. emitted errors
    emitted = set()
    for f in code:
        emitted |= {i for i in ids_in(repo.read(f)) if i.startswith("ERR-")}
    if emitted and emitted <= defined:
        r.ok.append(f"{len(emitted)} ERR emitted in code, all documented")

    # 5. verification: tests for automated IDs, recorded evidence for manual and metric IDs
    for d in repo.prds(include_shared=False):
        items = items_of[d["path"]]
        for e in as_list(d["fm"].get("evidence")):
            if not isinstance(e, dict) or not e.get("id") or not e.get("evidence"):
                r.fail.append(f"{d['path']}: evidence entries need id and evidence (and by, date)")
        evidence = evidence_ids(d["fm"])
        verified, pending = verification(items, test_ids, evidence)
        if items:
            r.ok.append(f"{d['path']}: {len(verified)} of {len(items)} IDs verified")
        if pending:
            r.info.append(f"{d['path']}: pending, no test or evidence yet (does not fail): {', '.join(pending)}")
        stray = sorted(evidence - set(items))
        if stray:
            r.warn.append(f"{d['path']}: evidence for IDs not in the tables: {', '.join(stray)}")
        if "history" in d["fm"]:
            r.info.append(f"{d['path']}: the `history` field is no longer read (git keeps the history); "
                          f"move any manual evidence to `evidence` and delete it")

    # 6. conformance exceptions
    for d in live:
        if repo.doc_type(d) != "adr":
            continue
        for c in as_list(d["fm"].get("conformance")):
            if not isinstance(c, dict):
                r.fail.append(f"{d['path']}: conformance entries need service, deadline and ticket")
                continue
            deadline = str(c.get("deadline") or "")
            msg = f"{d['path']}: exception for {c.get('service')} until {deadline or '(no deadline)'}"
            try:
                valid_date = bool(deadline) and _dt.date.fromisoformat(deadline) is not None
            except ValueError:
                valid_date = False
            if not deadline or not c.get("ticket") or not c.get("service"):
                r.fail.append(msg + " — needs service, deadline and ticket")
            elif not valid_date:
                r.fail.append(msg + " — deadline must be a date written YYYY-MM-DD")
            elif deadline < today:
                r.fail.append(msg + " — EXPIRED")
            else:
                r.warn.append(msg)

    # 6b. known technical debt (system docs): a reminder, never a failure once it is well formed
    for d in local_live:
        if repo.doc_type(d) != "system-doc":
            continue
        for c in as_list(d["fm"].get("debt")):
            if not isinstance(c, dict) or not c.get("item") or not c.get("ticket") or not c.get("deadline"):
                r.fail.append(f"{d['path']}: debt entries need item, deadline and ticket")
                continue
            deadline = str(c["deadline"])
            try:
                _dt.date.fromisoformat(deadline)
            except ValueError:
                r.fail.append(f"{d['path']}: debt \"{c['item']}\" — deadline must be a date written YYYY-MM-DD")
                continue
            msg = f"{d['path']}: debt \"{c['item']}\" ({c['ticket']}) until {deadline}"
            (r.warn if deadline < today else r.info).append(msg + (" — OVERDUE" if deadline < today else ""))

    # 7. referenced documents and contracts exist
    subdirs = ("prd/", "system/", "adr/", "design/", "customer/", "archive/")
    broken = []
    for d in local_live:
        for ref in set(re.findall(r"`([^`\s]+)`", d["body"])):
            ref = ref.split("@")[0].rstrip(".,;:")
            if ref.endswith(".md") and ref.startswith(repo.docs_dir + "/"):
                target = ref
            elif ref.endswith(".md") and ref.startswith(subdirs):
                target = f"{repo.docs_dir}/{ref}"
            elif ref.startswith(repo.contracts_dir + "/"):
                target = ref
            else:
                continue
            shared_target = ""
            if repo.shared_dir and target.startswith(repo.docs_dir + "/"):
                shared_target = repo.shared_dir + target[len(repo.docs_dir):]
            if _placeholder(target):
                broken.append(f"{d['path']} → {ref} (unfilled placeholder)")
            elif not repo.exists(target) and not (shared_target and repo.exists(shared_target)):
                broken.append(f"{d['path']} → {ref}")
    if broken:
        r.fail.append(f"broken references: {'; '.join(broken)}")
    else:
        r.ok.append("every referenced document and contract exists")

    # 8. verifiable diagrams and paths
    for d in local_live:
        body = d["body"]
        for m in re.finditer(r"<!--\s*pdd:enum\s+(\S+)\s*-->", body):
            target = m.group(1)
            if _placeholder(target) or not repo.exists(target):
                r.fail.append(f"{d['path']}: pdd:enum file not found: {target} (remove the marker if there is no enum)")
                continue
            states = state_names(mermaid_after(body, m.end()))
            text = repo.read(target)
            absent = sorted(s for s in states if not re.search(rf"\b{re.escape(s)}\b", text))
            if absent:
                r.fail.append(f"{d['path']}: states in diagram but not in {target}: {', '.join(absent)}")
            else:
                r.ok.append(f"{d['path']}: {len(states)} diagram states found in {target}")
        for m in re.finditer(r"<!--\s*pdd:entities\s+(\S+)\s*-->", body):
            target = m.group(1).rstrip("/")
            if _placeholder(target) or not repo.exists(target):
                r.fail.append(f"{d['path']}: pdd:entities path not found: {target} (remove the marker if there are no migrations)")
                continue
            entities = entity_names(mermaid_after(body, m.end()))
            text = "\n".join(repo.read(f) for f in repo.walk(target)).lower()
            absent = sorted(e for e in entities if e.lower() not in text)
            if absent:
                r.fail.append(f"{d['path']}: entities in diagram but not in {target}: {', '.join(absent)}")
            else:
                r.ok.append(f"{d['path']}: {len(entities)} diagram entities found in {target}")
        for m in re.finditer(r"<!--\s*pdd:events\s+catalog=(\S+)\s*-->", body):
            target = m.group(1)
            if _placeholder(target) or not repo.exists(target):
                r.fail.append(f"{d['path']}: pdd:events catalog not found: {target}")
                continue
            events = event_names(section_after(body, m.end()))
            catalog = repo.read(target)
            absent = sorted(e for e in events if e not in catalog)
            if absent:
                r.fail.append(f"{d['path']}: events not in the catalog {target}: {', '.join(absent)}")
            else:
                r.ok.append(f"{d['path']}: {len(events)} events found in the catalog {target}")
        for m in re.finditer(r"<!--\s*pdd:paths\s+root=(\S+)\s*-->", body):
            root = m.group(1).rstrip("/")
            if _placeholder(root) or not repo.exists(root):
                r.fail.append(f"{d['path']}: pdd:paths root not found: {root}")
                continue
            paths = re.findall(r"`([^`\s]+/[^`\s]*|[^`\s]+\.[A-Za-z0-9]+)`", section_after(body, m.end()))
            absent = [p for p in paths if not repo.exists(f"{root}/{p}")]
            if absent:
                r.fail.append(f"{d['path']}: paths not found under {root}: {', '.join(absent)}")
            elif not paths:
                r.warn.append(f"{d['path']}: pdd:paths marker with no paths under it")
            else:
                r.ok.append(f"{d['path']}: {len(paths)} module paths exist under {root}")

    # 9. against the base branch: regressions, new versions for changed documents, immutable ADRs
    if base:
        try:
            changed = changed_files(repo, base, repo.docs_dir)
            mb = _merge_base(repo, base)
            base_tests = test_ids_at(repo, mb)
        except subprocess.CalledProcessError as exc:
            detail = (exc.stderr or "").strip() or f"{base} is not a commit"
            r.fail.append(f"could not compare with {base}: {detail}")
            changed, mb, base_tests = [], base, set()
        except FileNotFoundError:
            r.fail.append("could not compare: git is not installed")
            changed, mb, base_tests = [], base, set()
        for d in repo.prds(include_shared=False):
            lost = sorted(i for i, k in items_of[d["path"]].items()
                          if k == "automated" and i in base_tests and i not in test_ids)
            if lost:
                r.fail.append(f"{d['path']}: IDs that had tests in {base} and lost them (regression): {', '.join(lost)}")
        for status, old_rel, rel in changed:
            if status == "D" or not rel.endswith(".md") or not repo.exists(rel):
                continue
            fm, body = split_frontmatter(repo.read(rel))
            try:
                old_fm, old_body = split_frontmatter(_git(repo, "show", f"{mb}:./{old_rel}"))
            except subprocess.CalledProcessError:
                continue
            kind = str(fm.get("type"))
            if kind in VERSIONED_TYPES:
                if body.strip() == old_body.strip() and _comparable(fm) == _comparable(old_fm):
                    continue
                new_v, old_v = semver(fm.get("version")), semver(old_fm.get("version"))
                if new_v == old_v:
                    r.fail.append(f"{rel}: changed without a new version")
                elif new_v < old_v:
                    r.fail.append(f"{rel}: version went down ({old_fm.get('version')} → {fm.get('version')})")
                elif kind == "prd":
                    old_rows, new_rows = row_texts(old_body), row_texts(body)
                    ids = sorted(i for i in set(old_rows) | set(new_rows) if old_rows.get(i) != new_rows.get(i))
                    if ids and new_v[:2] == old_v[:2]:
                        r.fail.append(f"{rel}: a patch version cannot add, change or remove requirements "
                                      f"({', '.join(ids)}); use a minor or major version")
                    elif ids:
                        r.info.append(f"{rel}: requirements added, changed or removed in this branch: {', '.join(ids)} "
                                      f"(update the tests that cite them)")
            elif kind == "adr" and str(old_fm.get("status")) == "accepted" and str(fm.get("status")) == "accepted":
                strip = lambda f: {k: v for k, v in f.items() if k != "conformance"}  # noqa: E731
                if strip(fm) != strip(old_fm) or body.strip() != old_body.strip():
                    r.fail.append(f"{rel}: accepted ADR edited; write a new ADR that supersedes it")
    return r


def cmd_check(repo: Repo, args) -> int:
    report = run_checks(repo, args.today, args.base)
    mut = ((repo.config.get("checks") or {}).get("mutation") or {})
    enabled = str(mut.get("enabled", "false")).lower() == "true"
    if args.mutation or (enabled and args.base):
        command = mut.get("command")
        if not command:
            report.warn.append("mutation requested but checks.mutation.command is not set")
        else:
            files, git_error = [], ""
            if args.base:
                try:
                    code_files, _ = repo.code_and_test_files()
                    code_set = set(code_files)
                    files = [new for status, _, new in changed_files(repo, args.base)
                             if status != "D" and new in code_set]
                except subprocess.CalledProcessError as exc:
                    git_error = (exc.stderr or "").strip() or f"{args.base} is not a commit"
                except FileNotFoundError:
                    git_error = "git is not installed"
            if git_error:
                report.fail.append(f"mutation: could not list changed files: {git_error}")
            elif args.base and not files:
                report.info.append("mutation skipped: no changed code files")
            else:
                if not args.base:
                    report.info.append("mutation without --base: {files} is empty, so the command runs on the whole code base")
                cmd = str(command).replace("{files}", shlex.quote(",".join(files)) if files else "''")
                out = sys.stderr if args.json else None
                done = subprocess.run(cmd, shell=True, cwd=repo.root, stdout=out)
                (report.ok if done.returncode == 0 else report.fail).append(f"mutation command exited {done.returncode}")
    if args.json:
        print(json.dumps(report.__dict__, ensure_ascii=False, indent=2))
    else:
        report.print()
    return 1 if report.fail else 0


# --------------------------------------------------------------------------
# verify
# --------------------------------------------------------------------------

def cmd_verify(repo: Repo, args) -> int:
    print("pdd verify is no longer needed: verification is computed from tests and evidence by `pdd check` "
          "and `pdd index`. Remove the verify job from .github/workflows/pdd.yml.")
    return 0


# --------------------------------------------------------------------------
# history
# --------------------------------------------------------------------------

def cmd_history(repo: Repo, args) -> int:
    rel = norm_path(args.file)
    commits = doc_commits(repo, rel)
    if not commits:
        print(f"No commits found for {rel} (is it committed, and is this a git repository?)")
        return 1
    if args.show:
        match = [c for c in commits if c["version"] == args.show]
        if not match:
            print(f"{rel} has no committed version {args.show}. Versions: "
                  f"{', '.join(dict.fromkeys(c['version'] for c in commits if c['version']))}")
            return 1
        sys.stdout.write(match[-1]["text"])
        return 0
    if args.json:
        print(json.dumps([{k: v for k, v in c.items() if k != "text"} for c in commits], ensure_ascii=False, indent=2))
        return 0
    print(f"# {rel}\n")
    print("| Version | Date | Commit | Message |")
    print("|---|---|---|---|")
    previous = None
    rows = []
    for c in commits:
        label = c["version"] if c["version"] != previous else ""
        previous = c["version"]
        rows.append(f"| {label} | {c['date']} | {c['commit'][:7]} | {c['subject']} |")
    print("\n".join(reversed(rows)))
    print(f"\nWhy each version changed: `git show <commit>`. Text of a version: "
          f"`pdd history {rel} --show <version>`.")
    return 0


# --------------------------------------------------------------------------

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="pdd", description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    parser.add_argument("--version", action="version", version=f"pdd {VERSION}")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("index", help="list documents with title and description")
    p.add_argument("--archive", action="store_true", help="include the archive")
    p.add_argument("--stats", action="store_true",
                   help="add per-PRD stability and review stats (not for context-free reviewers)")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("check", help="static checks; exit 1 on failure")
    p.add_argument("--base", help="git ref to compare against (regressions, new versions, ADR immutability; "
                                  "runs mutation when checks.mutation.enabled is true)")
    p.add_argument("--today", default=_dt.date.today().isoformat())
    p.add_argument("--mutation", action="store_true", help="run checks.mutation.command even if not enabled")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("history", help="versions of a document, read from git")
    p.add_argument("file", help="document path, relative to the repository root")
    p.add_argument("--show", metavar="VERSION", help="print the text of that version")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("verify", help=argparse.SUPPRESS)
    p.add_argument("--today")
    p.add_argument("--dry-run", action="store_true")

    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    repo = Repo(args.root)
    return {"index": cmd_index, "check": cmd_check, "history": cmd_history,
            "verify": cmd_verify}[args.cmd](repo, args)


if __name__ == "__main__":
    sys.exit(main())
