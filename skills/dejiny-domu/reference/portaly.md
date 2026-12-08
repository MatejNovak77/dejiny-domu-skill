# Portály archivů a jak z nich dostat snímky

Matriky jsou online u osmi státních archivů – podle toho, **kde dům stojí** (u lidí odjinud: kde žili; dnešní kraje zhruba odpovídají).
**Co se kde smí** (nástrojem, za peníze, zveřejnit obrázky) je v `podminky.md` – nástroje se tím řídí samy:

| Archiv | Oblast | Portál s matrikami | Vyzkoušeno se skillem |
|---|---|---|---|
| SOA Zámrsk | východní Čechy (Hradecký a Pardubický kraj) | ARON – aron.vychodoceskearchivy.cz | **ano – hotové nástroje** |
| SOA Praha | střední Čechy | eBadatelna – ebadatelna.soapraha.cz | **částečně** – `ebadatelna.py` hledá knihy a obsah, snímky uloží uživatel v prohlížeči (celá kniha jako ZIP po registraci) |
| SOA Plzeň | západní Čechy | Porta fontium – portafontium.eu | **ručně** – snímek uloží uživatel (firewall proti skriptům, jen nevýdělečně) |
| SOA Třeboň | jižní Čechy | digi.ceskearchivy.cz | **jen číst** – snímky jen k prohlížení online, čte uživatel |
| SOA Litoměřice | severní Čechy | Digitální badatelna – digi.soalitomerice.cz | **částečně – `soal_zoomify.py`** (knihu najdi v prohlížeči) |
| AHMP | hl. m. Praha | Archivní katalog – digi.ahmp.cz | **částečně – `soal_zoomify.py`** (svazek a snímek najdi v prohlížeči) |
| MZA Brno | jižní Morava, Vysočina z části | Acta Publica – www.mza.cz/actapublica | **částečně – `mza.py`** hledá knihy, snímek uloží uživatel (ALTCHA) |
| MZA Brno – gruntovní a pozemkové knihy | totéž | ARON MZA – www.mza.cz/aron | **prohlížeč** – katalog v `agent-browser --headed` tempem člověka nebo uživatel ručně; skriptu API vrací 403 |
| ZA Opava | severní Morava a Slezsko, Olomoucko a Litovelsko | Digitální badatelna – digi.archives.cz/da/ | **jen prohlížeč** – knihu a čísla snímků najdeš v prohlížeči (CAPTCHU řeší uživatel), snímek uloží uživatel; skripty archiv od 11/2026 odmítá |
| Národní archiv | židovské matriky (HBMa), soupisy; pražské policejní přihlášky 1850–1914 | digitalnibadatelna.nacr.cz; digi.nacr.cz/prihlasky2 | badatelna **v prohlížeči uživatele** (ověření „jste člověk“ řeší uživatel); přihlášky `policie_prihlasky.py` |

Pro **20. století** (městské domy, adresáře, stavební povolení) jsou hlavní **IPR Praha** (staré plány a letecké snímky
Prahy) a **DNNT na ndk.cz** (neveřejný tisk čitelný po přihlášení) – sekce níže.

**Nástroj selže nebo vrátí nesmysl?** Nejdřív `python3 -I tools/zdravi.py --jen <portál>`: zkusí pevný známý svazek. Selže-li i ten, změnil se portál (nebo má výpadek) – nehledej chybu v datech, zapiš to do `poznamky_pro_skill.md`.
Adresy u nevyzkoušených portálů ověř při prvním použití (portály se mění). Pro pohraničí a mimo ČR viz `metodika.md` → Prameny mimo ČR
(Matricula pro Rakousko/Německo, Geneteka pro Polsko, FamilySearch pro Slovensko) a níže.

## Památkový katalog NPÚ (pamatkovykatalog.cz) – uživatel v prohlížeči, `tools/pamatky.py uan`
Kulturní památky a objekty, které památkáři jen evidují (návesní kaple, boží muka, mlýny, domy bez ochrany).
- **Katalog hledá uživatel:** robots.txt zakazuje Claude-User i ostatní AI agenty (26. 11. 2026), proto
  `pamatky.py "Obec"` ani `pamatky.py detail` nepoužívej a WebFetch tam nesmí. Uživatel na pamatkovykatalog.cz
  zadá obec (u města ulici, čp.) a pošle ti z karty objektu: název, katalogové číslo, ochranu, vznik a stavební vývoj,
  popis, **literaturu o objektu**, trvalý odkaz a odkaz „veškerá literatura a dokumentace“ (MIS, Carmen níže).
  Objekty jen se zmínkou jinde (např. kaple na návsi u jiného čísla) ať projde taky.
- `python3 -I tools/pamatky.py uan "Osada čp"` (z projektu) → území s archeologickými nálezy (ÚAN, Státní archeologický
  seznam, služba ArcGIS geoportal.npu.cz `Tematicke/CP_UAN`): kategorie a název území v místě domu i do 300 m.
  Mimo vymezená území platí ÚAN III. Data CC BY-SA 4.0, nástroj bere jen kategorii a název.
- **Chybějící dům v katalogu neznamená, že nemá historickou hodnotu.** Údaje NPÚ (datace, popis) jsou `lit`, ne doklad.
- Fotky a plány (MIS, Carmen na iispp.npu.cz) jsou dílo NPÚ: do výstupu jen odkaz (`podminky.md`).
- **MIS** (fotky, plány a mapy i u objektů, které v katalogu nejsou): nástroje ani WebFetch na iispp.npu.cz nesmí
  (robots.txt, `podminky.md`). Uživatel hledá v prohlížeči na iispp.npu.cz/vyhledavani
  (obec, zpřesnit slovem „kaple“, „čp. 12“) a pošle ti, co našel. Staré evidenční listy a fotky (60.–90. léta)
  ukážou dřívější podobu.
- **Carmen** (plány, stavebněhistorické průzkumy, restaurátorské zprávy; sbírka plánů NPÚ v Praze): stejně jako MIS
  hledá uživatel v prohlížeči. Odkaz na všechno k objektu je v katalogu u objektu
  („veškerá literatura a dokumentace“). Průzkum (SHP) domu je nejlepší popis, co je z které doby – kopii objedná
  uživatel u NPÚ (gnr.sbirkaplanu@npu.cz, k neveřejnému užití; badatelna byla 8. 11. 2026 dočasně zavřená).

## Veduty a mapy v digitálních knihovnách (MZK, UK…) – `tools/veduty.py`
Grafické sbírky (veduty, grafické listy, pohlednice, diapozitivy) a mapy knihoven: MZK (Mollova sbírka, mapy.mzk.cz,
grafiky.mzk.cz), Univerzita Karlova (plány Prahy, diapozitivy staveb), VKOL a další. Nástroj hledá přes Českou
digitální knihovnu (CDK), přímo na weby MZK nechodí (podmínky Krameria MZK: ručně).
- `python3 -I tools/veduty.py "Telč"` → veduty a mapy s geografickým heslem obce: rok | druh | název | heslo | žánr |
  knihovna | přístup | odkaz. Druhý argument zúží roky (`veduty.py "Beroun" 1800-1900`). Heslo ukáže, která ze
  stejnojmenných obcí to je („Pavlov (Břeclav, Česko)“ × „Pavlov (Žďár nad Sázavou, Česko)“). Část obce má heslo
  s městem („Smíchov (Praha, Česko)“), hledej jen „Smíchov“.
- Hledá jen podle hesla, ne v názvu („Pavlov“ v názvu = portréty I. P. Pavlova). Malá ves heslo často nemá (Lniště nic).
- `python3 -I tools/veduty.py mapy 48.830 14.615 [od-do]` → mapy, jejichž rozsah v katalogu místo obsahuje, od listů
  1 : 25 000 po mapy panství a okresních hejtmanství (celá mapa do ±0,45° šířky a ±0,7° délky, ne Čechy ani Evropa).
  Souřadnice z RÚIAN. Najde i to, co heslo nemá (Lniště: mapa panství Nové Hrady 1847, okres Kaplice 1887, listy
  1 : 25 000 z let 1917–1941). Místo bývá u okraje listu. Veduty a pohlednice podle polohy nenajde: ručně
  grafiky.mzk.cz a muzea (`esbirky.py`).
- `public` = volně online, `onsite` = jen v knihovně. Mapové listy 1 : 25 000 a 1 : 75 000 z 20. stol. bývají onsite.
- **Veduta není plán:** perspektiva, zkratka a idealizace. Dům podle veduty jen „podobný“, ověř mapou (stabilní katastr).
  Datace grafik bývá odhad („[1840?]“).
- Obrázek do výstupu jen volné dílo a podle podmínek knihovny (`podminky.md`, Kramerius MZK = souhlas), jinak popis,
  citace (knihovna, název, rok, signatura) a odkaz.

## Archiv města Ostravy (badatelna.ostrava.cz) – prohlížeč
Digitální badatelna AMO (Archivní Vademecum, Bach systems): ~120 tis. záznamů, 1,7 mil. snímků. Databáze **Stavební
dokumentace**, Sčítací operáty, Domovské matriky a knihy přihlášených, Hřbitovní a kremační knihy, Mapy a plány,
Fotografie, Kroniky, inventáře fondů. Nástroj není (aplikace se session), hledej v prohlížeči (`agent-browser`, bez
ochrany), jen pár dotazů.
- Pole nahoře hledá ve všech popisech. Ulice („Nádražní“) najde inventární záznamy s adresou a čp.: stavební spisy
  okresního úřadu a města (stavebník, firma, „Nádražní čp. 344, strojnická dílna… (18 plánů)“), spolky, živnosti.
  Hledej i čp. s názvem části obce (Přívoz, Vítkovice, Mariánské Hory) a německý název ulice.
- **Spisy stojících domů má stavební úřad městského obvodu, AMO jen zbořené** (amo.ostrava.cz › Nehledejte u nás).
- Sčítání v AMO jen 1900, 1910, 1921 obcí okresu Moravská Ostrava, ostatní podle tehdejšího okresu (`prameny.md`).
- Detail: fond, NAD, číslo pomůcky, inventární číslo, signatura, je-li digitalizováno. Do citace „Archiv města
  Ostravy, <fond>, inv. č. …, sign. …“. Publikovat text i obrázek jen se souhlasem AMO (`podminky.md`).

## Veduty v archivech do roku 1850 (www.veduty.cz) – prohlížeč
Soupis vedut vzniklých do roku 1850 (MV ČR, archivy ČR a SR, mapová sbírka PřF UK): ~14 000 záznamů, většinou se skenem.
Města, zámky, kláštery, kostely, poutní místa, požáry a povodně; ves jen výjimečně. Nástroj není (aplikace se session),
hledej sám v prohlížeči (`agent-browser`, ochranu nemá, robots.txt Claude-User nejmenuje), jen pár dotazů.
- Pole vpravo nahoře = fulltext celého záznamu: „Telč“ najde i soubory vedut jiných měst, kde je Telč jen zmínka. Zpřesni
  **Rozšířené vyhledávání → Popis veduty** (jen co je na obrázku) a přepínač **Celé slovo**; německý název zkus zvlášť.
- Detail: popis, přepis legendy, autor, nakladatel, datace, technika, **archiv uložení a fond**, číslo soupisu (II/5-1296)
  a „Přímý odkaz na záznam“ (permalink) – ten dej do citace. Rejstřík „Místo“ (Telč (okr. Jihlava)) ukáže všechny
  veduty místa.
- Veduta není plán: perspektiva, zkratky, idealizace, kopie starších předloh (datace vydání ≠ stav místa). Dům podle ní
  jen „podobný“, ověř stabilním katastrem.
- Sken patří archivu uložení: do výstupu jen popis, citace a odkaz, obrázek podle podmínek toho archivu (`podminky.md`).
- Po roce 1850 a malé obce: `veduty.py` (grafiky a pohlednice knihoven), městské archivy mají vlastní digitální archivy
  s mapami a vedutami (např. Archiv města Plzně, digiarchiv.plzen.eu), kroniky a muzea.

## Translokační plány židovských obydlí 1727–1728 (www.vugtk.cz/plany) – `tools/translokace.py`
Plány z let 1727–1728 k nařízení odstěhovat Židy od kostelů a křesťanských domů: ~200 měst a vsí v Čechách
(Národní archiv, Sbírka map a plánů) a na Moravě (MZA). Aplikaci udělal VÚGTK s Národním archivem, u plánu ukáže
i indikační skicu a dnešní letecký snímek.
- `python3 -I tools/translokace.py "Boskovice"` → číslo plánu | lokalita, německý název, okres | rok | název plánu |
  archiv, sbírka, inv. č., signatura | odkaz. Hledá celé jméno obce česky nebo německy (Boskowitz), ne kus.
- `python3 -I tools/translokace.py detail 98` → autor (měřič), verifikace (hejtman), měřítko, legenda a co je
  zakresleno: počet židovských domů, synagoga, škola, kostel, fara, radnice, dvůr, hospoda; odkaz na židovskou matriku.
- **Plán je návrh, ne skutečnost**: kreslí, kde Židé bydlí a kam se mají přestěhovat. Zda se to stalo, ukážou až
  pozdější prameny (indikační skica, katastry, matriky). Dům přiřaď podle polohy na skice.
- Plán si uživatel prohlédne odkazem (obrázek se načítá po dlaždicích z chartae-antiquae.cz, nástroj ho nestahuje).
  Do výstupu zjištění s citací (archiv, Sbírka map a plánů, inv. č., signatura), obrázek se souhlasem archivu.

## Veřejný rejstřík a ARES (ares.gov.cz, or.justice.cz) – `tools/rejstrik.py`
ARES (Ministerstvo financí) má veřejné API: najde subjekty se sídlem na adrese. Veřejný rejstřík (or.justice.cz)
hledá jen podle názvu, IČO nebo spisové značky, proto nástroj jde přes ARES a na or.justice.cz jen odkáže.
- `python3 -I tools/rejstrik.py "Nové Město" 1700` → všechny adresy domu (rohový dům má dvě) a subjekty se sídlem
  v kterékoli z nich: IČO | název | právní forma | zápis | adresa | odkaz na výpis a sbírku listin. Část obce
  jako v adrese (Holešovice, ne Praha 7), číslo popisné, ne orientační. Stejnojmenné části obce vypíše zvlášť,
  rozliší je PSČ. Evidenční čísla (č. ev., chaty) vynechá.
- **Podnikající fyzické osoby jen spočítá**, jména nevypíše: jsou to žijící lidé, často jen bydliště.
- `python3 -I tools/rejstrik.py detail 00023272` → názvy a sídla s daty, předmět činnosti, ostatní skutečnosti
  (u SVJ „Datum vzniku společenství: 1.7.2000.“), spisová značka. Členy statutárního orgánu nevypíše.
- ARES podle adresy najde **jen dnes zapsané** subjekty. Zaniklé (družstvo, firma z 90. let) hledej na or.justice.cz
  ručně: název (ulice, obec, „SVJ <ulice>“) a „Platné i neplatné“. Sbírka listin (stanovy, prohlášení vlastníka,
  smlouvy) je u výpisu, otevře ji uživatel.
- Limit ARES: nejvýš 500 dotazů za minutu, neposílat opakovaně stejné dotazy. Nástroj na dům pošle 3–10 dotazů.

## Encyklopedie dějin měst (Brno, Plzeň, Ostrava) – `tools/brno_encyklopedie.py`
Encyklopedie dějin města Brna (Muzeum města Brna, MU): hesla domů a staveb (stavební vývoj, majitelé, fotky),
objekty (pamětní desky, Kameny zmizelých), události, ulice (názvy v čase) a osobnosti s bydlištěm.
- `python3 -I tools/brno_encyklopedie.py "Poděbradova" 5` → domy, objekty, události ulice a osobnosti s bydlištěm
  v domě, každý s odkazem; bez čísla celá ulice. Ulice dnešním názvem. `detail <odkaz>` → text hesla a citace.
- **Bydliště hledá jako text:** „Poděbradova 5“ najde i Olomouc, Poděbradova 5 (Elise Munková) a „Pekařská 4“ i 40.
  Bydliště v profilu osoby ověř, než ji k domu přiřadíš.
- Podmínky užití web neuvádí, robots.txt nemá: fakta s citací ano, fotky a delší text jen se souhlasem Muzea
  města Brna.
- **Plzeň** (encyklopedie.plzen.eu) a **Ostrava** (encyklopedie.ostrava.cz) mají stejnou strukturu (domy, osobnosti,
  ulice), ale starší web, který nástroj neumí: hledá uživatel v prohlížeči, nebo otevři heslo, když máš odkaz.

## Místní fotoarchivy měst a spolků – ručně
Města, muzea a spolky mívají vlastní weby s dobovými fotkami po ulicích a domech, mimo eSbírky a Commons. Každý je
jiný, nástroj nemá smysl. Hledá uživatel, nebo jeden dotaz vyhledávačem: „Zmizelá <město>“, „Historická <město>
fotografie“, „<obec> staré fotografie ulice“, „<město> fotoarchiv“. Ověřené příklady (11/2026):
- Historická Třebíč (historicka.trebic.cz → mapa dobových fotek na gis.trebic.cz), Zmizelá Kutná Hora
  (zmizelakutnahora.cz, ulice a náměstí), spolek Veselí přátelé historie (veselipratelehistorie.cz, fotoalba po ulicích
  a měšťanských domech), Olomouc z výšky (UP Olomouc, letecké snímky města 1927–2021).
