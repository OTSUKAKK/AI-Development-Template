# System Architecture — Draft until approved

## System boundary

[Services, devices, external systems, trust boundaries and deployment environment.]

## Modules and ownership

| Module | Responsibility | Owned paths | Public interface | Dependencies |
| --- | --- | --- | --- | --- |
| [module] | [purpose] | [path] | [contract] | [module] |

## Key data models

[Define entities, identifiers, persistence, lifecycle, migrations.]

## Interface contracts

Link versioned files in `specs/interfaces/` (OpenAPI, types or concise Markdown contracts). Assign a change approval owner. Do not let parallel implementers independently invent incompatible API formats.

## Architecture risks

[Security boundaries, reliability, performance, failure modes, third-party risks, costs.]

## Decision references

See `memory/DECISIONS.md`. Do not silently change an approved boundary. Create an ADR for substantive changes.
