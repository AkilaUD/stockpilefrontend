import pathlib

# Auth shell: larger radius + brand accent edge
p = pathlib.Path('src/components/auth/auth-shell.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('<div className="mt-6 rounded-md border border-line bg-surface-panel shadow-elev-sm">',
              '<div className="mt-6 overflow-hidden rounded-lg border border-line border-t-4 border-t-brand-primary bg-surface-panel shadow-elev-sm">')
p.write_text(t, encoding='utf-8')

# Wizard: progress track under the step rail
p = pathlib.Path('src/components/auth/wizard-shell.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('''      </ol>
    </nav>''', '''      </ol>
      <div className="mt-4 h-1 overflow-hidden rounded-full bg-surface-recessed" aria-hidden="true">
        <div
          className="h-full rounded-full bg-brand-primary transition-all duration-base ease-standard"
          style={{ width: `${((currentIndex + 1) / STEPS.length) * 100}%` }}
        />
      </div>
    </nav>''')
p.write_text(t, encoding='utf-8')

# Pricing hint radius
p = pathlib.Path('src/app/[locale]/(public)/pricing/page.tsx'); t = p.read_text(encoding='utf-8')
t = t.replace('rounded-sm border border-line bg-surface-recessed/50', 'rounded-md border border-line bg-surface-recessed/50')
p.write_text(t, encoding='utf-8')

# Content blocks radius consistency (contact + quotations cards)
for f in ['src/app/[locale]/(public)/contact/page.tsx', 'src/app/[locale]/(public)/quotations-and-estimations/page.tsx']:
    p = pathlib.Path(f); t = p.read_text(encoding='utf-8')
    t = t.replace('rounded-md border border-line bg-surface-panel p-6', 'rounded-lg border border-line bg-surface-panel p-6 shadow-elev-sm')
    t = t.replace('rounded-md border border-line bg-surface-panel p-6 md:p-8', 'rounded-lg border border-line bg-surface-panel p-6 shadow-elev-sm md:p-8')
    p.write_text(t, encoding='utf-8')
print('stage D polish done')
