"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

IBTRACS_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "ibtracs-arcgis",
        (
            ToolStep(
                "ibtracs_storm_track_history",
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
            ToolStep(
                "ibtracs_storm_season_index",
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
IBTRACS_ARCGIS_LINKS = (
    SurfaceLink(
        "ibtracs-arcgis",
        tools=("ibtracs_storm_track_history", "ibtracs_storm_season_index"),
        prompts=("breakwater-operator", "breakwater-steward"),
        skills=("breakwater-operations",),
    ),
)
