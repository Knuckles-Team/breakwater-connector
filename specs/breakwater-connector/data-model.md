# CONN-BREAKWATER-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-BREAKWATER-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `breakwater_connector/ontology/breakwater.ttl`.

## Record classes

- `NdbcObservation` (Ndbc Observation) rolls up onto `core:Observation`, `core:Concept`.
  - Source `ndbc_ndbc_observation` read by `ndbc_latest_obs`; the id is `id`; fields: `id` from `id`.
- `UsgsWaterObservation` (Usgs Water Observation) rolls up onto `core:Observation`, `core:Concept`.
  - Source `usgs_water_usgs_water_observation` read by `usgs_water_instantaneous_values`; the id is `id`; fields: `id` from `id`.
- `UsgsOgcFeature` (Usgs Ogc Feature) rolls up onto `core:Observation`, `core:Concept`.
  - Source `usgs_water_api_usgs_ogc_feature` read by `usgs_water_api_ogc_landing`; the id is `id`; fields: `id` from `id`.
- `TideObservation` (Tide Observation) rolls up onto `core:Observation`, `core:Concept`.
  - Source `tides_tide_observation` read by `tides_datagetter`; the id is `id`; fields: `id` from `id`.
- `FloodHazardArea` (Flood Hazard Area) rolls up onto `core:Region`, `core:Concept`.
  - Source `fema_nfhl_flood_hazard_area` read by `fema_nfhl_flood_boundary_query`; the id is `id`; fields: `id` from `id`.
- `StormTrack` (Storm Track) rolls up onto `core:Event`, `core:Concept`.
  - Source `nhc_storm_track` read by `nhc_current_storms`; the id is `id`; fields: `id` from `id`.
- `StormSurgeHazard` (Storm Surge Hazard) rolls up onto `core:Observation`, `core:Concept`.
  - Source `surge_storm_surge_hazard` read by `surge_hazard_query`; the id is `id`; fields: `id` from `id`.
- `StormTrackPoint` (Storm Track Point) rolls up onto `core:Observation`, `core:Concept`.
  - Source `ibtracs_storm_track_point` read by `ibtracs_storm_track_history`; the id is `id`; fields: `id` from `id`.
- `RainfallFrequency` (Rainfall Frequency) rolls up onto `core:Observation`, `core:Concept`.
  - Source `atlas14_rainfall_frequency` read by `atlas14_rainfall_frequency`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `floodZoneRegion` joins `FloodHazardArea` onto the core class `Region`.
- `observationPlace` joins `NdbcObservation` onto the core class `Place`.
- `gaugeRegion` joins `UsgsWaterObservation` onto the core class `Region`.
- `tideStationPlace` joins `TideObservation` onto the core class `Place`.
- `ogcFeatureRegion` joins `UsgsOgcFeature` onto the core class `Region`.
- `stormEventTrack` joins `StormTrack` onto the core class `Incident`.
- `surgeHazardRegion` joins `StormSurgeHazard` onto the core class `Region`.
- `trackPointPlace` joins `StormTrackPoint` onto the core class `Place`.
- `rainfallPlace` joins `RainfallFrequency` onto the core class `Place`.

## Identity and key fields

A record keeps the upstream fields it was read with; the connector adds no field of its own.

| Class | Identity and key fields |
|-------|-------------------------|
| `NdbcObservation` | station identifier, observation time, measured values |
| `UsgsWaterObservation` | site number, parameter code, time, value |
| `UsgsOgcFeature` | feature identifier, monitoring location, time, value |
| `TideObservation` | station identifier, product, time, value |
| `FloodHazardArea` | flood zone code, base flood elevation, polygon |
| `StormTrack` | storm identifier, name, current position |
| `StormSurgeHazard` | map layer, hurricane category, minimum and maximum surge height, polygon |
| `StormTrackPoint` | storm identifier, season, point time, wind speed, distance to land |

`StormTrackPoint` records of one storm order by point time. The distance to land field carries the inland reach of a track point.
