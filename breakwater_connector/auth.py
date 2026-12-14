"""The place each Breakwater upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import (
    FemaNfhlApi,
    NdbcApi,
    NhcApi,
    TidesApi,
    UsgsWaterApi,
    UsgsWaterApiApi,
)

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_ndbc_http = client_factory(
    url_env="BREAKWATER_NDBC_BASE_URL",
    auth=NoAuth(),
    tls="ndbc",
    delegation=True,
)

_usgs_water_http = client_factory(
    url_env="BREAKWATER_USGS_BASE_URL",
    auth=NoAuth(),
    tls="usgs_water",
    delegation=True,
)

_usgs_water_api_http = client_factory(
    url_env="BREAKWATER_USGS_API_BASE_URL",
    auth=NoAuth(),
    tls="usgs_water_api",
    delegation=True,
)

_tides_http = client_factory(
    url_env="BREAKWATER_TIDES_BASE_URL",
    auth=NoAuth(),
    tls="tides",
    delegation=True,
)

_fema_nfhl_http = client_factory(
    url_env="BREAKWATER_FEMA_BASE_URL",
    auth=NoAuth(),
    tls="fema_nfhl",
    delegation=True,
)

_nhc_http = client_factory(
    url_env="BREAKWATER_NHC_BASE_URL",
    auth=NoAuth(),
    tls="nhc",
    delegation=True,
)


def get_ndbc_client() -> NdbcApi:
    """Return the ndbc client over the SDK-governed HTTP client."""
    return NdbcApi(_ndbc_http())


def get_usgs_water_client() -> UsgsWaterApi:
    """Return the usgs_water client over the SDK-governed HTTP client."""
    return UsgsWaterApi(_usgs_water_http())


def get_usgs_water_api_client() -> UsgsWaterApiApi:
    """Return the usgs_water_api client over the SDK-governed HTTP client."""
    return UsgsWaterApiApi(_usgs_water_api_http())


def get_tides_client() -> TidesApi:
    """Return the tides client over the SDK-governed HTTP client."""
    return TidesApi(_tides_http())


def get_fema_nfhl_client() -> FemaNfhlApi:
    """Return the fema_nfhl client over the SDK-governed HTTP client."""
    return FemaNfhlApi(_fema_nfhl_http())


def get_nhc_client() -> NhcApi:
    """Return the nhc client over the SDK-governed HTTP client."""
    return NhcApi(_nhc_http())
