"""Advisory favorite comparisons; no recipe selection or write decisions."""

from .menu_metadata import metadata
from .planning_allocations import day_settings, recipe_metadata


def favorite_advice(ctx, bodies):
    """Find potential improvements in fresh attendance without claiming plan feasibility."""
    if not ctx["config"].get("week") or ctx["args"]["action"] not in {"suggest_period", "create_period"}:
        return []
    config, facts = ctx["config"], ctx["facts"]
    recipes = {recipe["id"]: recipe for recipe in ctx["recipes"]}
    warnings = []
    for body in bodies:
        recipe_id, current = body["recipe_id"], body["date"]
        fans = {key for key, p in config["profiles"].items() if recipe_id in p.get("favorites", [])}
        if not fans or day_settings(ctx, current).get("recipe_id"):
            continue
        block = metadata(body["notes"])
        reached = {p for p in fans if facts[current][p]["present"]}
        reached.update(e["profile_id"] for e in block.get("extras", []) if e["profile_id"] in fans)
        duration = recipe_metadata(recipes[recipe_id]).get("zubereitungszeit_min")
        alternatives = []
        for candidate in bodies:
            target = candidate["date"]
            if target == current or day_settings(ctx, target).get("recipe_id"):
                continue
            potential = {p for p in fans if facts[target][p]["present"]}
            limit = day_settings(ctx, target)["max_minutes"]
            if len(potential) <= len(reached) or (
                limit is not None and (duration is None or duration > limit)
            ):
                continue
            alternatives.append({"date": target, "present_favorites": sorted(potential)})
        if alternatives:
            warnings.append(
                {
                    "recipe_id": recipe_id,
                    "recipe_title": recipes[recipe_id]["title"],
                    "date": current,
                    "reached_favorites": sorted(reached),
                    "possible_alternatives": alternatives,
                    "status": "advisory_unverified",
                    "message": "Mögliche Verbesserung; Gesamtplan einschliesslich Aufwärmquellen erneut prüfen.",
                }
            )
    return warnings