- Archivy měst: AHMP Sbírka fotografií (~40 tis., část online v Archivním katalogu, hledej adresu nebo čp.,
  `portaly.md` → AHMP), AMO Ostrava (Fotografie v Digitální badatelně), okresní archivy (Sbírka fotografií
  v eBadatelně, Porta fontium – SOkA Cheb, jen nevýdělečně).
- Do výstupu fakta (co je na fotce, rok) s citací a odkazem; fotku jen se souhlasem majitele webu nebo autora.

## Slavné vily (slavnevily.cz) – ručně, pro vily 1900–1945
Web k edici knih Slavné vily (Foibos, po krajích): stránka vily má adresu s čp., stavebníka, architekta, roky stavby
a úvod textu z knihy. Jen vybrané architektonicky cenné vily.
- Hledání (pole Hledej, obec nebo ulice) běží na serveru; robots.txt ho nezakazuje. Stačí jeden dotaz na dům,
  pak stránka vily `/vily/<kraj>/<vila>`. Hledá i v textu: „Zlín“ najde i vily jinde, kde se Zlín zmiňuje.
- Celý text je v knize kraje (citace: autor, Slavné vily … kraje, rok, strana). Do výstupu fakta s citací,
  fotky (Jiří Podrazil a další) a delší text jen se souhlasem nakladatele.

## Archiv města Brna (digiarchiv.brno.cz, archiv.brno.cz) – `tools/brno_scitani.py`
Brno, předměstí a připojené obce. Sčítání lidu 1850, 1857, 1870, 1880, 1890, 1900, 1921 (1910 jen v badatelně AMB)
po domech, s vytěženým jmenným rejstříkem; adresáře města 1779–1946 v PDF.
- `python3 -I tools/brno_scitani.py ulice "Křen"` → tehdejší názvy ulic v operátech: do 1900 **německy** („Kröna“,
  „Adlergasse“, předměstí s číslem domu „Altbrünn 143“), 1921 česky, připojené obce „Královo Pole-Luční“. Starý název
  ulice najdi v Encyklopedii dějin města Brna (encyklopedie.brna.cz, ulice s názvy v čase; `brno_encyklopedie.py`).
- `python3 -I tools/brno_scitani.py dum "Kröna" 75` → operáty domu po letech (počet osob, je-li snímek, odkaz do
  prohlížeče). Číslo hledá přesně, jak je v operátu.
- `python3 -I tools/brno_scitani.py osoby "Kröna" 75 [rok]` → lidé z rejstříku po letech s citací (svazek, strana,
  řádek). Řádky bez čitelného jména dočti ze snímků. Rejstřík píše jména jako operát (Novak, Chafranek).
- `python3 -I tools/brno_scitani.py hledej "Příjmení" [jméno] [rok]` → kde člověk bydlel (rok, ulice, číslo).
- Snímky nástroj nestahuje, uživatel je otevře odkazem. Do výstupu přepis a citace, snímek jen se souhlasem AMB.
- **Adresáře města Brna 1779–1946** (archiv.brno.cz › Digitální badatelna › Adresáře): PDF po ročnících, bez textové
  vrstvy – stáhni ročník a stránky čti jako obrázky (`pdftoppm -f N -l N -r 150`). Velké (ročník 1903: 400 MB), stahuj
  jen potřebné. Archivní fondy AMB: Archivní Vademecum (archivalie.brno.cz/vademecum), robots.txt zakazuje vše → jen
  ručně v prohlížeči; fondy najde i `narp.py`.

## Fotoateliér Seidel, Český Krumlov (fotobanka.seidel.cz) – `tools/seidel.py`
Negativy Josefa (do 1935) a Františka Seidela (do 1970) a sbírka pohlednic R. Finka: Krumlovsko, Šumava, Pošumaví,
českorakouské pomezí. Fotobanka se 8. 11. 2026 teprve plní („testovací provoz“), co dnes chybí, může přibýt.
- `python3 -I tools/seidel.py "Slavče"` → dvě skupiny: **obec na snímku** (pohled, dům, kostel, pohlednice) a
  **zákazníci ateliéru z obce**: portrét s jménem a adresou z knihy zakázek („Klimová Theresie, Slavče 23, Post Č.
  Křemže“, 1926). Adresa s čp. = kdo v domě bydlel a jak vypadal. Zákazník je jen v detailu, nástroj ho načte
  u prvních 30 snímků (pomalé, ~1 s na snímek).
- Hledání webu je volné (Mohuřice → „Moric“), nástroj nechá jen snímky s obcí v adrese, popisu nebo popisku na desce.
  U pohledů z 50. let je „zákazník“ ten, kdo si fotku objednal, ne obyvatel.
- **Stejnojmenné obce** rozliší pošta v adrese: Slavče u Křemže („P. Křemže“) × Slavče u Trhových Svinů. Německé názvy
  zkus zvlášť (Schweinitz), přepisy jmen bývají zkomolené (Klimová × „Klinová“ na desce).
- `python3 -I tools/seidel.py detail <id>` → datum, zákazník, adresa, popisek na desce, číslo negativu, technika,
  odkaz a citace. Fotku otevře uživatel odkazem; do výstupu jen se souhlasem muzea.

## Heimatbücher (katalog Německé národní knihovny) – `tools/heimatbuch.py`
Vysídlení Němci vydali po 1945 ke stovkám obcí Heimatbücher, Ortschroniken, Häuserbücher a seznamy domů s majiteli
k 1945, často s fotkami statků a plánkem vsi s čísly domů. Vydávaly je Heimatkreise (spolky okresů) a jednotlivci
vlastním nákladem, v malých nákladech; české knihovny je mají zřídka, DNB skoro všechny (povinný výtisk).
- `python3 -I tools/heimatbuch.py "Bleiswedel"` → rok | název | autor | vydavatel | odkaz d-nb.info. **Německý název**
  obce (víc názvů za sebou), u malé vsi zkus i okres (Kaplitz, Prachatitz) – vsi bývají v knize celého okresu nebo
  farnosti. Velké město a stejné jméno v Německu (Schweinitz) dají moc nálezů: nástroj pak nechá jen místopisné
  tituly; co nesedí na Čechy, přeskoč. ⌂ = v názvu domy, majitelé, obyvatelé (Häuserverzeichnis, Hauseigentümer).
- Katalog DNB (SRU) je zdarma a bez registrace, metadata CC0. Kde kniha je a co v ní je: `kniha.py`
  (Kniha, která není online). Půjčí ji uživatel: česká knihovna z výpisu, meziknihovní výpůjčka z Německa
  v místní knihovně, Sudetendeutsche Bibliothek v Mnichově, nebo antikvariát (zvlášť když zákazník bude chtít
  knihu mít).
- Do výstupu údaje z knihy s citací (autor, název, rok, strana). Kniha je vydaná po 1950 a autorsky chráněná:
  fotky a delší úryvky jen se souhlasem vydavatele (Heimatkreis, dědici autora). Údaje o lidech ověř v matrice
  nebo katastru, psali je pamětníci po letech.
- **GenWiki (wiki-de.genealogy.net), stránka okresu – jen uživatel:** Anubis odmítá Claude-User, Claude ho neotevírá.
  Uživatel zadá do hledání GenWiki německý název obce; stránky mají názvy `Bezirk Prachatitz`, `Gerichtsbezirk …`,
  `Pfarrei …`, vsi `Winterberg (Böhmen)` (stránka jen s názvem vsi často neexistuje). Ať pošle text stránky okresu
  (Ctrl+A, Ctrl+C). Oddíl **Bibliographie** má i brožury vsí, které DNB nemá (Kubohütten, Sablat u Prachatitz),
  **Andere Gesellschaften** Heimatkreis a patronátní město (Ingolstadt pro Prachatitz) s Heimatsammlung (muzeum
  vysídlených). Odkaz „Liste aller … Gemeinden und Dörfer“ dá části obce s německými názvy samot, mlýnů
  a hospod (Pfefferschlag: Holzmühle, Gasthaus Schmied-Jogl), počty obyvatel a faru.
- **GOV, adresáře a Ortsfamilienbücher (genealogy.net) – jen uživatel**, stejná ochrana jako GenWiki. GOV
  (gov.genealogy.net, Geschichtliches Ortsverzeichnis) je rozcestník k německé obci: historické názvy, příslušnost
  k farnosti, soudu a okresu. Adresáře (adressbuecher.genealogy.net) a Online-OFB (online-ofb.de) hledá uživatel podle
  příjmení a německého názvu obce. Přepsané adresáře projektu **DES** (des.genealogy.net, „Search in all projects“)
  Claude smí otevřít (robots.txt pouští, `Crawl-delay` 6 s). Z Čech a Moravy zatím: Friedland (Böhmen) 1905,
  politický okres Trautenau 1911, okres Budweis 1901, Neutitschein 1880 (12/2026).
- **Heimatkreise zanikají** (pamětníci vymřeli): kontakty na GenWiki bývají staré (Prachatitz: web zrušen,
  Heimatbrief vycházel 1948–2018). Jestli spolek žije, ověř: web, poslední ročník Heimatbriefu v DNB
  (`heimatbuch.py` s názvem okresu). Živý Heimatkreis má Ortsbetreuer (správce obce: fotky, plánky, seznamy
  domů); dotaz napiš uživateli německy (co hledá, čp., jména). Sbírky zaniklých spolků bývají v Heimatsammlung
  patronátního města, v Sudetendeutsches Museum nebo Sudetendeutsches Archiv (Mnichov): dotaz tam.
- Weby Heimatkreisů (Ortsbilder, Häuserlisten) najde uživatel i přes vyhledávač („Heimatkreis Kaplitz“,
  „<německý název> Häuserliste“).
- **Digitalizované Heimatbriefe a brožury:** katalog SLUB Dresden (katalog.slub-dresden.de; hledej „Heimatkreis
  <okres>“, filtr „Online-Zugriff“) má časopisy a brožury vysídlených okresů, část i online celé. Claude ho smí
  otevřít (robots.txt blokuje jen ClaudeBot), DNB doplňuje.
- **Padlí z obce:** denkmalprojekt.org (jen `http://`, https neodpovídá), stránka „Tschechien“ (covers_intl/tschechien.htm)
  má přes 900 českých obcí s přepisy pomníků padlých, Gedenkbücher a obětí vyhnání (české i německé jméno, okres).
  Claude smí otevřít. Hroby vojáků: Volksbund Gräbersuche (volksbund.de) hledá uživatel sám: po hledání chce jméno,
  adresu, datum narození a e-mail hledajícího, ty Claude nevyplňuje.
- **Poválečné soupisy obyvatel** (Gemeindeseelenliste = rekonstrukce německých obyvatel obce před vyhnáním,
  sestavená 1960–64, s ní Gemeindevermisstenliste; Bundesarchiv, fond B 530 Kirchlicher Suchdienst): popisy
  po obcích na Archivportal-D (archivportal-d.de, hledej „Gemeindeseelenliste <německý název okresu>“, jeden
  záznam pokrývá víc vsí abecedně, např. „Altenbuch–Bernsdorf“). Jen popis, bez skenu: kopii objednat v Bundesarchivu.
  Ochrana Anubis: nástroje ne, hledej v prohlížeči uživatele (Claude in Chrome nebo
  vestavěný prohlížeč Claude desktop; Anubis projde bez klikání), jinak hledá
  uživatel a Claude poradí německý název obce a okresu.

## Bundesarchiv, Digitales Bildarchiv (bild.bundesarchiv.de) – jen ručně
Fotky, letecké snímky a plakáty německých archivů; z Česka hlavně města v Sudetech 1938–1945 (propagandistické
roty wehrmachtu, ADN), vesnice skoro nikdy: Reichenberg 40, Eger 56, Rumburg 11, Komotau 4, Prachatitz 0 (11/2026).
- Hledá uživatel (pole Suche, **německý název**), stačí jednou: když nic, dál nehledej.
- Do placeného výstupu jen objednaný snímek s poplatkem (publikace přes databázi, „Quelle: Bundesarchiv, Bild …,
  Foto: …“). Zdarma jen soukromě a na nekomerčním webu do 800 px. Fotky z daru Bundesarchivu na Commons
  (CC BY-SA 3.0 DE, „Bundesarchiv Bild …“) smí i do placeného výstupu; najde je `commons.py`.

## Bildarchiv Austria (ÖNB), Polona, Śląska Biblioteka Cyfrowa – ručně, SBC v prohlížeči
Doplňky pro obce s vazbou na Rakousko a Polsko; hledá uživatel, SBC ty v jeho prohlížeči (**německý, polský i český název**), když nic, dál nehledej.
- **Bildarchiv Austria** (bildarchivaustria.at, Rakouská národní knihovna): fotky a negativy monarchie, hlavně
  Vídeň a Rakousko; české obce sporadicky. Web picturemaxx bez API, do Europeany fotky českých obcí neposílá.
  Pohlednice ÖNB najde `akon.py`. Snímek do výstupu jen objednaný (ceník Tarifordnung ÖNB, bildarchiv@onb.ac.at).
- **Polona** (polona.pl, Polská národní knihovna): pohlednice a grafika, u Česka nejspíš pohraničí s Polskem (neověřeno). Nástrojům
  spojení odmítá (reset při TLS), Claude ho neotevírá. Licence u každého objektu (volná díla smí do výstupu).
- **Śląska Biblioteka Cyfrowa** (sbc.org.pl): slezské knihy, noviny a pohlednice, nejspíš i Těšínsko a Opavsko
  (Teschen, Troppau; neověřeno). Výsledky hledání vykresluje JavaScript, nástroj je nepřečte: hledej
  v prohlížeči uživatele (Claude in Chrome nebo vestavěný prohlížeč Claude desktop). robots.txt zakazuje jen stahování
  ZIP. Licence u objektu.

## Deutsche Digitale Bibliothek (DDB) a Bildindex / Foto Marburg – `tools/ddb.py`
DDB sdružuje sbírky německých muzeí, archivů a knihoven. Pro české obce hlavně: **Bildarchiv Foto Marburg** (fotky
památek, kostelů a domů, místa jako „Schweinitz (Kreis Böhmisch Budweis)“), **Deutsche Fotothek** (pohlednice kolem
1910, PDM), Mediathek Humboldtovy univerzity (diapozitivy), Architekturmuseum TU Berlin (skicáře, plány, CC0).
- `python3 -I tools/ddb.py "Rumburk" "Rumburg"` → obrázky s názvem v místě nebo popisu: id | rok | název | místo | druh |
  instituce | licence | odkaz. **Zadej i německý název**, české obce bývají jen pod ním. Druhý až poslední argument
  roky (`ddb.py "Telč" "Teltsch" 1900-1940`). Nejvýš 100 nejrelevantnějších, seřazené podle roku.
- Veřejné API verze 2 bez klíče (nové klíče DDB nevydává, registrace na webu je k ničemu). Hledání na webu DDB
  robots.txt zakazuje, stránky předmětů ne.
- **Stejnojmenná místa v Německu** (Schweinitz u Jessenu, mince, šlechtici „von Schweinitz“) pozná sloupec místo.
  Rok je datace předmětu: u fotky stavby bývá rok stavby (kostel 1201), ne snímku.
- `python3 -I tools/ddb.py detail <id>` → místo, rok, druh, popis, instituce, fotograf a práva, licence, odkaz, citace,
  co smí do výstupu: PDM a CC0 volně (s institucí a fotografem), CC BY a CC BY-SA s autorem a licencí, NC jen
  nevýdělečně, „práva vyhrazena“ jen se souhlasem instituce.
- **Bildindex** (www.bildindex.de) má Foto Marburg celý, ale chrání ho ověření Proof-of-Work a robots.txt pouští jen
  Google. Většinu najde `ddb.py`; Bildindex jen když něco chybí, v prohlížeči uživatele
  (Claude in Chrome nebo vestavěný prohlížeč Claude desktop), ověření řeší uživatel.

## Europeana (www.europeana.eu) – `tools/europeana.py`
Souhrnný katalog evropských muzeí, knihoven a archivů. Pro české obce přidá hlavně to, co jiné nástroje nemají:
Mapovou sbírku PřF UK (mapy okresů a okolí, CC BY-NC), MAK Vídeň, maďarská a rakouská muzea, lipské muzeum.
- **Osobní API klíč zdarma:** https://pro.europeana.eu/page/get-api → účet Europeany (web chrání Cloudflare,
  zařídí uživatel) → v profilu zaškrtnout podmínky a „Request a personal API key“; projektový klíč netřeba. Uložit do `~/.config/europeana/api-key` (nebo proměnná `EUROPEANA_API_KEY`). Nástroj ho
  posílá v hlavičce, ne v adrese. Veřejný klíč `api2demo` je jen na vyzkoušení.
- `python3 -I tools/europeana.py "Rumburk" "Rumburg"` → obrázky (TYPE:IMAGE) s některým názvem **nebo se souřadnicemi
  do 2 km od středu obce** z RÚIAN (spouštět ze složky projektu; `--km` změní okruh): id | rok | název | instituce |
  licence | odkaz. Roky posledním argumentem (`1900-1940`), `--volne` = jen licence pro placený výstup.
