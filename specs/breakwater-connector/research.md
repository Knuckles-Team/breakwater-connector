# CONN-BREAKWATER-CONNECTOR — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `breakwater_connector/__init__.py:28` declares the SDK `Connector` over the brief's clients, one prefix per upstream.
- Caller: each served tool calls `breakwater_connector/api_client.py:56` (the brief's operations).
- Guard: `breakwater_connector/api_client.py:50` refuses an empty id before any request.
- Client: `breakwater_connector/auth.py:21` builds the SDK-governed HTTP client of each upstream.
- Contract: `breakwater_connector/connector_contracts.py:9` re-exports the served tuples; the declarations live one module per resource in `breakwater_connector/contracts/`, each step declaring the refusals its call can produce.
- Source declaration: `breakwater_connector/connector_sources.py:7` holds the declared sources.
- Ontology: `breakwater_connector/ontology/breakwater.ttl:10` declares the record classes with their catalog parents and the join properties.
- Tests: `tests/test_api_client.py:389` binds row `CONN-BREAKWATER-CONNECTOR-R001`.
- Existing rows: `CONN-BREAKWATER-CONNECTOR-R001`, `CONN-BREAKWATER-CONNECTOR-R002`, `CONN-BREAKWATER-CONNECTOR-R003` in [requirements.md](requirements.md).
- Test of the guard: `tests/test_api_client.py:495` binds row `CONN-BREAKWATER-CONNECTOR-R002`.
- Refusals: `tests/test_api_client.py:440` binds row `CONN-BREAKWATER-CONNECTOR-R002` over every contract step.
- Join test: `tests/test_ontology.py:29` binds row `CONN-BREAKWATER-CONNECTOR-R003`.
- Cross-repo row: `SCION-CONNECTOR-CONTROL-R019.1` (the SDK components the connector builds on).

## Assumptions

- A-1: The upstreams, their auth and their operations come from the connector brief. Status: decided D-1. Decision: the SDK client factory owns transport, authentication and TLS of each upstream.
- A-2: The operations are the brief's real ones. Status: decided D-2. Decision: extend the operations and the rows in the same change.
- A-3: An empty id is the one input the connector guards. Status: resolved-by-fact `breakwater_connector/api_client.py:50`. Decision: guard that one input and let the provider refuse the rest.

## Gap sweep

- crud: `CONN-BREAKWATER-CONNECTOR-R001`
- consumers: `CONN-BREAKWATER-CONNECTOR-R001`
- config: n/a: each upstream owns its base-URL and credential variables through the SDK client factory
- docs: n/a: README and packaged skills describe the tools; no row owns prose
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: `CONN-BREAKWATER-CONNECTOR-R002`
- performance: n/a: one provider request per call, bounded by the SDK client
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-BREAKWATER-CONNECTOR-R001`

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; re-run it once the index is available
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only

## Decisions

- D-1: The brief names the upstreams and their auth; the SDK client factory owns the wire.
- D-2: The generated operations are the brief's; the connector author extends the rows in the same change.
- D-3: The fleet joins are stated in the spec and the join properties are declared in the ontology.

## Alternatives

- One generic tool with an action argument. Rejected: each operation is its own tool so risk classes and approvals attach to one operation.
- A hand-written HTTP client. Rejected: the SDK client factory owns authentication, TLS, retries and rotation.
- Declare the join classes in another connector's pack. Rejected: the fleet joins classes through the catalog parents and the join properties this pack declares.

## Review

- Author: the scaffold, from the sample operations; the authoring agent replaces this line with its own name
- Reviewer: pending. A different agent must run `spec-red-team`, replace this line with its own name and close every finding it records; the scaffold never claims a review happened
