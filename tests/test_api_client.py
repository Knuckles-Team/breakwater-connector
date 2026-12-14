"""Tests of the Breakwater client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from breakwater_connector.api_client import (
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
from breakwater_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (NdbcApi, "latest_obs", "get", "/data/latest_obs/latest_obs.txt", {}, {}, None),
    (NdbcApi, "active_stations", "get", "/activestations.xml", {}, {}, None),
    (NdbcApi, "station_metadata", "get", "/metadata/stationmetadata.xml", {}, {}, None),
    (
        NdbcApi,
        "realtime_station",
        "get",
        "/data/realtime2/1.txt",
        {"station": "1"},
        {},
        None,
    ),
    (
        UsgsWaterApi,
        "instantaneous_values",
        "get",
        "/nwis/iv/",
        {
            "format": "x",
            "sites": "x",
            "parameter_cd": "x",
            "b_box": "x",
            "start_dt": "x",
            "end_dt": "x",
        },
        {
            "format": "x",
            "sites": "x",
            "parameterCd": "x",
            "bBox": "x",
            "startDT": "x",
            "endDT": "x",
        },
        None,
    ),
    (
        UsgsWaterApi,
        "daily_values",
        "get",
        "/nwis/dv/",
        {
            "format": "x",
            "sites": "x",
            "parameter_cd": "x",
            "start_dt": "x",
            "end_dt": "x",
        },
        {"format": "x", "sites": "x", "parameterCd": "x", "startDT": "x", "endDT": "x"},
        None,
    ),
    (
        UsgsWaterApi,
        "site_service",
        "get",
        "/nwis/site/",
        {
            "format": "x",
            "b_box": "x",
            "state_cd": "x",
            "county_cd": "x",
            "parameter_cd": "x",
        },
        {
            "format": "x",
            "bBox": "x",
            "stateCd": "x",
            "countyCd": "x",
            "parameterCd": "x",
        },
        None,
    ),
    (
        UsgsWaterApi,
        "statistics",
        "get",
        "/nwis/stat/",
        {"format": "x", "sites": "x", "parameter_cd": "x", "statistic_cd": "x"},
        {"format": "x", "sites": "x", "parameterCd": "x", "statisticCd": "x"},
        None,
    ),
    (UsgsWaterApiApi, "ogc_landing", "get", "/ogcapi/v1/", {}, {}, None),
    (UsgsWaterApiApi, "ogc_collections", "get", "/ogcapi/v1/collections", {}, {}, None),
    (
        UsgsWaterApiApi,
        "continuous_items",
        "get",
        "/ogcapi/v1/collections/continuous/items",
        {
            "limit": 1,
            "offset": 1,
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "monitoring_location_id": "x",
            "api_key": "x",
        },
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "monitoring_location_id": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsWaterApiApi,
        "daily_items",
        "get",
        "/ogcapi/v1/collections/daily/items",
        {
            "limit": 1,
            "offset": 1,
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "monitoring_location_id": "x",
            "api_key": "x",
        },
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "datetime": "x",
            "parameter_code": "x",
            "monitoring_location_id": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsWaterApiApi,
        "monitoring_locations",
        "get",
        "/ogcapi/v1/collections/monitoring-locations/items",
        {
            "limit": 1,
            "offset": 1,
            "bbox": "x",
            "site_type": "x",
            "id": "x",
            "q": "x",
            "api_key": "x",
        },
        {
            "limit": "1",
            "offset": "1",
            "bbox": "x",
            "site_type": "x",
            "id": "x",
            "q": "x",
            "api_key": "x",
        },
        None,
    ),
    (
        UsgsWaterApiApi,
        "time_series_metadata",
        "get",
        "/ogcapi/v1/collections/time-series-metadata/items",
        {},
        {},
        None,
    ),
    (
        TidesApi,
        "datagetter",
        "get",
        "/api/datagetter",
        {
            "product": "x",
            "station": "x",
            "begin_date": "x",
            "end_date": "x",
            "datum": "x",
            "time_zone": "x",
            "units": "x",
            "format": "x",
        },
        {
            "product": "x",
            "station": "x",
            "begin_date": "x",
            "end_date": "x",
            "datum": "x",
            "time_zone": "x",
            "units": "x",
            "format": "x",
        },
        None,
    ),
    (
        FemaNfhlApi,
        "flood_boundary_query",
        "get",
        "/arcgis/rest/services/public/NFHL/MapServer/27/query",
        {
            "where": "x",
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "out_sr": "x",
            "in_sr": "x",
            "return_geometry": "x",
            "return_count_only": "x",
            "f": "x",
        },
        {
            "where": "x",
            "geometry": "x",
            "geometryType": "x",
            "spatialRel": "x",
            "outSR": "x",
            "inSR": "x",
            "returnGeometry": "x",
            "returnCountOnly": "x",
            "f": "x",
        },
        None,
    ),
    (
        FemaNfhlApi,
        "bfe_query",
        "get",
        "/arcgis/rest/services/public/NFHL/MapServer/16/query",
        {
            "where": "x",
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "out_sr": "x",
            "in_sr": "x",
            "return_geometry": "x",
            "return_count_only": "x",
            "f": "x",
        },
        {
            "where": "x",
            "geometry": "x",
            "geometryType": "x",
            "spatialRel": "x",
            "outSR": "x",
            "inSR": "x",
            "returnGeometry": "x",
            "returnCountOnly": "x",
            "f": "x",
        },
        None,
    ),
    (NhcApi, "current_storms", "get", "/CurrentStorms.json", {}, {}, None),
    (
        SurgeApi,
        "surge_hazard_query",
        "get",
        "/tropical/rest/services/tropical/StormSurgeRisk/MapServer/1/query",
        {
            "layer": "1",
            "where": "x",
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "in_sr": "x",
            "out_fields": "x",
            "return_geometry": "x",
            "f": "x",
        },
        {
            "where": "x",
            "geometry": "x",
            "geometryType": "x",
            "spatialRel": "x",
            "inSR": "x",
            "outFields": "x",
            "returnGeometry": "x",
            "f": "x",
        },
        None,
    ),
    (
        IbtracsApi,
        "storm_track_history",
        "get",
        "/arcgis/rest/services/cdo/IBTrACS/MapServer/1/query",
        {
            "layer": "1",
            "where": "x",
            "out_fields": "x",
            "order_by_fields": "x",
            "result_offset": "x",
            "result_record_count": "x",
            "f": "x",
        },
        {
            "where": "x",
            "outFields": "x",
            "orderByFields": "x",
            "resultOffset": "x",
            "resultRecordCount": "x",
            "f": "x",
        },
        None,
    ),
    (
        IbtracsApi,
        "storm_season_index",
        "get",
        "/arcgis/rest/services/cdo/IBTrACS/MapServer/1/query",
        {
            "layer": "1",
            "where": "x",
            "out_fields": "x",
            "return_distinct_values": "x",
            "order_by_fields": "x",
            "f": "x",
        },
        {
            "where": "x",
            "outFields": "x",
            "returnDistinctValues": "x",
            "orderByFields": "x",
            "f": "x",
        },
        None,
    ),
    (
        Atlas14Api,
        "rainfall_frequency",
        "get",
        "/cgi-bin/hdsc/new/fe_text_mean.csv",
        {"lat": "x", "lon": "x", "data": "x", "units": "x", "series": "x"},
        {"lat": "x", "lon": "x", "data": "x", "units": "x", "series": "x"},
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-BREAKWATER-CONNECTOR-R001
@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-BREAKWATER-CONNECTOR-R002
@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = NdbcApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-BREAKWATER-CONNECTOR-R002
@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = NdbcApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-BREAKWATER-CONNECTOR-R002
@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with the path argument empty)
GUARDED = (
    (NdbcApi, "realtime_station", {"station": ""}),
    (
        SurgeApi,
        "surge_hazard_query",
        {
            "layer": "",
            "where": "x",
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "in_sr": "x",
            "out_fields": "x",
            "return_geometry": "x",
            "f": "x",
        },
    ),
    (
        IbtracsApi,
        "storm_track_history",
        {
            "layer": "",
            "where": "x",
            "out_fields": "x",
            "order_by_fields": "x",
            "result_offset": "x",
            "result_record_count": "x",
            "f": "x",
        },
    ),
    (
        IbtracsApi,
        "storm_season_index",
        {
            "layer": "",
            "where": "x",
            "out_fields": "x",
            "return_distinct_values": "x",
            "order_by_fields": "x",
            "f": "x",
        },
    ),
)


# spec: CONN-BREAKWATER-CONNECTOR-R002
@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R002")
@pytest.mark.parametrize("case", GUARDED)
def test_an_empty_id_refuses_with_not_found(case):
    client, name, args = case
    declared = {
        refusal.code
        for contract in CONTRACTS
        for step in contract.steps
        for refusal in step.refusals
    }
    assert "NOT_FOUND" in declared
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "NOT_FOUND"
    assert calls == []