- Fotky a evidenční listy **NPÚ** (z MIS) vynechá, jinak zahltí okolí; podrobněji ručně v MIS, sem `--npu`.
  Deutsche Fotothek a Foto Marburg najde i `ddb.py` (licence se mezi portály liší, rozhoduje ta u předmětu).
- `python3 -I tools/europeana.py detail <id>` → název, popis, datace, autor, místo, druh, instituce, odkaz na web
  instituce a obrázek, licence, citace a co smí do výstupu (PDM, CC0, CC BY, CC BY-SA ano; NC jen nevýdělečně;
  „jen vzdělávání“ a „práva vyhrazena“ jen se souhlasem instituce).

## Herder-Institut Marburg, Bildarchiv (bildkatalog.herder-institut.de) – jen ručně
Asi 800 000 fotek, negativů, diapozitivů, pohlednic a kreseb ze střední a východní Evropy, z Česka větší soubory
(hlavně německá místa, památky, města), od 16. století, těžiště fotky a pohlednice od konce 19. století. Online
Bildkatalog popisuje asi třetinu, o zbytku poradí archiv.
- **Claude Bildkatalog neotevírá, ani nástrojem, ani v Chromu:** robots.txt jmenuje Claude-User a zakazuje celý web,
  web chrání Anubis (nástroji „Access Denied“). Hledá uživatel sám v prohlížeči; ty poradíš, co zadat: **německý
  název obce** (Krummau, Schweinitz), okres, památku. Výsledky ať zkopíruje (Ctrl+A, Ctrl+C) nebo vyfotí obrazovku.
- Skeny: objednávka u bildarchiv@herder-institut.de (Bestellformular), TIF 300 dpi. Podle ceníku (Kostenverzeichnis
  2025) je 20 už digitalizovaných snímků za čtvrtletí zdarma, nové skeny 10 zdarma, pak 10 € + 5 €/snímek; rešerše
  archivem 2,50 € + 7,50 € za každou čtvrthodinu.
- **Obrázek do výstupu jen s písemným souhlasem:** reprodukce smí jen pro uvedený účel, dalším osobám ani do sbírek
  bez souhlasu, publikace na žádost (Publikationsantrag) od 30 € do 1 000 výtisků, kromě výrobních nákladů.
  Bez souhlasu do výstupu jen zjištění, inv. č. a citace „Herder-Institut, Marburg, Bildarchiv, inv. č. …“.

## Obchody a katalogy pohlednic (akpool.de, delcampe.net, ansichtskarten-lexikon.de) – jen ručně
Sběratelské obchody a aukce mají pohlednice i malých vsí, které ve sbírkách chybí. **Jen vodítko:** že pohled
na obec, hospodu nebo dům existuje, z kterého roku (razítko „gelaufen 1912“) a co je na něm.
- **Claude hledání neotevírá:** akpool.de má v robots.txt pro Claude-User zakázané hledání i stránky předmětů,
  delcampe.net zakazuje hledání všem, ansichtskarten-lexikon.de chrání hledání Cloudflare. Hledá uživatel sám:
  **český i německý název obce** (Rumburk Rumburg), u delcampe kategorie Pohlednice, Česko. Výsledky ať
  zkopíruje (Ctrl+A, Ctrl+C) nebo vyfotí obrazovku; ty z nich vybereš roky a pohledy.
- **Obrázek do výstupu ne:** sken patří prodejci, často s vodoznakem. Do výstupu jen zjištění („pohlednice
  hostince čp. 12, odeslaná 1912, nabízená v obchodě akpool“), bez odkazu na nabídku (zmizí).
- Kdo pohlednici koupí, má originál a smí ho naskenovat; obrázek je volné dílo, když autor fotky (fotograf,
  vydavatel) zemřel před víc než 70 lety, u neznámého autora 70 let od vydání.

## Místní historické weby a fotoalba obcí – přes vyhledávač
Staré fotky a pohlednice malých obcí často nejsou v žádné sbírce, ale na webu obce, místního spolku, regionálního
dějepisného webu nebo ve zpravodaji (výzvy „sbíráme staré fotografie“). Nástroje skillu je nenajdou.
- Hledej vyhledávačem `<obec> stará fotografie pohlednice` (případně i `<obec> náměstí historie`, německý název);
  otevírej jen nalezené stránky, nic neprocházej plošně.
- Dům na pohledu urči podle mapy a dnešního stavu (střecha, štít, sousedé), jistotu nech potvrdit uživatele.
- **Obrázek do výstupu ne:** patří autorovi webu nebo sběrateli. Do výstupu jen popis a odkaz na stránku
  („pohlednice náměstí kolem roku 1910, dům vlevo, web …“), obrázek jen s jeho svolením.

## Street View s časovou osou (Google Maps, Mapy.com Panorama) – jen uživatel
Jak dům vypadal v posledních ~15 letech, které online archivy nepokrývají: přístavba, nová okna a omítka, zbořená
stodola, kdy zmizel nápis obchodu. Google má v Česku ročníky asi od 2009 (ikona hodin vlevo nahoře, „Zobrazit další
data“), Mapy.com Panorama starší jízdy (pole „Nejnovější“ → rok; nejvíc ročníků krajská města, celá ČR 2021–2023).
- **Snímky nesmí do výstupu ani se screenshotovat:** Google zakazuje Street View v tisku a PDF i snímek obrazovky
  „for any purpose“, Mapy.com povolují Panoramu jen odkazem nebo přes API a zakazují ji stahovat i analyzovat obraz.
  Proto **neprochází Claude ani v Chromu a nečte screenshoty**: prochází uživatel a slovy popíše, co se mezi ročníky
  změnilo („2011 ještě dřevěná okna, 2019 plastová, stodola zbořená mezi 2012 a 2017“). Ty to zapíšeš s roky.
- Odkaz na dům: `mista.py ruian "Osada čp"` vypíše i odkaz do Street View a Mapy.com na polohu domu.
- Do PDF popis a odkaz (Google: Sdílet → Kopírovat odkaz; ověř, že otevře zvolený ročník). Na web vložené panorama:
  Google Sdílet → Vložit mapu, Mapy.com Nástroje → Sdílet s pevným rokem (iframe). Obličeje a SPZ rozmazané,
  přesto na webu zákazníka jen se souhlasem majitele domu.
- Starší letecké ročníky na Mapy.com jen prohlížet, screenshot smí jen u aktuální letecké a základní mapy
  („Zdroj: Mapy.com“ a copyright z rohu). Letecké snímky do výstupu ber z ČÚZK (`ortofota.py`, CENIA 50. let).

## NCAP, spojenecké letecké snímky 1939–45 (airphotofinder.ncap.org) – jen uživatel
National Collection of Aerial Photography (Historic Environment Scotland): snímky průzkumných letů RAF, USAAF a
dalších spojenců. Česko pokrývá jen asi 35 letů 1943–45 (sbírka ACIU) a část MAPRW, hlavně kolem cílů náletů:
továrny, rafinerie, nádraží, velká města (přesný seznam letů NCAP nezveřejňuje). Pro dům ve vsi daleko od cílů nejspíš nic; starší
české letecké snímky (od 1936) má Archiv ČÚZK (`cuzk_archiv.py lms`).
- **Claude ho neotevírá, ani nástrojem, ani v Chromu:** podmínky webu (čl. 8.1) zakazují jakéhokoli robota
  a automatizovaný nástroj i jen pro přístup. Hledá uživatel sám v Air Photo Finderu (mapa, posunout na obec,
  filtr let 1943–1945); ty poradíš, kde a co hledat, a z jeho popisu zapíšeš zjištění (let, datum, snímek).
- Většina z 30 milionů snímků není digitalizovaná: Scan on Demand podle čísla letu a snímku, placená rešerše
  NCAP £90 předem (nevratně). Mimo NCAP mají ukořistěné snímky Luftwaffe americké Národní archivy (NARA).
- **Obrázek do výstupu jen s licencí NCAP:** osobní užití zdarma, do zprávy (report) £15, do knihy od £55 za snímek
  bez DPH. Bez licence jen zjištění a citace „NCAP, sbírka, let, snímek, datum“.

## Zaniklé obce a objekty (www.zanikleobce.cz) – `tools/zanikleobce.py`
Dobrovolnický portál (Pavel Beran, od 2005): přes 7 600 zaniklých vsí, samot, mlýnů, dvorů, cihelen, továren, kaplí
a hradů, hlavně v pohraničí vysídleném po 1945, ale i mlýny a dvory ve vnitrozemí. U místa bývají dobové fotky
a pohlednice, články přispěvatelů, počty obyvatel a domů 1921/1930, odkazy a komentáře pamětníků a potomků.
- `python3 -I tools/zanikleobce.py "Lniště"` → místa do 3 km od středu obce (RÚIAN) a s obcí v názvu: id | název |
  druh | vzdálenost | fotky | odkaz + začátek popisu. Spouštět ze složky projektu. `--km` změní okruh.
  Seznam míst bere z mapy webu (jeden dotaz, `~/.cache/dejiny-domu/zanikleobce/`, obnova po 30 dnech).
- **Hledání webu a filtry (adresy s `?`) robots.txt zakazuje**, web kvůli robotům padal na 429. Nástroj je nepoužívá,
  ručně taky jen výjimečně. Limit 1 dotaz za 2 s.
- `python3 -I tools/zanikleobce.py detail <id>` → názvy (i německý), kdo místo vložil, okres, typ, důvod a období
  zániku, stav, počty obyvatel a domů, popisky fotek s odkazy (dobové × novodobé), články s autorem a začátkem
  textu (bývají v nich čísla domů a majitelé: Pleticha „stavení č.p. 96 a 97, patřící rodině Lischka“), počet komentářů.
- Texty píšou dobrovolníci: údaje ověř v pramenech (matrika, katastr), cituj jako „Zaniklé obce a objekty, místo
  vložil …, odkaz“. Fotky a texty patří přispěvatelům a web brání jejich kopírování: do výstupu zjištění s citací
  a odkaz, fotku nebo delší text jen se souhlasem autora přes správce (beran@seznam.cz).

## Wikimedia Commons (commons.wikimedia.org) – `tools/commons.py`
Fotky, pohlednice, rytiny, plány a mapy, které nahráli lidé, muzea a knihovny. Jen volné licence: obrázek smí i do
placeného výstupu (Public domain a CC0 se zdrojem, CC BY a CC BY-SA s autorem a licencí).
- `python3 -I tools/commons.py "Rumburk"` → kategorii obce najde přes Wikidata (vlastnost P373) a rozliší podle polohy
  z RÚIAN (spouštět ze složky projektu). Projde strom kategorií, napřed historické (History, Postcards, Old…, 1900s),
  vynechá lidi, silnice, zastávky, znaky, přírodu, zvuk a video. Vypíše rok | soubor | kategorie | licence | odkaz:
  soubory do roku 1960 a nedatované přímo z historické kategorie (pohlednice bývají bez data). Druhý argument roky
  (`commons.py "Telč" 1800-1920`).
- **Stejnojmenné obce** (Slavče): nástroj vypíše kategorie s nejbližší obcí z RÚIAN a skončí, vyber `--kategorie
  "Slavče (Vrábče)"`. Bez kategorie na Wikidatech najdi kategorii na webu a zadej ji stejně.
- Větší města mají stovky kategorií: nástroj projde 60 (asi minuta, Rumburk 76 souborů), víc `--kategorii 120`.
- **Dům ve městě:** v kategorii města je ulice hluboko a 60 kategorií na ni nedojde (Olomouc: „nic“, přitom
  kategorie ulic fotky domu mají). Zadej adresu, i víc ulic u nárožního domu:
  `commons.py "Olomouc" --adresa "Ostružnická 7" --adresa "Pekařská" --adresa "Dolní nám." --cp 412` → projde napřed
  kategorie „Ostružnická 7 (Olomouc)“ a „Ostružnická (Olomouc)“ (jiný tvar názvu dohledá) a zvlášť vypíše soubory s domem
  v názvu („Ostružnická 7“, „č.p. 412“) z let všech.
  Vesnice bývá hotová za pár sekund a často nemá nic starého (Lniště, Nežetice, Dobrovítov 0).
- Kategorie u souboru říká, co na něm je: v kategorii obce bývají i obrazy z muzea, portréty a hrad za vsí
  (Blíževedly = Ronov). Rok je datum vzniku podle Commons („before 1882“ = nejpozději).
- `python3 -I tools/commons.py detail "<soubor>"` → popis, datum, autor, zdroj, licence, odkaz na obrázek a citace.
  Licenci určil ten, kdo soubor nahrál: u starých děl s „Own work“ jde o jeho sken, dílo samo je volné stářím.

## Fortepan (fortepan.hu) – jen ručně
Maďarský komunitní fotoarchiv (přes 200 000 fotek amatérů a rodin, 1900–1990), vše CC BY-SA 3.0. Z Česka jen asi
1 250 fotek na 77 místech, hlavně Praha (680) a Brno (200), lázně a výlety 1950–1970; vesnice skoro nikdy (10. 11. 2026).
- Hledá uživatel na fortepan.hu (místa bývají **maďarsky**: Prága), nebo na Commons: Fortepan tam nahrál velkou část
  sbírky (soubory „… Fortepan 12345.jpg“), hledání `Fortepan Obec` v Commons najde i soubory bez kategorie obce,
  které `commons.py` nevidí.
- Smí do výstupu i za peníze: uveďte „Fortepan / jméno dárce, číslo fotky“ a licenci CC BY-SA 3.0.

## Pohlednice AKON, Rakouská národní knihovna (akon.onb.ac.at) – `tools/akon.py`
Ansichtskarten Online: pohlednice 1896–1925 z celé monarchie, Čechy, Morava a Slezsko hlavně německy (Krummau,
Prachatitz, Komotau). Otevřená data ÖNB Labs mají 34 846 pohlednic ve volném díle, z Česka asi 1 700 (391 míst:
města, lázně, hrady, hory; vesnice výjimečně). Plný AKON je asi dvakrát větší, ale jen jako mapová aplikace.
- `python3 -I tools/akon.py "Prachatice"` → pohlednice do 3 km od středu obce (RÚIAN) a s obcí v názvu: id | datace |
  název | vzdálenost | vydavatel | odkaz. `--km 1` zúží okruh (město), druhý argument roky (`akon.py "Telč" 1900-1910`).
  Spouštět ze složky projektu (střed obce z RÚIAN); obec mimo ČR nebo německý název: hledá jen podle názvu.
  Data (2 MB) stáhne poprvé do `~/.cache/dejiny-domu/akon/`, obnoví po půl roce.
- Poloha je střed místa podle GeoNames, ne místo záběru: pohlednice z okruhu může ukazovat sousední obec, a naopak
  pohlednice vsi bývá přiřazená k blízkému městu (Grundthale u Chomutova = „Komotau“). Rozhoduje název.
- Datace: „odesláno 1905“ = poštovní razítko, „před 1907“ = nejpozději; vydání bývá o pár let dřív.
- `python3 -I tools/akon.py detail <id>` → název, datace, budova, vydavatel, fotograf, signatura, odkaz na obrázek
  v plném rozlišení (IIIF) a citace. **Obrázek je volné dílo (Public Domain Mark), smí i do placeného výstupu s citací.**
- Plný AKON: nástroj vypíše odkaz na mapu u obce (`#center=<geohash>&zoom=13`), uživatel klikne na značku. Pohlednice
  jen z mapy nejsou v otevřených datech: do výstupu popis a odkaz, obrázek se souhlasem ÖNB (akon@onb.ac.at).
  Trvalý odkaz pohlednice: `http://data.onb.ac.at/AKON/<id>`.

## Sbírky muzeí a galerií (eSbírky, www.esbirky.cz) – `tools/esbirky.py`
Portál Národního muzea se sbírkami desítek muzeí a galerií: fotografie a skleněné negativy (Etnografický archiv NM,
krajská muzea), pohlednice, kresby, obrazy, mapy, předměty. Ochranu ani podmínky užití nemá, licence je u předmětu.
- `python3 -I tools/esbirky.py "Holešovice"` → předměty s obcí v názvu: id | datace | název | nosič | sbírka | licence.
  Druhý argument zúží roky (`esbirky.py "Telč" 1850-1950`). Jen název obce, bez dalších slov.
- Hledání webu je volné („Nežetice“ najde Sezemice, „Telč“ i střelecké terče), řadí podle shody. Nástroj projde prvních
  5 stran (90 předmětů) a nechá jen ty s obcí v názvu (i v jiném pádě: „ze Lniště“, „v Telči“). Zmínku jen v popisu
  nenajde – pak web s filtrem Typ předmětu.
- `python3 -I tools/esbirky.py detail <id>` → popis, místo, instituce, sbírka, inv. č., licence, co smí do výstupu,
  odkaz a citace. Místo bývá jen „Česko“, stejnojmenné obce rozliší popis a sbírka (městské muzeum).
- Datace bývá jen století („1901–2000“) – podobu domu k roku z ní neurčíš, ověř mapou nebo ortofotem.
- Obrázek: PDM, CC0, CC BY = smí i do placeného výstupu s autorem, institucí a licencí; CC BY-NC… (většina NM) jen
  nevýdělečně, jinak popis, citace a odkaz. Obrázek otevře uživatel odkazem.

