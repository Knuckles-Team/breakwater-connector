# CONN-BREAKWATER-CONNECTOR — Breakwater connector

Owner: breakwater-connector.

## Outcome

The Breakwater connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Breakwater.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Breakwater operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Breakwater tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Breakwater upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Breakwater record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which parcels and communities fall in the flood hazard zones and storm tracks that breakwater monitors?

- Join keys: NFHL FIRM panel and zone codes to parcel geography; storm names to community alerts
- OWL: FloodHazardArea floodZoneRegion core:Region
- SHACL: every flood hazard area names the region it covers
- UQL: SELECT ?f ?r WHERE { ?f a bw:FloodHazardArea ; bw:floodZoneRegion ?r }

The join properties the ontology declares for this question:

- `:floodZoneRegion` joins `:FloodHazardArea` onto the declared core class `core:Region`.

### CQ-2 Which breakwater observations and flood zones overlap the species ranges and wetlands that fieldguide and stratigraph map?

- Join keys: gauge and buoy coordinates to species range and wetland polygons
- OWL: NdbcObservation observationPlace core:Place; UsgsWaterObservation gaugeRegion core:Region; TideObservation tideStationPlace core:Place
- SHACL: every observation names a place; every gauge names a region
- UQL: SELECT ?o ?p WHERE { ?o a bw:NdbcObservation ; bw:observationPlace ?p }

The join properties the ontology declares for this question:

- `:observationPlace` joins `:NdbcObservation` onto the declared core class `core:Place`.
- `:gaugeRegion` joins `:UsgsWaterObservation` onto the declared core class `core:Region`.
- `:tideStationPlace` joins `:TideObservation` onto the declared core class `core:Place`.

### CQ-3 Which breakwater gauges and storm tracks correspond to the utility and groundwater records that utilityline holds for the same watershed?

- Join keys: OGC feature ids and storm names to watershed utilities and species ranges
- OWL: UsgsOgcFeature ogcFeatureRegion core:Region; StormTrack stormEventTrack core:Incident
- SHACL: every OGC feature names a region; every storm track names an incident
- UQL: SELECT ?g ?r WHERE { ?g a bw:UsgsOgcFeature ; bw:ogcFeatureRegion ?r }

The join properties the ontology declares for this question:

- `:ogcFeatureRegion` joins `:UsgsOgcFeature` onto the declared core class `core:Region`.
- `:stormEventTrack` joins `:StormTrack` onto the declared core class `core:Incident`.

### CQ-4 Which storm surge hazard polygons and storm track points reach the parcels and communities that deedline and townsquare catalog?

- Join keys: surge polygon geometry and track point coordinates to parcel and community geography
- OWL: StormSurgeHazard surgeHazardRegion core:Region; StormTrackPoint trackPointPlace core:Place; RainfallFrequency rainfallPlace core:Place
- SHACL: every surge hazard names the region it covers; every track point names a place; every rainfall frequency table names a place
- UQL: SELECT ?h ?r WHERE { ?h a bw:StormSurgeHazard ; bw:surgeHazardRegion ?r }

The join properties the ontology declares for this question:

- `:surgeHazardRegion` joins `:StormSurgeHazard` onto the declared core class `core:Region`.
- `:trackPointPlace` joins `:StormTrackPoint` onto the declared core class `core:Place`.
- `:rainfallPlace` joins `:RainfallFrequency` onto the declared core class `core:Place`.
