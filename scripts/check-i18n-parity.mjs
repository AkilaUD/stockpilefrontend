#!/usr/bin/env node
// Verifies en.json and si.json define exactly the same message keys.
// Exits 1 (listing the keys) if either locale is missing a key the other has.
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const messagesDir = join(here, "..", "src", "messages");
const locales = ["en", "si"];

function flatten(obj, prefix = "", out = new Set()) {
  for (const [key, value] of Object.entries(obj)) {
    const path = prefix ? `${prefix}.${key}` : key;
    if (value !== null && typeof value === "object" && !Array.isArray(value)) {
      flatten(value, path, out);
    } else {
      out.add(path);
    }
  }
  return out;
}

const keySets = Object.fromEntries(
  locales.map((locale) => {
    const raw = readFileSync(join(messagesDir, `${locale}.json`), "utf8");
    return [locale, flatten(JSON.parse(raw))];
  }),
);

let failed = false;
for (const locale of locales) {
  const others = locales.filter((other) => other !== locale);
  for (const other of others) {
    const missing = [...keySets[other]].filter((key) => !keySets[locale].has(key));
    if (missing.length > 0) {
      failed = true;
      console.error(`${locale}.json is missing ${missing.length} key(s) present in ${other}.json:`);
      for (const key of missing) console.error(`  - ${key}`);
    }
  }
}

if (failed) {
  process.exit(1);
}
console.log(`i18n parity OK: ${keySets.en.size} keys in each of ${locales.join(", ")}.`);
