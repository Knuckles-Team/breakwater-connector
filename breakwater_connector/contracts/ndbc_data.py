"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NDBC_DATA_CONTRACTS = (
    ToolUseContract(
        "ndbc-data",
        (
            ToolStep(
                "ndbc_latest_obs",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "ndbc_realtime_station",
                params=("station",),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
NDBC_DATA_LINKS = (
    SurfaceLink(
        "ndbc-data",
        tools=("ndbc_latest_obs", "ndbc_realtime_station"),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
