"""Surge hazard and storm track reads: documented response shapes, no live calls."""

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from breakwater_connector.api_client import Atlas14Api, IbtracsApi, SurgeApi

BASE = "https://provider.invalid"

# The documented shape of an ArcGIS query reply over the surge risk footprint layer.
SURGE_REPLY = {
    "displayFieldName": "Name",
    "fields": [{"name": "MinPS", "type": "esriFieldTypeDouble"}],
    "features": [
        {
            "attributes": {"Name": "Category 1", "MinPS": 3.0, "MaxPS": 6.0},
            "geometry": {"rings": [[[-90.2, 29.9], [-90.1, 29.9], [-90.2, 29.9]]]},
        }
    ],
}

# The documented best-track fields: storm id, season, time, wind and distance to land.
TRACK_REPLY = {
    "features": [
        {
            "attributes": {
                "SID": "2005236N23285",
                "SEASON": 2005,
                "ISO_TIME": 1125100800000,
                "USA_WIND": 100,
                "DIST2LAND": 0,
            }
        },
        {
            "attributes": {
                "SID": "2005236N23285",
                "SEASON": 2005,
                "ISO_TIME": 1125122400000,
                "USA_WIND": 110,
                "DIST2LAND": 35,
            }
        },
    ]
}


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


def _recorder(reply, status=200):
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(status, json=reply)

    return calls, handler


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R004")
def test_surge_operation_calls_its_endpoint_and_returns_the_polygons():
    calls, handler = _recorder(SURGE_REPLY)
    result = SurgeApi(_client(handler)).surge_hazard_query(
        layer="4",
        geometry="-90.2,29.9,-89.9,30.1",
        geometry_type="esriGeometryEnvelope",
        in_sr="4326",
        f="json",
    )
    (request,) = calls
    assert request.method == "GET"
    assert (
        request.url.path
        == "/tropical/rest/services/tropical/StormSurgeRisk/MapServer/4/query"
    )
    assert dict(request.url.params) == {
        "geometry": "-90.2,29.9,-89.9,30.1",
        "geometryType": "esriGeometryEnvelope",
        "inSR": "4326",
        "f": "json",
    }
    assert result["features"][0]["attributes"]["MaxPS"] == 6.0


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R004")
@pytest.mark.parametrize(
    "status,code", [(429, "RATE_LIMITED"), (400, "INVALID_ARGUMENT")]
)
def test_surge_reply_errors_refuse_with_their_typed_code(status, code):
    _, handler = _recorder({}, status)
    with pytest.raises(RefusalError) as error:
        SurgeApi(_client(handler)).surge_hazard_query(layer="4")
    assert error.value.reason == code


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R004")
def test_a_blocked_surge_surface_refuses_upstream_unavailable():
    def handler(request):
        raise httpx.ConnectError("blocked", request=request)

    with pytest.raises(RefusalError) as error:
        SurgeApi(_client(handler)).surge_hazard_query(layer="4")
    assert error.value.reason == "UPSTREAM_UNAVAILABLE"


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R005")
def test_storm_track_history_calls_its_endpoint_with_the_storm_identifier():
    calls, handler = _recorder(TRACK_REPLY)
    result = IbtracsApi(_client(handler)).storm_track_history(
        layer="0",
        where="SID='2005236N23285'",
        out_fields="SID,ISO_TIME,USA_WIND,DIST2LAND",
        order_by_fields="ISO_TIME ASC",
        f="json",
    )
    (request,) = calls
    assert request.method == "GET"
    assert request.url.path == "/arcgis/rest/services/cdo/IBTrACS/MapServer/0/query"
    assert dict(request.url.params) == {
        "where": "SID='2005236N23285'",
        "outFields": "SID,ISO_TIME,USA_WIND,DIST2LAND",
        "orderByFields": "ISO_TIME ASC",
        "f": "json",
    }
    times = [feature["attributes"]["ISO_TIME"] for feature in result["features"]]
    assert times == sorted(times)
    assert result["features"][1]["attributes"]["DIST2LAND"] == 35


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R005")
def test_storm_season_index_calls_its_endpoint_with_the_season():
    calls, handler = _recorder(TRACK_REPLY)
    IbtracsApi(_client(handler)).storm_season_index(
        layer="0",
        where="SEASON=2005",
        out_fields="SID,NAME",
        return_distinct_values="true",
        f="json",
    )
    (request,) = calls
    assert request.url.path == "/arcgis/rest/services/cdo/IBTrACS/MapServer/0/query"
    assert request.url.params["where"] == "SEASON=2005"
    assert request.url.params["returnDistinctValues"] == "true"


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R005")
@pytest.mark.parametrize("method", ["storm_track_history", "storm_season_index"])
def test_an_empty_layer_refuses_before_any_request(method):
    calls, handler = _recorder({})
    with pytest.raises(RefusalError) as error:
        getattr(IbtracsApi(_client(handler)), method)(layer="")
    assert error.value.reason == "NOT_FOUND"
    assert calls == []


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R005")
@pytest.mark.parametrize(
    "status,code", [(429, "RATE_LIMITED"), (400, "INVALID_ARGUMENT")]
)
def test_track_reply_errors_refuse_with_their_typed_code(status, code):
    _, handler = _recorder({}, status)
    with pytest.raises(RefusalError) as error:
        IbtracsApi(_client(handler)).storm_track_history(layer="0")
    assert error.value.reason == code


# The documented preamble and table of a point frequency reply.
RAINFALL_TEXT = (
    "Point precipitation frequency estimates (inches)\n"
    "by duration for ARI (years):, 1,2,5,10\n"
    "5-min:, 0.353,0.423,0.504,0.563\n"
)


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R004")
def test_rainfall_operation_calls_its_endpoint_and_returns_the_table_text():
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(
            200, text=RAINFALL_TEXT, headers={"content-type": "text/csv"}
        )

    result = Atlas14Api(_client(handler)).rainfall_frequency(
        lat="38.9", lon="-77.0", data="depth", units="english", series="pds"
    )
    (request,) = calls
    assert request.url.path == "/cgi-bin/hdsc/new/fe_text_mean.csv"
    assert dict(request.url.params) == {
        "lat": "38.9",
        "lon": "-77.0",
        "data": "depth",
        "units": "english",
        "series": "pds",
    }
    assert "5-min:, 0.353" in result["text"]


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R004")
@pytest.mark.parametrize(
    "status,code", [(429, "RATE_LIMITED"), (400, "INVALID_ARGUMENT")]
)
def test_rainfall_reply_errors_refuse_with_their_typed_code(status, code):
    _, handler = _recorder({}, status)
    with pytest.raises(RefusalError) as error:
        Atlas14Api(_client(handler)).rainfall_frequency(lat="1", lon="2")
    assert error.value.reason == code


@pytest.mark.spec("CONN-BREAKWATER-CONNECTOR-R004")
def test_a_blocked_rainfall_surface_refuses_upstream_unavailable():
    def handler(request):
        raise httpx.ConnectError("blocked", request=request)

    with pytest.raises(RefusalError) as error:
        Atlas14Api(_client(handler)).rainfall_frequency(lat="1", lon="2")
    assert error.value.reason == "UPSTREAM_UNAVAILABLE"
