"""Cake layer/filling/frosting sizing from pan geometry + technique schedule."""
import math

TECHNIQUES = {
    "piping": (2, 35, "borders and rosettes; chill the crumb coat first"),
    "drip": (2, 20, "ganache at 32-34 C over a cold cake"),
    "fondant": (4, 90, "roll 4 mm thick; sharp edges need a chilled cake"),
    "fresh-flowers": (3, 30, "only food-safe, unsprayed flowers, stems wrapped"),
    "stencil": (3, 25, "dust over a firm, chilled surface"),
    "mirror-glaze": (5, 60, "glaze at 35 C over a frozen mousse cake"),
}
FROSTING_FACTOR = {"buttercream": 0.45, "ganache": 0.55, "chantilly": 0.30, "fondant": 0.70}
FILLINGS = {"brigadeiro", "strawberry", "lemon-curd", "dulce-de-leche", "ganache"}


def plan_cake(req):
    diameter = float(req.get("diameter_cm", 0))
    height = float(req.get("layer_height_cm", 0))
    layers = req.get("layers") or []
    frosting = req.get("frosting", "buttercream")
    techniques = req.get("techniques") or []
    if not 10 <= diameter <= 45:
        raise ValueError("diameter_cm must be between 10 and 45")
    if not 2 <= height <= 8:
        raise ValueError("layer_height_cm must be between 2 and 8")
    if not 1 <= len(layers) <= 8:
        raise ValueError("layers must have between 1 and 8 entries")
    if frosting not in FROSTING_FACTOR:
        raise ValueError("unknown frosting: %s" % frosting)
    for layer in layers:
        if layer.get("filling", "brigadeiro") not in FILLINGS:
            raise ValueError("unknown filling: %s" % layer.get("filling"))
    for tech in techniques:
        if tech not in TECHNIQUES:
            raise ValueError("unknown technique: %s" % tech)

    area = math.pi * (diameter / 2) ** 2
    batter_per_layer = area * height * 0.62
    batter_g = batter_per_layer * len(layers)
    filling_g = area * 0.55 * max(0, len(layers) - 1)
    total_height = len(layers) * height + max(0, len(layers) - 1) * 0.5
    surface = math.pi * diameter * total_height + area
    frosting_g = surface * FROSTING_FACTOR[frosting]
    servings = max(1, round(area / 28))
    decorating_min = sum(TECHNIQUES[t][1] for t in techniques)
    schedule_min = 35 + 40 + decorating_min  # bake + cool/crumb-coat + decorating

    warnings = []
    if len(layers) >= 5:
        warnings.append("5+ layers: use dowels and a cake board between tiers.")
    if diameter >= 30:
        warnings.append("Large pan: bake with a heating core or flower nail for an even crumb.")
    if "fresh-flowers" in techniques:
        warnings.append("Fresh flowers must be food-safe and unsprayed; wrap stems before inserting.")
    if frosting == "chantilly" and total_height > 14:
        warnings.append("Tall chantilly cakes slump: keep refrigerated and serve within hours.")
    if not warnings:
        warnings.append("Structure looks sound for a home celebration cake.")

    rows = []
    for i, layer in enumerate(layers, 1):
        rows.append({"label": "Layer %d · %s" % (i, layer.get("flavor", "vanilla")),
                     "value": "%d g batter" % round(batter_per_layer),
                     "note": "filling: " + layer.get("filling", "brigadeiro")})
    rows.append({"label": "Filling total", "value": "%d g" % round(filling_g),
                 "note": "%d gaps" % max(0, len(layers) - 1)})
    rows.append({"label": "Frosting · " + frosting, "value": "%d g" % round(frosting_g),
                 "note": "outside surface %.0f cm2" % surface})
    for tech in techniques:
        diff, minutes, note = TECHNIQUES[tech]
        rows.append({"label": "Technique · " + tech, "value": "%d min" % minutes,
                     "note": "difficulty %d/5 · %s" % (diff, note)})

    return {
        "diameter_cm": diameter, "layer_count": len(layers),
        "layers": [{"flavor": l.get("flavor", "vanilla"),
                    "filling": l.get("filling", "brigadeiro")} for l in layers],
        "frosting": frosting, "techniques": techniques,
        "servings": servings, "batter_g": round(batter_g),
        "batter_per_layer_g": round(batter_per_layer),
        "filling_g": round(filling_g), "frosting_g": round(frosting_g),
        "total_height_cm": round(total_height, 1),
        "decorating_min": decorating_min, "schedule_min": schedule_min,
        "rows": rows, "warnings": warnings,
        "chart": [["batter", round(batter_g), "#f59e0b"],
                  ["filling", round(filling_g), "#f472b6"],
                  ["frosting", round(frosting_g), "#fbbf24"]],
    }


def demo_request():
    return {
        "diameter_cm": 20, "layer_height_cm": 4,
        "layers": [{"flavor": f, "filling": "brigadeiro"}
                   for f in ("vanilla", "chocolate", "vanilla", "chocolate")],
        "frosting": "buttercream", "techniques": ["piping", "drip"],
    }
