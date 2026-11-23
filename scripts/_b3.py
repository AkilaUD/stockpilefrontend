import pathlib
# button: modern radius
p=pathlib.Path('src/components/ui/button.tsx'); t=p.read_text(encoding='utf-8')
t=t.replace('"rounded-sm select-none",','"rounded-md select-none",')
t=t.replace('''  primary: [
    "border border-ink bg-brand-primary text-ink-on-signal",
    "hover:bg-brand-primary-hover",
  ],''','''  primary: [
    "bg-brand-primary text-ink-on-signal shadow-elev-sm",
    "hover:bg-brand-primary-hover",
  ],''')
p.write_text(t,encoding='utf-8'); print('button')

# product card: rounded-lg, image fallback component, hover elevation
p=pathlib.Path('src/components/catalogue/product-card.tsx'); t=p.read_text(encoding='utf-8')
t=t.replace('import { StatusPill, type StatusTone } from "@/components/ui/status-pill";',
 'import { StatusPill, type StatusTone } from "@/components/ui/status-pill";\nimport { ImageWithFallback } from "@/components/ui/image-with-fallback";')
t=t.replace('"group flex h-full flex-col overflow-hidden rounded-sm border border-line bg-surface-panel transition-colors duration-instant ease-standard hover:border-line-strong",',
 '"group flex h-full flex-col overflow-hidden rounded-lg border border-line bg-surface-panel transition duration-instant ease-standard hover:border-line-strong hover:shadow-elev-md",')
t=t.replace('''        {src ? (
          <div className="relative aspect-square overflow-hidden border-b border-line bg-surface-recessed">
            {/* eslint-disable-next-line @next/next/no-img-element -- same-origin rewrite */}
            <img
              src={src}
              alt={item.image?.alt ?? item.name}
              loading="lazy"
              decoding="async"
              className="absolute inset-0 h-full w-full object-cover transition-transform duration-instant ease-standard group-hover:scale-[1.02]"
            />
          </div>
        ) : (
          <div className="aspect-square border-b border-line bg-surface-recessed" aria-hidden="true" />
        )}''',
'''        <ImageWithFallback src={src} alt={item.image?.alt ?? item.name} className="aspect-square border-b border-line" imgClassName="transition-transform duration-base ease-standard group-hover:scale-[1.03]" />''')
p.write_text(t,encoding='utf-8'); print('product-card')
