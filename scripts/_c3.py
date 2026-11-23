import pathlib

# 1. AddToListButton re-skin
p = pathlib.Path('src/components/home/add-to-list-button.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('''      <Link
        href="#materials-list"
        className={cx(
          "type-stamp inline-flex items-center gap-1 border border-line-strong px-2 py-1 text-ink",
          "transition-colors hover:bg-surface-recessed focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus",
        )}
      >''', '''      <Link
        href="#materials-list"
        className={cx(
          "type-meta inline-flex items-center gap-1 rounded-md border border-line-strong px-2 py-1 font-semibold text-ink",
          "transition-colors hover:bg-surface-recessed focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus",
        )}
      >''')
t = t.replace('''      className={cx(
        "inline-flex items-center gap-1.5 border border-ink bg-surface-elevated px-2.5 py-1.5",
        "type-label text-ink transition-colors hover:bg-brand-primary",
        "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus",
        compact && "px-2 py-1",
      )}''', '''      className={cx(
        "inline-flex items-center gap-1.5 rounded-md bg-brand-primary px-2.5 py-1.5 shadow-elev-sm",
        "type-meta font-semibold text-ink-on-signal transition hover:brightness-95",
        "focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus",
        compact && "px-2 py-1",
      )}''')
p.write_text(t, encoding='utf-8')

# 2. Product detail: add-to-list action
p = pathlib.Path('src/app/[locale]/(public)/products/[slug]/page.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('import { BadgeCheck, FileText, Truck } from "lucide-react";',
              'import { BadgeCheck, FileText, Truck } from "lucide-react";\nimport { AddToListButton } from "@/components/home/add-to-list-button";\nimport type { ProductListItem } from "@/lib/api/catalogue";')
t = t.replace('rounded-sm border border-line bg-surface-panel', 'rounded-lg border border-line bg-surface-panel')
t = t.replace('''            {detail.canAddToRfq && (
              <div className="mt-6 border-t border-line pt-5">
                <ButtonLink href="/rfq" fullWidth>
                  {tActions("requestQuote")}
                </ButtonLink>
                <p className="mt-2 type-meta text-ink-muted">{t("requestQuoteHint")}</p>
              </div>
            )}''', '''            <div className="mt-6 flex flex-col gap-3 border-t border-line pt-5">
              <AddToListButton
                product={{
                  publicId: detail.publicId,
                  slug: detail.slug,
                  name: detail.name,
                  sku: detail.sku,
                  supplier: { publicId: detail.supplier.publicId ?? "", slug: detail.supplier.slug, name: detail.supplier.name, verified: Boolean(detail.supplier.verifiedAt) },
                  category: { slug: "", name: "" },
                  price: detail.price ?? null,
                  priceState: detail.price?.state ?? "",
                  stockState: detail.stock?.state ?? "",
                  minOrderQuantity: detail.minOrderQuantity ?? null,
                  leadTimeDays: detail.leadTimeDays ?? null,
                  itemType: detail.itemType,
                  attributes: [],
                } satisfies ProductListItem}
              />
              {detail.canAddToRfq && (
                <div>
                  <ButtonLink href="/rfq" fullWidth>
                    {tActions("requestQuote")}
                  </ButtonLink>
                  <p className="mt-2 type-meta text-ink-muted">{t("requestQuoteHint")}</p>
                </div>
              )}
            </div>''')
p.write_text(t, encoding='utf-8')

# 3. Products toolbar: clear filters when active
p = pathlib.Path('src/app/[locale]/(public)/products/page.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('''  const toolbar = (
    <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
      <p className="type-body text-ink-muted" aria-live="polite">
        {t("count", { count: data.totalItems })}
      </p>''', '''  const filtersActive = Boolean(category || q || verifiedOnly || inStockOnly);
  const toolbar = (
    <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
      <p className="type-body text-ink-muted" aria-live="polite">
        {t("count", { count: data.totalItems })}
        {filtersActive && (
          <>
            {" · "}
            <Link href="/products" className="font-medium text-ink underline underline-offset-4 hover:text-ink-accent">
              {t("clearFilters")}
            </Link>
          </>
        )}
      </p>''')
p.write_text(t, encoding='utf-8')

# 4. Suppliers: responsive grid + card radius
p = pathlib.Path('src/app/[locale]/(public)/suppliers/page.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('<ul className="catalogue-grid gap-3 md:gap-4">', '<ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 md:gap-4">')
p.write_text(t, encoding='utf-8')
p = pathlib.Path('src/components/catalogue/supplier-directory-card.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('rounded-sm border border-line bg-surface-panel p-4', 'rounded-lg border border-line bg-surface-panel p-4 shadow-elev-sm hover:shadow-elev-md')
t = t.replace('transition-colors duration-instant', 'transition duration-instant')
p.write_text(t, encoding='utf-8')

# 5. Facet summary radius
p = pathlib.Path('src/components/catalogue/facet-summary.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('rounded-sm border border-line bg-surface-panel', 'rounded-lg border border-line bg-surface-panel')
p.write_text(t, encoding='utf-8')
print('catalogue upgrades done')
