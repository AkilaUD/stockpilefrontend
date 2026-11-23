import pathlib
p = pathlib.Path('src/app/[locale]/(public)/page.tsx')
t = p.read_text(encoding='utf-8')
t = t.replace('''import { LedgerCover, type FolioStats } from "@/components/home/ledger-cover";
import { MaterialsListBuilder, type BuilderOption } from "@/components/home/materials-list-builder";
import {
  ClosingEntry,
  DepartmentIndex,
  FieldNotes,
  LedgerSectionHead,
  ProductRegister,
  SupplierDesk,
  WorkflowStates,
} from "@/components/home/ledger-sections";
import { HomeFaq } from "@/components/home/home-faq";
import { HomeGsap } from "@/components/home/home-gsap";''',
'''import { HomeHero, type HeroStats } from "@/components/home/home-hero";
import { MaterialsListBuilder, type BuilderOption } from "@/components/home/materials-list-builder";
import {
  ArticlesSection,
  ClosingCta,
  DepartmentGrid,
  NewestProducts,
  SupplierSection,
  Workflow,
} from "@/components/home/home-sections";
import { HomeFaq } from "@/components/home/home-faq";
import { HomeGsap } from "@/components/home/home-gsap";''')
t = t.replace('''/**
 * Material Ledger home — the opened order book.
 *
 * Cover (folio + live sheet) → the visitor's own materials list → numbered
 * materials index → current register → document-state workflow with a
 * labelled example returns sheet → supplier desk → field-notes annex → FAQ →
 * open closing entry. All counts, entries and suppliers are live catalogue
 * reads; the only figures that are not live are inside the stamped EXAMPLE
 * returns sheet. No invented metrics or testimonials.
 */''',
'''/**
 * Modern Construction Procurement home.
 *
 * Hero (search + live newest materials) → materials list builder →
 * departments → newest products → workflow with a labelled example
 * comparison → suppliers → articles → FAQ → closing CTA. All counts,
 * entries and suppliers are live catalogue reads; the only figures that
 * are not live are inside the labelled EXAMPLE comparison. No invented
 * metrics or testimonials.
 */''')
t = t.replace('function LedgerSkeleton()', 'function SectionSkeleton()')
t = t.replace('let stats: FolioStats | null = null;', 'let stats: HeroStats | null = null;')
t = t.replace('return <LedgerCover locale={locale} stats={stats} sheetItems={sheetItems} />;',
 'return <HomeHero locale={locale} stats={stats} items={sheetItems} />;')
t = t.replace('return <DepartmentIndex locale={locale} departments={departments} />;',
 'return <DepartmentGrid locale={locale} departments={departments} />;')
t = t.replace('return <ProductRegister locale={locale} items={listing.items} />;',
 'return <NewestProducts locale={locale} items={listing.items} />;')
t = t.replace('return <SupplierDesk locale={locale} suppliers={directory.items.slice(0, 6)} />;',
 'return <SupplierSection locale={locale} suppliers={directory.items.slice(0, 6)} />;')
t = t.replace('return <FieldNotes locale={locale} articles={page.items} />;',
 'return <ArticlesSection locale={locale} articles={page.items} />;')
t = t.replace('<LedgerSkeleton />', '<SectionSkeleton />')
t = t.replace('''      <section className="shell-public py-10 sm:py-12">
        <LedgerSectionHead folio={t("workflow.folio")} title={t("workflow.title")} lede={t("workflow.lede")} />
        <WorkflowStates''',
'''      <section className="shell-public py-10 sm:py-12">
        <Workflow''')
t = t.replace('<ClosingEntry locale={locale} />', '<ClosingCta locale={locale} />')
p.write_text(t, encoding='utf-8'); print('page')
print('Ledger' in t)
