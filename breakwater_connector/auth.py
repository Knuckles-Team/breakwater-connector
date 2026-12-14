"""The place each Breakwater upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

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

_surge_http = client_factory(
    url_env="BREAKWATER_SURGE_BASE_URL",
    auth=NoAuth(),
    tls="surge",
    delegation=True,
)

_ibtracs_http = client_factory(
    url_env="BREAKWATER_IBTRACS_BASE_URL",
    auth=NoAuth(),
    tls="ibtracs",
    delegation=True,
)

_atlas14_http = client_factory(
    url_env="BREAKWATER_ATLAS14_BASE_URL",
    auth=NoAuth(),
    tls="atlas14",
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


def get_surge_client() -> SurgeApi:
    """Return the surge client over the SDK-governed HTTP client."""
    return SurgeApi(_surge_http())


def get_ibtracs_client() -> IbtracsApi:
    """Return the ibtracs client over the SDK-governed HTTP client."""
    return IbtracsApi(_ibtracs_http())


def get_atlas14_client() -> Atlas14Api:
    """Return the atlas14 client over the SDK-governed HTTP client."""
    return Atlas14Api(_atlas14_http())
