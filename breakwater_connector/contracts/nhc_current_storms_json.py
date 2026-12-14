"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

NHC_CURRENT_STORMS_JSON_CONTRACTS = (
    ToolUseContract(
        "nhc-current-storms-json",
        (
            ToolStep(
                "nhc_current_storms",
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
NHC_CURRENT_STORMS_JSON_LINKS = (
    SurfaceLink(
        "nhc-current-storms-json",
        tools=("nhc_current_storms",),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
