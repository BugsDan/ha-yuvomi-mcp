"""Compatibility of exported menu schemas and authoritative validation."""

from copy import deepcopy
from unittest.mock import AsyncMock

import probatio
import pytest

from custom_components.yuvomi_mcp.const import MENU_TOOLS
from custom_components.yuvomi_mcp.runtime import Runtime
from custom_components.yuvomi_mcp.schema_compat import agent_schema


def test_advertised_bounds_do_not_modify_original():
    original = {"type": "object", "properties": {"x": {"type": "number", "exclusiveMinimum": 0}}}
    snapshot = deepcopy(original)
    advertised = agent_schema(original)
    assert original == snapshot
    assert advertised["properties"]["x"]["minimum"] == 0
    assert "exclusiveMinimum" not in advertised["properties"]["x"]
    assert "strictly greater than 0" in advertised["properties"]["x"]["description"]


@pytest.mark.parametrize("name", sorted(MENU_TOOLS))
def test_default_ha_openapi_conversion_has_no_boolean_exclusive_bounds(name):
    runtime = Runtime(AsyncMock(), {}, lambda: MENU_TOOLS)
    schema = probatio.to_openapi(runtime.parameters[name])

    def check(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key in {"exclusiveMinimum", "exclusiveMaximum"}:
                    assert not isinstance(item, bool)
                check(item)
        elif isinstance(value, list):
            for item in value:
                check(item)

    check(schema)


@pytest.mark.parametrize("field", ["portion", "additional_portions"])
@pytest.mark.parametrize("value", [0, -1])
async def test_invalid_override_still_rejected_before_execution(field, value):
    client = AsyncMock()
    runtime = Runtime(client, {}, lambda: MENU_TOOLS)
    runtime.planning = AsyncMock()
    result = await runtime.call(
        "get_menu_planning_context",
        {"action": "suggest_period", "overrides": [{"date": "2026-12-09", field: value}]},
        call_id="c",
        scope="s",
        owner="u",
    )
    assert result["code"] == "invalid_arguments"
    client.call_tool.assert_not_called()
    runtime.planning.get_context.assert_not_called()


def test_positive_portions_remain_valid_and_zero_total_invalid():
    runtime = Runtime(AsyncMock(), {}, lambda: MENU_TOOLS)
    context = runtime.validators["get_menu_planning_context"]
    assert context.is_valid(
        {"action": "suggest_period", "overrides": [{"date": "2026-12-09", "portion": 0.5}]}
    )
    save = runtime.validators["save_menu_plan"]
    args = {
        "context_id": "c",
        "assignments": [{"date": "2026-12-09", "recipe_id": 1, "requested_total_servings": 0}],
    }
    assert not save.is_valid(args)
    args["assignments"][0]["requested_total_servings"] = 0.5
    assert save.is_valid(args)
