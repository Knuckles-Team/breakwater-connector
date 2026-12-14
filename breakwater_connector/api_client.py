"""The Breakwater API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _text(response: Any) -> dict[str, Any]:
    """The plain-text body, as the one `text` field."""
    return {"text": response.text}


def _send(call: Any, *args: Any, decode: Any = None, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return (decode or _result)(response)


def _require_id(value: Any, name: str = "id") -> None:
    """Refuse an empty path argument with the code `connector_contracts.py` declares, before any request."""
    if value is None or value == "":
        raise RefusalError("NOT_FOUND", f"the {name} is empty, so no record has it")


class NdbcApi:
    """One method per Breakwater Ndbc API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def latest_obs(self) -> dict[str, Any]:
        """GET /data/latest_obs/latest_obs.txt: Latest observations from every active station."""
        return _send(
            self._http.get,
            "/data/latest_obs/latest_obs.txt",
        )

    def active_stations(self) -> dict[str, Any]:
        """GET /activestations.xml: Active station list as XML."""
        return _send(
            self._http.get,
            "/activestations.xml",
        )

    def station_metadata(self) -> dict[str, Any]:
        """GET /metadata/stationmetadata.xml: Station metadata as XML."""
        return _send(
            self._http.get,
            "/metadata/stationmetadata.xml",
        )

    def realtime_station(self, station: str) -> dict[str, Any]:
        """GET /data/realtime2/{station}.txt: Realtime data for one station (last 45 days)."""
        _require_id(station, "station")
        return _send(
            self._http.get,
            f"/data/realtime2/{station}.txt",
        )


