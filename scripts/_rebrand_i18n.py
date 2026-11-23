"""One-shot ApparelDotz i18n rebrand for en.json / si.json."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "src" / "messages"


def walk_replace(obj: object) -> object:
    if isinstance(obj, dict):
        return {k: walk_replace(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk_replace(v) for v in obj]
    if isinstance(obj, str):
        s = obj
        s = s.replace("Stockpile.lk", "ApparelDotz.com")
        s = s.replace("stockpile.lk", "appareldotz.com")
        s = s.replace("Stockpile", "ApparelDotz")
        s = s.replace("STOCKPILE", "APPARELDOTZ")
        s = s.replace(
            "construction material procurement",
            "apparel materials and services procurement",
        )
        s = s.replace("construction materials", "apparel materials")
        s = s.replace("construction material", "apparel material")
        s = s.replace("Construction Trade Technologies (Pvt) Ltd.", "ApparelDotz")
        s = s.replace(
            "Construction Trade Technologies (Private) Limited", "ApparelDotz"
        )
        s = s.replace("Construction Trade Technologies (pvt) Ltd.", "ApparelDotz")
        s = s.replace("the construction industry", "the apparel industry")
        s = s.replace("construction companies", "apparel companies")
        s = s.replace("construction sector", "apparel sector")
        s = s.replace("for construction", "for apparel")
        return s
    return obj


def patch_en(data: dict) -> dict:
    data["a11y"]["mostSearchedDescription"] = (
        "Top searched apparel products and services on ApparelDotz, "
        "linking to their categories"
    )

    nav = data["nav"]
    nav["utilityTagline"] = "Impossible to possibilities"
    nav["shopByDepartment"] = "Supplier list"
    nav["allDepartments"] = "All suppliers"
    nav["getQuotes"] = "Suppliers"
    nav["howItWorks"] = "Ware house solutions"
    nav["news"] = "Our webs"
    nav["help"] = "Strategic partners"
    nav["viewAllDepartments"] = "View all"

    footer = data["footer"]
    footer["tagline"] = (
        "1st Apparel supplier base in the world — we cater only for apparel "
        "related materials and services. We convert impossibles to reality."
    )
    footer["stockpileGroup"] = "ApparelDotz"
    footer["brandGroup"] = "ApparelDotz"
    footer["ownerLine"] = (
        "ApparelDotz.com — apparel materials and services marketplace."
    )
    footer["hours"] = "27×7"
    footer["email"] = "info@appareldotz.com"
    footer["copyright"] = "© {year} ApparelDotz."

    home = data["home"]
    home["meta"] = {
        "title": "World 1st Apparel supplier Base",
        "description": (
            "Find apparel related suppliers and services, compare quotations "
            "and place orders on ApparelDotz.com."
        ),
    }
    home["hero"].update(
        {
            "headline": "World 1st Apparel supplier Base",
            "lede": (
                "We support you to find apparel related suppliers and services. "
                "Build your materials list with global vendors with competitive prices."
            ),
            "bannerCta": "Learn how ApparelDotz works",
            "bannerAlt": "Apparel materials and sewing capacity across global vendors",
            "browseCta": "Browse products and services",
            "proofLine": (
                "Free for buyers · Apparel materials and services · "
                "Order when a quote fits"
            ),
            "flowLabel": "World 1st Apparel supplier Base",
        }
    )
    home["departments"].update(
        {
            "title": "Shop by Materials or services",
            "lede": (
                "Browse fabric, trims, packing, machines, services and open "
                "capacities — filters on every box."
            ),
            "imageAlt": "Apparel materials and services catalogue",
        }
    )
    home["benefits"]["title"] = "Why buyers build their list on ApparelDotz"
    home["benefits"]["items"][0]["title"] = "Add your materials or services"
    home["benefits"]["items"][0]["body"] = (
        "Build your materials list with global vendors with competitive prices "
        "— one place for apparel related needs."
    )
    home["benefits"]["example"]["item"] = "Cotton jersey fabric × 500 kg"
    home["supplierValue"]["title"] = (
        "Buyers are already building lists. Quote the ones that match you."
    )
    home["supplierValue"]["lede"] = (
        "Register, publish your products or services, and receive requests "
        "matched to what you offer."
    )
    home["faq"]["items"][0] = {
        "q": "What is ApparelDotz?",
        "a": (
            "ApparelDotz is your complete solution for finding and trading "
            "apparel materials and services. We connect buyers with suppliers "
            "to find the right products, get quotations and place orders easily."
        ),
    }
    home["faq"]["items"][1]["a"] = (
        "Build your list, add quantities and notes, and submit once. ApparelDotz "
        "routes it to suppliers whose products or services match; their quotes "
        "arrive in your workspace."
    )
    home["finalCta"].update(
        {
            "title": "Ready to get best prices for products and services",
            "lede": (
                "Build your materials list with global vendors with competitive "
                "prices, then order with the comparison in front of you."
            ),
            "browseCta": "Browse products and services",
        }
    )
    home["workflow"]["lede"] = (
        "ApparelDotz is your complete solution for finding and trading apparel "
        "materials and services."
    )
    home["workflow"]["steps"] = [
        {
            "label": "Search",
            "title": "Find the supplier/Services",
            "body": (
                "Browse departments or search the live catalogue of apparel "
                "products and services."
            ),
        },
        {
            "label": "Publish",
            "title": "Publish your products or services",
            "body": (
                "Submit quantities and notes once. ApparelDotz routes the "
                "request to matching suppliers."
            ),
        },
        {
            "label": "Quotes",
            "title": "Collect replies",
            "body": "Suppliers respond in your workspace with prices and lead times.",
        },
        {
            "label": "Compare",
            "title": "Find order for my products or services",
            "body": "Compare quotes side by side, then accept the offer that fits.",
        },
        {
            "label": "Order",
            "title": "Confirm the buy",
            "body": "Accepted quotes become orders you and the supplier can track.",
        },
    ]
    home["stats"] = {
        "products": "Products",
        "suppliers": "Suppliers",
        "departments": "Ware house capacity",
        "categories": "Open sewing capacities",
        "openOrderQtys": "Open order qtys",
    }
    home["mostSearched"] = {
        "title": "Most Searched Products",
        "t1": "Fabric",
        "t2": "Trims",
        "t3": "Packing",
        "t4": "Machines",
        "t5": "Services",
        "t6": "Thread shop",
    }
    home["becomeSupplier"].update(
        {
            "title": "Are you a supplier or service provider? Choose a plan.",
            "lede": (
                "Publish your products or services and find orders that match "
                "what you offer."
            ),
            "cta": "ApparelDotz For Suppliers",
        }
    )
    ledger = home["ledger"]
    ledger["headline"] = "World 1st Apparel supplier Base"
    ledger["lede"] = (
        "Build your materials list with global vendors with competitive prices. "
        "Send one request, compare returns, then order."
    )
    ledger["searchHint"] = (
        "Search the live catalogue — or add items straight from products and "
        "services on this page."
    )
    ledger["startList"] = "Build your materials list"
    ledger["browse"] = "Browse all products and services"
    ledger["builder"]["title"] = "Add your materials or services"
    ledger["builder"]["searchLabel"] = "Find a material or service"
    ledger["builder"]["searchPlaceholder"] = (
        "Search fabric, trims, packing, machines..."
    )
    ledger["builder"]["descriptionPlaceholder"] = "Material or service description"
    ledger["builder"]["colMaterial"] = "Material / Service"
    ledger["builder"]["colCategory"] = "Category"
    home["index"]["title"] = "Materials and services index"
    home["register"]["title"] = "Newest products and services"
    home["register"]["viewAll"] = "View all products"
    home["supplierDesk"]["tabTitle"] = "Sell through ApparelDotz"
    home["supplierDesk"]["tabBody"] = (
        "Open a supplier account to publish products or services, receive matched "
        "requests, and trade under a verified profile."
    )
    home["supplierDesk"]["plateAlt"] = "Apparel materials ready for dispatch"
    home["closing"].update(
        {
            "title": "Ready to get best prices for products and services",
            "lede": (
                "Add your materials or services, send one request, and let "
                "vendors connect with you."
            ),
            "startCta": "Build your materials list",
        }
    )

    pages = data["pages"]
    pages["quotations"]["email"] = "rfq@appareldotz.com"
    pages["quotations"]["lede"] = (
        "Send us your list of items. We'll dispatch it to our network of apparel "
        "suppliers — they quote you directly. Free, always."
    )
    pages["howItWorks"].update(
        {
            "title": "How it works",
            "lede": (
                "ApparelDotz is your complete solution for finding and trading "
                "apparel materials and services. We connect buyers with suppliers "
                "to find the right products, get quotations and place orders easily."
            ),
            "buyersBody": (
                "Looking for apparel related materials or services? Click below "
                "to see how ApparelDotz can help you."
            ),
            "buyersCta": "ApparelDotz for Buyers",
            "suppliersBody": (
                "Are you a supplier or service provider of apparel materials and "
                "services? Click below to see how ApparelDotz can work for you."
            ),
            "suppliersCta": "ApparelDotz for Suppliers",
        }
    )
    pages["supplierBenefits"]["title"] = "ApparelDotz For Suppliers"
    pages["supplierBenefits"]["eyebrow"] = "APPARELDOTZ FOR SUPPLIERS"
    pages["supplierBenefits"]["ctaTitle"] = (
        "Ready to get best prices for products and services? Register below."
    )
    pages["pricing"]["lede"] = "Are you a supplier or service provider? Choose a plan."
    pages["pricing"]["tiers"] = [
        {
            "name": "Starter",
            "price": "Rs. 10,000",
            "features": [
                "Free advertising product/services",
                "Supplier log in",
                "Tracking update",
                "Boost $1 per day",
                "New website creation - $150",
            ],
        },
        {
            "name": "Standard",
            "price": "Rs. 15,000",
            "features": [
                "Free advertising product/services",
                "Supplier log in",
                "Tracking update",
                "Boost $1 per day",
                "New website creation - $100",
                "One dedicated person",
                "Local and overseas order follow up",
            ],
        },
        {
            "name": "Enterprise",
            "price": "Rs. 20,000",
            "features": [
                "Free advertising product/services",
                "Supplier log in",
                "Tracking update",
                "Boost $0.5 per day",
                "Website - free",
                "One dedicated person",
                "Local and overseas order follow up",
                "Back office - if required",
            ],
        },
    ]
    pages["pricing"]["customEmail"] = "info@appareldotz.com"
    pages["pricing"]["learnMore"] = (
        "Click HERE to learn how ApparelDotz can help your business."
    )
    pages["about"].update(
        {
            "tagline": "ApparelDotz: World 1st Apparel supplier base.",
            "body": [
                (
                    "ApparelDotz.com is the first apparel supplier base in the "
                    "world — we cater only for apparel related materials and "
                    "services. We convert impossibles to reality."
                ),
                (
                    "We support you to find apparel related suppliers and "
                    "services. Buyers build materials lists with global vendors "
                    "at competitive prices; suppliers publish products or "
                    "services and find matching orders."
                ),
                (
                    "From fabric, trims, packing and machines to warehouse "
                    "capacity, open sewing capacities, back offices in Sri "
                    "Lanka, factory for sale, thread shop, ERP support, and "
                    "finance and taxation — ApparelDotz connects the apparel "
                    "trade in one place."
                ),
                (
                    "Place to update required materials and services. The "
                    "vendors can connect with the customers. 27×7 on ApparelDotz.com."
                ),
            ],
            "closing": (
                "Ready to get best prices for products and services — discover, "
                "compare, and order on ApparelDotz."
            ),
        }
    )
    pages["contact"]["questionsEmail"] = "info@appareldotz.com"
    pages["contact"]["quotesEmail"] = "rfq@appareldotz.com"
    pages["contact"]["workLink"] = "ApparelDotz Careers"
    pages["howItWorksForBuyers"]["title"] = (
        "ApparelDotz works to find you the right product at the right price, "
        "quickly and efficiently in 3 simple steps."
    )
    pages["howItWorksForBuyers"]["eyebrow"] = "APPARELDOTZ FOR BUYERS"

    if "catalogue" in data and "supplier" in data["catalogue"]:
        data["catalogue"]["supplier"]["lede"] = (
            "The companies that sell apparel materials and services on ApparelDotz.com."
        )

    return walk_replace(data)  # type: ignore[return-value]


def patch_si(data: dict) -> dict:
    """Apply English structural keys + Sinhala-friendly brand swaps where present."""
    data = walk_replace(data)  # type: ignore[assignment]
    nav = data.get("nav", {})
    nav["utilityTagline"] = "Impossible to possibilities"
    nav["shopByDepartment"] = "Supplier list"
    nav["getQuotes"] = "Suppliers"
    nav["howItWorks"] = "Ware house solutions"
    nav["news"] = "Our webs"
    nav["help"] = "Strategic partners"
    data["nav"] = nav

    footer = data.get("footer", {})
    footer["brandGroup"] = "ApparelDotz"
    footer["stockpileGroup"] = "ApparelDotz"
    footer["hours"] = "27×7"
    footer["email"] = "info@appareldotz.com"
    footer["copyright"] = "© {year} ApparelDotz."
    footer["tagline"] = (
        "1st Apparel supplier base in the world — we cater only for apparel "
        "related materials and services. We convert impossibles to reality."
    )
    footer["ownerLine"] = (
        "ApparelDotz.com — apparel materials and services marketplace."
    )
    data["footer"] = footer

    home = data.get("home", {})
    if "hero" in home:
        home["hero"]["headline"] = "World 1st Apparel supplier Base"
        home["hero"]["lede"] = (
            "We support you to find apparel related suppliers and services. "
            "Build your materials list with global vendors with competitive prices."
        )
        home["hero"]["flowLabel"] = "World 1st Apparel supplier Base"
        home["hero"]["browseCta"] = "Browse products and services"
    if "stats" in home:
        home["stats"] = {
            **home["stats"],
            "departments": "Ware house capacity",
            "categories": "Open sewing capacities",
            "openOrderQtys": "Open order qtys",
        }
    if "mostSearched" in home:
        home["mostSearched"].update(
            {
                "t1": "Fabric",
                "t2": "Trims",
                "t3": "Packing",
                "t4": "Machines",
                "t5": "Services",
                "t6": "Thread shop",
            }
        )
    if "closing" in home:
        home["closing"]["title"] = "Ready to get best prices for products and services"
    if "ledger" in home and "builder" in home["ledger"]:
        home["ledger"]["builder"]["title"] = "Add your materials or services"
        home["ledger"]["startList"] = "Build your materials list"
        home["ledger"]["headline"] = "World 1st Apparel supplier Base"
    data["home"] = home

    pages = data.get("pages", {})
    if "pricing" in pages:
        pages["pricing"]["customEmail"] = "info@appareldotz.com"
        pages["pricing"]["lede"] = (
            "Are you a supplier or service provider? Choose a plan."
        )
        pages["pricing"]["tiers"] = [
            {
                "name": "Starter",
                "price": "Rs. 10,000",
                "features": [
                    "Free advertising product/services",
                    "Supplier log in",
                    "Tracking update",
                    "Boost $1 per day",
                    "New website creation - $150",
                ],
            },
            {
                "name": "Standard",
                "price": "Rs. 15,000",
                "features": [
                    "Free advertising product/services",
                    "Supplier log in",
                    "Tracking update",
                    "Boost $1 per day",
                    "New website creation - $100",
                    "One dedicated person",
                    "Local and overseas order follow up",
                ],
            },
            {
                "name": "Enterprise",
                "price": "Rs. 20,000",
                "features": [
                    "Free advertising product/services",
                    "Supplier log in",
                    "Tracking update",
                    "Boost $0.5 per day",
                    "Website - free",
                    "One dedicated person",
                    "Local and overseas order follow up",
                    "Back office - if required",
                ],
            },
        ]
    if "howItWorks" in pages:
        pages["howItWorks"]["lede"] = (
            "ApparelDotz is your complete solution for finding and trading "
            "apparel materials and services. We connect buyers with suppliers "
            "to find the right products, get quotations and place orders easily."
        )
    if "about" in pages:
        pages["about"]["tagline"] = "ApparelDotz: World 1st Apparel supplier base."
        pages["about"]["body"] = [
            (
                "ApparelDotz.com is the first apparel supplier base in the world "
                "— we cater only for apparel related materials and services. "
                "We convert impossibles to reality."
            ),
            (
                "We support you to find apparel related suppliers and services. "
                "Buyers build materials lists with global vendors at competitive "
                "prices; suppliers publish products or services and find matching orders."
            ),
            (
                "From fabric, trims, packing and machines to warehouse capacity, "
                "open sewing capacities, back offices in Sri Lanka, factory for "
                "sale, thread shop, ERP support, and finance and taxation — "
                "ApparelDotz connects the apparel trade in one place."
            ),
            (
                "Place to update required materials and services. The vendors "
                "can connect with the customers. 27×7 on ApparelDotz.com."
            ),
        ]
        pages["about"]["closing"] = (
            "Ready to get best prices for products and services — discover, "
            "compare, and order on ApparelDotz."
        )
    if "contact" in pages:
        pages["contact"]["questionsEmail"] = "info@appareldotz.com"
        pages["contact"]["quotesEmail"] = "rfq@appareldotz.com"
    if "quotations" in pages:
        pages["quotations"]["email"] = "rfq@appareldotz.com"
    data["pages"] = pages
    return data


def escape_icu_apostrophes(obj: object) -> object:
    """next-intl message files store literal apostrophes as ''."""
    if isinstance(obj, dict):
        return {k: escape_icu_apostrophes(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [escape_icu_apostrophes(v) for v in obj]
    if isinstance(obj, str):
        # Collapse existing doubled apostrophes, then re-double all.
        return obj.replace("''", "'").replace("'", "''")
    return obj


def main() -> None:
    en_path = ROOT / "en.json"
    si_path = ROOT / "si.json"
    en = escape_icu_apostrophes(patch_en(json.loads(en_path.read_text(encoding="utf-8"))))
    en_path.write_text(json.dumps(en, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", en_path)

    si = escape_icu_apostrophes(patch_si(json.loads(si_path.read_text(encoding="utf-8"))))
    si_path.write_text(json.dumps(si, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", si_path)


if __name__ == "__main__":
    main()
