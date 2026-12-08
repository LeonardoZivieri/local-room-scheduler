# Tickets adapter · GitHub Issues

The only place that knows how to talk to the ticket tool. To switch tools (Jira, Linear), rewrite this file keeping the same operations.

## Conventions

- **Title:** `[<ID>] <summary>`, where `<ID>` is the main REQ or ERR.
- **Body** always ends with this section, which is what PDD reads:

  ```markdown
  ## Traceability
  - IDs: REQ-X-001, ERR-X-002
  - PRD: docs/prd/<file>.md@<version>
  - Design: docs/design/<file>.md (when there is one)
  - Service: <service>
  ```

- **Labels:** `pdd`, `service:<name>`, plus `pdd:gap` for a gap found in the lean flow or `bug` when the code diverges from a document.

## Setup (once)

Labels must exist before `gh issue create` can use them:

```
gh label create pdd --repo LeonardoZivieri/local-room-scheduler --force
gh label create pdd:gap --repo LeonardoZivieri/local-room-scheduler --force
gh label create bug --repo LeonardoZivieri/local-room-scheduler --force
gh label create service:<name> --repo LeonardoZivieri/local-room-scheduler --force   # one per service in pdd.config.yaml
```

## Operations

Write each body to a temporary file outside the repository (for example `$(mktemp)`), shown below as `body.md`.

| Operation | Command |
|---|---|
| Create | `gh issue create --repo LeonardoZivieri/local-room-scheduler --title "[ID] summary" --body-file body.md --label pdd,service:<name>` |
| Find by ID | `gh issue list --repo LeonardoZivieri/local-room-scheduler --state all --search "<ID> in:title,body" --json number,title,state` |
| Update | `gh issue edit <number> --repo LeonardoZivieri/local-room-scheduler --body-file body.md` |
| Close | `gh issue close <number> --repo LeonardoZivieri/local-room-scheduler --comment "Delivered in <PR>"` |
| Comment | `gh issue comment <number> --repo LeonardoZivieri/local-room-scheduler --body "<text>"` |

## Rules

- Before creating, always **find by ID**: if an open ticket already cites the ID, update it instead.
- Closing a ticket never changes the PRD. An ID counts as verified as soon as a test cites it.