class UsgsWaterApi:
    """One method per Breakwater Usgs Water API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def instantaneous_values(
        self,
        format: str | None = None,
        sites: str | None = None,
        parameter_cd: str | None = None,
        b_box: str | None = None,
        start_dt: str | None = None,
        end_dt: str | None = None,
    ) -> dict[str, Any]:
        """GET /nwis/iv/: Near-real-time water measurements."""
        return _send(
            self._http.get,
            "/nwis/iv/",
            params=_compact(
                {
                    "format": format,
                    "sites": sites,
                    "parameterCd": parameter_cd,
                    "bBox": b_box,
                    "startDT": start_dt,
                    "endDT": end_dt,
                }
            ),
        )

    def daily_values(
        self,
        format: str | None = None,
        sites: str | None = None,
        parameter_cd: str | None = None,
        start_dt: str | None = None,
        end_dt: str | None = None,
    ) -> dict[str, Any]:
        """GET /nwis/dv/: Historical daily values."""
        return _send(
            self._http.get,
            "/nwis/dv/",
            params=_compact(
                {
                    "format": format,
                    "sites": sites,
                    "parameterCd": parameter_cd,
                    "startDT": start_dt,
                    "endDT": end_dt,
                }
            ),
        )

    def site_service(
        self,
        format: str | None = None,
        b_box: str | None = None,
        state_cd: str | None = None,
        county_cd: str | None = None,
        parameter_cd: str | None = None,
    ) -> dict[str, Any]:
        """GET /nwis/site/: Monitoring site metadata."""
        return _send(
            self._http.get,
            "/nwis/site/",
            params=_compact(
                {
                    "format": format,
                    "bBox": b_box,
                    "stateCd": state_cd,
                    "countyCd": county_cd,
                    "parameterCd": parameter_cd,
                }
            ),
        )

    def statistics(
        self,
        format: str | None = None,
        sites: str | None = None,
        parameter_cd: str | None = None,
        statistic_cd: str | None = None,
    ) -> dict[str, Any]:
        """GET /nwis/stat/: Daily, monthly and annual statistics."""
        return _send(
            self._http.get,
            "/nwis/stat/",
            params=_compact(
                {
                    "format": format,
                    "sites": sites,
                    "parameterCd": parameter_cd,
                    "statisticCd": statistic_cd,
                }
            ),
        )


class UsgsWaterApiApi:
    """One method per Breakwater Usgs Water Api API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def ogc_landing(self) -> dict[str, Any]:
        """GET /ogcapi/v1/: OGC API landing page."""
        return _send(
            self._http.get,
            "/ogcapi/v1/",
        )

    def ogc_collections(self) -> dict[str, Any]:
        """GET /ogcapi/v1/collections: OGC API collections."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections",
        )

    def continuous_items(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        datetime: str | None = None,
        parameter_code: str | None = None,
        monitoring_location_id: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/continuous/items: Continuous (real-time) observations."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/continuous/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "datetime": datetime,
                    "parameter_code": parameter_code,
                    "monitoring_location_id": monitoring_location_id,
                    "api_key": api_key,
                }
            ),
        )

    def daily_items(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        datetime: str | None = None,
        parameter_code: str | None = None,
        monitoring_location_id: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/daily/items: Daily value observations."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/daily/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "datetime": datetime,
                    "parameter_code": parameter_code,
                    "monitoring_location_id": monitoring_location_id,
                    "api_key": api_key,
                }
            ),
        )

    def monitoring_locations(
        self,
        limit: int | None = None,
        offset: int | None = None,
        bbox: str | None = None,
        site_type: str | None = None,
        id: str | None = None,
        q: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/monitoring-locations/items: Monitoring location metadata."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/monitoring-locations/items",
            params=_compact(
                {
                    "limit": limit,
                    "offset": offset,
                    "bbox": bbox,
                    "site_type": site_type,
                    "id": id,
                    "q": q,
                    "api_key": api_key,
                }
            ),
        )

    def time_series_metadata(self) -> dict[str, Any]:
        """GET /ogcapi/v1/collections/time-series-metadata/items: Time series metadata."""
        return _send(
            self._http.get,
            "/ogcapi/v1/collections/time-series-metadata/items",
        )


class TidesApi:
    """One method per Breakwater Tides API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def datagetter(
        self,
        product: str | None = None,
        station: str | None = None,
        begin_date: str | None = None,
        end_date: str | None = None,
        datum: str | None = None,
        time_zone: str | None = None,
        units: str | None = None,
        format: str | None = None,
    ) -> dict[str, Any]:
        """GET /api/datagetter: CO-OPS observations and predictions; product selects water_level, predictions, hourly_height, daily_max_min, currents, currents_predictions, visibility, wind."""
        return _send(
            self._http.get,
            "/api/datagetter",
            params=_compact(
                {
                    "product": product,
                    "station": station,
                    "begin_date": begin_date,
                    "end_date": end_date,
                    "datum": datum,
                    "time_zone": time_zone,
                    "units": units,
                    "format": format,
                }
            ),
        )