## Industriální topografie VCPD FA ČVUT (industrialnitopografie.cz) – `tools/industrial.py`
Průmyslové a technické stavby celé ČR (~4 800): mlýny, pivovary, cihelny, sklárny, továrny, doly, mosty, nádraží,
vodárny. Hodí se, když byl dům mlýnem, hospodou s pivovarem, továrnou nebo stál u nich.
- `python3 -I tools/industrial.py "Beroun"` → objekty v obci: id | název | obec – část (okres) | druh | datace. Část obce
  (Holešovice) najde fulltext. Zvlášť vypíše obce s podobným názvem (Moravský Beroun) a objekty, kde je obec jen
  v textu (most přes Berounku); zmínky ověří jako celé slovo, protože API hledá i uvnitř slov. Skupinu nad 20 objektů
  jen spočítá.
  Druhý argument zúží: `industrial.py "Beroun" mlýn`.
- `python3 -I tools/industrial.py detail <id>` → adresa, poloha, datace s událostmi (založen, přestavěn, zbořen), stav,
  památková ochrana, dějiny objektu, **literatura**, osoby a firmy, odkaz a citace podle vzoru VCPD.
- Údaje jsou `lit` (zpracování z literatury a terénu), ne doklad z pramene. Obsah „všechna práva vyhrazena“: do výstupu
  jen zjištění vlastními slovy s citací a odkaz, texty a fotky nepřebírat (`podminky.md`).
- API webu (`api.databaze.fa.cvut.cz`) jen čte přes `…/filter` a `…/detail`. Holá cesta kolekce (`POST structureMap`)
  bez přihlášení záznam založí – nezkoušet (8. 11. 2026). Chybu nebo chybějící objekt hlásí VCPD: jan.zikmund@fa.cvut.cz.

## NTM – Archiv architektury a stavitelství (Praha), badatelna
Pozůstalosti architektů a stavitelů (asi 200 000 plánů), výkresy, skici, fotky, korespondence.
- Fond najdi v NARP: `narp.py "<příjmení architekta>"` (archiv „Národní technické muzea – Archiv architektury
  a stavitelství“), `narp.py detail <id>` dá číslo NAD a inventář. Seznam fondů je i jako PDF na ntm.cz.
- Online nic není: studium jen v badatelně po objednání (badatelna@ntm.cz), materiál z depozitáře mimo Prahu trvá
  déle. Navrhni to uživateli jako dotaz archivu (`archivni_dotazy.md`) s fondem a stavbou (adresa, rok).
- Kopie jen pro studium badatele, zveřejnění se smlouvou (`podminky.md`). Návrh nemusí být postavený.

## Archeologická mapa ČR (AMČR) – digiarchiv.aiscr.cz, ručně
Archeologické akce (výzkumy při stavbách), lokality a nálezy po katastrech, u části dokumentace zprávy a plány.
- Hledá uživatel v Digitálním archivu AMČR podle katastrálního území nebo obce, ty radíš: akce na návsi nebo
  u domu ukáže starší zástavbu a dataci, chybějící záznam neznamená, že tu nic nebylo (výzkum se dělá jen při stavbách).
- Licence CC BY-NC 4.0: jen nekomerčně a s uvedením autora. API (api.aiscr.cz, OAI-PMH na hromadné stahování)
  komerčně jen s písemnou smlouvou – nástroj skill nemá. Citace: „AIS CR: Archeologická mapa České republiky [cit. datum]“.

## Filmová místa – www.filmovamista.cz, v prohlížeči uživatele
Databáze míst, kde se točily filmy a seriály, často až na adresu s číslem domu a se záběrem ze scény.
- Cloudflare nástroje nepustí: hledej v prohlížeči uživatele (Claude in Chrome nebo vestavěný prohlížeč
  Claude desktop), ověření „nejsem robot“ řeší uživatel. Zadej obec, pak i název čtvrti nebo ulice; výsledky a detail místa čti jako text stránky. Bez připojeného
  prohlížeče hledá uživatel a pošle text (Ctrl+A, Ctrl+C) a mapu jako screenshot. Adresu ověříš v RÚIAN.
- Vyplatí se hlavně ve městech. Když není dům, hledej sousedy ze stejné doby: záběr ukáže, jak vypadala ulice nebo dvůr.
- Do textu film, rok, díl, scénu a odkaz vlastními slovy. Záběry patří tvůrcům filmu, texty webu jsou CC BY-NC-SA 3.0 (`podminky.md`).

## Národní archivní portál (portal.nacr.cz) – `tools/narp.py`, seznam fondů všech archivů
Ústřední evidence Národního archivního dědictví: každý fond v každém archivu ČR (i muzea a knihovny), bez snímků.
Řekne, **co se k obci dochovalo a kde to leží** – než napíšeš archivu, víš název fondu, číslo NAD a jestli je přístupný.
- `python3 -I tools/narp.py "Slavče"` → fondy se slovem v názvu, seřazené podle archivu. Hledá se v názvu fondu,
  takže zkus i tehdejší obec, panství („Velkostatek Trhové Sviny“) nebo cech.
- `python3 -I tools/narp.py detail <id>` → NAD, značka, přístupnost, téma, počty knih a kartonů, název inventáře, odkaz.
- **Stejnojmenné obce** rozliší závorka („Slavče (u Trhových Svinů)“ × „(u Českých Budějovic)“). Vyber podle okresu.
- Obsah inventářů tu většinou není („strojopisná pomůcka“ = jen v archivu). Fond bez pomůcky je nezpracovaný.
- „Nepřístupný“ fond: zeptej se archivu, často jde o nezpracovaný fond nebo ochranu osobních údajů.
- Stejný software ARON jako SOA Zámrsk (níže), API `https://portal.nacr.cz/aron/api/aron`.

## ARON (SOA Zámrsk) – hotové nástroje
- **Hledání svazků:** `python3 -I tools/aron_search.py "Holice"` → řádky `apu_id | signatura, roky | druh, obce`.
  Popis obsahuje druh knihy (NAROZENÝCH / ODDANÝCH / ZEMŘELÝCH, index) a všechny obce farnosti.
- **Informace o svazku:** `python3 -I tools/aron_img.py <apu_id> info` → název a počet snímků.
- **Stažení snímku:** `python3 -I tools/aron_img.py <apu_id> <snímek> 1 pracovni/holice_n_57.jpg`
  (úroveň 1 = poloviční rozlišení – stačí na orientaci; 0 = plné rozlišení – na čtení a výřez).
  Jen část stránky v plném rozlišení: `… <snímek> 0 pracovni/detail.jpg 0.0,0.4,1.0,0.7`.
- **Odkaz na snímek** (pole `odkaz` v `zaznamy.json`): `python3 -I tools/aron_img.py <apu_id> link <snímek>`.
- **Svazek do dat:** `python3 -I tools/aron_img.py <apu_id> svazek` (klíč = prvních 8 znaků apu_id → pole `svazek` v zápisu).
- **Sčítání lidu:** `aron_search.py scitani "Obec"` – operáty 1857–1921 jsou ve fondech „Okresní úřad …“ (Sčítací operáty › rok
  › soudní okres › obec) a obec má v popisu jen svůj název, takže je hledání slovem „sčítání“ ani filtrem fondu nenajde.
  Osada bývá pod tehdejší obcí (Švihov u Nasavrk pod Krupínem). Ověřeno: okres Chrudim 1900, 1910, 1921 se snímky.
- V ARON jsou i další fondy (některé gruntovní knihy, kroniky) – `aron_search.py "Obec" "název fondu"`.
- Stejnojmenných obcí bývá víc (Vinice u Hořic × Vinice u Velké Jesenice). Výsledky jsou seřazené podle farnosti;
  zúžit jde víc slovy oddělenými čárkou, která musí být v popisu všechna: `aron_search.py "Vinice,Hořice"`
  (nebo hledej sousední obec či farní obec).
- U starých far hledej nejdřív **souhrnné indexy** (popis „index NAROZENÝCH…“ přes mnoho let), často sahají do 17. století.
- Obec nenalezena? Zkus název **bez přívlastku** („Lhota“ místo „Horní Lhota“) a starý název. Starší matriky
  (před ~1784) bývají ve faře sousedního města; indexy fary mají oddíly po vesnicích
  („Copulati Gross Lhota“).
- Ber ohled na server: stahuj jen to, co čteš; žádné hromadné stahování celých svazků. Limit rychlosti hlídá
  `tools/slusne.py` (SKILL.md → Co nikdy).

## SOA Třeboň (digi.ceskearchivy.cz) – jen číst
- **Podmínky:** snímky „pouze za účelem on-line prohlížení“, kopírování zakázáno; robots.txt zakazuje robotům stránky
  aplikace a archiv `trebon.py` blokuje. Nástroj proto stojí (`podminky.md`). Snímky čte uživatel v prohlížeči, ty radíš:
  která kniha, který snímek, jak číst písmo. Snímek pro výstup objednat u archivu (25 Kč) nebo požádat o souhlas.
- Níže je popis nástroje pro případ, že archiv souhlas dá:
- `trebon.py misto "Obec"` → id místa. Diakritiku a mezery nástroj odstraní sám (portál zná jen „RatiborskeHory“).
  Portál vrátí vždy jen jedno místo – **zkontroluj vypsaný název a okres**: u stejnojmenných obcí jinou (Buk → Bukovka),
  u měst i okres nebo synagogu (Jindřichův Hradec → okres 1949–1960). Správné id pak najdi na portálu a pracuj s ním.
  Malé osady portál jako místo nezná vůbec (Malá Chyška) – hledej farní nebo sousední obec (Chyšky) a osadu v popisu knih.
  Občasná chyba 500 bývá výpadek portálu – nástroj zkouší znovu; když trvá, zkus to později.
- `trebon.py svazky <id|"Obec">` → knihy místa (id knihy, druh, roky, obce).
- `trebon.py rejstrik <id_knihy> <písmeno>` → **dobrovolnický jmenný rejstřík** knihy se snímkem, obrovská úspora.
  Ne každá kniha ho má; prázdný výsledek = rejstřík chybí, ne „osoba tam není“.
- `trebon.py snimek <id_knihy> <snímek> pracovni/x.jpg [nahled]`, `trebon.py svazek <id_knihy>` (do `svazky.json`).
- Trvalý odkaz: `https://digi.ceskearchivy.cz/<id_knihy>/<snímek>`.
- Některé fary mají knihy po vesnicích, které nejsou v seznamu svazků místa (Vacov → Žár) – hledej podle titulků knih fary.
- **Civilní matriky (1920–1945) lidí bez vyznání** jsou v knihách okresních úřadů (např. Tábor, kniha 12304) a mají
  dobrovolnický rejstřík (`trebon.py rejstrik 12304 N`). Dobrá cesta, když farní matrika mlčí. V `svazky "Obec"`
  se neukážou (patří okresu, ne obci) – id knihy najdi na portálu.

## SOA Plzeň (Porta fontium, portafontium.eu) – ručně
- **Podmínky:** prohlížení i popisy archiválií jen „vyjma výdělečných účelů“, web blokuje skripty firewallem. `portafontium.py`
  proto stojí (`podminky.md`). Pro soukromé bádání snímek uloží uživatel v prohlížeči do `pracovni/` a ty ho přečteš.
- Níže je popis nástroje pro případ, že archiv souhlas dá:
- `portafontium.py fara <fara>` → knihy fary: kniha | obce | roky a druhy (`*` N, `oo` O, `+` Z, `i` index) | popis.
  `<fara>` je název římskokatolické fary („Dolní Bělá“, „Mýto“ – diakritiku nástroj odstraní) nebo přímo část
  její adresy (`dolni-bela` =
  `…/contents/register/soap-pn/cirkev-rimskokatolicka/dolni-bela`). Obec → faru nástroj nehledá: faru zjisti ve vyhledávání
  matrik na portálu (pole Místo, v prohlížeči) nebo v popisech knih okolních far. Bez prohlížeče: stránka
  `https://www.portafontium.eu/searching/register?search_api_views_fulltext_1=<obec>` vypíše odkazy
  `/register/soap-pn/<kniha>` – `<kniha>` (např. `kdyne-29`) rovnou použij v `portafontium.py info`.
- `portafontium.py info <kniha>` (`dolni-bela-17`) → signatura, druh, text desky a **obsah** – u knih psaných po vesnicích
  vypíše, na kterých foliích je která obec („Ves X z let 1862–1901 = fol. 121–200“).
- `portafontium.py snimek <kniha> <snímek> pracovni/x.jpg [nahled] [x0,y0,x1,y1]` → celá stránka v plném rozlišení jedním
  požadavkem (IIIF), `nahled` = 1/4. Číslo snímku = pořadí náhledu v prohlížeči; soubory nesou číslo folia
  (`dolni-bela-17_0951` = fol. 95), takže u knih se souvislou foliací je **snímek ≈ folio**.
- `link <kniha> <snímek>` → trvalý odkaz, `svazek <kniha>` → `svazky.json` (klíč `pf_<kniha>`).
- Bez prohlížečového User-Agentu portál vrací 403 (nástroj ho posílá). Jmenné hledání portál nemá – indexy jsou jen uvnitř knih
  (`*i`, `ooi`, `+i` v seznamu knih fary).
- **Fotografie a kroniky** hledá uživatel v prohlížeči. Odkaz potřebuje celou sadu parametrů formuláře, jinak vrátí prázdný
  seznam i tam, kde výsledky jsou (prázdno bez toho neznamená „nic není“):
  `https://www.portafontium.eu/searching/photo?mode=0&field_archives=All&search_api_views_fulltext=&search_api_views_fulltext_1=<obec>&field_doc_place_field_doc_place_location_latlon_op=-&search_api_views_fulltext_2=&search_api_aggregation_3=&field_doc_dates_field_doc_dates_from=&field_sign=`
  (kroniky: `/searching/chronicle` se stejnými parametry). Fotek z české strany je málo, hlavně z větších měst.

## SOA Praha (eBadatelna, ebadatelna.soapraha.cz) – `tools/ebadatelna.py`
- **Archiv v listopadu 2026 oznámil**, že automatizované nástroje eBadatelnu přetěžují, a dočasně zavedl limity
  provozu; hledá řešení, jak je do budoucna pustit. Do té doby nástroj jen hledá knihy a čte jejich obsah (pár dotazů),
  **snímky nestahuje** – brzda ho na `/d/` a `/a/` zastaví (`podminky.json`). Snímky otevře uživatel v prohlížeči
  (odkaz z `link` / `a-link`) a uloží je do `pracovni/`, nebo stáhne celou knihu jako ZIP (níže). Narazí-li i prohlížeč
  na omezení nebo „Forbidden“, skonči a řekni to uživateli.
- **Podmínky:** robots.txt zakazuje ClaudeBota (trénink modelů), GPTBota a robota „rodokmen“, Claude-User ne (8. 11. 2026).
  Ostatním robotům zakazuje digitalizáty (`/d/`, `/a/`).
  Portál vrací HTTP 403 každému User-Agentu se slovem „rodokmen“ (i úvodní stránku), ostatním ne (11. 11. 2026).
  Při 403 nic neobcházej, čti v prohlížeči (stránka `/d/<id>/<snímek>` načte celý snímek, výřez zvětši a vyfoť obrazovku).
- **Celá kniha:** uživatel se zaregistruje (zdarma), otevře knihu, na záložce „Popis knihy“ vlevo dole klikne
  „Stáhnout knihu jako ZIP“ a rozbalí ho do `pracovni/<kniha>/`. U knihy, kterou čteš celou, šetrnější než snímek po snímku.
- `ebadatelna.py hledat "Obec"` → celé názvy lokalit („Lhota - obec X - okres Y“); `matriky "Obec"` (nebo celý název)
  → matrikaId | kniha | druh | roky | fara | počet snímků. U stejnojmenných obcí vypíše možnosti.
- `ebadatelna.py info <matrikaId>` → obsah knihy včetně **rozvržení stran po vesnicích** (např. „1–48 Ves A, 49–82 Ves B,
  1–30 Ves C …“ – každá ves může mít vlastní stránkování) – u takových knih neodhaduj snímek podle roku, ale podle stran
  dané vsi (číslo strany je nahoře na snímku). Takové knihy bývají řazené po vsích, ne chronologicky – je-li rejstřík,
  začni jím.
- `ebadatelna.py link <matrikaId> <snímek>` (odkaz pro uživatele i do `odkaz`), `svazek` (klíč `ebad_<id>`); `snimek` teď nejde (výše).
- **Archiválie** (urbáře, gruntovní a pozemkové knihy velkostatků – most přes 17. století): `a-info <archivalieId>`,
  `a-link`, `a-svazek` (klíč `ebad_a_<id>`; `a-snimek` teď nejde). Archiválii nástroj nehledá – najdi ji na portálu v prohlížeči;
  id je v adrese `…/pages/ArchivaliePage/archivalieId/<id>`.
- Starší snímky bývají z mikrofilmu nebo silně vybledlé – čti ze zesílené verze:
  `python3 -I tools/zesil_snimek.py x.jpg [x0,y0,x1,y1]` (výřez pro web pak dělej z originálu).
- Denní údržba kolem 4:44 (asi 2 minuty).

