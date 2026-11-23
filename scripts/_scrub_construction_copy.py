"""Scrub remaining construction copy from en.json after ApparelDotz rebrand."""
from __future__ import annotations

import json
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "src" / "messages" / "en.json"


def scrub_string(v: str) -> str:
    replacements = [
        (
            "The construction catalogue — every product ApparelDotz.com suppliers list, browsable by category and searchable by name, supplier or SKU.",
            "The apparel catalogue — every product and service ApparelDotz.com suppliers list, browsable by category and searchable by name, supplier or SKU.",
        ),
        (
            "Contractor reviewing quotations on site",
            "Buyer reviewing apparel quotations at a desk",
        ),
        (
            "Supplier loading steel sections for delivery",
            "Apparel materials packed for dispatch",
        ),
        (
            "Contractors, Architects, Consultants, or everyone",
            "buyers, brands, or everyone",
        ),
        (
            "Architects, Consultants and Contractors",
            "apparel buyers and brands",
        ),
        (
            "Architects, Consultants, Contractors and Developers",
            "apparel buyers, brands and manufacturers",
        ),
        ("Wooden Flooring", "Cotton Jersey"),
        ("Building Materials", "Fabric"),
        ("Gibraltar Teak Cotton Jersey 24mm", "Cotton Jersey 180 GSM"),
        ("Gibraltar Teak Wooden Flooring 24mm", "Cotton Jersey 180 GSM"),
        (
            "MC - Manhole Cover, FWP for Fluted Wall Panel, etc.",
            "CJ - Cotton Jersey, ZPR for Zipper, etc.",
        ),
        (
            "stockpile-supplier-gibraltar-teak-wooden-flooring-24mm",
            "lanka-fabric-mills-cotton-jersey-180gsm",
        ),
        (
            "cement, lime, and similar products",
            "cut fabric panels, printed labels, and similar made-to-order items",
        ),
        (
            "including construction, packaging, and consumer goods",
            "including packaging and apparel accessories",
        ),
    ]
    for old, new in replacements:
        v = v.replace(old, new)
    # Second-pass leftovers from partial replacements
    v = v.replace("Gibraltar Teak ", "")
    v = v.replace("under Timber", "under Knits")
    v = v.replace("Timber Building Products", "Fabric products")
    return v


def walk(obj: object) -> object:
    if isinstance(obj, dict):
        return {k: walk(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk(v) for v in obj]
    if isinstance(obj, str):
        return scrub_string(obj)
    return obj


def esc_icu(obj: object) -> object:
    if isinstance(obj, dict):
        return {k: esc_icu(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [esc_icu(v) for v in obj]
    if isinstance(obj, str):
        return obj.replace("''", "'").replace("'", "''")
    return obj


def main() -> None:
    data = esc_icu(walk(json.loads(P.read_text(encoding="utf-8"))))
    P.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    raw = P.read_text(encoding="utf-8").lower()
    print("construction", raw.count("construction"))
    print("wooden flooring", raw.count("wooden flooring"))
    print("manhole", raw.count("manhole"))
    print("steel sections", raw.count("steel sections"))


if __name__ == "__main__":
    main()