class FemaNfhlApi:
    """One method per Breakwater Fema Nfhl API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def flood_boundary_query(
        self,
        where: str | None = None,
        geometry: str | None = None,
        geometry_type: str | None = None,
        spatial_rel: str | None = None,
        out_sr: str | None = None,
        in_sr: str | None = None,
        return_geometry: str | None = None,
        return_count_only: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/public/NFHL/MapServer/27/query: Flood hazard boundary features (NFHL layer 27)."""
        return _send(
            self._http.get,
            "/arcgis/rest/services/public/NFHL/MapServer/27/query",
            params=_compact(
                {
                    "where": where,
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "spatialRel": spatial_rel,
                    "outSR": out_sr,
                    "inSR": in_sr,
                    "returnGeometry": return_geometry,
                    "returnCountOnly": return_count_only,
                    "f": f,
                }
            ),
        )

    def bfe_query(
        self,
        where: str | None = None,
        geometry: str | None = None,
        geometry_type: str | None = None,
        spatial_rel: str | None = None,
        out_sr: str | None = None,
        in_sr: str | None = None,
        return_geometry: str | None = None,
        return_count_only: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/public/NFHL/MapServer/16/query: Base flood elevation features (NFHL layer 16)."""
        return _send(
            self._http.get,
            "/arcgis/rest/services/public/NFHL/MapServer/16/query",
            params=_compact(
                {
                    "where": where,
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "spatialRel": spatial_rel,
                    "outSR": out_sr,
                    "inSR": in_sr,
                    "returnGeometry": return_geometry,
                    "returnCountOnly": return_count_only,
                    "f": f,
                }
            ),
        )


class NhcApi:
    """One method per Breakwater Nhc API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def current_storms(self) -> dict[str, Any]:
        """GET /CurrentStorms.json: Currently active named storms."""
        return _send(
            self._http.get,
            "/CurrentStorms.json",
        )


class SurgeApi:
    """One method per Breakwater Surge API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def surge_hazard_query(
        self,
        layer: str,
        where: str | None = None,
        geometry: str | None = None,
        geometry_type: str | None = None,
        spatial_rel: str | None = None,
        in_sr: str | None = None,
        out_fields: str | None = None,
        return_geometry: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /tropical/rest/services/tropical/StormSurgeRisk/MapServer/{layer}/query: Storm surge hazard polygons of one StormSurgeRisk map layer (a hurricane category footprint) for a bounding box, with the surge height bounds per polygon."""
        _require_id(layer, "layer")
        return _send(
            self._http.get,
            f"/tropical/rest/services/tropical/StormSurgeRisk/MapServer/{layer}/query",
            params=_compact(
                {
                    "where": where,
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "spatialRel": spatial_rel,
                    "inSR": in_sr,
                    "outFields": out_fields,
                    "returnGeometry": return_geometry,
                    "f": f,
                }
            ),
        )


class IbtracsApi:
    """One method per Breakwater Ibtracs API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def storm_track_history(
        self,
        layer: str,
        where: str | None = None,
        out_fields: str | None = None,
        order_by_fields: str | None = None,
        result_offset: str | None = None,
        result_record_count: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/cdo/IBTrACS/MapServer/{layer}/query: Best-track points of a storm (where SID) or a season (where SEASON) in time order, with wind speed and the distance to land fields."""
        _require_id(layer, "layer")
        return _send(
            self._http.get,
            f"/arcgis/rest/services/cdo/IBTrACS/MapServer/{layer}/query",
            params=_compact(
                {
                    "where": where,
                    "outFields": out_fields,
                    "orderByFields": order_by_fields,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "f": f,
                }
            ),
        )

    def storm_season_index(
        self,
        layer: str,
        where: str | None = None,
        out_fields: str | None = None,
        return_distinct_values: str | None = None,
        order_by_fields: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/cdo/IBTrACS/MapServer/{layer}/query: Distinct storm identifiers and names of one season."""
        _require_id(layer, "layer")
        return _send(
            self._http.get,
            f"/arcgis/rest/services/cdo/IBTrACS/MapServer/{layer}/query",
            params=_compact(
                {
                    "where": where,
                    "outFields": out_fields,
                    "returnDistinctValues": return_distinct_values,
                    "orderByFields": order_by_fields,
                    "f": f,
                }
            ),
        )


class Atlas14Api:
    """One method per Breakwater Atlas14 API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def rainfall_frequency(
        self,
        lat: str | None = None,
        lon: str | None = None,
        data: str | None = None,
        units: str | None = None,
        series: str | None = None,
    ) -> dict[str, Any]:
        """GET /cgi-bin/hdsc/new/fe_text_mean.csv: Point precipitation frequency table (depth by duration and return period) for a latitude and longitude."""
        return _send(
            self._http.get,
            "/cgi-bin/hdsc/new/fe_text_mean.csv",
            params=_compact(
                {"lat": lat, "lon": lon, "data": data, "units": units, "series": series}
            ),
            decode=_text,
        )
