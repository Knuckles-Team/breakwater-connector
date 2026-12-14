"""MCP connector for Breakwater."""

from scion_sdk.connector import Connector

from .api_client import (
    FemaNfhlApi,
    NdbcApi,
    NhcApi,
    TidesApi,
    UsgsWaterApi,
    UsgsWaterApiApi,
)
from .auth import (
    get_fema_nfhl_client,
    get_ndbc_client,
    get_nhc_client,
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
    ),
    instructions="Operate Breakwater. Read before you change; confirm before you delete.",
)
