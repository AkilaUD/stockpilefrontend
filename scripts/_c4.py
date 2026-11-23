import pathlib
p = pathlib.Path('src/components/home/materials-list-builder.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('import { LedgerSheet, LedgerTotals } from "@/components/ui/desk-register";',
              'import { PanelSheet, PanelTotals } from "@/components/ui/desk-register";')
t = t.replace('''const inputClass =
  "w-full border border-line-strong bg-surface-elevated px-2 py-1.5 type-body-sm text-ink outline-none focus:border-ink";''',
'''const inputClass =
  "w-full rounded-md border border-line-strong bg-surface-elevated px-2.5 py-2 type-body-sm text-ink outline-none transition focus:border-ink focus:ring-2 focus:ring-focus/30";''')
t = t.replace('<LedgerSheet\n        folio={t("builder.folio")}', '<PanelSheet')
t = t.replace('<LedgerTotals', '<PanelTotals')
t = t.replace('</LedgerSheet>', '</PanelSheet>')
t = t.replace('htmlFor="ledger-search" className="type-folio text-ink-muted"', 'htmlFor="ledger-search" className="type-label text-ink-muted"')
t = t.replace('className="h-11 w-full border border-line-strong bg-surface-elevated pr-3 pl-10 type-body text-ink outline-none placeholder:text-ink-muted focus:border-ink"',
              'className="h-11 w-full rounded-md border border-line-strong bg-surface-elevated pr-3 pl-10 type-body text-ink outline-none placeholder:text-ink-muted transition focus:border-ink focus:ring-2 focus:ring-focus/30"')
t = t.replace('<ul className="mt-2 divide-y divide-line border border-line">', '<ul className="mt-2 divide-y divide-line overflow-hidden rounded-md border border-line">')
t = t.replace('<span className="type-entry-no text-ink-muted">', '<span className="type-data text-ink-muted">')
t = t.replace('<span className="type-ledger-data text-ink">', '<span className="type-data text-ink">')
t = t.replace('className="inline-flex items-center gap-1 border border-ink px-2 py-1 type-label text-ink transition-colors hover:bg-brand-primary focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus"',
              'className="inline-flex items-center gap-1 rounded-md bg-brand-primary px-2.5 py-1.5 type-meta font-semibold text-ink-on-signal transition hover:brightness-95 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus"')
t = t.replace('<div className="type-folio hidden grid-cols-', '<div className="type-label hidden grid-cols-')
t = t.replace('<span className="type-entry-no pt-2 text-ink-muted">', '<span className="type-data pt-2 text-ink-muted">')
t = t.replace('<p className="type-ledger-data break-words text-ink-muted">', '<p className="type-data break-words text-ink-muted">')
t = t.replace('className="border border-line-strong p-1.5 text-ink transition-colors hover:bg-surface-recessed focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus"',
              'className="rounded-md border border-line-strong p-1.5 text-ink transition-colors hover:bg-surface-recessed focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus"')
t = t.replace('className="border border-line-strong p-1.5 text-ink transition-colors hover:border-danger hover:text-danger focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus"',
              'className="rounded-md border border-line-strong p-1.5 text-ink transition-colors hover:border-danger hover:text-danger focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-focus"')
# comment wording
t = t.replace("The visitor's working page of the ledger. Lines come from the cover sheet,\n * the register, live search, or a blank line;", "The visitor's materials list. Lines come from the catalogue,\n * live search, or a blank line;")
p.write_text(t, encoding='utf-8')
print('builder reskinned')
