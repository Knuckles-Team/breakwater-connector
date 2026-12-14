"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="ndbc_latest_obs",
        source_id="ndbc_ndbc_observation",
        record_type="NdbcObservation",
        id_field="id",
        ontology_class="NdbcObservation",
        fields={"id": "id"},
    ),
    source_meta(
        tool="usgs_water_instantaneous_values",
        source_id="usgs_water_usgs_water_observation",
        record_type="UsgsWaterObservation",
        id_field="id",
        ontology_class="UsgsWaterObservation",
        fields={"id": "id"},
    ),
    source_meta(
        tool="usgs_water_api_ogc_landing",
        source_id="usgs_water_api_usgs_ogc_feature",
        record_type="UsgsOgcFeature",
        id_field="id",
        ontology_class="UsgsOgcFeature",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tides_datagetter",
        source_id="tides_tide_observation",
        record_type="TideObservation",
        id_field="id",
        ontology_class="TideObservation",
        fields={"id": "id"},
    ),
    source_meta(
        tool="fema_nfhl_flood_boundary_query",
        source_id="fema_nfhl_flood_hazard_area",
        record_type="FloodHazardArea",
        id_field="id",
        ontology_class="FloodHazardArea",
        fields={"id": "id"},
    ),
    source_meta(
        tool="nhc_current_storms",
        source_id="nhc_storm_track",
        record_type="StormTrack",
        id_field="id",
        ontology_class="StormTrack",
        fields={"id": "id"},
    ),
    source_meta(
        tool="surge_hazard_query",
        source_id="surge_storm_surge_hazard",
        record_type="StormSurgeHazard",
        id_field="id",
        ontology_class="StormSurgeHazard",
        fields={"id": "id"},
    ),
    source_meta(
        tool="ibtracs_storm_track_history",
        source_id="ibtracs_storm_track_point",
        record_type="StormTrackPoint",
        id_field="id",
        ontology_class="StormTrackPoint",
        fields={"id": "id"},
    ),
    source_meta(
        tool="atlas14_rainfall_frequency",
        source_id="atlas14_rainfall_frequency",
        record_type="RainfallFrequency",
        id_field="id",
        ontology_class="RainfallFrequency",
        fields={"id": "id"},
    ),
)
