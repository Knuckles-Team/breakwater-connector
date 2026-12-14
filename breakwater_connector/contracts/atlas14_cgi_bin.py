"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

ATLAS14_CGI_BIN_CONTRACTS = (
    ToolUseContract(
        "atlas14-cgi-bin",
        (
            ToolStep(
                "atlas14_rainfall_frequency",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
ATLAS14_CGI_BIN_LINKS = (
    SurfaceLink(
        "atlas14-cgi-bin",
        tools=("atlas14_rainfall_frequency",),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
