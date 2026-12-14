"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NDBC_ACTIVESTATIONS_XML_CONTRACTS = (
    ToolUseContract(
        "ndbc-activestations-xml",
        (
            ToolStep(
                "ndbc_active_stations",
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
NDBC_ACTIVESTATIONS_XML_LINKS = (
    SurfaceLink(
        "ndbc-activestations-xml",
        tools=("ndbc_active_stations",),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
