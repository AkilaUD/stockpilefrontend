import type { CategoryNode } from "@/lib/api/catalogue";

/*
 * One authoritative navigation source for ApparelDotz.
 *
 * Everything the header, footer, mobile drawer and home page render as
 * "navigation" is derived from this module. Destinations resolve to real routes.
 * Category labels come from the backend tree; DEPARTMENT_ORDER controls sort.
 */

/** ApparelDotz top-level department order (slug → index for sorting). */
export const DEPARTMENT_ORDER = [
  "fabric",
  "trims",
  "packing",
  "machines",
  "constructions",
  "w-offs",
  "services",
  "non-production-items",
  "back-offices-in-sl",
  "factory-for-sale",
  "thread-shop",
  "erp-support",
  "finance-and-taxation",
] as const;

/** Sort a backend category tree into ApparelDotz order; unknown roots append. */
export function sortDepartments(tree: CategoryNode[]): CategoryNode[] {
  const bySlug = new Map(tree.map((node) => [node.slug, node]));
  const ordered = DEPARTMENT_ORDER.map((slug) => bySlug.get(slug)).filter(
    (node): node is CategoryNode => node !== undefined,
  );
  const seen = new Set(ordered.map((node) => node.slug));
  const extras = tree.filter((node) => !seen.has(node.slug));
  return [...ordered, ...extras];
}

/**
 * Href for a category page. Backend category slugs are FULL PATHS; the category
 * route is a single dynamic segment — slashes are percent-encoded.
 */
export function categoryHref(slug: string): string {
  return `/categories/${encodeURIComponent(slug)}`;
}

/** Optional row icons for the vertical menu (apparel art may be absent). */
export const DEPARTMENT_ICONS: Record<string, string> = {};

/** Full-bleed mosaic photography for home department tiles (≥ photo scale). */
export const DEPARTMENT_PHOTOS: Record<string, string> = {
  fabric: "/home/departments/fabric.jpg",
  trims: "/home/departments/trims.jpg",
  packing: "/home/departments/packing.jpg",
  machines: "/home/departments/machines.jpg",
  services: "/home/departments/services.jpg",
  "thread-shop": "/home/departments/thread-shop.jpg",
  "factory-for-sale": "/home/departments/factory-for-sale.jpg",
  "back-offices-in-sl": "/home/departments/back-offices-in-sl.jpg",
};

export interface NavLink {
  /** next-intl message key under the `nav` namespace. */
  labelKey: string;
  href: string;
}

/** Utility bar: Suppliers · Pricing · Supplier List. */
export const UTILITY_LINKS: NavLink[] = [
  { labelKey: "getQuotes", href: "/suppliers" },
  { labelKey: "pricing", href: "/pricing" },
  { labelKey: "supplierList", href: "/suppliers" },
];

/**
 * Hub bar: Suppliers · Ware house solutions · Our webs · About Us · Strategic partners.
 */
export const HUB_LINKS: NavLink[] = [
  { labelKey: "getQuotes", href: "/suppliers" },
  { labelKey: "howItWorks", href: "/how-it-works" },
  { labelKey: "news", href: "/news" },
  { labelKey: "aboutUs", href: "/about-us" },
  { labelKey: "help", href: "/help" },
];

export const SUPPLIER_LINKS: NavLink[] = [
  { labelKey: "supplierLogin", href: "/supplier-login" },
  { labelKey: "supplierRegistration", href: "/supplier-register" },
  { labelKey: "requestForQuote", href: "/rfq" },
];

/** Mobile drawer quick links. */
export const MOBILE_QUICK_LINKS: NavLink[] = [
  { labelKey: "getQuotes", href: "/suppliers" },
  { labelKey: "howItWorks", href: "/how-it-works" },
  { labelKey: "ourSuppliers", href: "/suppliers" },
  { labelKey: "aboutUs", href: "/about-us" },
  { labelKey: "contact", href: "/contact" },
  { labelKey: "help", href: "/help" },
];

export interface MostSearchedTile {
  /** next-intl message key under `home.mostSearched`. */
  labelKey: string;
  href: string;
  image: string;
  alt: string;
}

/**
 * Most-searched tiles mapped to apparel department roots.
 * Prefer text tiles when apparel artwork is not yet available (empty image
 * handled by the home section as a label-first card).
 */
export const MOST_SEARCHED: MostSearchedTile[] = [
  {
    labelKey: "t1",
    href: categoryHref("fabric"),
    image: "",
    alt: "Fabric",
  },
  {
    labelKey: "t2",
    href: categoryHref("trims"),
    image: "",
    alt: "Trims",
  },
  {
    labelKey: "t3",
    href: categoryHref("packing"),
    image: "",
    alt: "Packing",
  },
  {
    labelKey: "t4",
    href: categoryHref("machines"),
    image: "",
    alt: "Machines",
  },
  {
    labelKey: "t5",
    href: categoryHref("services"),
    image: "",
    alt: "Services",
  },
  {
    labelKey: "t6",
    href: categoryHref("thread-shop"),
    image: "",
    alt: "Thread shop",
  },
];

/** Footer link groups. */
export const FOOTER_GROUPS: Array<{
  /** next-intl key under the `footer` namespace for the group title. */
  titleKey: string;
  links: NavLink[];
}> = [
  {
    titleKey: "brandGroup",
    links: [
      { labelKey: "howItWorks", href: "/how-it-works" },
      { labelKey: "supplierBenefits", href: "/how-it-works-for-suppliers" },
      { labelKey: "registerAsSupplier", href: "/pricing" },
    ],
  },
  {
    titleKey: "companyGroup",
    links: [
      { labelKey: "aboutUs", href: "/about-us" },
      { labelKey: "contact", href: "/contact" },
      { labelKey: "termsOfUse", href: "/terms-of-use" },
    ],
  },
  {
    titleKey: "supportGroup",
    links: [
      { labelKey: "userGuide", href: "/user-guide" },
      { labelKey: "sitemap", href: "/sitemap/sitemap.xml" },
    ],
  },
];

/** Social profiles — update when ApparelDotz accounts are live. */
export const SOCIAL_LINKS = [
  { labelKey: "linkedin", href: "https://www.linkedin.com/" },
  { labelKey: "facebook", href: "https://www.facebook.com/" },
  { labelKey: "instagram", href: "https://www.instagram.com/" },
  { labelKey: "youtube", href: "https://www.youtube.com/" },
] as const;
