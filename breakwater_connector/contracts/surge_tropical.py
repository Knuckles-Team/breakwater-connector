"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

SURGE_TROPICAL_CONTRACTS = (
    ToolUseContract(
        "surge-tropical",
        (
            ToolStep(
                "surge_hazard_query",
                params=("layer",),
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
SURGE_TROPICAL_LINKS = (
    SurfaceLink(
        "surge-tropical",
        tools=("surge_hazard_query",),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