## AHMP Praha – Archivní katalog digi.ahmp.cz, snímky `tools/soal_zoomify.py`
- Od 30. 11. 2026 jediný katalog (starý katalog.ahmp.cz se přesměrovává). Na vstupu automatické ověření „jste člověk“
  (prohlížeč ho spočítá sám za pár sekund, skript ho neprojde – neobcházej ho) → svazek (Sbírka matrik, sčítání,
  soupis obyvatel) a snímek najdi v prohlížeči.
- Každý snímek má na obrázkovém serveru jiný název: na stránce snímku ho dá obrázek náhledu
  (`document.querySelector('#navigatorImage').src` bez `/TileGroup0/0-0-0.jpg`), tvar
  `https://digi-images.ahmp.cz/ximage/ahmp/zoomify/cz/archives/CZ-321100010/<fond>/dao/images/<…>.jpg`.
  Snímek pak stáhni nástrojem: `python3 -I tools/soal_zoomify.py <adresa> 0 pracovni/x.jpg [--oblast x0,y0,x1,y1]`
  (2 = čtvrtinové rozlišení na orientaci). Obrázkový server skript pustí (26. 11. 2026).
- Trvalý odkaz na snímek: ikona odkazu u snímku, tvar `https://digi.ahmp.cz/pragapublica/permalink/<XID>/<id snímku>`.
  Staré odkazy `…/pragapublica/permalink?xid=<XID>&scan=<N>` zatím otevřou správný snímek s upozorněním, že jsou zastaralé.
- Pražské matriky 1890–1940 většinou **nemají rejstříky**
  a farností je mnoho – bez přesného data a farnosti (z úmrtí/sňatku nebo od rodiny) je hledání velmi drahé.
- **Stavební dokumentace domu** (ahmp.cz › Hledám předky › Stavební dokumentace, 9. 11. 2026): spisy domů
  stojících dnes předal magistrát koncem 40. a začátkem 50. let **odborům výstavby městských částí** – tam jsou jako
  „živý spis“ (nahlédne vlastník nebo s plnou mocí; po povodni 2002 někde chybí, kopie nejsou). V AHMP jen torza:
  NAD 4/21 Magistrát I, Hlavní spisovna – odd. D (stavební řízení 1. pol. 19. stol., ojediněle s plány);
  NAD 4/36 Magistrát I, Referát III stavební („staré“ spisy, hlavně Nové Město, Holešovice-Bubny, Vinohrady, Břevnov,
  skoro bez plánů); NAD 5 Magistrát II, Technické presidium (významné projekty a obecní stavby); NAD 1575 Sbírka map
  a plánů (plány města a vybraných objektů, hledá se v Archivním katalogu). Fondy nejsou úplně zpracované → dotaz
  badatelně s **přesnou adresou a čp.** (`archivni_dotazy.md`).
- Technické fondy Magistrátu I (popis fondu na ahmp.cz › Fondy › Magistrát hl. m. Prahy I.): Stavební úřad 1883–1949
  (regulace a parcelace, obecní budovy, stavební policie 1922–49, obnova po válce 1946–49), agenda komunikací
  a kanalizace, asanace Josefova, Starého a Nového Města; Hlavní spisovna má **domovní ukazatele 1784–1904**
  (pomocné knihy k domům). Výchozí literatura: Umělecké památky Prahy (svazky po čtvrtích), stavebně historické
  průzkumy SÚRPMO v knihovně NPÚ.

## SOA Litoměřice (severní Čechy) – `tools/soal_zoomify.py`
- Digitální badatelna digi.soalitomerice.cz má na vstupu automatické ověření (asi 15 s „počítání“) → knihu najdi
  sám v prohlížeči uživatele (Claude in Chrome nebo vestavěný prohlížeč Claude desktop), ověření řeší uživatel:
  Matriky, obec do „Místo / Lokalita“, Enter; svazek otevři kliknutím ve výsledcích a ověř signaturu.
- **Adresy snímků** na záložce snímků téhož svazku (`actualDetailTab=attachmentsImg`) bez listování prohlížečem, jen pro
  snímky, které čteš, postupně s pauzou 3 s: entita `document.querySelector('[entityuuid]').getAttribute('entityuuid')`,
  id snímků z `select.getScanSelect option` (hodnota „<číslo>%20<id>“), pak `fetch('/digitalnibadatelna/showZoomify/<entita>/<id>')`
  a z odpovědi celá adresa `https://images.soalitomerice.cz/…/dao/images/<složka>/<uuid>.jpg` (složka se mění i v knize,
  adresu neskládej). `showZoomify` volej z otevřeného detailu téhož svazku. Odpověď bez adresy („Server Exception“,
  HTTP 200, ~2,8 kB) je chyba aplikace, ne blok: v některých dnech u třetiny dotazů, jindy vůbec (11–12/2026). Zopakuj
  po 5–10 s, nejvýš 4×, pak detail načti znovu. Adresy celého svazku nesbírej, každá je dotaz na aplikaci (limit níže).
- Snímky stahuj nástrojem `python3 -I tools/soal_zoomify.py "<celá adresa>" <zmenšení> pracovni/x.jpg` (cookies nepotřebuje):
  `3`–`5` (1–6 dlaždic; větší číslo = nejmenší náhled) jen rozvržení stránky (tabulka, prázdná strana, změna oddílu), text
  nepřečteš; `2` (~12 dlaždic) na hledání oddílu a roku, `1` (~42) na procházení zápisů (čísla domů, jména a rodiče
  se přečtou), `0` jen výřezem `--oblast` na přepis zápisu (celá stránka v plném rozlišení ~140 dlaždic, zbytečně).
- **Obrázkový server omezuje:** při rychlém stahování HTTP 429 (27.–28. 11. 2026 čtyřikrát, odeznělo za 5–25 min).
  Brzda proto pouští 2 dlaždice za s a nejvýš 150 za 10 min, pak sama počká; od té doby 429 nepřišlo. Dávku snímků
  pusť na pozadí, nespěchej.
- **POZOR: limit aplikace (detail výsledku, přepínání snímků) neznáme.** rodokmen-skill hlásí blok už po 25–100 rychlých
  krocích: stránka „!“ (HTTP 200, ~116 B), pak 35 minut nic neposílej. Za 9 dní tempem člověka (11–12/2026) jsme ho
  neviděli, jen ověření „jste člověk“ na začátku relace a po pauze delší než ~30 min (relace vyprší; projde jím
  uživatel). V prohlížeči proto jen najdi knihu a cestu k obrázkům, pak už jen nástroj. Pomocníkům to napiš do zadání.

## ZA Opava (severní Morava, Slezsko, Olomoucko, Litovelsko) – jen v prohlížeči
- Pozor na hranici: obce na Litovelsku a Olomoucku patří pod **ZA Opava**, ne pod MZA Brno.
- **Bez prohlížeče to nejde.** Badatelna `https://digi.archives.cz/da/` (stará adresa matriky.archives.cz jen přesměruje)
  má ochranu proti robotům (Radware) a **od listopadu 2026 nepouští nástroje ani k obrázkům**: skriptu vrátí obrázkový
  server HTTP 503 hned na první snímek, prohlížeč ze stejné adresy týž snímek načte (13. 11. 2026). `soal_zoomify.py`,
  curl ani WebFetch nepoužívej, brzda je zastaví (`podminky.json`). Potřebuješ připojený prohlížeč (Claude in Chrome –
  uživatel ho připojí příkazem `/chrome`, nebo vestavěný prohlížeč Claude desktop); jinak ať knihu najde a snímky uloží uživatel.
  Úvodní ověření projde samo, ale hledání často skončí **CAPTCHou: tu vyřeší uživatel** v okně prohlížeče, ty nikdy.
- Hledej obec a vyfiltruj Matriky (ikona, potom znovu lupa). Hledání vrací i civilní matriky (u obce stovky svazků) –
  filtr „Datum od – do“ (podle začátku svazku, např. 1680–1873) nechá jen církevní. Knihy bývají řazené po obcích
  a na konci mají rejstřík. Vedle farních knih bývají i **druhopisy** („T“ v signatuře, viz `matriky.md`).
- **Svazek otevři trvalým odkazem** `https://digi.archives.cz/da/permalink?xid=<id>` (id = konec odkazu
  `vysledekDetail/<id>` ve výsledcích) – bez nového hledání, ale jen v prohlížeči, který prošel ověřením. Přímá adresa
  `vysledekDetail/<id>` ukáže výsledek posledního hledání, ne svazek z adresy. Vždy ověř signaturu a název knihy.
  Mezi stránkami badatelny aspoň 5 s, po desítkách dotazů za den hlásí showZoomify chybu (denní limit).
- **Seznam svazků a ID snímků si hned ulož** do `pracovni/<svazek>/` – relace po pár hodinách vyprší a výsledky
  hledání platí jen v ní. Na detailu svazku: entita `document.querySelector('[entityuuid]').getAttribute('entityuuid')`
  (u svazků uložených v jiném archivu nemá tvar UUID – nehledej ji regexem), ID snímků jsou hodnoty
  `select.getScanSelect option` (tvar „N%20uuid“). Snímek pak otevřeš kdykoli bez hledání:
  `/da/showZoomifySeparate?imageNumberSeparate=N&myEntityUuid=<entita>&myImageUuid=<uuid>`.
- **Snímek uloží uživatel** tlačítkem stažení v prohlížeči snímků (celý snímek v plném rozlišení, jeden soubor) do
  `pracovni/`: ty mu řekni svazek (trvalý odkaz) a čísla snímků. Najdi je co nejméně snímky: náhledy, záhlaví
  stránek, rejstřík. Druhá cesta: v Claude in Chrome přiblíž zápis a ulož snímek obrazovky. Dlaždice nestahuj ani
  neskládej vlastním `fetch` nebo `new Image()` – to jsou dotazy navíc, které prohlížeč sám nedělá.
- **Tempo snímků:** v prohlížeči blok po ~15–20 snímcích rychle za sebou (10. 11. 2026, „Server Exception“, náhledy
  se nenačtou); denní limit asi 50 snímků (rodokmen-skill). Po prvním odmítnutí ten den skonči
  (`python3 -I tools/slusne.py zablokuj digi.archives.cz "denní limit"`) – druhé odmítnutí blokaci prodlouží.
  „Server Exception“ hned po CAPTCHA limit není: otevři znovu `https://digi.archives.cz/da/` nebo adresu snímku.
- **Náhrada na FamilySearch:** matriky ZA Opava (sbírka „Czech Republic, Church Books“, signatury `217000010-…`)
  a pozemkové a gruntovní knihy Opavy a Olomouce („Land Records, 1450–1889“) jsou tam v plném rozlišení bez CAPTCHY.
  Svazek páruj přes „vol. NNNN“ v katalogu FS = inventární číslo ZA Opava (popisky let ve FS bývají chybné). Čísla
  snímků se liší knihu od knihy (0, ±1, někde +7 až +8): před čtením porovnej stránku s archivem (folio, rok, aspoň
  dvě jména), nikdy nepočítej s odhadnutým posunem. Do `odkaz` dej snímek, ze kterého jsi opravdu četl.
- **Pozemkové knihy** (gruntovní knihy měst): na začátku svazku bývá rejstřík jmen s čísly zápisů (písmena po dvou
  snímcích) – najdi zápis v rejstříku, ne listováním.
- **Co dalšího tam je kromě matrik** (vlevo dlaždice druhu): **Mapy, atlasy, technické výkresy** (~41 tis. záznamů,
  ~30 tis. se snímky), **Pozemkové knihy** (gruntovnice, purkrechtní registra, knihy kupních smluv, urbáře; od 2012),
  **Sčítání** 1869–1921 (pole Číslo popisné, u části obcí vytěžená jména), **Kartotéky** (odsunové kartotéky,
  Volkskartei, domovské právo, **evidenční karty domů s majiteli a obyvateli**), **Kroniky**, **Veduty**, **Fotografie
  a pohlednice**, **Spolkové spisy**. **Kroniky s přepisem** (přes 1 500, strojový přepis i kurentu): dlaždice Kroniky
  a typ přílohy OCR; na snímku tlačítko OCR otevře okno s textem a polem Prohledat OCR (hledá v celé knize – čp.,
  jméno). Hlavní hledání text kronik neprohledává, kroniku najdi podle obce. **Katastry Slezska** najde hledání obce bez filtru druhu (Štítina 9. 11.):
  josefský katastr (parcelní protokol a kniha pozemnostních archů, protokol **se snímky**, 176), Matrika výnosu
  pozemků 1820–1842, Stabilní katastr slezský (protokol parcel, pozemnostní archy, popis hranic, **indikační skica**,
  ta jen v kartonu bez snímků → skicu i originální mapu stáhne `cuzk_archiv.py listy`, Štítina = skici „Sl446“, stejné
  číslo jako signatura ZAO Sl. 446). Číslo u záznamu = počet snímků, bez čísla jen popis. Staré názvy obcí: Místopisný
  rejstřík obcí českého Slezska a severní Moravy (Turek, ZAO 2004), odkaz na stránce archivu Digitální badatelna ›
  Informace.
- **POZOR na blokování** stránek aplikace: rychlé dotazy → CAPTCHA, „operace vyhodnoceny jako
  nestandardní“ nebo „Access blocked“ na 30 minut; po desítkách dotazů za den vrací showZoomify „Server Exception“
  (denní limit – pokračuj až další den). Pauza 3–6 s mezi stránkami, dávky do ~80 stránek, žádné rychlé `fetch` hned
  po hledání a stránky výsledků neprocházej za sebou. Delší smyčku pusť v prohlížeči na pozadí, výsledky ukládej do
  `window` nebo `localStorage` a vyzvedávej po částech (nástroj pro JavaScript má limit asi 45 s). Pomocníkům to napiš do zadání.

## MZA Brno (jižní Morava, Acta Publica) – `tools/mza.py`, bez prohlížeče
- `mza.py hledat "Obec"` → obec_id | název s německým názvem a okresem (bez diakritiky i podle začátku názvu).
  Stejnojmenných obcí bývá víc (Pohořelice u Brna × u Zlína) – vyber podle okresu.
- **Sčítání lidu (MZA):** `mza.py scitani "Obec"` → roky, rozsah čísel popisných, fond a odkaz na portál sčítacích
  operátů (www.mza.cz/scitacioperaty, bez ALTCHA). Obec, kterou našeptávač portálu nezná, tam není (Telč ne).
- `mza.py matriky <obec_id>` → knihy obce: id | číslo knihy | původce (fara, typ) | roky N | O | Z (`i` = index) | obce | snímků.
  Jsou tam i knihy, které obec jen zmiňují (německé stavovské úřady 1938–45, sousední fary) – podívej se na původce.
- **Stránku knihy a snímky chrání ověření ALTCHA** (od listopadu 2026), nástroj ho neobchází a podmínky chtějí
  souhlas k dalšímu využití (`podminky.md`). Uživatel otevře `…/actapublica/matrika/detail/<id>` v prohlížeči,
  ověření vyřeší sám a pošle snímek obrazovky nebo snímek uloží do `pracovni/`. Části knihy („oddaní (1673–1716)
  201–250“) jsou v levém panelu stránky – podle nich skoč na správný snímek, neodhaduj podle roku. Trvalý odkaz
  (`…detail/<id>?image=…`) opiš z adresního řádku.
- `info`, `link`, `svazek` a `snimek` čtou stránku knihy, proto teď skončí hláškou PODMÍNKY; fungují jen bez ALTCHA
  a se souhlasem archivu. `svazky.json` (klíč `mza_<id>`) zapiš ručně přes `zapis.py`.
- `<id>` je číslo z adresy `…/actapublica/matrika/detail/<id>`, ne číslo knihy (to je ve druhém sloupci).
- Obrázkový server bere jen HTTP/2 – snímky stahuje nástroj přes `curl` (Python sám dostane HTTP 426). Starý curl
  bez HTTP/2 → nainstaluj novější.
- Adresa actapublica.eu bývá za Cloudflare zablokovaná („Sorry, you have been blocked“ – podle IP); nástroj jde na
  www.mza.cz. Když blokuje i ta, ať uživatel vypne VPN nebo zkusí jinou síť.

## MZA Brno – gruntovní a pozemkové knihy (ARON MZA) – ručně
- Gruntovní knihy, knihy listin (smluv) statků, pozemkové knihy obcí, josefinský katastr, vceňovací operáty stabilního
  katastru a fondy velkostatků jsou na **www.mza.cz/aron**, ne v Acta Publica. Stejný software jako ARON SOA Zámrsk.
- Skriptu (`aron_search.py` s adresou MZA) vrátilo API HTTP 403 (11/2026), skripty a API proto ne. Katalog jde
  procházet v prohlížeči: `agent-browser --headed`, tempem člověka (pauzy mezi kroky), jen hledání a knihy k domu,
  nic hromadně. Nebo hledá uživatel sám a posílá snímky obrazovky. Objeví-li se ALTCHA nebo blok, přestaň.
- Přímá adresa hledání s filtrem jen digitalizáty: `https://www.mza.cz/aron/arch-desc?p=1&s=50&q=<obec>&f=%5B%7B%22source%22%3A%22DIGITAL%22%2C%22value%22%3A%5B%22Ano%22%5D%7D%5D`.
  Hledá se celými slovy v popisu: „Staré Město Telč“ najde gruntovní knihy předměstí, „gruntovní Telč“ nic.
  Výpis přečteš přes `agent-browser get text body`.
