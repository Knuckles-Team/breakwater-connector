"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "ndbc_ndbc_observation",
        ("NdbcObservation",),
        "BREAKWATER_NDBC_BASE_URL",
        "ndbc_latest_obs",
        federation_key="id",
    ),
    DataLocation(
        "usgs_water_usgs_water_observation",
        ("UsgsWaterObservation",),
        "BREAKWATER_USGS_BASE_URL",
        "usgs_water_instantaneous_values",
        federation_key="id",
    ),
    DataLocation(
        "usgs_water_api_usgs_ogc_feature",
        ("UsgsOgcFeature",),
        "BREAKWATER_USGS_API_BASE_URL",
        "usgs_water_api_ogc_landing",
        federation_key="id",
    ),
    DataLocation(
        "tides_tide_observation",
        ("TideObservation",),
        "BREAKWATER_TIDES_BASE_URL",
        "tides_datagetter",
        federation_key="id",
    ),
    DataLocation(
        "fema_nfhl_flood_hazard_area",
        ("FloodHazardArea",),
        "BREAKWATER_FEMA_BASE_URL",
        "fema_nfhl_flood_boundary_query",
        federation_key="id",
    ),
    DataLocation(
        "nhc_storm_track",
        ("StormTrack",),
        "BREAKWATER_NHC_BASE_URL",
        "nhc_current_storms",
        federation_key="id",
    ),
)
