"""Lossy presentation-only schema compatibility; authoritative validation remains unchanged."""

from copy import deepcopy


def agent_schema(schema):
    """Avoid legacy boolean exclusive bounds in HA/OpenAPI conversion.

    Relaxing an exclusive bound in the advertised schema is safe only because
    Runtime always validates the original schema before executing a tool.
    """
    result = deepcopy(schema)

    def visit(node):
        if not isinstance(node, dict):
            return
        for exclusive, inclusive, choose, wording in (
            ("exclusiveMinimum", "minimum", max, "greater than"),
            ("exclusiveMaximum", "maximum", min, "less than"),
        ):
            value = node.get(exclusive)
            if type(value) in (int, float):
                node.pop(exclusive)
                current = node.get(inclusive)
                node[inclusive] = choose(current, value) if type(current) in (int, float) else value
                description = node.get("description", "")
                node["description"] = (description + f" Must be strictly {wording} {value}.").strip()
        for key in ("properties", "patternProperties", "$defs", "definitions", "dependentSchemas"):
            children = node.get(key)
            if isinstance(children, dict):
                for child in children.values():
                    visit(child)
        for key in ("items", "additionalProperties"):
            visit(node.get(key))

    visit(result)
    return result
