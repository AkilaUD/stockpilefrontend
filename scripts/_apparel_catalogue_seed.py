"""Replace construction catalogue harvest with ApparelDotz sample seed.

Honest sample: PriceOnRequest, no stockpile.lk media, apparel names only.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "tools" / "catalogue-migrate" / "out" / "catalogue.json"

CATEGORIES = [
    ("fabric", "Fabric"),
    ("trims", "Trims"),
    ("packing", "Packing"),
    ("machines", "Machines"),
    ("constructions", "Constructions"),
    ("w-offs", "W/OFFs"),
    ("services", "Services"),
    ("non-production-items", "Non Production items"),
    ("back-offices-in-sl", "Back offices in SL"),
    ("factory-for-sale", "Factory for sale"),
    ("thread-shop", "Thread shop"),
    ("erp-support", "ERP support"),
    ("finance-and-taxation", "Finance and taxation"),
]

SUPPLIERS = [
    ("lanka-fabric-mills", "Lanka Fabric Mills", "Colombo", "Knitted and woven apparel fabrics."),
    ("trim-hub-asia", "Trim Hub Asia", "Gampaha", "Buttons, zippers, labels and sewing trims."),
    ("packright-garments", "PackRight Garments", "Kalutara", "Poly bags, hangers and export packing."),
    ("sewtech-machines", "SewTech Machines", "Kandy", "Industrial sewing and finishing machines."),
    ("capacity-connect", "Capacity Connect", "Colombo", "Open sewing capacity and CM/CMT services."),
    ("thread-house-sl", "Thread House SL", "Colombo", "Apparel sewing threads and specialty yarns."),
    ("merch-desk-sl", "Merch Desk SL", "Colombo", "Back-office merchandising support in Sri Lanka."),
    ("erp-apparel-assist", "ERP Apparel Assist", "Colombo", "ERP setup and apparel ops support."),
]

# (category_slug, sku_suffix, name, unit, material)
PRODUCTS = [
    ("fabric", "COT-JERSEY-180", "Cotton jersey 180 GSM — solid", "Kg", "Cotton"),
    ("fabric", "POLY-INTERLOCK-220", "Polyester interlock 220 GSM", "Kg", "Polyester"),
    ("fabric", "LINEN-BLEND-SHIRTING", "Linen blend shirting — yarn dyed", "Meters", "Linen blend"),
    ("fabric", "RIB-1X1-CUFF", "1x1 rib cuffing fabric", "Kg", "Cotton"),
    ("fabric", "DENIM-11OZ", "11 oz stretch denim", "Meters", "Cotton"),
    ("trims", "YKK-COIL-5", "Coil zipper #5 — apparel grade", "Nos.", "Metal/plastic"),
    ("trims", "BTN-4H-18L", "4-hole resin button 18L", "Gross", "Resin"),
    ("trims", "WOVEN-LABEL-MAIN", "Main woven label — custom", "Nos.", "Polyester"),
    ("trims", "CARE-LABEL-SET", "Care label set — multi-language", "Nos.", "Satin"),
    ("trims", "ELASTIC-WAIST-25MM", "Waist elastic 25 mm", "Meters", "Elastic"),
    ("packing", "POLYBAG-CLEAR-L", "Clear poly bag — large garment", "Nos.", "PE"),
    ("packing", "HANGER-ADULT", "Adult garment hanger", "Nos.", "Plastic"),
    ("packing", "TISSUE-SHEETS", "Acid-free tissue sheets", "Pack", "Paper"),
    ("packing", "EXPORT-CARTON", "Export carton — apparel", "Nos.", "Corrugated"),
    ("machines", "SNGL-NEEDLE-LOCK", "Single needle lockstitch machine", "Nos.", "Steel"),
    ("machines", "OVERLOCK-4TH", "4-thread overlock machine", "Nos.", "Steel"),
    ("machines", "COVERSTITCH", "Coverstitch machine", "Nos.", "Steel"),
    ("machines", "FUSING-PRESS", "Fusing press — apparel", "Nos.", "Steel"),
    ("constructions", "PATTERN-BLOCK-SET", "Basic pattern block set — adult", "Set", "Card"),
    ("constructions", "GRADING-RULES", "Apparel grading rules pack", "Set", "Plastic"),
    ("w-offs", "FABRIC-WOFF-MIX", "Fabric W/OFF mixed lots", "Kg", "Mixed"),
    ("w-offs", "TRIM-WOFF-ASSORT", "Trim W/OFF assortment", "Lot", "Mixed"),
    ("services", "CMT-CAPACITY-OPEN", "Open CMT sewing capacity", "Dozen", "Service"),
    ("services", "SAMPLE-ROOM", "Sample room development", "Style", "Service"),
    ("services", "QA-INLINE", "Inline QA inspection", "Day", "Service"),
    ("non-production-items", "CUTTING-TABLE-MAT", "Cutting table mat", "Nos.", "PVC"),
    ("non-production-items", "NEEDLE-ASSORT", "Industrial needle assortment", "Pack", "Steel"),
    ("back-offices-in-sl", "MERCH-BACK-OFFICE", "Merchandising back office — SL", "Month", "Service"),
    ("back-offices-in-sl", "ORDER-FOLLOWUP-DESK", "Order follow-up desk — SL", "Month", "Service"),
    ("factory-for-sale", "FACTORY-LISTING-INFO", "Factory for sale — listing enquiry", "Lot", "Service"),
    ("thread-shop", "POLY-CORE-40-2", "Poly-core spun thread 40/2", "Cone", "Polyester"),
    ("thread-shop", "EMBROIDERY-RAYON", "Embroidery rayon thread set", "Set", "Rayon"),
    ("thread-shop", "OVERLOCK-TEX-27", "Overlock thread Tex 27", "Cone", "Polyester"),
    ("erp-support", "ERP-SETUP-APPAREL", "Apparel ERP setup support", "Project", "Service"),
    ("erp-support", "ERP-TRAINING", "ERP user training — apparel ops", "Day", "Service"),
    ("finance-and-taxation", "TAX-ADVISORY-EXPORT", "Export finance & taxation advisory", "Hour", "Service"),
    ("finance-and-taxation", "COSTING-WORKSHOP", "Garment costing workshop", "Day", "Service"),
]

SUPPLIER_BY_CAT = {
    "fabric": "lanka-fabric-mills",
    "trims": "trim-hub-asia",
    "packing": "packright-garments",
    "machines": "sewtech-machines",
    "constructions": "capacity-connect",
    "w-offs": "trim-hub-asia",
    "services": "capacity-connect",
    "non-production-items": "sewtech-machines",
    "back-offices-in-sl": "merch-desk-sl",
    "factory-for-sale": "capacity-connect",
    "thread-shop": "thread-house-sl",
    "erp-support": "erp-apparel-assist",
    "finance-and-taxation": "erp-apparel-assist",
}


def slugify(sku: str) -> str:
    return sku.lower().replace("/", "-").replace(" ", "-")


# Per-category defaults: (lead time days, MOQ). MOQ is expressed in the product's unit.
CATEGORY_TERMS = {
    "fabric": (21, 500),
    "trims": (14, 1000),
    "packing": (10, 5000),
    "machines": (30, 1),
    "constructions": (7, 1),
    "w-offs": (3, 100),
    "services": (7, 1),
    "non-production-items": (7, 10),
    "back-offices-in-sl": (14, 1),
    "factory-for-sale": (30, 1),
    "thread-shop": (7, 100),
    "erp-support": (14, 1),
    "finance-and-taxation": (3, 1),
}

# Product-specific apparel specs, keyed by SKU. Numeric labels (GSM, Width (cm))
# are stored as numbers by the seeder so buyers can sort and compare them.
SKU_SPECS = {
    "COT-JERSEY-180": [("Composition", "100% cotton"), ("GSM", "180"), ("Width (cm)", "180"), ("Construction", "Single jersey knit"), ("Colour", "Solid dyed")],
    "POLY-INTERLOCK-220": [("Composition", "100% polyester"), ("GSM", "220"), ("Width (cm)", "170"), ("Construction", "Interlock knit"), ("Colour", "Solid dyed")],
    "LINEN-BLEND-SHIRTING": [("Composition", "55% linen, 45% cotton"), ("GSM", "140"), ("Width (cm)", "145"), ("Construction", "Plain weave"), ("Colour", "Yarn dyed")],
    "RIB-1X1-CUFF": [("Composition", "95% cotton, 5% elastane"), ("GSM", "240"), ("Width (cm)", "90"), ("Construction", "1x1 rib knit"), ("Colour", "Solid dyed")],
    "DENIM-11OZ": [("Composition", "98% cotton, 2% elastane"), ("GSM", "370"), ("Width (cm)", "150"), ("Construction", "3/1 twill weave"), ("Colour", "Indigo")],
    "YKK-COIL-5": [("Trim Type", "Zipper"), ("Size", "#5 coil"), ("Finish", "Metal-look")],
    "BTN-4H-18L": [("Trim Type", "Button"), ("Size", "18L (11.5 mm)"), ("Finish", "Matt")],
    "WOVEN-LABEL-MAIN": [("Trim Type", "Label"), ("Size", "Custom"), ("Finish", "Damask woven")],
    "CARE-LABEL-SET": [("Trim Type", "Label"), ("Size", "Standard care set"), ("Finish", "Printed satin")],
    "ELASTIC-WAIST-25MM": [("Trim Type", "Elastic"), ("Size", "25 mm"), ("Finish", "Knitted")],
    "POLYBAG-CLEAR-L": [("Packing Type", "Poly bag"), ("Dimensions", "45 x 60 cm"), ("Finish", "Self-adhesive seal")],
    "HANGER-ADULT": [("Packing Type", "Hanger"), ("Dimensions", "42 cm"), ("Finish", "Notched")],
    "TISSUE-SHEETS": [("Packing Type", "Tissue"), ("Dimensions", "50 x 75 cm"), ("Finish", "Acid free")],
    "EXPORT-CARTON": [("Packing Type", "Carton"), ("Dimensions", "60 x 40 x 40 cm"), ("Finish", "5-ply")],
    "SNGL-NEEDLE-LOCK": [("Machine Type", "Lockstitch"), ("Condition", "New"), ("Power (V)", "220")],
    "OVERLOCK-4TH": [("Machine Type", "Overlock"), ("Condition", "New"), ("Power (V)", "220")],
    "COVERSTITCH": [("Machine Type", "Coverstitch"), ("Condition", "New"), ("Power (V)", "220")],
    "FUSING-PRESS": [("Machine Type", "Fusing press"), ("Condition", "New"), ("Power (V)", "380")],
    "POLY-CORE-40-2": [("Thread Type", "Poly-core spun"), ("Thread Count", "40/2"), ("Length (m)", "5000")],
    "EMBROIDERY-RAYON": [("Thread Type", "Rayon embroidery"), ("Thread Count", "120/2"), ("Length (m)", "1000")],
    "OVERLOCK-TEX-27": [("Thread Type", "Polyester overlock"), ("Thread Count", "Tex 27"), ("Length (m)", "5000")],
}


def apparel_specs(cat: str, sku: str, unit: str) -> list[dict]:
    lead_time, moq = CATEGORY_TERMS[cat]
    specs = [{"label": label, "value": value} for label, value in SKU_SPECS.get(sku, [])]
    specs.append({"label": "MOQ", "value": str(moq)})
    specs.append({"label": "Lead Time Days", "value": str(lead_time)})
    return specs


def main() -> None:
    cat_name = {s: n for s, n in CATEGORIES}
    suppliers_by_slug = {s[0]: s for s in SUPPLIERS}

    categories = []
    for slug, name in CATEGORIES:
        categories.append(
            {
                "slug": slug,
                "path": slug,
                "url": f"https://appareldotz.com/en/{slug}.html",
                "name": name,
                "nameSi": name,
                "description": f"{name} for apparel buyers and suppliers on ApparelDotz.com.",
                "productCount": 0,
                "imageFile": None,
            }
        )

    suppliers = []
    for slug, display, district, about in SUPPLIERS:
        suppliers.append(
            {
                "slug": slug,
                "displayName": display,
                "url": f"https://appareldotz.com/en/{slug}",
                "verified": True,
                "about": about,
                "website": None,
                "phone": None,
                "email": f"hello@{slug.replace('-', '')}.example",
                "location": f"{district}, Sri Lanka",
                "latLng": None,
                "productsCount": None,
                "logoFile": None,
                "district": district,
            }
        )

    products = []
    counts = {s: 0 for s, _ in CATEGORIES}
    for cat, sku, name, unit, material in PRODUCTS:
        supplier_slug = SUPPLIER_BY_CAT[cat]
        supplier_name = suppliers_by_slug[supplier_slug][1]
        product_slug = slugify(sku)
        counts[cat] += 1
        products.append(
            {
                "slug": product_slug,
                "url": f"https://appareldotz.com/en/{product_slug}.html",
                "sku": sku,
                "name": name,
                "brand": "ApparelDotz Sample",
                "manufacturer": supplier_name,
                "categoryPath": [{"name": cat_name[cat], "slug": cat}],
                "supplierSlug": supplier_slug,
                "supplierName": supplier_name,
                "price": None,
                "currency": "LKR",
                "availability": "EnquireForAvailability",
                "priceState": "OnRequest",
                "description": (
                    f"{name}. Sample listing for ApparelDotz apparel materials "
                    f"and services — request a quote for live pricing."
                ),
                "specs": [
                    {"label": "Unit Of Measure", "value": unit},
                    {"label": "Primary Material", "value": material},
                    {"label": "Brand", "value": "ApparelDotz Sample"},
                    {"label": "Country of Origin", "value": "Sri Lanka"},
                    *apparel_specs(cat, sku, unit),
                ],
                "leadTimeDays": CATEGORY_TERMS[cat][0],
                "unit": unit,
                "material": material,
                "warranty": "N/A",
                "images": [],
            }
        )

    for cat in categories:
        cat["productCount"] = counts.get(cat["slug"], 0)

    data = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "source": "appareldotz-apparel-sample-seed",
        "counts": {
            "categories": len(categories),
            "suppliers": len(suppliers),
            "products": len(products),
            "media": 0,
        },
        "categories": categories,
        "suppliers": suppliers,
        "products": products,
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} products={len(products)} suppliers={len(suppliers)} cats={len(categories)}")


if __name__ == "__main__":
    main()
