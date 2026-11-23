import Image from "next/image";
import { ArrowDown, ArrowRight } from "lucide-react";
import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { ProductListItem } from "@/lib/api/catalogue";
import { formatMoney } from "@/lib/money";
import { StatusPill } from "@/components/ui/status-pill";
import { buttonClassName } from "@/components/ui/button";
import { HeroSearch } from "./hero-search";
import { AddToListButton } from "./add-to-list-button";

export interface HeroStats {
  products: number;
  suppliers: number;
  departments: number;
  categories: number;
}

const STOCK_TONES = { InStock: "success", OutOfStock: "danger", EnquireForAvailability: "warning" } as const;

export async function HomeHero({
  locale,
  stats,
  items,
}: {
  locale: string;
  stats: HeroStats | null;
  items: ProductListItem[];
}) {
  const t = await getTranslations({ locale, namespace: "home" });
  const tCat = await getTranslations({ locale, namespace: "catalogue" });
  const tProduct = await getTranslations({ locale, namespace: "catalogue.product" });

  const statCells = stats
    ? [
        { label: t("stats.products"), value: stats.products },
        { label: t("stats.suppliers"), value: stats.suppliers },
        { label: t("stats.departments"), value: stats.departments },
        { label: t("stats.categories"), value: stats.categories },
      ]
    : [];

  return (
    <section className="bg-surface-inverse text-ink" data-surface="dark" data-hero>
      <div className="shell-public py-10 sm:py-14">
        <div className="grid items-start gap-10 lg:grid-cols-[minmax(0,6fr)_minmax(0,5fr)]">
          <div>
            <p data-hero-reveal className="type-label flex items-center gap-2 text-ink-muted">
              <span aria-hidden className="inline-block h-2.5 w-2.5 bg-brand-primary" />
              {t("hero.flowLabel")}
            </p>
            <h1 data-hero-reveal className="type-display-lg mt-4 text-ink">{t("hero.headline")}</h1>
            <p data-hero-reveal className="type-body mt-4 max-w-[54ch] text-ink-muted">{t("hero.lede")}</p>

            <div data-hero-reveal className="mt-7">
              <HeroSearch />
              <p className="type-meta mt-2">{t("ledger.searchHint")}</p>
            </div>

            <div data-hero-reveal className="mt-7 flex flex-wrap items-center gap-3">
              <a href="#materials-list" className={buttonClassName({ variant: "primary", size: "lg" })}>
                {t("ledger.startList")}
                <ArrowDown className="size-4" aria-hidden />
              </a>
              <Link href="/products" className={buttonClassName({ variant: "secondary", size: "lg" })}>
                {t("hero.browseCta")}
                <ArrowRight className="size-4" aria-hidden />
              </Link>
            </div>
            <p data-hero-reveal className="type-meta mt-4">{t("hero.proofLine")}</p>

            {statCells.length > 0 ? (
              <dl data-hero-reveal className="mt-9 grid grid-cols-2 gap-px overflow-hidden rounded-lg border border-line bg-line sm:grid-cols-4">
                {statCells.map((stat) => (
                  <div key={stat.label} className="bg-surface-elevated px-4 py-3">
                    <dd className="type-title-lg text-ink" data-count-up={stat.value}>{stat.value.toLocaleString(locale)}</dd>
                    <dt className="type-meta mt-0.5">{stat.label}</dt>
                  </div>
                ))}
              </dl>
            ) : null}
          </div>

          <div className="overflow-hidden rounded-lg bg-surface-elevated shadow-elev-lg" data-hero-panel>
            <div className="relative aspect-[16/8] overflow-hidden">
              <Image src="/home/home-hero-materials.jpg" alt={t("hero.bannerAlt")} fill priority sizes="(min-width: 1024px) 42vw, 100vw" className="object-cover" />
            </div>
            <div className="flex items-center justify-between gap-3 border-b border-line px-4 py-3 sm:px-5">
              <h2 className="type-title-sm text-ink">{t("register.title")}</h2>
              <Link href="/products?sort=newest" className="type-body-sm inline-flex shrink-0 items-center gap-1 font-semibold text-ink hover:underline">
                {t("register.viewAll")} <ArrowRight className="size-3.5" aria-hidden />
              </Link>
            </div>
            {items.length === 0 ? (
              <p className="type-body-sm px-5 py-6 text-ink-muted">{t("ledger.sheetEmpty")}</p>
            ) : (
              <ul className="divide-y divide-line">
                {items.map((item) => (
                  <li key={item.publicId} className="flex items-start justify-between gap-3 px-4 py-3 sm:px-5" data-hero-row>
                    <div className="min-w-0">
                      <Link href={`/products/${item.slug}`} className="type-body-sm font-semibold text-ink hover:underline">{item.name}</Link>
                      <p className="type-meta mt-0.5 break-words">{item.sku} · {item.supplier.name}</p>
                      <p className="type-data mt-1 text-ink">
                        {item.price?.state === "Public" && typeof item.price.amount === "number"
                          ? formatMoney({ amount: item.price.amount, currency: item.price.currency, locale })
                          : tProduct("priceOnRequest")}
                      </p>
                    </div>
                    <div className="flex shrink-0 flex-col items-end gap-2">
                      <StatusPill tone={(STOCK_TONES as Record<string, "success" | "danger" | "warning">)[item.stockState] ?? "neutral"}>
                        {tCat.has(`stock.${item.stockState}`) ? tCat(`stock.${item.stockState}`) : item.stockState}
                      </StatusPill>
                      <AddToListButton product={item} compact />
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
