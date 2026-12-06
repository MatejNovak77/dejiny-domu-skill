# dejiny-domu-skill

## Commity

Conventional Commits, popis česky:

```
<typ>(<scope>): <popis>
```

- **typ:** `feat`, `fix`, `docs`, `refactor`, `style`, `test`, `chore`, `release`
- **scope** (volitelný): `skill` (SKILL.md), `reference` (reference/), `nastroje` (tools/), `web` (template/), `readme`, `plugin` (.claude-plugin/)
- popis malým písmenem, bez tečky na konci, max ~72 znaků; detaily do těla commitu
- jeden commit = jedna logická změna; nemíchat víc funkcí do jednoho
- verze zvlášť: `release: 0.3.7` (bump `.claude-plugin/plugin.json` + `skills/dejiny-domu/VERZE`)

Příklady:

```
feat(web): odkazy /zdroj/ v příbězích jako kartičky
fix(nastroje): ipr_praha prázdný obrázek podle velikosti
docs(reference): městský dům 20. století
release: 0.3.6
```

Kontrolu formátu dělá `tests/commit_msg.py`; po naklonování ho zapni obalem:
`printf '#!/bin/sh\nexec python3 "$(git rev-parse --show-toplevel)/tests/commit_msg.py" "$1"\n' > .git/hooks/commit-msg && chmod +x .git/hooks/commit-msg`

## Texty pro Clauda (SKILL.md, reference/)
- Každý řádek SKILL.md se platí v tokenech v každé session každého uživatele, i když funkci nepotřebuje. Proto
  v něm jen kdy funkci použít a odkaz na referenci, podrobnosti do `reference/`. Velikost hlídá test (strop
  `MAX_BAJTU` v `tests/test_skill_md.py`). Když ho změna překročí, něco v SKILL.md zkrať nebo přesuň do reference,
  strop nezvyšuj. **Proč:** pravidla jen přibývají a každé zvlášť vypadá levně. SKILL.md měl 41 kB (~12 tisíc
  tokenů na session), po přesunu nástrojů k pramenům 32 kB.
- Nástroj k pramenu (portál, sbírka, rejstřík) se zapisuje do Mapy pramenů (`prameny.md`, sloupec Kde) a do sekce
  `portaly.md`, ne do tabulky nástrojů v SKILL.md. Ta má jen nástroje pro práci s daty a projektem (zápis, výřezy,
  kontrola, limity). **Proč:** Claude hledá prameny v Mapě pramenů (Fáze 2, plán pramenů), tabulka v SKILL.md je
  jen zdvojovala a s každým novým zdrojem rostla (40 řádků, 9 kB).
- Reference Claude nečte celé, ale hledá v nich sekci podle nadpisu (v sessions služby 305 hledání, 0 načtení celého
  `portaly.md`). Proto má každá sekce v nadpisu portál i nástroj a obsahuje vše potřebné k jeho použití. Pravidlo,
  které platí pro víc portálů, patří do sekce, kterou Claude při té práci otevře, nebo se na něj odkazuje
  („`portaly.md` → DNNT“). **Proč:** co je jinde v souboru, Claude při hledání sekce neuvidí.
- Pravidlo obecně, ne pro jeden případ: pojmenuje třídu situací (např. „nepřítomnost v seznamu = nedoloženo“),
  konkrétní případ jen jako příklad. **Proč:** pravidlo na jeden případ Claude v jiné situaci nepozná a pravidla se
  množí jako záplaty na stejnou chybu.
- Každé pravidlo s důvodem („Proč: …“): podle něj Claude pozná, kdy platí i v nové situaci a kdy ne.
- Princip, ne postup. Kroky jen tam, kde záleží na pořadí.
- Jedna věc na jednom místě: před přidáním pravidla hledej podobné a rozšiř ho, jinde na něj jen odkaž.
- Příklady bez adres, čp. a jmen ze skutečných domů (jen Lniště nebo smyšlené).

## Plugin
Plugin je celé repo (`.claude-plugin/plugin.json`). Adresář pluginů Anthropicu ho 15. 11. odmítl: od neověřených
organizací nebere skripty vůbec (ani ve `skills/`), o ověření zatím nejde požádat. Z pokusů zůstalo: nástroje bez `#!`
(spouštějí se přes `python3`/`bash`) a v šabloně webu `*.sablona` místo `package.json` a `.npmrc`. Nic z toho nevracet.

## Knihovny webu (template/web)
V šabloně jsou `package.sablona.json` a `npmrc.sablona` (adresář pluginů nepřijme `package.json` s polem `scripts`
ani `.npmrc` od neověřených autorů); `novy_projekt.py` je v projektu přejmenuje na `package.json` a `.npmrc`.
Lock proto generuj v projektu založeném ze šablony a `package-lock.json` (a změněný `package.json` jako
`package.sablona.json`) zkopíruj zpět do šablony.
`package-lock.json` generuj **npm 10** (`npx -y npm@10 install`): npm 11 vynechá volitelné `@emnapi/*` a `npm ci`
v npm 10 pak skončí chybou (audit D03). Ověř `npm ci` v npm 10 i 11, `npm audit` a `npm run build` na skutečném projektu.
Nejnižší Node = nejvyšší `engines.node` v locku (teď undici ≥ 22.19): oprav `package.sablona.json` (`engines`) i `SKILL.md`.

## Před vydáním verze

`python3 -m unittest discover tests` – testy `zapis.py`, `kontrola.py`, `export_web.py` a `novy_projekt.py` (bez sítě, pár sekund). Spouštěj i po každé změně těch nástrojů.

`python3 -I skills/dejiny-domu/tools/zdravi.py` – všechny portály musí projít (výpadek zkus znovu za chvíli).

## Vydání verze

1. Verze v `.claude-plugin/plugin.json`, `skills/dejiny-domu/VERZE` a README („Aktuální verze“) → commit `release: X.Y.Z`.
2. Tag `vX.Y.Z` a push (větev i tag).
3. GitHub release se shrnutím pro uživatele (novinky, opravy, jak aktualizovat projekt), česky, bez interních
   detailů: `gh release create vX.Y.Z --title "X.Y.Z – …" --notes-file poznamky.md`.
   Sekce Poděkování: přispěvatelé od minulé verze jménem a GitHub účtem, s tím, co udělali (`git log --format=%an`,
   autoři issues). **Proč:** v PR a issues jim to slibujeme („zmíním v poznámkách k vydání“), u 0.15.0 se na to zapomnělo.
4. Otevřená issue opravená v této verzi (`git log vPŘEDCHOZÍ..vX.Y.Z --grep '#'`) zavřít s komentářem „Vyšlo ve
   verzi X.Y.Z, projekt aktualizujete …“. Issue se do té doby nezavírá a commit ho neodkazuje slovy „Fixes/Closes #č“
   (GitHub by ho zavřel hned po pushi), jen „#č“. **Proč:** uživatel dostane opravu až s vydáním; dřív zavřené
   issue tvrdí, že je vyřešeno, a autor neví, kdy si opravu může nainstalovat.
