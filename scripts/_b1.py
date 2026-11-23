import pathlib

# ---- layout.tsx fonts: Archivo display + Inter body, Plex Mono kept for SKU/data only ----
p = pathlib.Path('src/app/[locale]/layout.tsx')
t = p.read_text(encoding='utf-8')
t = t.replace(
 'import { IBM_Plex_Mono, Noto_Sans_Sinhala, Source_Sans_3, Source_Serif_4 } from "next/font/google";',
 'import { Archivo, IBM_Plex_Mono, Inter, Noto_Sans_Sinhala } from "next/font/google";')
t = t.replace('''/*
 * Material Atlas type system (frontend/DESIGN.md):
 *   Source Serif 4 — editorial display
 *   Source Sans 3 — UI / body
 *   Noto Sans Sinhala — /si glyph coverage in the body stack
 *
 * next/font self-hosts under /_next/static/media (CSP font-src 'self').
 */
const sourceSerif = Source_Serif_4({
  variable: "--font-source-serif",
  subsets: ["latin"],
  weight: ["600", "700"],
  display: "swap",
});

const sourceSans = Source_Sans_3({
  variable: "--font-source-sans",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  display: "swap",
});''',
'''/*
 * Modern Construction Procurement type system (frontend/DESIGN.md):
 *   Archivo — industrial grotesque display / headings
 *   Inter — UI / body
 *   Noto Sans Sinhala — /si glyph coverage in the body stack
 *
 * next/font self-hosts under /_next/static/media (CSP font-src 'self').
 */
const archivo = Archivo({
  variable: "--font-archivo",
  subsets: ["latin"],
  weight: ["500", "600", "700", "800"],
  display: "swap",
});

const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  display: "swap",
});''')
t = t.replace('/* Material Ledger data voice — real tabular mono for SKUs, entry numbers,\n   quantities, prices and folio references (DESIGN.md). */',
 '/* Tabular mono for SKUs, references, quantities and prices only (DESIGN.md). */')
t = t.replace('className={`${sourceSerif.variable} ${sourceSans.variable} ${notoSinhala.variable} ${plexMono.variable}`}',
 'className={`${archivo.variable} ${inter.variable} ${notoSinhala.variable} ${plexMono.variable}`}')
p.write_text(t, encoding='utf-8'); print('layout')

# ---- globals.css font bridge ----
p = pathlib.Path('src/app/globals.css')
t = p.read_text(encoding='utf-8')
t = t.replace('''  /* Type families — Material Atlas: Source Serif 4 display + Source Sans 3 UI,
     with Noto Sans Sinhala in the body stack for /si. */
  --font-display: var(--font-source-serif), "Source Serif 4", "Noto Serif", Georgia, serif;
  --font-body: var(--font-source-sans), var(--font-noto-sinhala), "Source Sans 3", "Noto Sans Sinhala", system-ui, sans-serif;''',
'''  /* Type families — Modern Construction Procurement: Archivo display + Inter UI,
     with Noto Sans Sinhala in the body stack for /si. */
  --font-display: var(--font-archivo), "Archivo", var(--font-noto-sinhala), system-ui, sans-serif;
  --font-body: var(--font-inter), var(--font-noto-sinhala), "Inter", "Noto Sans Sinhala", system-ui, sans-serif;''')
p.write_text(t, encoding='utf-8'); print('globals fonts')

# ---- tokens.css: modern geometry/surfaces, retire ledger ----
p = pathlib.Path('src/styles/tokens.css')
t = p.read_text(encoding='utf-8')
t = t.replace('--palette-neutral: #f7f5f0;', '--palette-neutral: #f4f4f1;')
t = t.replace('--palette-neutral-recessed: #ebe7df;', '--palette-neutral-recessed: #e9e9e6;')
t = t.replace('''  --surface-page: var(--palette-neutral);
  --surface-panel: var(--palette-neutral);''',
'''  --surface-page: var(--palette-neutral);
  --surface-panel: var(--palette-neutral-elevated);''')
t = t.replace('''  --line: rgb(229 231 235 / 0.8);          /* quiet hairline */
  --line-strong: rgb(209 213 219 / 0.9);   /* input borders, structural rules */''',
'''  --line: rgb(20 20 20 / 0.1);             /* quiet hairline */
  --line-strong: rgb(20 20 20 / 0.22);     /* input borders, structural rules */''')
t = t.replace('''  --corner-none: 0;
  --corner-sm: 2px; /* inputs, chips — hard industrial edge */
  --corner-md: 4px; /* buttons, panels */
  --corner-lg: 8px; /* dialogs only */''',
'''  --corner-none: 0;
  --corner-sm: 4px; /* inputs, chips */
  --corner-md: 8px; /* buttons, panels, cards */
  --corner-lg: 12px; /* dialogs, hero panels */''')
# retire ledger block
import re
t = re.sub(r'  /\* ={70,}\n     MATERIAL LEDGER.*?--layout-home-max: 90rem; /\* 1440px opened-book measure \*/\n', '''  --layout-home-max: 90rem; /* 1440px home measure */
''', t, flags=re.S)
assert '--ledger-' not in t, [l for l in t.splitlines() if '--ledger-' in l]
p.write_text(t, encoding='utf-8'); print('tokens')

# ---- typography.css: sans display, sans labels, drop ledger roles ----
p = pathlib.Path('src/styles/typography.css')
t = p.read_text(encoding='utf-8')
t = t.replace('font-weight: 600;\n  }\n\n  .type-display-lg', 'font-weight: 700;\n  }\n\n  .type-display-lg')
# labels/micro: sans not mono
t = t.replace('''  .type-label {
    font-family: var(--font-mono);''', '''  .type-label {
    font-family: var(--font-body);''')
t = t.replace('''  .type-micro {
    font-family: var(--font-mono);''', '''  .type-micro {
    font-family: var(--font-body);''')
# remove ledger roles block (folio..total)
start = t.index('  /* -----------------------------------------------------------------------------\n     Material Ledger roles')
end = t.index('  /* -----------------------------------------------------------------------------\n     Editorial measure')
t = t[:start] + t[end:]
t = t.replace('Material Atlas type roles (DESIGN.md):\n     Source Serif 4 — editorial display (statements, section titles)\n     Source Sans 3  — UI / body (navigation, forms, tables, data)',
 'Modern Construction Procurement type roles (DESIGN.md):\n     Archivo — industrial display (statements, section titles)\n     Inter  — UI / body (navigation, forms, tables, data)')
p.write_text(t, encoding='utf-8'); print('typography')
print('done')