- Postup: záložka **Archiválie** → hledat název obce → vlevo filtr **Digitální podoba: Ano** → **Druh archiválie:
  pozemková kniha** (příp. úřední kniha, mapa). Typický výsledek: pozemková kniha obce (fond Pozemkové knihy,
  „Jednotlivé obce“, ~1818–1885) a **Kniha listin** celého statku (fond Pozemkové knihy, „Celý statek“, od pol. 18. stol.).
  Města a obce mají knihy i ve fondech SOkA („Archiv města Telč“: kniha trhová 1606–1753, gruntovní 1758–1887;
  „Archiv obce …“: knihy pozemkové držby 1787–1879).
  Celé hledání bez filtru ukáže i nedigitalizované archiválie (karton jen v badatelně) a panství obce v popisu map.
- Podmínky jako u Acta Publica: snímky dál využít jen se souhlasem MZA (`podminky.md`), do výstupu přepis a odkaz.
- **Lánové rejstříky 1656–1679** (fond D 1, 372 svazků, digitalizované 2013–14): svazek = panství nebo statek, ne obec.
  Hledej obec s filtrem digitalizátů, ve výsledcích „Lánový rejstřík panství …“ (Hlína → Kounice a Vlasatice, sign. 181).
  Uvnitř svazku obec po obci, německy (kurent), na konci obce „Extract Dorff …“ se souhrnem (starousedlí, nově
  osazení, pustky; **osedlí = starousedlí + nově osazení**, „Latus“ je jen mezisoučet strany). Svazky jsou druhá
  vizitace 1669–79: zápis „X vor Y“ = X držitel k roku svazku, Y z první vizitace 1656/57 – datuj podle roku svazku,
  ne podle rozsahu „1656–1674“ v ARON. Pořadí jde po oddílech (starousedlí, nově osazení, nové pustky, staré pustky)
  a v nich od největšího gruntu, **není to pořadí domů ve vsi**; u staré pustky stojí jméno posledního držitele před
  1656, ne obyvatele. Rejstřík je jen poddanská půda: panský dům, mlýn ani fara v něm být nemají. Čísla domů ještě
  nejsou: k domu vede návaznost jmen (u nově osazeného stojí, čí pustku a kdy vzal) na gruntovní knihu.
  Starší odkazy z webu (aplikace v Silverlightu, inventář v PDF) nehledej, stačí ARON.

## Databáze obětí (holocaust.cz, Institut Terezínské iniciativy) – `tools/obeti.py`
- Židé deportovaní z českých zemí (a Romové z tábora v Letech): narození, transporty, osud a u mnoha
  „Adresa/místo registrace v Protektorátu“ s číslem domu. **Přesné adresy jsou hlavně u Prahy**, jinde často jen obec.
- **Souhlas:** databáze obsahuje citlivé údaje a při vstupu chce potvrzení podmínek. Potvrdí je uživatel sám v terminálu
  (`python3 -I tools/obeti.py souhlas` v běžném terminálu, `!` v Claude Code nemá vstup; platí 30 dní), Claude ho nespouští ani nepotvrzuje. Bez něj nástroj skončí.
- `obeti.py ulice "Dlouhá" --cislo 7 --cislo 612`: hledá podle názvu ulice (celá slova, bez čísla – s číslem
  portál nenajde nic, část slova taky ne), pak čte detail každé oběti a seskupí je podle adresy. Hledej i **starý název
  ulice a stará čísla** (rohový dům má dvě adresy, ulice se přejmenovávaly a přečíslovávaly). Bez `--cislo` vypíše celou
  ulici: sousední domy se hodí jako kontext. Detail = 1 dotaz na osobu, dlouhá ulice → `--max`.
- `hledat --prijmeni Nováková [--bydliste Obec]` a `detail <odkaz>` pro konkrétní osobu (obyvatel domu ze sčítání).
- Do výstupu jen fakta (jméno, narození, adresa, transport, osud) s citací „Databáze obětí, Institut Terezínské
  iniciativy (holocaust.cz)“ a odkazem na oběť. Dokumenty a fotky ne: patří Národnímu archivu nebo dárcům.
  Prázdný výsledek neznamená, že v domě Židé nežili (databáze má jen oběti, adresa u části chybí).

## Pražské policejní přihlášky 1850–1914 (Národní archiv) – `tools/policie_prihlasky.py`
- **Podmínky:** jen zákaz v robots.txt, podmínky užití ani ochrana nenalezeny (8. 11. 2026, `podminky.md`). Hledej jen
  konkrétní osoby a stahuj jen karty, které opravdu potřebuješ.
- Karty pražských rodin: hlava rodiny, manželka s rokem a místem narození, děti s roky, adresy, někdy místo sňatku.
  Výborné, když rodina žila v Praze a nevíš farnost (pražské matriky nemají rejstříky).
- `python3 -I tools/policie_prihlasky.py Kolar [Jan] [1850] [1870]` – příjmení bez diakritiky (začátek jména), jméno a roky
  narození volitelně. Bez prohlížeče vrátí jen prvních 20 výsledků, proto hledej co nejúžeji.
  Kartu stáhni `policie_prihlasky.py karta <pořadí> pracovni/karta.jpg Kolar [Jan] [1850] [1870]` (stejné hledání; jde i pořadí
  nad 20) – vypíše citaci a trvalý odkaz (`index.php?action=link&ref=czarch:CZ-100000010:874&karton=K&folium=F`).
- **Nepokrývá Smíchov, Vinohrady, Žižkov, Karlín a další předměstí před 1922** (byla to samostatná města). Náboženství karty neuvádějí.

## Matricula (Rakousko, Bavorsko, Polsko…; data.matricula-online.eu) – `tools/matricula_*.sh`
- Bez přihlášení. Seznam knih: `…/de/oesterreich/<diecéze>/<farnost>/?page=N`; snímek knihy `…/<id>/?pg=<snímek>`
  (zároveň trvalý odkaz).
- URL obrázku obsahuje `csrf` a `ctrl` počítané JavaScriptem → je potřeba prohlížeč (Playwright / Claude in Chrome):
  otevři knihu, klikni na stránku (`.docview-pagelink`), URL obrázku vezmi z `performance.getEntriesByType('resource')`
  a stáhni `bash tools/matricula_dl.sh "<url>" pracovni/x.jpg`. Víc stránek: soubor řádků „<snímek> <url>“ → `matricula_batch.sh`.
- Rejstřík najdeš bez prohlížeče: HTML stránky knihy má seznam `labels` s popisky snímků („04-Index Taufe_0001“).
- Vojenské matriky (např. Štýrský Hradec) tam nejsou – jsou v Kriegsarchivu ve Vídni (offline).

## Polsko – Geneteka (geneteka.genealodzy.pl)
- Zdarma dobrovolnické indexy křtů, sňatků a úmrtí po farnostech; hledej ve webovém rozhraní (vojvodství → farnost →
  příjmení). Index je vodítko – skeny často online nejsou (farní nebo diecézní archiv), pak zápis žádej tam.
- **Farní příslušnost se měnila**: obec mohla patřit k sousední faře (Lipowa → Radziechowy do 1896) – hledej i tam.
- Nestahuj hromadně: PTG uvádí „linkujemy, nie pobieramy danych“ (odkazujeme, nestahujeme) a po desítkách rychlých dotazů
  server vrací nefiltrovaná data. Dotazy dávkuj, s pauzami, a výsledky si ověř.
- Jednotlivý dotaz jde i bez prohlížeče: `https://geneteka.genealodzy.pl/api/getAct.php?draw=1&start=0&length=10&bdm=B&rid=B&w=12sl&search_lastname=<příjmení>&search_name=&search_lastname2=&search_name2=&from_date=1850&to_date=1900&exac=1`
  (`bdm`/`rid` B křty, S sňatky, D úmrtí; `w` vojvodství, např. 12sl slezské, 08op opolské) → JSON. Past: `recordsTotal` > 0
  a prázdné `data` – zkus jen jedno příjmení bez křestního jména a užší roky. Stránkování opakuje řádky.
- Skeny některých polských far jsou i na Matricule (výše) nebo FamilySearch (níže).

## FamilySearch (jen ručně, přes uživatele)
- **Podmínky:** zakazují roboty, hromadné stahování a „scraping“; stahovat smí uživatel ručně pro osobní nekomerční
  potřebu. Žádné volání API ani stahování snímků z tvé strany.
- Přihlášení je potřeba i na hledání v indexech. České matriky tam skoro zindexované nejsou (Slovensko ano, hlavně křty).
- Užitečné na indexy matrik. Výsledek je vodítko – ověř v matrice.
- Postup: řekni uživateli, co hledat (příjmení, jméno otce, místo, roky). Výsledek nebo snímek pošle jako snímek
  obrazovky nebo uložený soubor do `pracovni/`, ty ho přečteš.

## Hroby a hřbitovy
- Kde jsou předci pohřbeni, víš z rozhovoru s rodinou (Fáze 1). Fotky náhrobků (jména, data, rodná příjmení) jsou
  cenný pramen hlavně pro 20. století, kde matriky ještě nejsou přístupné.
- Evidence hrobových míst: správa hřbitova (kdo je v hrobě uložen, kdo platí nájem – často žijící potomek);
  řada měst má online vyhledávání hrobů. Mezinárodně BillionGraves a Find a Grave: **hledá jen uživatel**, robots.txt
  oba weby Claude-User celé zakazuje (`podminky.md`).
- **Hřbitovní pasporty obcí (GisOnline.cz)** – `tools/hroby.py`: hroby a zemřelí se jménem, narozením, úmrtím a pohřbem,
  hlavně 1920–2020. `najdi "<obec>"` zkusí adresy app.gisonline.cz/<obec> a vypíše obec a okres podle RÚIAN (obce stejného
  jména!), `stahni <projekt>` uloží `data/hroby.json`, `hledej <příjmení>` vypíše zemřelé. Číslo popisné u hrobů není:
  shoda jména s obyvatelem je vodítko, ověř ji. Fotky náhrobků jen odkazem, jména zemřelých za posledních ~50 let
  na veřejný web jen se souhlasem rodiny. Jiné mapové portály obcí hledej na webu obce („mapa hřbitova“).
- **Válečné hroby a pomníky padlých (Centrální evidence válečných hrobů MO, evidencevh.mo.gov.cz)** –
  `tools/valecne_hroby.py`. `obec "<Obec>" [--orp <ORP>]`: pomníky, desky a hroby s polohou (náves, osada, GPS), nápisem
  a **přepsanými jmény** (rok narození, úmrtí, místo smrti). Hledá jen podle názvu obce, ne části obce (Lniště → Slavče);
  stejnojmenné obce rozliší `--orp`. `padli <Příjmení> [Jméno] --obec <Obec>`: Evidence padlých (~50 000 vojáků
  rakousko-uherské armády z kartoték VÚA, ne všichni padlí) s domovskou obcí, okresem, útvarem, smrtí a prameny s odkazem
  do Digitální studovny VÚA (kartotéka padlých, matriky pluků, Verlustliste). Podle obce hledat nejde, jen podle
  jména; obec a jméno bývají německy. Číslo domu evidence nemá: shodu s obyvatelem ověř podle věku a obce. Server občas
  vrátí chybu 500, nástroj zopakuje. Fotky v evidenci jen odkazem (úřady je nahrávají bez licence).

## Ortofota po letech (ČÚZK a kraje) – `tools/ortofota.py`
- `python3 -I tools/ortofota.py serie "Osada čp" 100 --zapsat dum` → ročníky do `pracovni/ortofota/`, výřezy a `mapy.json`
  (jen ČÚZK); `ortofota.py vrstvy` = seznam. Série = ~30 požadavků, prázdné ročníky (tam se ten rok nesnímkovalo) vynechá.
- ČÚZK: WMS `https://geoportal.cuzk.gov.cz/geoserver/wms_ortofoto_archiv/wms`, vrstva = rok (`1998`…`2023`), EPSG:5514.
  Stará adresa `WMS_ORTOFOTO_ARCHIV` na ags.cuzk.cz je zrušená. Dnešní ortofoto: `ags.cuzk.gov.cz/arcgis1/rest/services/ORTOFOTO`.
- Kraje (ArcGIS `…/MapServer/export`, S-JTSK), nástroj se ptá jen kraje domu a jen na roky, které ČÚZK nemá:
  Jihočeský `gis.kraj-jihocesky.cz/arcgis/rest/services/podkladove/orto<rok>` (2003–2025), Plzeňský
  `mapy.kr-plzensky.cz/arcgis/rest/services/PODKLAD/ortofoto<rok>` (2005, 2008, 2011), Jihomoravský
  `gis.jmk.cz/arcgis/rest/services/Ortofoto_<rok>` (okresní `Ortofoto_Brno_1996`, `_Znojmo_1998`, `_Hodonin_1999`,
  `_Blansko_2000`, `_Vyskov_2000`, `_Breclav_2001`, pak 2003–2018), Zlínský `mapy.kr-zlinsky.cz/arcgis/rest/services/ortofoto_<rok>`
  (2002, 2005, 2008, 2014; ve snímku vodoznak GEODIS). Moravskoslezský (`gis2.msk.cz`, 2000–2024) jen dlaždice a kraj
  použití ortofota dřív odmítl – nepoužívat. Ostatní kraje veřejný archiv ortofot nemají (stav 9. 11. 2026).
- Snímky 1952–56 krajů jsou stejné jako CENIA (`cuzk_archiv.py mapa cenia50`).

## IPR Praha – staré plány a letecké snímky Prahy (gs-pub.praha.eu) – `tools/ipr_praha.py`, bez tokenu
Pro Prahu výrazně lepší než Archiv ČÚZK (jeho spojené vrstvy stabilního katastru Prahu nepokrývají). Vše georeferencované
v S-JTSK (EPSG 5514) → stejný výřez pro celou sérii = prolínání map na webu (`mapy.json`, stejná `skupina`).
- `python3 -I tools/ipr_praha.py serie "Ulice čp/čo" 300 --zapsat okoli` (okolí) a `… 90 --zapsat dum` (detail domu) → celá
  série do `pracovni/ipr/`, výřezy a `mapy.json` se skupinou; pak doplň popisy. `ipr_praha.py vrstvy` = seznam.
Ruční dotazy, když nástroj nestačí:
- Plány: `https://gs-pub.praha.eu/imgs/rest/services/arch/<služba>/ImageServer/exportImage?bbox=x0,y0,x1,y1&bboxSR=5514&imageSR=5514&size=1200,1200&format=jpg&f=image`.
  Služby: `stabilni_katastr_cisarske_otisky_2880`, `stabilni_katastr_originaly_1440`, `plan_pav_1889`, `plan_orient_1909`,
  `plan_vysko_1920`, **`plan_orient_1938` (s čísly popisnými a orientačními)**, `plan_prahy_1944`, `byvaly_pozemkovy_katastr`.
  Herget 1791, Jüttner 1816, Mayr 1869, polohopisné 1884 a 1891 pokrývají jen centrum (mimo něj vrátí prázdný obrázek ~23 kB).
- Letecké snímky: `https://gs-pub.praha.eu/arcgis/rest/services/ort/ortofotomapa_archiv/MapServer/export?bbox=…&bboxSR=5514&imageSR=5514&size=…&format=jpg&f=image&layers=show:<id>`
  – id 0 = 1938, 4 = 1945, 8 = 1953, 150 = 1966, 12 = 1975, 16 = 1989, 20 = 1996, 36 = zaplavené území 2002 (seznam: `…/MapServer?f=json`).
- Střed výřezu = parcela domu v S-JTSK: `https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/MapServer/5/query?where=KATASTRALNIUZEMI%3D<kód k. ú.>+AND+KMENOVECISLO%3D<parcela>&returnGeometry=true&outSR=5514&f=json`.
- **Všechny adresy domu a sousedů** (rohové domy, přečíslování): `mista.py okoli "Ulice čp/čo" 80`, ručně adresní místa v obálce
  `…/RUIAN/MapServer/1/query?geometry=x0,y0,x1,y1&geometryType=esriGeometryEnvelope&inSR=5514&outFields=*&f=json`.
- Zdroj do `mapy.json`: „IPR Praha, Geoportál hl. m. Prahy (geoportalpraha.cz), <služba>“.

## DNNT – díla nedostupná na trhu (ndk.cz): tisk 20. století z domova – `tools/dnnt.py`
Adresáře, ročenky, odborné časopisy a noviny zhruba 1900–2000 jsou v Krameriu NK „private“. Většina z nich má ale
`dnnt: true` – kdokoli je přečte z domova po přihlášení na **ndk.cz**. Pro dějiny městských domů je to hlavní zdroj.
- **Podmínky NDK:** díla nedostupná na trhu jsou jen pro osobní čtení registrovaného čtenáře; stahovat, ukládat
  a robotizovaně vytěžovat je zakázáno (`podminky.md`). Nástroj proto jen hledá a dává úryvky.
- **Postup s nástrojem:** `dnnt.py hledej 'text_ocr:"Dlouhá 14"' --ulozit dl14` → `dnnt.py kontext <pid> 'slova'`
  (úryvky bez přihlášení) → `dnnt.py ocr pracovni/dnnt/dl14.tsv` (veřejné stránky) → `dnnt.py adresa pracovni/dnnt/ocr
  "Dlouhá" 14 16` (najde i „Dlou-há“). Celý adresář nebo obor nejdřív `hledej` s `--titul`.
