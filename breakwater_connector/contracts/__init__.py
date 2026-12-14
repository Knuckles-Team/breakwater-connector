"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .fema_nfhl_arcgis import FEMA_NFHL_ARCGIS_CONTRACTS, FEMA_NFHL_ARCGIS_LINKS
from .ndbc_activestations_xml import (
    NDBC_ACTIVESTATIONS_XML_CONTRACTS,
    NDBC_ACTIVESTATIONS_XML_LINKS,
)
from .ndbc_data import NDBC_DATA_CONTRACTS, NDBC_DATA_LINKS
from .ndbc_metadata import NDBC_METADATA_CONTRACTS, NDBC_METADATA_LINKS
from .nhc_current_storms_json import (
    NHC_CURRENT_STORMS_JSON_CONTRACTS,
    NHC_CURRENT_STORMS_JSON_LINKS,
)
from .tides_api import TIDES_API_CONTRACTS, TIDES_API_LINKS
from .usgs_water_api_ogcapi import (
    USGS_WATER_API_OGCAPI_CONTRACTS,
    USGS_WATER_API_OGCAPI_LINKS,
)
from .usgs_water_nwis import USGS_WATER_NWIS_CONTRACTS, USGS_WATER_NWIS_LINKS

CONTRACTS = (
    *NDBC_DATA_CONTRACTS,
    *NDBC_ACTIVESTATIONS_XML_CONTRACTS,
    *NDBC_METADATA_CONTRACTS,
    *USGS_WATER_NWIS_CONTRACTS,
    *USGS_WATER_API_OGCAPI_CONTRACTS,
    *TIDES_API_CONTRACTS,
    *FEMA_NFHL_ARCGIS_CONTRACTS,
    *NHC_CURRENT_STORMS_JSON_CONTRACTS,
)
LINKS = (
    *NDBC_DATA_LINKS,
    *NDBC_ACTIVESTATIONS_XML_LINKS,
    *NDBC_METADATA_LINKS,
    *USGS_WATER_NWIS_LINKS,
    *USGS_WATER_API_OGCAPI_LINKS,
    *TIDES_API_LINKS,
    *FEMA_NFHL_ARCGIS_LINKS,
    *NHC_CURRENT_STORMS_JSON_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "ndbc-data",
            "ndbc-activestations-xml",
            "ndbc-metadata",
            "usgs_water-nwis",
            "usgs_water_api-ogcapi",
            "tides-api",
            "fema_nfhl-arcgis",
            "nhc-current-storms-json",
        ),
    ),
)
