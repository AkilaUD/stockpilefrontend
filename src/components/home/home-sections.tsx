import Image from "next/image";
import { ArrowRight, ArrowUpRight, CheckCircle2 } from "lucide-react";
import { getTranslations } from "next-intl/server";
import { Link } from "@/i18n/navigation";
import type { CategoryNode, ProductListItem, SupplierDirectoryItem } from "@/lib/api/catalogue";
import type { ArticleSummary } from "@/lib/api/content";
import { categoryHref } from "@/lib/navigation/navigation";
import { ProductCard } from "@/components/catalogue/product-card";
import { SectionHeader } from "@/components/ui/page-header";
import { StatusPill } from "@/components/ui/status-pill";
import { buttonClassName } from "@/components/ui/button";

export async function DepartmentGrid({ locale, departments }: { locale: string; departments: CategoryNode[] }) {
  const t = await getTranslations({ locale, namespace: "home" });
  return (
    <>
      <SectionHeader eyebrow={t("index.title")} title={t("departments.title")} lede={t("departments.lede")} />
      <ul className="mt-7 grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
        {departments.map((dept) => (
          <li key={dept.slug}>
            <Link href={categoryHref(dept.slug)} className="group flex h-full flex-col rounded-lg border border-line bg-surface-panel p-4 transition hover:border-line-strong hover:shadow-elev-md focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus">
              <span className="flex items-start justify-between gap-2">
                <span className="type-title-sm text-ink">{dept.name}</span>
                <ArrowUpRight className="size-4 shrink-0 text-ink-muted transition group-hover:text-ink" aria-hidden />
              </span>
              <span className="type-meta mt-2">
                {t("index.subcategories", { count: dept.children.length })}
                {dept.children.length > 0 ? ` — ${dept.children.slice(0, 3).map((c) => c.name).join(" · ")}` : ""}
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </>
  );
}

export async function NewestProducts({ locale, items }: { locale: string; items: ProductListItem[] }) {
  const t = await getTranslations({ locale, namespace: "home" });
  const tCat = await getTranslations({ locale, namespace: "catalogue" });
  const tProduct = await getTranslations({ locale, namespace: "catalogue.product" });
  const stockLabel = (state: string) => (tCat.has(`stock.${state}`) ? tCat(`stock.${state}`) : state);
  return (
    <>
      <SectionHeader
        eyebrow={t("register.title")}
        title={t("newestProducts.title")}
        actions={<Link href="/products?sort=newest" className="type-body-sm inline-flex items-center gap-1 font-semibold text-ink hover:underline">{t("newestProducts.viewAll")} <ArrowRight className="size-4" aria-hidden /></Link>}
      />
      <ul className="mt-7 grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5">
        {items.slice(0, 10).map((item) => (
          <li key={item.publicId}>
            <ProductCard item={item} locale={locale} priceOnRequest={tProduct("priceOnRequest")} stockLabel={stockLabel} />
          </li>
        ))}
      </ul>
    </>
  );
}

export interface WorkflowStep { state: string; title: string; body: string; }

export async function Workflow({
  locale,
  steps,
  example,
}: {
  locale: string;
  steps: WorkflowStep[];
  example: { title: string; note: string; item: string; supplierHeader: string; unitPriceHeader: string; leadTimeHeader: string; totalHeader: string; rows: { supplier: string; unitPrice: string; leadTime: string; total: string }[] };
}) {
  const t = await getTranslations({ locale, namespace: "home" });
  return (
    <>
      <SectionHeader eyebrow={t("workflow.title")} title={t("benefits.title")} lede={t("workflow.lede")} />
      <div className="mt-7 grid gap-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)]">
        <ol className="grid gap-3 sm:grid-cols-2">
          {steps.map((step, index) => (
            <li key={step.state} data-workflow-step className="rounded-lg border border-line bg-surface-panel p-4">
              <span className="flex items-center justify-between">
                <span className="flex size-8 items-center justify-center rounded-full bg-brand-primary font-display text-sm font-bold text-ink-on-signal">{index + 1}</span>
                <StatusPill tone={index === steps.length - 1 ? "success" : "neutral"}>{step.state}</StatusPill>
              </span>
              <h3 className="type-title-sm mt-3 text-ink">{step.title}</h3>
              <p className="type-body-sm mt-1 text-ink-muted">{step.body}</p>
            </li>
          ))}
          <li className="relative min-h-40 overflow-hidden rounded-lg sm:col-span-2">
            <Image src="/home/home-process-journey.jpg" alt={t("workflow.processPlateCaption")} fill sizes="(min-width: 1024px) 55vw, 100vw" className="object-cover" />
          </li>
        </ol>

        <div className="self-start rounded-lg border border-line bg-surface-panel p-5">
          <p className="type-label text-ink-muted">{t("workflow.exampleStamp")}</p>
          <h3 className="type-title-md mt-2 text-ink">{example.title}</h3>
          <p className="type-body-sm mt-1 text-ink-muted">{example.note}</p>
          <p className="type-body-sm mt-4 font-semibold text-ink">{example.item}</p>
          <div className="mt-3 overflow-x-auto">
            <table className="w-full min-w-80 border-t border-line text-left">
              <thead>
                <tr className="type-label text-ink-muted">
                  <th className="py-2 pr-2 font-semibold">{example.supplierHeader}</th>
                  <th className="py-2 pr-2 font-semibold">{example.unitPriceHeader}</th>
                  <th className="py-2 pr-2 font-semibold">{example.leadTimeHeader}</th>
                  <th className="py-2 text-right font-semibold">{example.totalHeader}</th>
                </tr>
              </thead>
              <tbody>
                {example.rows.map((row) => (
                  <tr key={row.supplier} className="type-data border-t border-line text-ink">
                    <td className="py-2 pr-2">{row.supplier}</td>
                    <td className="py-2 pr-2">{row.unitPrice}</td>
                    <td className="py-2 pr-2">{row.leadTime}</td>
                    <td className="py-2 text-right">{row.total}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="relative mt-5 aspect-[16/8] overflow-hidden rounded-md">
            <Image src="/home/home-buyer-desk.jpg" alt={t("workflow.plateAlt")} fill sizes="(min-width: 1024px) 35vw, 100vw" className="object-cover" />
          </div>
        </div>
      </div>
    </>
  );
}

export async function SupplierSection({ locale, suppliers }: { locale: string; suppliers: SupplierDirectoryItem[] }) {
  const t = await getTranslations({ locale, namespace: "home" });
  return (
    <>
      <SectionHeader eyebrow={t("supplierDesk.title")} title={t("newestSuppliers.title")} lede={t("supplierDesk.meta", { count: suppliers.length })} actions={<Link href="/suppliers" className="type-body-sm inline-flex items-center gap-1 font-semibold text-ink hover:underline">{t("newestSuppliers.viewAll")} <ArrowRight className="size-4" aria-hidden /></Link>} />
      <div className="mt-7 grid gap-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)]">
        <ul className="grid gap-3 sm:grid-cols-2">
          {suppliers.map((supplier) => (
            <li key={supplier.publicId} className="rounded-lg border border-line bg-surface-panel p-4">
              <p className="flex flex-wrap items-center gap-2">
                <span className="type-title-sm text-ink">{supplier.name}</span>
                {supplier.verified ? <span className="type-meta inline-flex items-center gap-1 font-medium text-ink"><CheckCircle2 className="size-3.5" aria-hidden />{t("supplierDesk.verified")}</span> : null}
              </p>
              <p className="type-meta mt-1">
                {supplier.district ?? supplier.location ?? t("supplierDesk.locationPending")}
                {typeof supplier.productCount === "number" ? ` · ${t("supplierDesk.products", { count: supplier.productCount })}` : ""}
              </p>
              <Link href={`/suppliers/${supplier.slug}`} className="type-body-sm mt-3 inline-flex items-center gap-1 font-semibold text-ink hover:underline">
                {t("supplierDesk.profile")} <ArrowUpRight className="size-3.5" aria-hidden />
              </Link>
            </li>
          ))}
        </ul>
        <div className="self-start">
          <div className="relative aspect-[16/9] overflow-hidden rounded-lg">
            <Image src="/home/home-supplier-yard.jpg" alt={t("supplierDesk.plateAlt")} fill sizes="(min-width: 1024px) 35vw, 100vw" className="object-cover" />
          </div>
          <div className="mt-4 rounded-lg border border-line bg-surface-panel p-5">
            <h3 className="type-title-md text-ink">{t("supplierDesk.tabTitle")}</h3>
            <p className="type-body-sm mt-2 text-ink-muted">{t("supplierDesk.tabBody")}</p>
            <div className="mt-4 flex flex-wrap gap-3">
              <Link href="/supplier-register" className={buttonClassName({ variant: "primary", size: "md" })}>{t("supplierDesk.tabCta")}</Link>
              <Link href="/pricing" className={buttonClassName({ variant: "secondary", size: "md" })}>{t("supplierDesk.pricingCta")}</Link>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}

export async function ArticlesSection({ locale, articles }: { locale: string; articles: ArticleSummary[] }) {
  const t = await getTranslations({ locale, namespace: "home" });
  return (
    <>
      <SectionHeader eyebrow={t("annex.title")} title={t("news.title")} actions={<Link href="/news" className="type-body-sm inline-flex items-center gap-1 font-semibold text-ink hover:underline">{t("news.viewAll")} <ArrowRight className="size-4" aria-hidden /></Link>} />
      <ul className="mt-7 grid gap-3 md:grid-cols-2 lg:grid-cols-3">
        {articles.map((article) => (
          <li key={article.publicId}>
            <Link href={`/news/post/${encodeURIComponent(article.slug)}`} className="group flex h-full flex-col rounded-lg border border-line bg-surface-panel p-4 transition hover:border-line-strong hover:shadow-elev-md focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus">
              <span className="type-meta">{article.kind}{article.publishedAt ? ` · ${new Date(article.publishedAt).toLocaleDateString(locale, { year: "numeric", month: "short", day: "numeric" })}` : ""}</span>
              <span className="type-title-sm mt-2 text-ink group-hover:underline">{article.title}</span>
              {article.excerpt ? <span className="type-body-sm mt-2 line-clamp-3 text-ink-muted">{article.excerpt}</span> : null}
            </Link>
          </li>
        ))}
      </ul>
    </>
  );
}

export async function ClosingCta({ locale }: { locale: string }) {
  const t = await getTranslations({ locale, namespace: "home" });
  return (
    <section className="rounded-lg bg-surface-inverse px-5 py-8 sm:px-8" data-surface="dark">
      <div className="flex flex-wrap items-end justify-between gap-6">
        <div className="max-w-[56ch]">
          <h2 className="type-display-md text-ink">{t("finalCta.title")}</h2>
          <p className="type-body mt-2 text-ink-muted">{t("finalCta.lede")}</p>
        </div>
        <div className="flex flex-wrap gap-3">
          <a href="#materials-list" className={buttonClassName({ variant: "primary", size: "lg" })}>{t("ledger.startList")}</a>
          <Link href="/suppliers" className={buttonClassName({ variant: "secondary", size: "lg" })}>{t("finalCta.browseCta")}</Link>
        </div>
      </div>
    </section>
  );
}
