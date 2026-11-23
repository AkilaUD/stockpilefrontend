import pathlib
p = pathlib.Path('src/components/ui/desk-register.tsx')
t = p.read_text(encoding='utf-8')
t = t.replace('''/* ---------------------------------------------------------------------------
   Material Ledger — an opened order-book sheet: folio header, ruled rows and
   a totals foot. The sheet is a table-like register, never a card grid.
   ------------------------------------------------------------------------ */
export function LedgerSheet({''',
'''/* ---------------------------------------------------------------------------
   PanelSheet — structured data panel: header, rows and a totals foot.
   ------------------------------------------------------------------------ */
export function PanelSheet({''')
t = t.replace('className={cx("border border-line-strong bg-surface-elevated", className)}',
 'className={cx("rounded-lg border border-line bg-surface-elevated shadow-elev-sm", className)}')
t = t.replace('<header className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 border-b-2 border-line-strong px-4 py-3 sm:px-5">',
 '<header className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 border-b border-line px-4 py-3 sm:px-5">')
t = t.replace('{folio ? <span className="type-folio text-ink-muted">{folio}</span> : null}',
 '{folio ? <span className="type-label text-ink-muted">{folio}</span> : null}')
t = t.replace('{footer ? <footer className="border-t-2 border-line-strong px-4 py-3 sm:px-5">{footer}</footer> : null}',
 '{footer ? <footer className="border-t border-line px-4 py-3 sm:px-5">{footer}</footer> : null}')
t = t.replace('/** One ruled ledger line. Entry number, main entry, data cells, stamp/action. */\nexport function LedgerRow({',
 '/** One panel row. Index, main entry, data cells, status/action. */\nexport function PanelRow({')
t = t.replace('<span className="type-entry-no pt-0.5 text-ink-muted sm:pt-0">{entryNo}</span>',
 '<span className="type-data pt-0.5 text-ink-muted sm:pt-0">{entryNo}</span>')
t = t.replace('/** Totals foot — only ever rendered with honestly computed figures. */\nexport function LedgerTotals({',
 '/** Totals foot — only ever rendered with honestly computed figures. */\nexport function PanelTotals({')
t = t.replace('<span className="type-folio text-ink-muted">{label}</span>', '<span className="type-label text-ink-muted">{label}</span>')
t = t.replace('<span className="type-total text-ink">{value}</span>', '<span className="type-money text-ink">{value}</span>')
# deprecated aliases until Stage C sweep completes
t += '''
/** @deprecated Use PanelSheet. */
export const LedgerSheet = PanelSheet;
/** @deprecated Use PanelRow. */
export const LedgerRow = PanelRow;
/** @deprecated Use PanelTotals. */
export const LedgerTotals = PanelTotals;
'''
p.write_text(t, encoding='utf-8'); print('desk-register')

# status-pill: Stamp becomes non-rotated badge; keep export deprecated alias later removed in stage C
p = pathlib.Path('src/components/ui/status-pill.tsx')
t = p.read_text(encoding='utf-8')
t = t.replace('''/**
 * Ledger stamp — a rotated, bordered state mark ("IN STOCK", "ACCEPTED").
 * Text always carries the state; rotation is slight (-2deg) and removed
 * under prefers-reduced-motion by the global motion reset.
 */''',
'''/**
 * StateBadge — bordered state mark ("IN STOCK", "ACCEPTED").
 * Text always carries the state; tone is a redundant carrier only.
 */''')
t = t.replace('export function Stamp({', 'export function StateBadge({')
t = t.replace('"type-stamp inline-block -rotate-2 rounded-[2px] border-[1.5px] px-1.5 py-0.5 bg-surface-elevated/60"',
 '"type-label inline-block rounded-sm border px-1.5 py-0.5 bg-surface-elevated"')
t += '\n/** @deprecated Use StateBadge. */\nexport const Stamp = StateBadge;\n'
# stamp tones referenced type-stamp class removed; ensure STAMP_TONES ok
p.write_text(t, encoding='utf-8'); print('status-pill')
