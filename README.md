# breakwater-connector

![PyPI - Version](https://img.shields.io/pypi/v/breakwater-connector)
![PyPI - License](https://img.shields.io/pypi/l/breakwater-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/breakwater-connector)

> MCP connector for Breakwater.

## Overview

The connector serves the Breakwater API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `ndbc_latest_obs` | Latest observations from every active station |
| `ndbc_active_stations` | Active station list as XML |
| `ndbc_station_metadata` | Station metadata as XML |
| `ndbc_realtime_station` | Realtime data for one station (last 45 days) |
| `usgs_water_instantaneous_values` | Near-real-time water measurements |
| `usgs_water_daily_values` | Historical daily values |
| `usgs_water_site_service` | Monitoring site metadata |
| `usgs_water_statistics` | Daily, monthly and annual statistics |
| `usgs_water_api_ogc_landing` | OGC API landing page |
| `usgs_water_api_ogc_collections` | OGC API collections |
| `usgs_water_api_continuous_items` | Continuous (real-time) observations |
| `usgs_water_api_daily_items` | Daily value observations |
| `usgs_water_api_monitoring_locations` | Monitoring location metadata |
| `usgs_water_api_time_series_metadata` | Time series metadata |
| `tides_datagetter` | CO-OPS observations and predictions; product selects water_level, predictions, hourly_height, daily_max_min, currents, currents_predictions, visibility, wind |
| `fema_nfhl_flood_boundary_query` | Flood hazard boundary features (NFHL layer 27) |
| `fema_nfhl_bfe_query` | Base flood elevation features (NFHL layer 16) |
| `nhc_current_storms` | Currently active named storms |
| `surge_hazard_query` | Storm surge hazard polygons of one StormSurgeRisk map layer (a hurricane category footprint) for a bounding box, with the surge height bounds per polygon |
| `ibtracs_storm_track_history` | Best-track points of a storm (where SID) or a season (where SEASON) in time order, with wind speed and the distance to land fields |
| `ibtracs_storm_season_index` | Distinct storm identifiers and names of one season |
| `atlas14_rainfall_frequency` | Point precipitation frequency table (depth by duration and return period) for a latitude and longitude |

## Data sources

Declared in `breakwater_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `ndbc_ndbc_observation` | `ndbc_latest_obs` | `NdbcObservation` |
| `usgs_water_usgs_water_observation` | `usgs_water_instantaneous_values` | `UsgsWaterObservation` |
| `usgs_water_api_usgs_ogc_feature` | `usgs_water_api_ogc_landing` | `UsgsOgcFeature` |
| `tides_tide_observation` | `tides_datagetter` | `TideObservation` |
| `fema_nfhl_flood_hazard_area` | `fema_nfhl_flood_boundary_query` | `FloodHazardArea` |
| `nhc_storm_track` | `nhc_current_storms` | `StormTrack` |
| `surge_storm_surge_hazard` | `surge_hazard_query` | `StormSurgeHazard` |
| `ibtracs_storm_track_point` | `ibtracs_storm_track_history` | `StormTrackPoint` |
| `atlas14_rainfall_frequency` | `atlas14_rainfall_frequency` | `RainfallFrequency` |

## Installation

```bash
pip install breakwater-connector
breakwater-connector --transport stdio
```

For HTTP, `breakwater-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `BREAKWATER_NDBC_BASE_URL` | Endpoint | The ndbc API base URL. |
| `BREAKWATER_USGS_BASE_URL` | Endpoint | The usgs_water API base URL. |
| `BREAKWATER_USGS_API_BASE_URL` | Endpoint | The usgs_water_api API base URL. |
| `BREAKWATER_TIDES_BASE_URL` | Endpoint | The tides API base URL. |
| `BREAKWATER_FEMA_BASE_URL` | Endpoint | The fema_nfhl API base URL. |
| `BREAKWATER_NHC_BASE_URL` | Endpoint | The nhc API base URL. |
| `BREAKWATER_SURGE_BASE_URL` | Endpoint | The surge API base URL. |
| `BREAKWATER_IBTRACS_BASE_URL` | Endpoint | The ibtracs API base URL. |
| `BREAKWATER_ATLAS14_BASE_URL` | Endpoint | The atlas14 API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/breakwater-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/breakwater-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