- **Veřejně jinde:** `hledej` zkusí neveřejné stránky NK najít v České digitální knihovně (Krameria ostatních knihoven).
  Kde je stejný titul, rok a strana veřejně (třeba v MZK nebo VKOL), přečte ji `ocr` sám; přidá i veřejné nálezy, které NK nemá.
- **Čtecí list:** zbylé neveřejné stránky dá `hledej --ulozit dl14` do `pracovni/dnnt/dl14.html`. Pošli ho uživateli:
  u každé stránky odkaz na ndk.cz, úryvek a políčko, kam vlastními slovy zapíše fakta. Tlačítkem stáhne `dl14_poznamky.tsv`,
  uloží ho do `pracovni/dnnt/` a ty ho přečteš. Poznámka uživatele je `lit` s citací stránky, ne `doc`. Snímky obrazovky
  ani zkopírovaný text z DNNT nechtěj, podmínky kopírování zakazují.
- **Bez přihlášení** je vyhledávání veřejné i pro DNNT stránky (úryvky, test výskytu slova na stránce). OCR text
  neveřejných stran bez přihlášení vrátí 403. Úryvek z vyhledávání je `lit` (čteno z OCR), ne `doc`, a nemusí být
  souvislý text: umí slepit věty ze dvou různých článků téže stránky – souvislost ověř v celém OCR nebo na skenu.
- **Přístup:** uživatel musí být čtenářem zapojené knihovny. Seznam knihoven a kdo umí registraci na dálku:
  `https://ndk.cz/knihinst.json` (sloupce: knihovna, eduID / identity NDK, odkaz na vzdálenou registraci, kraj).
  Ověřeno (2026): Městská knihovna v Praze – levná registrace online přes Bank iD, pak přihlášení eduID. Na dálku
  dále např. NK ČR (bankovní identita), MZK Brno (Bank iD / MojeID, i krátkodobě) a několik krajských knihoven;
  ostatní chtějí jednu návštěvu. Ceny a možnosti ověř na webu knihovny.
- Metadata a nadřazené číslo: `/search/api/v5.0/item/<pid>`.
- Trvalý odkaz do `zaznamy.json`: `https://ndk.cz/uuid/<pid>`. Přepis ze skenu = `doc`; jen z OCR textu = `lit`.
- Užitečné tituly: Adresář Republiky československé pro průmysl, živnosti… (1927–1938, podle oborů), Adresář hl. m. Prahy
  1936, Orientační kniha Velké Prahy 1936/1937 (čp. → adresy), Stavitelské listy (stavební povolení), Právo lidu,
  Národní listy, Lidové noviny, ročenky spolků, Dílo družstevní svépomoci (1933).

## Noviny a ročenky – `tools/anno.py`, `tools/anno_snap.py`, `tools/kramerius.py`
**Kdy se vyplatí:** státní a vrchnostenští úředníci, soudci, učitelé, faráři, důstojníci, vojenští lékaři, notáři,
poštmistři, starostové, podnikatelé – noviny otiskovaly jmenování, přeložení, vyznamenání, penze, konkurzy, oznámení
sňatků a parte (zhruba od 1860). Z toho plyne, **kde člověk kdy žil** → kde hledat křty dětí, sňatek, úmrtí.
A když osoba „chybí“ v očekávaných matrikách (stěhovala se se službou). **Spíš ne:** sedláci a řemeslníci na vsi podle samotného
jména; obec + příjmení ale najde i je (Dějiny obce níže).
- ANNO (rakouské noviny 1700–1950, i Prager Zeitung, Wiener Zeitung): `python3 -I tools/anno.py '"Johann Nowak"' 1860 1915 [stran] [--snip]`
  – jména **německy** („Johann Nowak“, „Wenzel Dworschak“). Výřez místa: `tools/anno_snap.py <docId> "<dotaz>" pracovni/x.jpg`.
  ALEX a annoshow jsou za Cloudflare – neobcházet.
- Kramerius NK ČR (české noviny, ročenky, adresáře): `python3 -I tools/kramerius.py 'text_ocr:"Jan Novák" AND datum_begin:[1900 TO 1910]'`.
  Filtr `datum_begin` bere i čísla periodik (nástroj přidá pole `rok`, které v NK mají jen ona).
  Neveřejné stránky 20. století čti přes DNNT (výše).
- **Úřední listy**: soudní vyhlášky (dražba = Feilbietung, ve 20. století Zwangsversteigerung; pozůstalost =
  Verlassenschaft; svolání věřitelů; prohlášení za mrtvého, po roce 1945 „řízení k důkazu smrti“ u obětí války)
  a výzvy k odvodu uvádějí jméno, obec a **číslo domu** (u dražby i vložku), tedy i sedláky
  a řemeslníky. V NK: Amtsblatt zur Prager Zeitung (Čechy, 1825–1869 veřejně), Úřední list Brněnských novin (Morava,
  1897–1910 veřejně, 1920–1921 DNNT), Úřední list Republiky Československé (1923 veřejně), Úřední list Protektorátu
  (1941–1945 DNNT) a Úřední list Československé republiky (1945–1961 DNNT). Fulltext obce v celém Krameriu ale dá
  stovky titulů a úřední listy v šumu zapadnou. Proto nejdřív `kramerius.py 'text_ocr:<Obec>' --tituly` (počet stránek
  po titulech, i německý název a zkomoleniny níže), pak čti jen úřední listy:
  `kramerius.py 'root_title:"Amtsblatt zur Prager Zeitung" AND text_ocr:<Obec>'`, zúžit `AND text_ocr:Feilbietung`
  (česky `dražba`). Ke každé zmínce zapiš čp., jméno, datum a druh vyhlášky.
- **Zkomoleniny z OCR** (`kramerius.py`, `dnnt.py hledej`, i `--knihovna`): server hledá slovo doslova, diakritiku
  ignoruje (Radoškov = Radoskov), neskloňuje. OCR fraktury plete písmena (B→V/N, f→s, n→u, e→c) a v německém tisku
  minulo zkomolené jméno 6–13 % stránek, v jednom hlášeném případě skoro polovinu.
  - Navíc hledej `text_ocr:Slovo~1 AND NOT text_ocr:Slovo` (jedno písmeno jinak; `~2` nepřidá nic) u slov od ~7 písmen
    v tisku před ~1945, hlavně frakturou. U krátkých slov a české latinky přidá skoro jen jiná slova (Hlína~1 → Halina),
    nepoužívej.
  - Projdi úryvky. Když převládá jiné skutečné slovo (sousední obec: Malsching~1 → Kalsching, 5 600 stránek),
    vylouč ho `NOT text_ocr:(Slovo OR Kalsching)` a úryvky projdi znovu. Zkomoleniny jiného slova (Aalsching) zůstanou,
    rozhoduje úryvek.
  - `~1` uvnitř uvozovek nefunguje (fráze vrátí 0): `text_ocr:(Johann AND Krombholz~1)`.
  - České tvary `Slovo*` (Radoškova), německé jako samostatné slovo (`Saubernitzer`).
  - Stažené texty pak prohledej `ocr_hledej.py` (`reference/ocr.md`): najde i víc záměn v jednom slově.
- Kramerius jiné knihovny (VKOL, MZK, UK…): `kramerius.py '<dotaz>' 30 --knihovna vkol` (kód knihovny ukáže
  `--knihovna vse`) jde přes Českou digitální knihovnu – přímo na kramerius.vkol.cz nástroje nesmí (403 po 4 dotazech).
  Úryvky ČDK nevrací: okolí slova na veřejné stránce `kramerius.py text <pid> 'Herren.?gasse'`.
  ČDK nemá všechny knihovny (krajské noviny a okresní věstníky bývají jen v krajském Krameriu). Přímo se ptá
  KVK Liberec `--knihovna kvkli`, KK Vysočiny `kkvhb`, JVK České Budějovice `cbvk`, SVK Plzeň `svkpk`
  a MSVK Ostrava `svkos` (`vse` = ČDK i ony). Když nástroj hlásí,
  že knihovny zůstaly neprohledané, nález tam není vyloučený: zopakuj později, nebo hledej ručně.
- **Regionální noviny obce** (okresní a krajské týdeníky, nejbližší město; které obec zmiňují, ukáže `--tituly`):
  NK často nemá všechny ročníky, krajská knihovna může mít víc a veřejně (Reichenberger Zeitung: NK 40 ročníků,
  Kramerius KVK Liberec 79). Než v titulu
  začneš hledat, zjisti v **Souborném katalogu ČR** (aleph.nkp.cz, báze SKC; periodikum `wtl=<název> and wtp=se`),
  které knihovny ho mají a v části „Digitalizace“, kdo ho digitalizoval. Jen jednotlivé dotazy (robots.txt katalog
  robotům nedoporučuje); kde je kniha, ukáže i `kniha.py`. Panel NDK tomu nevěř: šedé roky v přehledu ročníků
  jsou jen dopočtené z let vydávání, ne fond knihovny, a „Místo uložení“ se signaturou nemusí odpovídat skutečnosti.
- **Převody domů v německých novinách** (1900–1938): rubrika „Besitzveränderungen“ (i „Besitzveränderung“) uvádí
  převody nemovitostí, kdo komu a jak („durch Kauf“ = koupě, „im Verlaßwege“, „im Erbswege“ = dědictví). Každý titul
  ji vede jinak: okresní noviny po vsích s číslem domu (Friedländer Zeitung: „Realität Nr. 53 in <obec>“), noviny
  krajského města skoro jen převody ve městě, často s parcelou a vložkou místo čísla domu (Budweiser Zeitung,
  Gablonzer Tagblatt). Hledej `text_ocr:((Besitzveränderungen OR Besitzveränderung) AND <Obec>)` v NK i
  `--knihovna vse`, německý název i se zkomoleninami (níže). Dotaz najde celou stránku, ne rubriku: v úryvku
  (`kramerius.py text <pid> 'Besitzver|<Obec>'`) ověř, že obec a číslo domu stojí přímo v rubrice. U vsí bez
  okresních novin v Krameriu nález čekat nelze. Kdo dům koupil, potvrdí pozemková kniha.
- **Obrázek z Krameria do výstupu** (plán města, veduta): `kramerius.py autori <uuid>` vypíše autory z katalogu s daty
  a konec ochrany (rok úmrtí posledního + 71). Licence „public“ znamená jen „čitelné“ (plán Olomouce 1946: public,
  autor † 1974 → chráněný do 2044).
- Vojenské schematismy: fulltext na archive.org (např. `militrschematis13kriegoog` = 1850).
- **Rizika:** jména se opakují a fulltext šumí („Winter“ = i zima, „Novák“ = nový obyvatel). Ztotožni jen při shodě víc údajů (bydliště,
  funkce navazující na matriku, časová posloupnost). Zdroj je „J“ (jiný pramen) – vodítko a příběh, ne náhrada matriky.
- Výstřižky jsou skvělé na web: ulož do `dokumenty/noviny/`, přes `vyrez.py` a do `dokumenty.json`.
- Pořadí: nejdřív matriky; noviny, když chybí stopa kvůli stěhování, nebo když jde o úředníka/vojáka a chceme příběh.

## Dějiny obce v Krameriovi (staré knihy volně) – `tools/kramerius.py`
`python3 -I tools/kramerius.py 'text_ocr:Obec AND dostupnost:public' 50` – jen volně čitelná díla. Pro ves vypadnou:
- **edice listin a urbářů** (Archiv český aj.) – nejstarší zmínky, vrchnosti, poddaní;
- **topografie**: Sommer, *Das Königreich Böhmen* (1833–49, po krajích; počet domů a obyvatel, fara, škola, mlýn,
  vrchnost), Palacký, *Popis království českého* (1848); **Seznamy míst** (1878–1913: obec, fara, pošta, škola);
- **Sedláček, *Místopisný slovník historický království Českého*** (1908, volně v NK): u vsi, komu patřily její
  díly od středověku (`root_title:"Místopisný slovník historický" AND text_ocr:"Obec"`);
- **Schaller, *Topographie des Königreichs Böhmen*** (1785–1791, po krajích a panstvích; počet čísel domů, komu
  patří díly vsi). V Krameriu není, všech 16 krajů má Bavorská státní knihovna: díly 1–8 = `bsb10801643`–`650`,
  díly 9–16 = `bsb10801652`–`659` (kraj je v názvu manifestu), rejstřík `bsb10801660`. Manifest
  `https://api.digitale-sammlungen.de/iiif/presentation/v2/<bsb>/manifest` (popisek snímku = číslo strany, snímek
  ≠ strana), text stránky `https://api.digitale-sammlungen.de/ocr/<bsb>/<snímek>` (hOCR), odkaz
  `https://www.digitale-sammlungen.de/view/<bsb>?page=<snímek>`; obrázek jen nevýdělečně (`podminky.json`).
- okresní vlastivědy a čítanky.
- **místní dějiny s domy** (paměti, dějiny města nebo obce): `python3 -I tools/kramerius.py knihy <kmen>` najde knihy
  s obcí v názvu (kmen chytí i přídavné jméno: „Paměti žamberské“ → `žamber`). Soupis domů v nich hledej
  `root_title:"<název>" AND text_ocr:<čp. nebo jméno>`, v okolí strany čti celý oddíl (staré číslo, jiné jméno).

Hledej **všechny podoby názvu**: česky i německy, staré pravopisy, a přes sousední nebo katastrální obec – prameny
se liší (Lniště: mapa 1827 „Ellnischen“, Sommer „Elnischt“; našel se až přes sousední Březí, „Pürchen“). V jedné knize:
`AND root_title:"Das Königreich Böhmen"`. Šum: obecná slova („lniště“ = lněné pole) a stejnojmenné vsi jinde –
kontroluj okres a sousední obce v úryvku. **OCR v edicích plete římské číslice** (roky, výměry, peníze): čísla ověř
na obrázku stránky. Zápis do `OBEC_UDALOSTI` se `zdroj` a stranou.

**Nula u úzkého dotazu neznamená, že nic není.** Tisk dům označuje jménem majitele, číslo domu píše málokdy
(obec + čp. dalo 0 nálezů u 3 domů ze 3, obec + příjmení u všech nové stopy). Až znáš držitele a obyvatele, hledej:
- obec ve všech podobách + jejich příjmení, víc jmen přes OR:
  `dnnt.py hledej 'text_ocr:(Obec OR Obci OR Ortsname) AND text_ocr:(Novák OR Nováková OR Nowak)'`;
  příjmení zúží obec z tisíců stran na desítky (legionáři, adresáře, školní zprávy, schematismy, místní monografie);
- obec + spolek, řemeslo nebo živnost (mlýn, hostinec, hasiči) a obec + událost (požár, Brand).
U běžného názvu obce nebo příjmení, které je zároveň obecným slovem (Pavlov, Svoboda, masopust), přidej
`AND text_ocr:(<sousední obec> OR <fara> OR <okres>)`, jinak výsledky zahltí jmenovci. Do deníku zapiš i dotazy
bez nálezu.

**Neveřejná kniha: přístup platí po stránkách.** Knihovna nastavuje licenci knize, dílu i stránce zvlášť, takže
„private“ nebo „onsite“ u knihy neznamená, že jsou neveřejné její stránky (KVK Liberec: kniha „private“, všech 151
stran „public“). Než dáš uživateli úkol „přečíst v knihovně“, spusť `kramerius.py stranky <uuid knihy>`. Vypíše,
kolik stran je veřejných, kolik jde číst po přihlášení (DNNT) a kolik jen v knihovně. Veřejné stránky přečte
`kramerius.py text`, celou knihu ale jen tam, kde to knihovna dovolí (`podminky.md`: některé knihovní řády soustavné
stahování zakazují). Hledání najde slovo i na stránkách „jen knihovna“ a vrátí jejich čísla, i když text nevydá.
Uživatel proto dostane seznam stran k přečtení, ne celou knihu. Tak se z nálezu „jen knihovna“ pozná i místní
monografie, o které by jinak nevěděl. **Proč:** cesta do knihovny stojí uživatele půl dne. Úkol bez seznamu stran
znamená číst celou knihu, a když jsou stránky veřejné, cesta je úplně zbytečná.

**Kniha, která není online** (místní kronika, vlastivěda, rukopis): než ji předáš uživateli „do knihovny“, zjisti,
co v ní je a kde ji půjčit. **Proč:** výpůjčka trvá týdny a vyplatí se jen u knihy, která o obci nebo domu píše.
Se seznamem stran si uživatel objedná jen kopii. Možné cesty, podle knihy:
- **Volná kopie v zahraničí (archive.org), kniha vydaná zhruba před 1930:** skeny amerických univerzit, Google Books
  a Bavorské státní knihovny, i s OCR. Jsou mezi nimi okresní vlastivědy, Heimatkunde a dějiny měst z Čech i Moravy,
  které české digitální knihovny (Kramerius) nemají. Hledej podle názvu, okres česky i německy:
  `https://archive.org/advancedsearch.php?q=title:(Heimatkunde AND Braunau)&fl[]=identifier&fl[]=title&fl[]=year&output=json`,
  text knihy `https://archive.org/download/<identifier>/<identifier>_djvu.txt`. Jen pár dotazů na knihu, nic hromadně.
  Do výstupu fakta s citací, obrázek jen s licencí u položky (`podminky.md`). **Proč:** katalogy DNB a českých
  knihoven online kopii v zahraničí neuvádějí, uživatel by jel do knihovny pro knihu, která je volně na webu.
