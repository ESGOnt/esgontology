# Ontology Governance

## Change process
1. Propose change with ADR in docs/adr/.
2. Plan mode: show proposed model/migration and wait for approval.
3. Implement in small commits (Conventional Commits).
4. Run `make ontology-check`.
5. Update CHANGELOG.md.

## Approval rules
- Semantic changes (new/removed class, changed domain/range, merged terms) require explicit approval.
- Mechanical fixes (labels, definitions, metadata) may be applied automatically.

## Deprecation policy
- Never delete a released term.
- Mark deprecated with owl:deprecated true and dcterms:isReplacedBy.
- Keep old IRIs resolvable.
