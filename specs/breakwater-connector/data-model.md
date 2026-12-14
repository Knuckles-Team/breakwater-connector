# Data model: breakwater-connector

Each record class below is declared in `breakwater_connector/ontology/breakwater.ttl` under the core class named in the Parent column. The Source column names the client prefix in `breakwater_connector/connector_sources.py` that serves it. A record keeps the upstream fields it was read with; the connector adds no field of its own.

| Class | Parent | Source | Identity and key fields |
|-------|--------|--------|-------------------------|
| `NdbcObservation` | `core:Observation` | `ndbc` | station identifier, observation time, measured values |
| `UsgsWaterObservation` | `core:Observation` | `usgs_water` | site number, parameter code, time, value |
| `UsgsOgcFeature` | `core:Observation` | `usgs_water_api` | feature identifier, monitoring location, time, value |
| `TideObservation` | `core:Observation` | `tides` | station identifier, product, time, value |
| `FloodHazardArea` | `core:Region` | `fema_nfhl` | flood zone code, base flood elevation, polygon |
| `StormTrack` | `core:Event` | `nhc` | storm identifier, name, current position |
| `StormSurgeHazard` | `core:Observation` | `surge` | map layer, hurricane category, minimum and maximum surge height, polygon |
| `StormTrackPoint` | `core:Observation` | `ibtracs` | storm identifier, season, point time, wind speed, distance to land |

`StormTrackPoint` records of one storm order by point time. The distance to land field carries the inland reach of a track point.
