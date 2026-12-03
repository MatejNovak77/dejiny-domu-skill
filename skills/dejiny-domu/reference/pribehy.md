# Zajímavosti a příběh domu

Tabulku držitelů nikdo číst nebude. „Dům třikrát vyhořel a pokaždé ho postavili znovu na stejném místě“ nebo
„chalupu koupil čeledín, který na ní dvacet let sloužil“ si přečte každý. Zajímavosti sbírej průběžně, ne až na konci.

## Zajímavosti – sbírej průběžně
Co najdeš při čtení, hned zapiš do `data/zajimavosti.md` (nadpis `##` + 2–5 vět) a řekni to uživateli jako příběh.
| Typ | Příklad |
|---|---|
| Nejstarší zmínka | první písemná zmínka o vsi / o gruntu, co v ní stojí doslova |
| Jedna rodina, sto let | stejné příjmení na gruntu přes generace, a kdy a proč se to zlomilo |
| Přiženění | vdova se znovu vdala a grunt přešel na nové příjmení |
| Ceny | za kolik se grunt prodával (kopy, zlaté), co to znamenalo (kolik krav, kolik let práce čeledína) |
| Pohromy | požár, povodeň, mor, cholera (úmrtí v matrice za pár týdnů), válka, rekvizice |
| Dělení a slučování | grunt rozdělený mezi syny, nový domek na dílu pole |
| Řemesla | kovárna, hospoda, mlýn, hamr v domě |
| Dvě vrchnosti | ves rozdělená mezi dvě panství, roboty jinam |
| Přečíslování | „dům měl tři různá čísla“ |
| 20. století | odsun Němců, kolektivizace, chalupáři. Jen fakta, citlivé věci se souhlasem (`soukromi.md`) |
| Mapy | co ukazuje stabilní katastr (1824–1843) a co zmizelo (stodola, rybník, cesta) |
| Ústní podání vs. prameny | co vypráví sousedé a co potvrdil (nebo vyvrátil) archiv; lidový výraz nejdřív porovnej se stavbou („obecní mlátička“ ve stodole s kamennou podlahou bývá mlat, ne stroj) |

Nejlepší 2–4 dej na úvod webu (`web.json` → `zajimavosti_na_uvodu`).

## Příběh domu
**Kdy:** když má hlavní dům zhruba 4 doložené držitele nebo pokrytí ~150 let (`kontrola.py` připomene).
**Postup:**
1. Sesbírej: události a držitele domu, obyvatele, zajímavosti, mapy, `pametnici.md`, dějiny obce.
2. Napiš **koncept do chatu** rovnou s poznámkami pod čarou (`[^1]` za tvrzením, `[^1]: …` pod textem), ať se dá
   každá věta ověřit proti prameni. Poznámka = odkaz `[Druh pramene, rok](/zdroj/<klic>/)` a za ním případný komentář
   (`– příjmení čtené nejistě.`; web kreslí odkaz jako štítek, dlouhý text v něm je nečitelný), u literatury citace se stranou, u
   pamětníka kdo a kdy. Obecné tvrzení o kraji nebo době označ v poznámce jako obecné, ne jako doklad pro dům; co
   doklad nemá, napiš jako domněnku. Uložíš ho až po schválení.
3. `data/pribeh.md`:
   ```markdown
   ---
   title: Příběh čp. 12
   lead: Jedna věta, která chytí.
   ---
   ## Ves pod hradem (1352–1650)
   …
   ## Novákovi (1786–1870)
   …
   ```
4. `web.json` → `"pribeh": {"menu": "Příběh domu", "tlacitko": "Přečíst příběh čp. 12"}` a `uvod`.

