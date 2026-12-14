"""MCP connector for Breakwater."""

from scion_sdk.connector import Connector

from .api_client import (
    Atlas14Api,
    FemaNfhlApi,
    IbtracsApi,
    NdbcApi,
    NhcApi,
    SurgeApi,
    TidesApi,
    UsgsWaterApi,
    UsgsWaterApiApi,
)
from .auth import (
    get_atlas14_client,
    get_fema_nfhl_client,
    get_ibtracs_client,
    get_ndbc_client,
    get_nhc_client,
    get_surge_client,
    get_tides_client,
    get_usgs_water_api_client,
    get_usgs_water_client,
)

connector = Connector(
    api=NdbcApi,
    get_client=get_ndbc_client,
    tool_prefix="ndbc",
    verbose_targets=(
        {
            "client_cls": UsgsWaterApi,
            "get_client": get_usgs_water_client,
            "prefix": "usgs_water",
        },
        {
            "client_cls": UsgsWaterApiApi,
            "get_client": get_usgs_water_api_client,
            "prefix": "usgs_water_api",
        },
        {"client_cls": TidesApi, "get_client": get_tides_client, "prefix": "tides"},
        {
            "client_cls": FemaNfhlApi,
            "get_client": get_fema_nfhl_client,
            "prefix": "fema_nfhl",
        },
        {"client_cls": NhcApi, "get_client": get_nhc_client, "prefix": "nhc"},
        {"client_cls": SurgeApi, "get_client": get_surge_client, "prefix": "surge"},
        {
            "client_cls": IbtracsApi,
            "get_client": get_ibtracs_client,
            "prefix": "ibtracs",
        },
        {
            "client_cls": Atlas14Api,
            "get_client": get_atlas14_client,
            "prefix": "atlas14",
        },
    ),
    instructions="Operate Breakwater. Read before you change; confirm before you delete.",
)
