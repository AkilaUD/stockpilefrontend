import pathlib
# globals: anchor offset under sticky header
p=pathlib.Path('src/app/globals.css'); t=p.read_text(encoding='utf-8')
if 'scroll-margin-top' not in t:
    t=t.replace('''  body {
    min-height: 100dvh;
  }''','''  body {
    min-height: 100dvh;
  }

  /* Sticky masthead must never cover anchored headings. */
  [id] {
    scroll-margin-top: 9.5rem;
  }''')
p.write_text(t,encoding='utf-8'); print('globals')

# site header polish
p=pathlib.Path('src/components/layout/site-header.tsx'); t=p.read_text(encoding='utf-8')
t=t.replace('<header className="sticky top-0 z-header border-b border-line bg-surface-page">',
 '<header className="sticky top-0 z-header border-b border-line bg-surface-page shadow-elev-sm">')
t=t.replace('Public masthead — Material Atlas (DESIGN.md).','Public masthead — Modern Construction Procurement (DESIGN.md).')
p.write_text(t,encoding='utf-8'); print('site-header')

# workspace header polish
p=pathlib.Path('src/components/layout/workspace-header.tsx'); t=p.read_text(encoding='utf-8')
t=t.replace('<div className="shell-workspace flex h-12 items-center gap-3">','<div className="shell-workspace flex h-14 items-center gap-3">')
t=t.replace('<header className="sticky top-0 z-header border-b border-line bg-surface-panel">','<header className="sticky top-0 z-header border-b-2 border-b-brand-primary bg-surface-panel shadow-elev-sm">')
p.write_text(t,encoding='utf-8'); print('workspace-header')

# footer: dark structural footer
p=pathlib.Path('src/components/layout/site-footer.tsx'); t=p.read_text(encoding='utf-8')
t=t.replace('<footer className="mt-auto border-t border-line bg-surface-elevated text-ink">',
 '<footer data-surface="dark" className="mt-auto border-t-4 border-t-brand-primary bg-surface-inverse text-ink">')
p.write_text(t,encoding='utf-8'); print('footer')