- `kniha.py "<název>" ["<autor>"]`: které knihovny ji mají (Knihovny.cz) a obsah z DNB, když ho naskenovala
  (jen u části knih).
- Recenze a citace: název knihy ve fulltextu Krameria (`text_ocr:"<název>"`) najde recenze ve vlastivědných
  časopisech a odkazy v jiných knihách. Ty prozradí, o čem kniha je (kapitola o domech, seznam usedlíků).
- Bibliografie regionu (literatura ve vlastivědě okresu, u německých vsí GenWiki → Bibliographie a sudetoněmecké
  bibliografie) uvádí i nevydané rukopisy a kde leží.
- Německé tituly, které české knihovny nemají: Sudetendeutsche Bibliothek a katalog Collegium Carolinum (Mnichov)
  prohledá uživatel, kopii stran objedná tam.
- Weby místních sběratelů a spolků mívají skeny knih, které jinde nejsou. Dej uživateli odkaz, do výstupu jen
  se souhlasem autora.

## Ostatní portály – obecný postup
Nástroje pro ně hotové nejsou. Postupuj takto a výsledek zapiš do `STAV.md`, ať to příště víš:
1. Otevři portál v prohlížeči sám (skill `agent-browser`, pasti v `SKILL.md` → Webové aplikace bez API; Claude in Chrome).
   Uživatele žádej až ve chvíli, kdy je potřeba přihlášení nebo souhlas.
   Najdi fond „Sbírka matrik“ / „Matriky“ a svazek podle obce a let.
2. **Snímek:** většina prohlížečů má tlačítko ke stažení obrázku – ulož do `pracovni/`. Když ne, podívej se v síťovém
   provozu, odkud se načítají dlaždice/obrázky (IIIF, DeepZoom, Zoomify), a stáhni celý obrázek touto cestou – jednotlivě,
   jen snímky, které čteš. Krajní možnost: požádej uživatele, ať snímek uloží a dá do `pracovni/`.
3. **Trvalý odkaz** na snímek (tlačítko „trvalý odkaz“/permalink, jinak URL svazku + číslo snímku) dej do `odkaz` v zápisu.
4. Svazek zapiš přes `zapis.py svazky <klic> pracovni/svazek.json` (ne ručně, souběžní pomocníci by si ho přepsali),
   v souboru `{"archiv": "SOA Třeboň", "portal": "digi.ceskearchivy.cz", "svazek": "N Volary 1784–1820, sign. …",
   "popis": "obce…", "url": "<odkaz na svazek>"}`.
5. Dál stejně jako u ARON: `vyrez.py`, `ramecek.py`, přepis, osoby, deník.
6. Když se postup osvědčí, napiš pro portál vlastní malý nástroj podle `trebon.py` (bez prohlížeče, pokud to jde)
   a postup zapiš do `STAV.md`. Poznatek zapiš i do `poznamky_pro_skill.md` (pro správce skillu).

## Starší prameny (17.–18. století)
- **Soupis poddaných podle víry 1651** – celé rodiny s věkem, po krajích; edice Národního archivu jako PDF
  (nacr.cz, hledej „Soupis poddaných podle víry“ + kraj). Fulltext v PDF, příjmení často bez diakritiky / s jinou ortografií
  (Šaršoun → „Šaroun“, dlouhé ſ jako f). Ves je v rámci panství; poznamenej si stránku edice.
- **Berní rula 1654** – jen hospodáři s půdou; edice a rejstříky v knihovnách (Kramerius/DNNT).
- **Gruntovní (pozemkové) knihy** – převody domů z otce na syna; online jen část (SOA Plzeň téměř vše, SOA Praha část,
  ostatní spíš badatelna). Fond „Velkostatek <panství>“.
- **Mapy stabilního katastru (1824–43)** – kde stál dům s číslem popisným: Archiv ČÚZK (ags.cuzk.gov.cz/archiv,
  nástroj `cuzk_archiv.py`, postup v `prameny.md`).
  Na **císařských otiscích** chybí u části listů barvy a čísla domů. Lepší jsou **indikační skici**: mají čísla domů
  a u pozemků jméno majitele („N. 13“ = patří k domu čp. 13). Dům bez pozemků mimo ves = domkář bez polí.
  Jméno majitele samotného domu bývá jen v písemném operátu (v Čechách v archivu, na Moravě online, viz níže).
  Parcela vedle domu na mapě k němu nemusí patřit: příslušnost ověř v protokolu. Výřezy map patří na web k domu (`mapy.json`).
  **Morava:** indikační skici MZA (www.mza.cz/indikacniskici, databáze D9) – hledání podle katastru (u měst i podle
  německého názvu a signatury), skica ~1825 i pozdější (1870–1911), prohlížeč pod ikonou „web MZA“. Bývají tu i skici,
  které `cuzk_archiv.py` hlásí jako nedostupné; u velkých měst skica chybět může. Jen v prohlížeči uživatele (skriptům
  403), tempem člověka; obrázky do výstupu jen se souhlasem MZA, přepis jmen ano.
  Jméno majitele domu na Moravě dá **písemný operát** v ARON MZA (fond D 10 Stabilní katastr – písemné operáty; obec
  hledej i německy, ve stromu fondu je „Obec (Německý název), okres“). Digitalizovaný bývá **duplikát**, originál ne.
  Kniha: protokol pozemkových parcel (u parcely čp. a majitel), souhrn a podpisy, pak protokol stavebních parcel
  (st. parcela, majitel, čp., „Wohnung und Hofraum“). Duplikát někdy stavební parcely nemá celé, jen pozdější vložené
  listy se změnami – úplný protokol je pak v originálu (archiv).
- **Dnešní adresa domu** podle čísla popisného: RÚIAN (`mista.py ruian "Osada čp"`: adresa, parcela, k. ú.). Pozor, staré centrum mívá od 19. století
  stejná čp., ale předměstí a vesnice čísla přečíslovávaly. Hodí se na procházku po místech, kde lidé z domu žili a pracovali.
  Stavbu podle obce a čísla popisného najde i nahlizenidokn.cuzk.gov.cz (ověření adresy z dokladu); vlastník je za
  CAPTCHou a je to údaj o žijícím člověku – nezjišťuj ho.

## Staré mapy a drobné památky (pro mapu na webu)
- **Ortofoto z 50. let** (CENIA): `cuzk_archiv.py mapa cenia50 …` (WMS `https://gis.cenia.cz/mapcache/ortofotomapa_historicka/wms`,
  vrstva `orto`, EPSG:5514; rok snímku `…/geoserver/ortofotomapa_historicka_roky/wms` GetFeatureInfo). Stará
  kontaminace.cenia.cz je vypnutá.
- **2. vojenské mapování (1836–52)**: WMS `https://gis.cenia.cz/mapcache/II_vojenske_mapovani/wms` (WMS 1.1.1, vrstva
  `II_vojenske_mapovani`, jen EPSG:5514). Výřez: střed převeď z lat/lon na S-JTSK přes
  `https://ags.cuzk.gov.cz/arcgis/rest/services/Utilities/Geometry/GeometryServer/project` (`inSR=4326`, `outSR=5514`, `transformation=1623`, `transformForward=false` – bez ní ujede o ~10 m,
  `geometries={"geometryType":"esriGeometryPoint","geometries":[{"x":lon,"y":lat}]}`, `f=json`), pak `GetMap` s `BBOX` ±1300 m,
  `WIDTH=1800&HEIGHT=1200`, a `vyrez.py <obrázek> mapa_<obec>_1845_2_vojenske_mapovani 0,0,1,1`. Na jednotlivé domy podrobnost
  nestačí, ale ukáže ves, cesty a mlýny. Starší adresa `geoportal.gov.cz/ArcGIS/services/CENIA/…` hlásí údržbu.
  CENIA je jen na orientaci (podmínky si odporují), **obrázek do výstupu z Geolabu** (níž).
- **Geolab UJEP** (`geolab.cz/stare-mapy`, dřív oldmaps.geolab.cz, od 2026 přesměrováno): I. a II. vojenské mapování
  Čech, Moravy a Slezska, Müllerovo mapování, neúplné III. mapování. Smí do PDF i na web s citací (Rakouský státní archiv
  s číslem listu, Geolab, MŽP). Listy nejsou georeferencované: `geolab.py klad 2vm-mo klad.jpg` → najdi list podle měst
  (Morava: sekce = řádek, kolona = sloupec, „O_10_I“ = sekce 10, východní kolona I) → `geolab.py export 2vm-mo O_10_I n.jpg`
  (náhled listu) → obec najdi v náhledu a vyřízni `export … x0,y0,x1,y1` (podíly 0–1, plné rozlišení; vadnou dlaždici
  na serveru obejde nástroj sám polovičním rozlišením, Olomouc 1vm-mo m039). Dlaždice Zoomify
  `oldmaps.geolab.cz/<dílo>/<list>/zoomify/`, seznam listů s rozměry je ve stránce díla.
- **3. vojenské mapování (1876–80)**: georeferencované jen jako speciální mapa 1 : 75 000 na CENIA (WMS
  `https://gis.cenia.cz/mapcache/III_vojenske_mapovani/wms`, vrstva `III_vojenske_mapovani`, EPSG:5514;
  `cuzk_archiv.py mapa vm3`) – jen ke čtení (podmínky CENIA u vojenských mapování si odporují). Do výstupu topografická sekce
  1 : 25 000 z ÚAZK (`cuzk_archiv.py rady` → `export nonstable`; klad `toposekce` má sekci a čísla rastrů v `KLD25no`).
  Geolab má III. mapování jen jako neúplnou sadu listů (od AOPK, `geolab.py listy 3vm-25`).
- **Kříže, boží muka, pomníky dnes**: ZABAGED (`https://ags.cuzk.gov.cz/arcgis/rest/services/ZABAGED_POLOHOPIS/MapServer`,
  vrstva 24 „Kříž, sloup kulturního významu“, 25 „Mohyla, pomník, náhrobek“; `query` s `geometry` = obálka kolem obce,
  `inSR=outSR=4326`). Názvy nemají, jen polohu. OpenStreetMap (Overpass, `historic=wayside_cross|wayside_shrine|memorial`)
  bývá podobné; přetížený server zkus znovu za chvíli.
- **Pomístní jména** (tratě, lesy, rybníky – „U hamru“, „Na tvrzi“, „Hradiště“): GEONAMES
  `https://ags.cuzk.gov.cz/arcgis/rest/services/GEONAMES/Vyhledavaci_sluzba_nad_daty_GEONAMES/MapServer/0/query` (obálka kolem obce).
- **Co kde stálo a proč**: obecní kronika (kronikář obvykle vyjmenuje kříže a kaple i s místem a důvodem), opisy kronik na webech
  obce a místních. Spojení: kronika řekne „kříž před čp. 24“ → RÚIAN dá polohu dnešního čp. 24 → bod `priblizne` s popisem,
  ze kterého pramene je. Shoda s křížem v ZABAGED/OSM je `prob`, ne jistota.
- **Tvrze a hrady**: Sedláček, *Hrady, zámky a tvrze království Českého* – původní vydání (1882–1927) je v Krameriovi veřejně
  (`kramerius.py '(text_ocr:Obec*) AND root_title:"Hrady, zámky a tvrze" AND dostupnost:public'`, text stránky přes
  `…/item/<uuid>/streams/TEXT_OCR`, kódování UTF-16). Novější regionální soupisy tvrzí bývají jen v knihovně.

## Odsun 1946 – jmenné seznamy transportů (Digitální badatelna VÚA, bez nástroje)
- Fond NAD 2352 „Skupiny pro odsun Němců“ (Vojenský historický archiv) v Digitální badatelně VÚA
  (`www.vuapraha.cz/badatelna`), veřejně a bez přihlášení: asi 970 transportů z roku 1946 se skenem jmenného seznamu.
  Skeny nemají textovou vrstvu a strojové OCR jména nečte spolehlivě, strany čte Claude jako obrázky.
- Stránka je aplikace v JavaScriptu, text z ní nástroj nepřečte. Čte se přes API, které stránka sama volá, a jen jeho
  čtecími cestami: `POST /badatelna/api/archival-collection/list` (fondy, pole `nad`), `POST
  /badatelna/api/archival-unit/public/list` s `{"size":-1,"filters":[{"operation":"EQ","field":"archivalCollection.id",
  "value":"<id fondu>"}]}` (celý katalog fondu jedním dotazem; seznamy jsou jednotky „Transport č. N, datum“
  s `size` > 0), `GET …/archival-unit/public/<id>` (strany v `publicContents`), `GET …/api/file/<pages[0].file.id>`
  (obrázek strany). POST je tu hledání, které posílá web sám, jiné cesty nezkoušet. Mezi stranami aspoň 3 s pauza
  a jen strany, které čteš.
- **Certifikát:** server neposílá mezilehlý certifikát, curl a Python proto skončí chybou certifikátu (prohlížeč si
  ho doplní sám). Ověření nikdy nevypínej (`-k`, `verify=False`): stáhni mezilehlý certifikát z adresy „CA Issuers“
  v certifikátu serveru (`openssl s_client … | openssl x509 -noout -ext authorityInfoAccess`), ověř ho `openssl verify`
  proti systémovým kořenům a předej systémové kořeny i s ním (`--cacert`). Proč: s vypnutým ověřením projde i podvržený
  server.
- **Transporty z okresu:** místo odjezdu spolehlivě uvádí až první list seznamu („Receipt for transport … left
  <stanice>“). Vodítko bez stahování dají popisy hlášení v katalogu („Transport č. … z Kaplice“). Jedno hlášení ale
  jmenuje i cizí transporty, proto každý ověř prvním listem. Transporty jedné sběrné oblasti mívají čísla ve stejné řadě.
- **Kolik transportů z okresu odjelo (druhá cesta):** soupis Wilhelm Jun, *Die Flüchtlings-Transporte des Jahres 1946*
  (verze 2009, veřejné PDF na stránce „Transportlisten“ spolku VSFF, www.sudetendeutsche-familienforscher.de/transportlisten/).
  Řádek = datum, sběrné místo (německý název, hledej německy), cíl v Německu a počet osob; část „Transportlisten nach
  Herkunftsorten“ je řazená podle sběrných míst. Má i transporty do sovětské zóny (SBZ), které starší přehled
  Bohmanna (1959) nemá. Čísla transportů VÚA v něm nejsou: páruj datem a počtem osob a počítej s posunem o pár dní
  (datum v soupisu může odpovídat přejezdu hranice, ne odjezdu z okresu). Transport ze soupisu, který ve fondu chybí,
  znamená, že jeho seznam ve VÚA nenajdeš. Autor sám píše, že soupis není úplný. Citace s odkazem na autora a stránku.
- **Obec v seznamu:** seznamy jdou po obcích, název obce stojí u prvního řádku bloku, dál jsou uvozovky. Vzorek každé
  ~10. strany najde blok obce, pak přečti jeho celé strany. Obec bývá rozdělená do několika transportů a osada může
  stát pod svým vlastním názvem i pod obcí. Ztotožnění podle jména, roku narození a obce; číslo domu uvádí jen část
  transportů.
- Do výstupu přepis a citace (VÚA, fond NAD 2352, číslo transportu a datum, strana). Obrázky jen se souhlasem VÚA
  (`podminky.md`). Rodina v seznamech chybí → „nedoloženo“ (`metodika.md` → Nepřítomnost): mohla odejít v divokém
  odsunu 1945 nebo až 1947, zůstat, nebo jet transportem bez dochovaného seznamu. Citlivé údaje → `soukromi.md`.

## Oběti 2. světové války
- **Arolsen Archives** (collections.arolsen-archives.org): dokumenty o vězních, nuceně nasazených a vysídlených. Vyhledávání
  v prohlížeči, vstupní prohlášení musí odsouhlasit uživatel.
- **Mauthausen – Raum der Namen** (raumdernamen.mauthausen-memorial.org): vězni zemřelí v Mauthausenu, s datem a místem
  narození i úmrtí. Takové údaje jsou citlivé – na web jen se souhlasem rodiny (`soukromi.md`).

## Příjmení dnes a DNA
- **Rozšíření příjmení dnes**: kdejsme.cz (počty nositelů po okresech). Rychle ukáže, jestli je příjmení vzácné a kde
  jsou jeho „hnízda“. Při hledání vzdálených příbuzných vyškrtni vlastní rodinu.
- **DNA** (jen když o to uživatel stojí, a jeho rozhodnutí): autosomální test (MyHeritage, Ancestry) najde bratrance
  do ~5. kolene. **Y-DNA** (FamilyTreeDNA, Y-37 až Big Y) se dědí po meči beze změny. Ověří, jestli dvě linie stejného
  příjmení mají společného předka, a u nemanželského dítěte může shoda s jiným příjmením ukázat otce. Kontakt se žijícími
  příbuznými vždy jen přes uživatele.
Všechno, co jde jen v badatelně, zapisuj do `data/archivni_dotazy.md` (archiv, fond, inventární číslo, co hledat).