**Víc příběhů** (dům, výměnek, ves, rodina): každý do `data/pribeh_<slug>.md` → stránka `/pribehy/<slug>/`.
Jakmile je aspoň jeden, `/pribehy/` je rozcestník s kartami (obrázek, období, název, lead) a pod nimi galerie fotek
(`dokumenty.json` → `skupina`, `par`; `web.md` → `galerie`). Frontmatter:
```markdown
---
title: Statek čp. 12
lead: Jedna věta, která chytí.
poradi: 1
obdobi: 1654–dnes
obrazek: foto_cp12_1935
---
```
`obrazek` = klíč ve `vyrezy/`. Slug `cp<adresa domu>` (čp. 12 → `cp12`, 12a → `cp12a`, ev. 3 → `cpev-3`) přidá tlačítko „Přečíst příběh domu“ na stránku domu, slug `obec`
tlačítko „Přečíst příběh obce“ na stránku obce. Tlačítko na úvodu vede na `web.json` → `pribeh.hlavni` (slug).
Starý `pribeh.md` pak už nepoužívej (s rozcestníkem se neukáže) – přejmenuj ho na `pribeh_<slug>.md`.

**Tvar** (800–1500 slov): kapitoly po obdobích nebo po rodinách držitelů. Nadpis = rodina nebo období a roky.
Začni krajinou a vsí (kdy vznikla, komu patřila), pak jednotliví držitelé a obyvatelé: kdo, odkud přišel, za kolik
koupil, kolik měl dětí, co je potkalo. Konkrétně: roky, ceny, citace z pramenů v uvozovkách, doklady v poznámkách pod čarou.
Velké dějiny jen tam, kde se dotkly domu (robota, 1848, války, 1945, kolektivizace). Co nevíme, napiš jako otázku.
Poslední kapitola „Dnes“: jen to, co majitel na web pustí.

**Obrázky v příběhu:** `![popisek](/img/<klic>.jpg)` na samostatném řádku; víc takových řádků hned pod sebou je
galerie. Klíč musí být v `dokumenty.json`, `mapy.json` nebo výřez zápisu, jinak ho export webu nezveřejní (a obrázek
pak nemá zapsaný původ). Víc atmosféry než skenů: dobové pohlednice obce, staré mapy a letecké snímky se stejným
výřezem po letech, fotky domu a jeho detailů (nadpraží, trámy). Ze snímků zápisů jen pár opravdu klíčových (koupě
gruntu, svatba, sčítání) – řádky rukopisu majitelé jinak přeskakují. Obrázek bez známého původu jen do soukromé verze.

**Vypravěčský styl** (na přání majitele: „čtivě, jako od Klostermanna“, „jako kronika pro vnuky“): krajina, roční
doby, práce na poli a v dílně, slova doby (grunt, výměnek, robota), věty, které se dobře čtou nahlas. Fakta se nemění:
- Jména, roky, ceny a místa jen z pramenů, poznámky pod čarou zůstávají. Dobová atmosféra smí být obecná (jak se
  v kraji žilo), ale nesmí domu přidat událost, kterou nemá doloženou.
- Domněnku pojmenuj („snad“, „nevíme, zda“). Ústní podání bez opory v prameni (oběšenec, poklad, požár) nepiš jako
  dějiny domu: buď výslovně jako vyprávění sousedů, nebo vůbec – a když ho majitel nechce, vynech ho.
- Pověsti obce patří do samostatné kapitoly se zdrojem (sbírka pověstí, kronika), ať čtenář pozná pověst od dějin.
- Po přepsání projdi text znovu proti datům (`domy.py`, zápisy): při přepisování se snadno posune rok, pořadí válek,
  odkud kdo přišel nebo kolik lidí odešlo.

## Příběh bez webu – jedna stránka
Ne každý majitel chce web. Příběh se dá dát rodině i jako jedna čtivá stránka:
`python3 -I tools/pribeh_stranka.py [slug]` → `vystup/pribeh[_slug].html`, jeden soubor s vloženými obrázky (pošle se
mailem, otevře v mobilu, vytiskne). S `--slozka` vznikne `vystup/pribeh[_slug]/` se stránkou a obrázky zvlášť –
lehčí, k nahrání na hosting; v aplikaci Claude ji můžeš zveřejnit jako soukromý Artifact a majitel pošle odkaz
rodině sám. Na stránce se obrázky kliknutím zvětší, poznámky pod čarou jsou na konci jako „Zdroje“ a odkazy na
stránky webu (`/zdroj/…`) zůstanou jen jako text. `vystup/` nejde do gitu. Stránka je soukromá kopie: kdo ji
dostane, může ji poslat dál – před sdílením mimo rodinu projdi `soukromi.md` (žijící lidé, dnešní majitelé).
