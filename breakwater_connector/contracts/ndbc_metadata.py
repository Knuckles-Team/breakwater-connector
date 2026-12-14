"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NDBC_METADATA_CONTRACTS = (
    ToolUseContract(
        "ndbc-metadata",
        (
            ToolStep(
                "ndbc_station_metadata",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
NDBC_METADATA_LINKS = (
    SurfaceLink(
        "ndbc-metadata",
        tools=("ndbc_station_metadata",),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
