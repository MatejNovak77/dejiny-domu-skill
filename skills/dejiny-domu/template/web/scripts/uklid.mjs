// `npm run uklid`: smaže sestavený web (dist/) a obrázky, které do public/ kopíruje `npm run data`.
// Uvolní místo na disku; `npm run nahled` (nebo `npm run data && npm run build`) vše obnoví.
// Obrázky v public/ smaže jen tehdy, když ke každému existuje originál ve vyrezy/ nebo zdroje/ projektu
// (např. na nepřipojeném síťovém disku by chyběl a `npm run data` by je neobnovil).
import { existsSync, lstatSync, readdirSync, rmdirSync, rmSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const web = fileURLToPath(new URL("..", import.meta.url));
const projekt = join(web, "..");

const dist = join(web, "dist");
if (existsSync(dist)) {
  rmSync(dist, { recursive: true, force: true });
  console.log("Smazáno dist/ (sestavený web).");
}

const slozky = [["img", "vyrezy"], ["zdroje", "zdroje"]];
const chybi = [];
for (const [sub, zdroj] of slozky) {
  const cil = join(web, "public", sub);
  if (!existsSync(cil) || lstatSync(cil).isSymbolicLink()) continue;
  for (const f of readdirSync(cil)) {
    if (f.endsWith(".jpg") && !existsSync(join(projekt, zdroj, f))) chybi.push(`${zdroj}/${f}`);
  }
}
if (chybi.length) {
  console.log(`Obrázky v public/ nechávám. Obrázky bez originálu: ${chybi.length} (např. ${chybi[0]}). ` +
    "Je připojený disk s obrázky? Když originál opravdu zmizel, pusť nejdřív `npm run data`.");
} else {
  // jen *.jpg, které tam dal export; jiné soubory (vlastní obrázky) zůstanou
  let pocet = 0;
  for (const [sub] of slozky) {
    const cil = join(web, "public", sub);
    if (!existsSync(cil) || lstatSync(cil).isSymbolicLink()) continue;
    for (const f of readdirSync(cil)) if (f.endsWith(".jpg")) { rmSync(join(cil, f), { force: true }); pocet++; }
    if (!readdirSync(cil).length) rmdirSync(cil);
  }
  console.log(`Smazané obrázky v public/img a public/zdroje: ${pocet}. \`npm run nahled\` je obnoví.`);
}
