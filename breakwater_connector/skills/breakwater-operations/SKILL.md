---
name: breakwater-operations
skill_type: skill
domain: connector
description: Operate Breakwater through its MCP tools. Use when reading or changing Breakwater records.
---

# Breakwater operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Ndbc
- `ndbc_latest_obs`: read. Latest observations from every active station.
- `ndbc_active_stations`: read. Active station list as XML.
- `ndbc_station_metadata`: read. Station metadata as XML.
- `ndbc_realtime_station`: read. Realtime data for one station (last 45 days).

## Usgs Water
- `usgs_water_instantaneous_values`: read. Near-real-time water measurements.
- `usgs_water_daily_values`: read. Historical daily values.
- `usgs_water_site_service`: read. Monitoring site metadata.
- `usgs_water_statistics`: read. Daily, monthly and annual statistics.

## Usgs Water Api
- `usgs_water_api_ogc_landing`: read. OGC API landing page.
- `usgs_water_api_ogc_collections`: read. OGC API collections.
- `usgs_water_api_continuous_items`: read. Continuous (real-time) observations.
- `usgs_water_api_daily_items`: read. Daily value observations.
- `usgs_water_api_monitoring_locations`: read. Monitoring location metadata.
- `usgs_water_api_time_series_metadata`: read. Time series metadata.

## Tides
- `tides_datagetter`: read. CO-OPS observations and predictions; product selects water_level, predictions, hourly_height, daily_max_min, currents, currents_predictions, visibility, wind.

## Fema Nfhl
- `fema_nfhl_flood_boundary_query`: read. Flood hazard boundary features (NFHL layer 27).
- `fema_nfhl_bfe_query`: read. Base flood elevation features (NFHL layer 16).

## Nhc
- `nhc_current_storms`: read. Currently active named storms.
