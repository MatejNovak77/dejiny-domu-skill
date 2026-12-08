# Prameny k dějinám domu a obce

Postup: **od dneška zpátky**. Každý pramen vám dá číslo domu, jméno držitele a odkaz na starší pramen.
Matriky (jak je číst, lhůty, písmo) → `matriky.md`. Portály a nástroje na stahování snímků → `portaly.md`.
Kde něco nevíš jistě (adresa portálu, co je digitalizované), ověř to. Co funguje, zapiš do `portaly.md` nebo `poznamky_pro_skill.md`.

## Mapa pramenů podle doby
| Doba | Pramen | Co dá k domu | Kde |
|---|---|---|---|
| dnes | katastr nemovitostí, RÚIAN | parcela, k. ú., dnešní obec | `mista.py ruian "Osada čp"` (hned ve Fázi 0 – dnešní obec a k. ú. bývají jiné, než se čeká), nahlizenidokn.cuzk.cz |
| 2009–dnes | Street View s časovou osou (Google, Mapy.com Panorama) | jak dům vypadal zvenku v posledních letech, kdy přibyla okna, omítka, přístavba, co zmizelo | prochází jen uživatel a popíše slovy (`portaly.md`); do PDF popis a odkaz, obrázek ne |
| 1943–1945 | spojenecké průzkumné letecké snímky (NCAP, **jen okolí cílů náletů**: továrny, nádraží, města) | dům a obec za války, škody po náletu | jen ručně uživatel v Air Photo Finderu (`portaly.md`); obrázek jen s licencí NCAP |
| 1938–dnes | letecké snímky | jak dům a dvůr vypadaly, kdy přibyly a zmizely stavby | ags.cuzk.gov.cz/archiv (Archiv ČÚZK, ročníky vypíše `cuzk_archiv.py lms`), ortofoto CENIA z 50. let (`cuzk_archiv.py mapa cenia50`, smí do PDF), ortofota po letech od 1998 (`ortofota.py serie`, ČÚZK smí do PDF), mapy.cz → „Letecká“ s volbou roku (jen prohlížet, starší ročníky do výstupu ne) |
| 1880–1950 | pozemkový katastr (mapa ~1900–1950) | parcely a budovy, sedí na dnešní mapu | `cuzk_archiv.py mapa pk` |
| 1946 | jmenné seznamy odsunových transportů (**jen pohraničí a německé vsi**) | kdo z obce odjel, kterým transportem, kdy a kam; jméno, rok narození, obec, povolání, u části transportů i čp. | Digitální badatelna VÚA, fond NAD 2352 (veřejně, bez přihlášení), postup `portaly.md` → Odsun 1946; chybí-li rodina, je to „nedoloženo“ |
| 1945–1952 | konfiskace a příděly (**hlavně pohraničí, majetek Němců, Maďarů a „zrádců“**) | komu dům vzali a komu ho přidělili, odhad, popis domu a živnosti, žádosti novoosídlenců | fondy Osidlovacího úřadu a Fondu národní obnovy (dům, živnost) a Národního pozemkového fondu (statek, půda) v SOA a SOkA, níže „Konfiskace a příděly 1945–1952“ |
| 1951–1992 | smlouvy, dědictví, evidence nemovitostí (od 1964) | vlastníci, ale **1951–1964 bez úplné evidence** (níže „Vlastníci po roce 1950“) | majitelé domu, katastrální pracoviště, SOkA |
| 1870–1950 | pozemkové knihy (vložky) a sbírka listin | vlastníci, kupní a svatební smlouvy, dluhy, výměnky | katastrální pracoviště (do 1950 často SOA / SOkA) – `archivni_dotazy.md` |
| 1913–1924 | Chytilův úplný adresář (Království české 1915, 1919; ČSR 1924; Slovensko 1921), **každá obec** | starosta, radní a výbor obce, hostinští, obchodníci a řemeslníci jménem, u osady v závorce, velkostatek; **bez čísel domů**, jen vodítko ke jménům ve vsi | Kramerius NK volně: `kramerius.py 'root_title:"Chytilův úplný adresář" AND text_ocr:"Obec"'`, okolí jména `kramerius.py text <pid> 'Obec'` |
| 1825–1961 | úřední listy: Amtsblatt zur Prager Zeitung (Čechy, 1825–1869), Úřední list Brněnských novin (Morava, 1897–1921), Úřední list ČSR (1923, 1945–1961) a Protektorátu (1941–1945) | soudní vyhlášky (dražby, exekuce, pozůstalosti, svolání věřitelů, prohlášení za mrtvého) a výzvy k odvodu se **jménem, obcí a číslem domu**, u dražby i číslo vložky; k vlastnímu domu zřídka (na 9 domech nic), spíš sousedé a obec | Kramerius NK, část přes DNNT; postup `portaly.md` → Noviny, Úřední listy |
| 1857–1921 | sčítání lidu (1857, 1869, 1880, 1890, 1900, 1910, 1921) | **celá domácnost po číslech domů**: jména, roky a místa narození, vztahy, řemesla, dobytek | SOkA. Jižní Čechy jsou na digi.ceskearchivy.cz (stejný portál jako matriky; snímky jen prohlížet, `podminky.md`) |
| 1784–1900 | matriky (od 1784 se v nich uvádí číslo domu) | kdo v domě bydlel při křtu, sňatku a úmrtí. **Čti podle čísla domu, ne podle jména.** Číslo je bydliště, ne vždy místo události (svatba v kostele, smrt v nemocnici, ženich z jiného domu) | `matriky.md`, `portaly.md` |
| 1824–1843 | stabilní katastr: císařské otisky, indikační skici, písemný operát | půdorys domu a dvora, číslo domu, parcely. **Indikační skica má u parcel i držitele** – jméno, nebo jen „N° X“ = čp. jeho domu (níže) | `cuzk_archiv.py` (Archiv ČÚZK: originální mapy s reambulací, otisky, skici), písemný operát (parcelní protokoly): Čechy Národní archiv, Morava MZA, Slezsko ZA Opava |
| 1785–1789 | josefský katastr | držitel, výměra pozemků, číslo domu | Čechy Národní archiv (fond Josefský katastr), Morava MZA, Slezsko ZA Opava (fond Josefský katastr: jen písemný operát, parcelní protokol a kniha pozemnostních archů po berních obcích, mezery hlavně Těšínsko; protokoly bývají v Digitální badatelně ZAO se snímky). Jinde často jen badatelna |
| 1748–1757 | tereziánský katastr (**Čechy, Morava**) | usedlíci podle kategorie (sedlák, chalupník), výměra | Čechy Národní archiv, Morava MZA. Slezsko má místo něj karolinský katastr. Výtahy bývají v regionální literatuře |
| 1550–1850 | **gruntovní knihy** (pozemkové knihy vrchnosti) | **všichni držitelé gruntu za sebou**: koupě, dědictví, cena, splátky, výminky, sirotci | fond velkostatku (panství) v SOA. Některé jsou digitalizované na portálech SOA |
| 1654 | berní rula (**jen Čechy**) | jméno hospodáře, kategorie usedlosti, výměra, dobytek | tištěná edice po krajích (Kramerius / knihovny) |
| 1656–1679 | lánové rejstříky (**Morava**, protějšek berní ruly) | **jména hospodářů** po kategoriích (láníci, pololáníci, čtvrtláníci, domkáři s poli i bez), nově osazení, pusté grunty (nové od 1657, staré), vinice; bez čísel domů | MZA fond D 1, **svazek = panství**, digitalizované v ARON MZA (`portaly.md` → ARON MZA). Edice F. Matějka: kraj brněnský 1673–75 (1981), jihlavský a znojemský 1671–78 (1983), hradišťský 1669–71 (1984), přerovský 1675–76 (sborník Ostrava 14, 1987) |
| 1727–1728 | translokační plány židovských obydlí (**jen ~200 obcí, kde žili Židé**) | plán ulice, náměstí nebo vsi s domy, synagogou, kostelem, často i radnicí a dvorem; sto let před stabilním katastrem | `translokace.py "Obec"`, `detail <č.>`; **plán je návrh přestěhování, ne doklad, že se stalo** – porovnej s indikační skicou |
| 1721–1790 | karolinský katastr (**Slezsko**) | usedlosti a poplatníci, pozemky, mlýny, lesy, řemesla ve městech | ZA Opava, fond Karolínský katastr (107 knih, 57 kartonů, částečně přístupný). Zda je obec online, ověř v Digitální badatelně ZAO (`portaly.md`), jinak dotaz archivu |
| 1651 | soupis poddaných podle víry (**jen Čechy**) | domácnosti s věkem, ale **ne vždy úplné**: děti někde všechny, jinde až od ~1 roku nebo od ~10 let (podle panství), věk zaokrouhlený | edice po krajích |
| 1400–1700 | urbáře | povinnosti a platy jednotlivých usedlostí | fond velkostatku v SOA, edice |
| pravěk–novověk | archeologické výzkumy a nálezy (AMČR) | starší fáze osídlení, zaniklé stavby, středověké jádro vsi; u běžné chalupy často nic | Digitální archiv AMČR (digiarchiv.aiscr.cz), hledej podle katastru; jen nekomerčně (`podminky.md`). Nejdřív `pamatky.py uan "Osada čp"`: leží dům na území s nálezy (ÚAN I prokázané, II předpokládané) a jak se území jmenuje – podle názvu pak hledej v AMČR; majiteli k tomu, že výkopy musí předem ohlásit archeologům |
| 1914–1918, 1939–1945 | pomníky padlých, válečné hroby, evidence padlých | jména mužů z obce, kteří padli, s rokem narození a smrti; u padlých v 1. sv. válce útvar, místo smrti a domovská obec. Shoda s obyvatelem domu podle jména a věku | `valecne_hroby.py obec "Obec"`, `padli <Příjmení> --obec X` |
| 1941–1945 | oběti nacismu (Databáze obětí, holocaust.cz) | deportovaní Židé (a Romové z Let) s adresou v protektorátu, transporty a osudem; přesné adresy hlavně v Praze, jinde obec | `obeti.py ulice "Ulice" --cislo N` (dnešní i staré názvy a čísla); souhlas s podmínkami potvrdí uživatel sám |
| vše | Památkový katalog NPÚ (památky i evidované objekty bez ochrany) | vznik a stavební vývoj, popis, literatura, odkazy na fotky a plány NPÚ | pamatkovykatalog.cz hledá uživatel v prohlížeči (robots.txt zakazuje AI, `portaly.md`); dům v katalogu chybět smí. Fotky obce i mimo katalog MIS, plány a stavebněhistorické průzkumy Carmen (obojí ručně, `portaly.md`) |
| 1700–1990 | průmyslové a technické stavby (Industriální topografie VCPD FA ČVUT) | mlýn, pivovar, cihelna, továrna: datace, majitelé firmy, přestavby, zánik, literatura | `industrial.py "Obec"`, `detail <id>`; jen vybrané stavby, chybět smí |
| 1930–dnes | filmy a seriály natočené u domu (Filmová místa) | scéna, rok, jak vypadala ulice nebo dvůr; hlavně města, u vesnice často nic | filmovamista.cz ručně, hledej obec i čtvrť (`portaly.md`) |
| 1850–1990 | fondy obce a úřadů: archiv obce, MNV, škola, JZD, spolky, firmy | stavební povolení, domovní knihy, konfiskace a přídělové listiny, kroniky, kolektivizace | **co se k obci dochovalo a kde:** `narp.py "Obec"` (Národní archivní portál, všechny archivy). Snímky nejsou, fond si vyžádej v SOkA → `archivni_dotazy.md` |
| 1990–dnes | veřejný rejstřík (ARES): firmy, družstva, společenství vlastníků se sídlem v domě | **datum vzniku SVJ ≈ kdy se prodávaly byty**, bytové družstvo jako vlastník, hospoda a obchod v přízemí; sbírka listin (stanovy, smlouvy) | `rejstrik.py "Část obce" <čp>`, `detail <IČO>`; jen dnes zapsané, zaniklé ručně (`portaly.md`). **Sídlo není doklad vlastnictví ani bydliště** |
| 1650–1900 | místní dějiny s domy: paměti a dějiny města či obce, vlastivědy (**hlavně města a městečka**) | soupis domů po číslech s držiteli a cenami, vytažený z gruntovních knih, staré číslo domu | `kramerius.py knihy <kmen názvu obce>` (podle názvu knihy, ne fulltext), literatura u obce na Wikipedii, německé vsi `heimatbuch.py`; v knize pak hledat čp., staré čp. a jména (`SKILL.md`, fáze 2) |
| vše | literatura, vlastivědy, kroniky obce a školy, noviny | události obce (požáry, války, stavby), staré názvy | Kramerius (`kramerius.py`), ANNO (`anno.py`), Google Books, archive.org (`portaly.md` → Kniha, která není online), SOkA (kroniky bývají online); kde je tištěná kniha nebo noviny i digitalizované v jiné knihovně: Souborný katalog ČR (`portaly.md` → Noviny) |
| 1500–1850 | veduty v archivech (Soupis vedut do roku 1850) | podoba města, zámku, kláštera, kostela, katastrofy | www.veduty.cz v prohlížeči (`portaly.md`), hlavně města; sken patří archivu uložení |
| 1600–1950 | veduty, grafické listy, pohlednice, plány měst (knihovny) | podoba vsi, kostela, zámku, náměstí; staré plány města | `veduty.py "Obec"` (MZK, UK a další přes CDK); veduta není plán, ověř mapou. Mapy malé vsi podle polohy: `veduty.py mapy <šířka> <délka>`; obrázky ručně grafiky.mzk.cz, muzea (`esbirky.py`) |
| 1880–1960 | Fotoateliér Seidel, Český Krumlov (**jen Krumlovsko, Šumava, Pošumaví**) | pohledy na obec a domy, pohlednice; **ateliérové portréty obyvatel se jménem a adresou s čp.** (kniha zakázek) | `seidel.py "Obec"`, `detail <id>`; stejnojmenné obce rozliší pošta v adrese |
| 1850–1945 | Deutsche Digitale Bibliothek: Foto Marburg (památky, kostely, domy), Deutsche Fotothek (pohlednice), univerzitní diapozitivy, architektonická muzea (**německá místa a města, památky**) | podoba kostela, náměstí, domů, ulic; pohlednice měst kolem 1910 | `ddb.py "Obec" "Německý název"`, `detail <id>`; licence u předmětu (PDM, CC0, CC BY-SA ano, NC ne) |
| 1800–1950 | Europeana: sbírky evropských muzeí a knihoven (**rakouská, maďarská, německá muzea, mapy PřF UK**) | podoba obce, kostela, hradu; mapy okresů a okolí | `europeana.py "Obec" "Německý název"` (okolí podle polohy i název), `detail <id>`; potřebuje klíč; licence u předmětu |
| 1880–1945 | Bildarchiv Herder-Institutu Marburg (**německá místa Čech, Moravy a Slezska**, ~800 tis. fotek, negativů, pohlednic, online třetina) | podoba obce, kostela, náměstí před odsunem; foto dokumentace památek | jen ručně uživatel v Bildkatalogu (Claude ho neotevírá), skeny objednat (`portaly.md`); obrázek jen se souhlasem a poplatkem |
| 1895–1945 | pohlednice v obchodech a aukcích (akpool.de, delcampe.net, ansichtskarten-lexikon.de; **i malé vsi, hospody, mlýny**) | že pohled na obec nebo dům existuje, rok odeslání, co je na něm | jen ručně uživatel, český i německý název (`portaly.md`); jen vodítko, obrázek do výstupu ne, koupená pohlednice je vlastní originál |
| 1900–1945 (vydáno po 1950) | Heimatbücher a seznamy domů vysídlených obcí (**jen pohraničí a německé vsi**) | majitelé a obyvatelé domu k 1945, často čp., fotky statků, vzpomínky | `heimatbuch.py "Německý název"` (katalog DNB), brožury vsí a Ortsbetreuer na GenWiki (stránka okresu, uživatel), Heimatbriefe v katalogu SLUB, padlí na denkmalprojekt.org, poválečné soupisy obyvatel přes Archivportal-D (uživatel), kniha přes MVS nebo Sudetendeutsche Bibliothek (`portaly.md`); fotky jen se souhlasem |
| 1850–2000 | zaniklé vsi, samoty, mlýny, dvory a kaple (zanikleobce.cz, **hlavně pohraničí po 1945, mlýny všude**) | co stálo kolem domu a zmizelo, dobové fotky a pohlednice, vzpomínky pamětníků, počty obyvatel a domů | `zanikleobce.py "Obec"` (okruh 3 km), `detail <id>`; příspěvky dobrovolníků, ověř v pramenech; fotky jen se souhlasem autora. Dvojice fotek dřív × dnes z pohraničí má kniha *Zmizelé Sudety* (Antikomplex, 7 vydání; web zmizelesudety.cz zrušen), v knihovnách |
| 1900–1990 | Fortepan (maďarský fotoarchiv, CC BY-SA; **z Česka hlavně Praha, Brno, lázně**) | amatérské a rodinné fotky ulic a domů | ručně fortepan.hu nebo „Fortepan Obec“ v hledání Commons (`portaly.md`); smí do výstupu s citací |
| 1700–1960 | Wikimedia Commons: pohlednice, fotky, rytiny, plány, které nahráli lidé a instituce (**hlavně města, hrady, kostely**) | podoba obce a jednotlivých staveb; u měst sbírky pohlednic (Brück & Sohn) | `commons.py "Obec"`, `detail "<soubor>"`; volná licence, smí do PDF s autorem a licencí |
| 1896–1925 | pohlednice AKON (Rakouská národní knihovna, **celá monarchie, hlavně města, lázně, hrady**) | podoba obce, náměstí, ulic, továren a hotelů kolem roku 1900 | `akon.py "Obec"` (okruh 3 km od středu obce, i německý název), `detail <id>`; obrázek volné dílo, smí do PDF s citací; plný AKON (asi 2× víc) odkazem na mapu |
| 1860–1990 | fotografie, pohlednice, kresby a předměty ve sbírkách muzeí (eSbírky) | podoba domu, ulice, náměstí, slavností; staré negativy Národního a krajských muzeí | `esbirky.py "Obec"`, `detail <id>` (název obce v názvu předmětu); obrázek podle licence předmětu |
| 1764–1880 | vojenská mapování (1. 1764–68, 2. 1836–52, 3. 1876–80) | vzhled vsi a okolí, cesty, mlýny | 3. mapování: topografická sekce 1 : 25 000 v ÚAZK (`cuzk_archiv.py rady`, smí do PDF), orientace `cuzk_archiv.py mapa vm3`; 1. a 2. mapování: Geolab (`geolab.py`, smí do PDF), WMS CENIA jen na orientaci (`portaly.md` → Staré mapy a drobné památky); mapire.eu (jen prohlížení) |

## Městský dům 20. století (činžák, vila, 1890–1990)
Matriky a sčítání do roku 1921 tu skoro nepomohou (dům často stojí až po 1921; sčítací archy z roku 1930 a pozdější
bývají nedostupné – ověř v archivu).
Osvědčené pořadí:
1. **Dnešní adresy domu i sousedů** z RÚIAN: `mista.py okoli "Ulice čp/čo" 80`. Rohový dům má dvě adresy.
   Brno: `brno_encyklopedie.py "Ulice" <číslo>` (heslo domu, osobnosti s bydlištěm, desky); Plzeň a Ostrava
   mají encyklopedii stejně, hledá uživatel (`portaly.md`). Vila 1900–1945: slavnevily.cz (`portaly.md`).
   Místní fotoarchivy („Zmizelá <město>“, mapy dobových fotek měst a spolků): `portaly.md` → Místní fotoarchivy.
2. **Staré plány a letecké snímky stejného výřezu** – kdy na parcele poprvé stojí budova. V Praze IPR (plány 1889, 1909,
   1920, 1938 s čísly popisnými, 1944, ortofota 1938–2006: `ipr_praha.py serie … --zapsat`); jinde `cuzk_archiv.py mapa pk`.
3. **Adresní kniha čp. → ulice a č. or.** (Praha: Orientační kniha Velké Prahy 1936/1937) – jaká orientační čísla dům
   tehdy měl. Bez toho nejde hledat v adresářích.
4. **Adresáře živností** (Obchodní a průmyslový adresář Čech, Moravy a Slezska 1905 – volně v Krameriu NK, hlavně
   firmy ve městech; Adresář Republiky československé 1927–1938, Adresář Prahy 1936, Adressbuch des Protektorates 1939,
   telefonní seznamy 1950; Brno: adresáře města 1779–1946 v PDF, `portaly.md` → Archiv města Brna) – obchody v přízemí, řemeslníci, lékaři. Řazené podle oborů – hlavička stránky řekne obor.
5. **Stavební povolení a soutěže:** Stavitelské listy (rubrika „Kde se bude stavěti?“ – stavebník, pozemek, počet pater),
   inzeráty „zadá práce na stavbu…“ v denících (Právo lidu, Národní listy). Stavebníkem bývá družstvo, stavitel nebo firma.
6. **Ročenky a seznamy členů spolků a zaměstnanců** (s adresami) – bydliště konkrétních lidí po letech; stejná osoba
   ve dvou ročnících s jinou adresou domu = **vodítko** k přečíslování, ne doklad (mohla se přestěhovat).
7. **Družstva:** jubilejní sborníky („Dílo družstevní svépomoci“ 1933), výroční brožury – počty domů, sídlo, fotky.
   Nástupce (lidové / stavební bytové družstvo) může mít archiv stavební dokumentace.
8. **Archiv:** stavební spis (stavební úřad městské části; v Praze odbor výstavby MČ, v AHMP jen torza → `portaly.md` AHMP), pozemková kniha (katastrální úřad), archiv družstva →
   `archivni_dotazy.md`. **Stojící dům má spis na stavebním úřadu, zbořený v archivu města** (tak to výslovně píše
   Archiv města Ostravy, ten má popisy spisů a plánů s adresou v Digitální badatelně, `portaly.md`; jinde podobně, ověř).
   Spis stojícího domu nahlédne vlastník nebo kdo má jeho plnou moc.
9. **Pozůstalost architekta nebo stavitele** (víš-li, kdo dům navrhl: Stavitelské listy, Památkový katalog, spis):
   `narp.py "<příjmení>"` najde jeho fond – často Archiv architektury a stavitelství NTM (výkresy, skici, fotky,
   korespondence). Návrh v pozůstalosti nemusí být postavený, nebo jinak: porovnej s plánem ze spisu a s mapou.
10. **Dokumentace přípojek u vodárny** (kanalizace, vodovod): plán přípojky s rokem bývá doklad přestavby, přístavby
   nebo nového bytu, i když chybí stavební spis. Dostane ji **jen vlastník domu** (nebo s jeho plnou mocí), takže o ni
   požádá on. Praha: PVK, žádost „Poskytnutí kopie z dokumentace přípojky“ na vyjadrovaciportal.cz, jen co
   bylo předáno do archivu PVK (od kdy, neuvádí), zpoplatněno podle ceníku PVK. Jinde se ptej místní vodárny.
   Starší plány stokové sítě a kanalizačních přípojek mívá archiv města (Praha: AHMP, technické fondy).
Většina tisku 1900–1990 je v Krameriu NK **neveřejná, ale v režimu DNNT** – čitelná z domova po přihlášení
(`portaly.md` → DNNT, nástroj `dnnt.py`: hledání, úryvky, hromadné čtení, `adresa` najde i rozdělená slova).
Bez přihlášení vidíš jen úryvky ve vyhledávání.

## Čísla domů – největší past
- Čísla popisná zavedla konskripce 1770–1771 (patent 10. 3. 1770), nový dům dostal další volné číslo. Dnešní
  čp. 12 může být v roce 1800 jiné číslo. **Kdy se přečíslovávalo** (vodítka, kde hledat; rok vždy ověř v obci):
  - **1785–1789 josefínský katastr**: místy nové číslování (Tábor 1785).
  - **1804–1815 první vlna, hlavně města** (konskripční patent 25. 10. 1804): Praha 1805 (každá čtvrť I–IV
    zvlášť, odtud „27/I“), Brno 1806, Tábor 1804. **Vsi** většinou drží řadu z 1770–71, ale přečíslovat se mohly.
  - **Kolem sčítání 1869–1910**: zákon o sčítání z 1869 ukládal před každým sčítáním (1869, 1880, 1890, 1900,
    1910) číslování obce zkontrolovat a doplnit, místní přečíslování proto hledej hlavně v těchto letech
    (Tábor 1880, Varnsdorf 1870 po povýšení na město). Usnesení o přečíslování se někdy neprovedlo (Pardubice 1880).
  - **Pozemkové knihy** (zákony 1871/1874, zakládány obec po obci do 80. let 19. stol.) čp. ustálily. Pozemková
    kniha a katastr znají jen čp., nikdy čísla po ulicích, takže jsou nejlepší kotvou.
  - **Od 1961 se čísluje za osadu / část obce** (vyhl. 97/1961, dřív zpravidla za celou obec): stejné čp. může
    být v jedné obci dvakrát, v různých osadách. Kde dřív běžela jedna řada za obec, mohlo se přečíslovat; zánik
    nebo vznik části obce přečíslování vynutí (České Budějovice 1970: sedm nových řad čp. pro části 1–7 včetně
    připojených vsí, 1978–79 sjednocení). Starší čp. pak bývá jen v archivu obce (SOkA, fond MNV).
- **Pasti, které vypadají jako stejný nebo jiný dům:**
  - Čp. zbořeného domu směla obec dát novému domu **až do 1. 7. 2010** (od novely 227/2009 zakázáno). Stejné čp.
    v různých letech může být jiný dům, i na jiném místě. Ověř přes parcelu.
  - Sloučené domy nesly víc čísel naráz (zákon 266/1920, dodnes Brno), rozdělený grunt má dvě čísla.
  - Židovské domy měly do 70. let 19. stol. vlastní řadu římskými čísly (Turnov do 1875, místy déle):
    „II“ není čp. 2.
  - Evidenční čísla (od 1961, chaty a dočasné stavby) jsou samostatná řada: čp. 5 a ev. č. 5 jsou dva domy.
  - **Číslo v hlavičce gruntovní knihy** bývá dopsané později, někdy staré i nové naráz (ve městě 1755 staré
    „N. 520“ i nové „N. 412“). Nedokládá, že dům to číslo měl v roce zápisu; číslo k roku ber z matriky nebo soupisu té doby.
  - **Římská číslice u čp.** = část obce nebo předměstí („288-IV“). Změní se i bez změny domu a písaři ji pletli:
    jedno čp. v matrikách 1900–1931 střídavě „IV“ a „II“ (IV převažuje do 1922, II od 1925), pak při vzniku
    nové části obce 1980 úplně jiné čp. Stejné číslo s jinou číslicí ztotožni přes osoby a dobu, jiné číslo se
    stejnou číslicí je jiný dům.
- **Orientační čísla** (podle ulic, patent z 23. 3. 1857; Brno 1867, Praha 60. léta, České Budějovice 1875)
  **nejsou přečíslování**: čp. platí dál a v matrikách i pozemkové knize se dům hledá podle čp. Adresa „ulice
  č.“ ze starého tisku je orientační číslo, ne čp.; v polovině 20. stol. se jim říkalo i „nová čísla“.
- **Stejná osoba pod dvěma čísly je jen vodítko.** Mohla se přestěhovat, mít dva domy nebo provozovny, starý údaj
  se mohl opisovat dál, nebo jde o jmenovce. Přečíslování dolož něčím, co se týká domu, ne osoby: srovnávací
  seznam čísel, vyhláška obce s datem, tentýž dům nebo parcela na mapě či v pozemkové knize pod oběma čísly,
  nebo totéž posunutí u **několika** sousedních domů naráz. Dokud to nemáš, zapiš obě možnosti (přečíslování ×
  přestěhování). Adresáře a OCR opisující tentýž zdroj nejsou dva nezávislé doklady.
- **Matriky v roce přečíslování:** farář někdy chvíli psal u domu obě čísla („starý 12 / nový 31“), pak už jen nová
  (Zruč nad Sázavou 1813, narození únor–říjen). To je doklad o domu, ne o osobě: projdi knihy v roce přečíslování
  a vypiš všechny dvojice, vznikne převodní tabulka.
- **Mapa a matrika v jiné řadě** (zkušenost ze Slezska): číslo domu na mapě stabilního katastru může být z jiné řady
  než čísla v matrikách a ve sčítání až do 20. století. Sčítací arch 1921 tam má v hlavičce dvě řady
  („Konskriptions- (alte) Nr.“ a „Orientierungs- (neue) Nr.“) – než v něm dům hledáš, zjisti, kterou z nich jsou
  domy seřazené. Vytesané číslo v nadpraží může být z kterékoli řady; kámen pak datuje doba, kdy to číslo platilo.
- **Jak přečíslování poznat** (od nejlevnějšího):
  - **Hromadná změna v matrikách:** v jednom roce „se přestěhuje“ víc rodin naráz a pořadí sousedů zůstane =
    přečíslování; mění-li číslo jen jedna rodina, je to spíš stěhování. Dvě nezávislé rodiny posunuté podle
    stejného pravidla (o konstantu, jeden konec vsi) přečíslování potvrdí.
  - **Počet domů proti nejvyššímu čp.:** počty domů ze sčítání (ČSÚ od 1869, Sommer 1833–49, Schaller 1785–91;
    Slezsko: Kneifl, *Topographie des k. k. Antheils von Schlesien* 1804–05, a Ens, *Das Oppaland* 1835–37, u Ense
    i počet kamenných a dřevěných domů – obojí v MDZ/BSB) proti nejvyššímu čp. v matrice; skok bez výstavby nebo čp.
    vysoko nad počtem domů = podezření. Jen vodítko.
    Topografie jsou řazené po panstvích: ves rozdělená mezi dvě vrchnosti bývá pod jedním panstvím s poznámkou
    „davon N nach …“, nebo pod každým jen se svým dílem. Než počet použiješ, projdi celý svazek (OCR v BSB).
  - **Kotva na mapě:** čp. z indikační skicy (držitel jménem nebo „N° X“) → stavební parcela → dnešní parcela
    (`mapa pk`, RÚIAN). Dvě kotvy se stejným posunem převod potvrdí. Jména na skice bývají psaná šikmo podél
    parcel: výřez nejdřív otoč vodorovně (`magick vyrez.jpg -rotate -47 -trim otoceny.jpg`), teprve pak čti.
  - **Sčítání po domech** (1869 × 1880 …): posun celé řady čp.; pražské sčítání 1869 má čp. i orientační číslo.
  - **Převodní seznamy** (staré → nové čp.) bývají jen v SOkA (archiv obce, MNV, ONV) a u katastrálního úřadu:
    dotaz e-mailem, online zřídka.
- Do `cisla` u domu zapiš všechna čísla s roky a **doklad** (klíč zápisu); převod jen z heuristiky je `prob`.
- Nový dům na parcele starého (vyhořel, rozdělení gruntu) dostává často nové číslo. Rozdělený grunt má dvě čísla.
- Do ztotožnění starého a nového čísla je všechno starší `prob`, s poznámkou proč.
- **Města: orientační čísla se měnila** (i ve 20. století, celé ulice najednou) a rohové domy mají dvě adresy.
  Nejdřív sestav **tabulku adres domu v čase** (čp., všechna č. or. a ulice, rok změny) a zapiš ji do `cisla` domu
  i do `STAV.md`. Každý nález s adresou („Dlouhá 38“, 1946) převeď podle **data** přes tuto tabulku: stejná
  adresa v jiném roce může být jiný dům (sousední nebo naproti přes ulici). Rok přečíslování hledej „kotvou“ – osobou
  nebo firmou, která má v jednom roce starou a v dalším novou adresu – a potvrď ho jako výš (vyhláška, celá ulice
  posunutá naráz, čp. beze změny). Údaj s adresou bez čp. a mimo ověřené období je `prob`.

## Vlastníci po roce 1950 – díra v evidenci
Zdroj: ČÚZK, Historie pozemkových evidencí (cuzk.gov.cz → Katastr nemovitostí → O katastru).
- **1951–1964 se vlastnictví nikde úplně nevedlo.** Od 1. 1. 1951 (občanský zákoník 141/1950 Sb.) vlastnictví
  přecházelo už samotnou smlouvou, rozhodnutím soudu nebo úřadu, zápis do pozemkové knihy nebyl potřeba. Jednotná
  evidence půdy (od 1956) zapisovala, **kdo půdu užívá, ne kdo ji vlastní** (JZD, státní statek).
- Od 1. 4. 1964 evidence nemovitostí: převod platil po registraci smlouvy státním notářstvím. Vlastníky do ní
  doplňovali postupně až do 1988, údaje jsou často neúplné. Od 1993 katastr nemovitostí.
- **Poslední zápis v pozemkové knize neznamená, že dům dál patřil témuž člověku.** Prodej, dědictví nebo
  konfiskace po 1950 v knize být nemusí. U držitele z knihy piš „podle pozemkové knihy (poslední zápis <rok>)“,
  ne „vlastnil do …“. Další řádek v `drzitele` dej až podle dokladu.
- Doklady za 1951–1992: smlouvy a usnesení o dědictví u majitelů (zeptej se jich, `pametnici.md`), sbírka listin
  a list vlastnictví evidence nemovitostí (katastrální pracoviště), spisy státního notářství a národního výboru
  (SOkA). Které fondy obce (MNV, JZD) se dochovaly, vypíše `narp.py "Obec"`; co v nich je, ověř dotazem →
  `archivni_dotazy.md`. Nic z toho není online.
- **Kopie z pozemkové knihy a sbírky listin** vydá katastrální úřad jen po ověření totožnosti: osobně, datovou schránkou
  (fyzická osoba ji má zdarma) nebo s úředně ověřeným podpisem; do knih se nahlížet nedá. Sazebník ČÚZK: kopie
  z pozemkové knihy 50 Kč za stranu A4. Prostým e-mailem se jen předem zeptej, zda knihy nejsou předané do archivu
  (SOA/SOkA). Proč: žádost obyčejným e-mailem úřad nevyřídí a uživatel zbytečně čeká.
- Od 1990 pomůže veřejný rejstřík: `rejstrik.py "Část obce" <čp>`. Společenství vlastníků jednotek (SVJ) vzniklo,
  až když se dům rozdělil na byty jako jednotky a ty měly víc vlastníků (do 2013 ze zákona při 5 jednotkách a 3
  vlastnících, od 2014 zápisem). Datum vzniku v `detail <IČO>` („Datum vzniku společenství“) je tedy **zhruba doba
  prodeje bytů**, ne den rozdělení domu. Bytové družstvo v domě bývá vlastníkem domu. Kdo vlastní dnes, řekne list
  vlastnictví.

## Konfiskace a příděly 1945–1952
Týká se hlavně pohraničí a domů, kde do 1945 žili Němci (také Maďaři a lidé označení za zrádce). Dekrety 1945
majetek zkonfiskovaly a stát ho přidělil novým obyvatelům. Úřady se dělily podle druhu majetku:
- **Dům, živnost, firma, rodinný domek, nábytek:** Osidlovací úřad a Fond národní obnovy (FNO, dekret 108/1945),
  oblastní úřadovny (Plzeň, Karlovy Vary, České Budějovice, Teplice, Pardubice, Opava, Olomouc, Trutnov…) a místní
  správy národního majetku. Ve fondech spisy o konfiskaci a přídělu, odhady, prodejní spisy; v Plzni i zvláštní
  řada přídělů rodinných domků.
- **Statek a zemědělská půda:** Národní pozemkový fond (NPF, dekrety 12 a 28/1945) a okresní osidlovací komise
  ministerstva zemědělství. Ve fondech přídělové spisy (žádost, přídělová listina, výměra, budovy).
- Najdi je: `narp.py "Osidlovací"`, `narp.py "Fond národní obnovy"`, `narp.py "Národní pozemkový fond"` a vyber
  úřadovnu, pod kterou obec patřila (podle okresu). `detail <id>` řekne přístupnost a inventáře. Malé okresní fondy
  bývají nezpracované, ptej se v archivu. Úřadovna OsÚ a FNO pro Liberecko, Ústecko a Brno v NARP chybí (11/2026; NPF má pobočku Teplice a Brno):
  pak MNV a ONV, které konfiskaci a příděl taky řešily (`narp.py "Obec"` → „Místní národní výbor …“ od 1945),
  a osidlovací komise okresu (Rumburk, Děčín, Kaplice…). Stejnojmenné obce mají MNV v různých archivech (Levín 3×).
- **Konfiskace proběhla ze zákona** (dekret 108/1945, u zemědělského majetku 12/1945), spis o ní vznikat nemusel.
  Výjimka: kdo prokázal věrnost republice (antifašisté). Otázka proto nezní „byl dům konfiskován?“, ale „komu ho
  stát přidělil, svěřil do národní správy nebo prodal, a kdy“. Že dům chybí ve výčtu konfiskací nebo přídělů
  v popisu složky MNV, nedokazuje ani jedno (`metodika.md` → Nepřítomnost). Rozhodne pozemková kniha a spisy.
- Nic z toho není online. Spis si vyžádej podle obce a čísla domu, nejlépe se jménem posledního německého
  majitele → `archivni_dotazy.md`. Příděl bývá zapsaný i v pozemkové knize (vklad pro přídělce).
- Jméno posledního německého majitele často dá Heimatbuch obce: seznam domů s čp. a majiteli k 1945
  (`heimatbuch.py "Německý název"`, řádky s ⌂).
- **Dům přestavěný na chalupu:** národní výbor (MNV nebo ONV) vydal rozhodnutí o změně užívání stavby na rekreační
  podle stavebního zákona (1958, od 1976 zákon 50/1976 Sb.). Bývá v něm staré čp., stáří a popis domu. Zeptej se na ně
  majitele, nejen na kupní smlouvu; když ho nemá, je ve stavebním spisu (stavební úřad) nebo ve fondu ONV či MNV v SOkA.
- **Kdy a kterým transportem rodina odjela (1946):** jmenné seznamy transportů VÚA → `portaly.md` → Odsun 1946.
- **Citlivé:** odsun a konfiskace se týkají rodin, které možná dosud žijí ve vsi nebo v Německu → `soukromi.md`.

## Gruntovní knihy – jak na ně
1. Zjisti **panství**, ke kterému ves (nebo dům!) patřila před 1848. Ves mohla patřit pod dvě panství (část domů
   jednomu, část druhému). Panství najdeš ve vlastivědě, v Sedláčkově Místopisném slovníku nebo v hlavičce matrik.
2. Fond „Velkostatek <panství>“ v příslušném SOA → inventář → gruntovní knihy pro danou ves (podle let).
   SOA Třeboň: na portálu strom fondů „Pozemkové knihy“ → archiv → fond velkostatku; totéž urbáře, vrchnostenská
   registra, kroniky. Portál smí uživatel jen prohlížet (`podminky.md`), ty radíš, kde hledat.
   MZA Brno (jižní Morava, Vysočina): gruntovní a pozemkové knihy jsou v **ARON MZA** (www.mza.cz/aron), ne v Acta
   Publica (ta má jen matriky). Postup v `portaly.md`, oddíl MZA.
3. Zápis o gruntu: „grunt N. N. … prodán … za … kop / zlatých“, splátky (vejrunky, německy „Wehrung/Wöhrung“ – v kurentu se plete s „Wohnung“ i „Waisen“, rozhoduje „-ehr-/-öhr-“), výměnek pro rodiče, podíly
   sourozenců. Postupně ho čti od posledního držitele zpátky. U každé změny držitele vznikne řádek v `drzitele`.
4. **Vrchnostenský dům** (myslivna, fara, dvůr, mlýn, hospoda, zámek) v poddanské gruntovní knize často není (kniha
   začne až čp. 2) a v tereziánském katastru chybí v rustikálu. Hledej ho pod vrchností: dominikál, fase vrchnosti
   a farářů, josefinský katastr „Der Obrigkeit“ (bez čísla domu), urbáře, účty velkostatku. Chybějící dům v poddanské
   knize ještě neznamená, že nestál.
   Po zavedení pozemkových knih (od ~1870) je panský majetek (velkostatek, dvůr, myslivna) zapsaný v **zemských
   deskách**, ne v pozemkové knize obce (Čechy: Národní archiv, Morava: MZA). Parcely se ale mezi deskami a knihou obce
   převáděly, takže panský dům nebo jeho pozemek může být i ve vložce obce. Hledej v obou. Železniční domek bývá
   v železniční knize.
5. Online nejsou všechny. Co není, zapiš do `archivni_dotazy.md` (fond, signatura, roky) a navrhni návštěvu badatelny.
   Ve kterém archivu fond velkostatku leží a jak se přesně jmenuje: `narp.py "Velkostatek <panství>"`.

## Stabilní katastr (Archiv ČÚZK, `cuzk_archiv.py`)
Archiv ČÚZK je na https://ags.cuzk.gov.cz/archiv/ (staré archivnimapy.cuzk.cz už neexistuje). Nástroj ho čte bez prohlížeče.
1. `python3 -I tools/cuzk_archiv.py listy "Osada čp"` → katastrální obec v době stabilního katastru (**malá ves bývá součástí
   katastru sousední obce**) a předpony rastrů originální mapy, otisku, evidenční mapy, skici a výkazu ploch
   (souhrn kultur celého katastru 1845 a 1948, ne po parcelách: jen kontext obce).
2. `cuzk_archiv.py prehled stable <om_SIGN_INV> pracovni/katastr/prehled.jpg` → všechny listy v jednom náhledu
   (pod každým id) → najdi ves, pak výřez ve velkém (`export stable <id> … x0,y0,x1,y1 5000`, podíly 0–1 jako u
   `vyrez.py`). Jednotlivé listy: `rastry stable <om_SIGN_INV>` a `export stable <id> list.jpg 0,0,1,1 1500`.
3. Mladší mapy k místu: `cuzk_archiv.py rady "Osada čp"` – otisky katastrálních map (města 1 : 1000, 1. pol.
   20. stol.: dům i číslo parcely v době, kdy stál), mapa evidence nemovitostí, Státní mapa 1 : 5000 ve více vydáních,
   **III. vojenské mapování**: topografická sekce 1 : 25 000 (`D1_21__…`, originál 1876–80 i pozdější vydání do 1953)
   a speciální mapa 1 : 75 000 (`D1_22__…`, ~20 vydání 1875–1952); **topografická mapa S-1952** 1 : 10 000 a 1 : 25 000
   (`D7_…`, 50.–60. léta, budovy vidět). Vypíše id rastrů pro `export nonstable <id>`.
   Čísla popisná v nich zpravidla nejsou, jen parcely. Listy vojenských map nejsou georeferencované: okolní názvy
   ukáže `cuzk_archiv.py mapa vm3 "Osada čp" vm3.jpg 1000 1000` (speciální mapa CENIA, jen ke čtení), ves na listu
   najdi `prehled`/`export` po částech (podíly 0–1). Sekce je mapa celé vsi s budovami, cestami a mlýny kolem 1880,
   **do PDF smí z ÚAZK** s citací „Ústřední archiv zeměměřictví a katastru, sign. D1/21, sekce 4453/4“.
- **Originální mapa** (om) je nejcennější: zeměměřiči do ní **dokreslovali změny při reambulaci 1869–1882 (změny
  červeně)**. Nová stavba nebo rozdělení parcely je tam i s číslem. Rok reambulace vypíše `listy`.
  **Barvy čísel (originální mapa i císařský otisk):** pozemkové parcely červeně, stavební černě – od mapování, i nové
  stavební z reambulace. **Červené číslo tedy reambulaci neznamená.** Z reambulace jsou zlomky (106/1), nová vysoká
  čísla a přeškrtnutá čísla (zrušená parcela), rumělkové čáry a dvě čárky přes zrušenou hranici. Číslo stavební parcely
  vyšší než ostatní ve vsi = zpravidla pozdější dům (čísla šla od nejstarších).
  **Budovy:** růžová = nespalná (zpravidla zděná), žlutá = spalná (dřevo, došky), stav při mapování; tmavě karmínová =
  kostel a významné (veřejné, panské) budovy. Červené šrafy na originální mapě = zděná budova zakreslená nebo ověřená
  při reambulaci. **Hustota šraf ani výplň stáří neurčí** – husté šrafy přes výplň mají budovy stojící už při mapování
  (myslivna, kostel) i novostavby (Lniště 74, 75 na zahradě z roku 1827); šrafy přes budovu, která byla
  na otisku žlutá, = nejspíš dřevěná stavba nahrazená zděnou. **Rozhoduje jen srovnání se stejným výřezem císařského
  otisku** (`export stable <id> … x0,y0,x1,y1`): co je na otisku, stálo při mapování; co tam není, nepiš „dům tu stál
  už v roce [mapování]“, ale „budova je do mapy dokreslená při opravě v roce [reambulace]“.
  **Kultury a značky** (louka, pastvina, zahrada, les, kaple, kříž, hřbitov, mlýn…): legenda `legenda-katastru.md`
  s obrázkem; barvu porovnej s obrázkem, neurčuj ji podle paměti.
- **Císařský otisk** (cio, barevný, 1824–43) = podoba vsi při mapování. Budovy nespalné růžově, spalné žlutě,
  v budovách **čísla stavebních parcel, ne čísla popisná** (Lniště, Hlína, Nežetice). U části listů barvy a čísla chybí.
- **Evidenční mapa** (sign. B2/a/14C, služba `nonstable`, vzor vypíše `listy`, když je naskenovaná) = pokračování
  originálu: od roku 1883 se změny kreslily sem, často až do 20.–30. let 20. století. Ukáže ves i za prvorepublikových
  majitelů (nové domy, dělení parcel). Doplňky mají data přímo na listu, poslední datum ověř tam. V některých
  k. ú. se pozdější změny kreslily i do originální mapy – i tam rozhoduje datum na listu, ne rok reambulace.
- **Indikační skica** (služba `skici`, předpona S0X) = pracovní mapa se jmény držitelů a změnami. Je v aplikaci ČÚZK,
  ale **patří Národnímu archivu (Čechy) nebo MZA (Morava) – na snímcích je vodoznak „NA + ZA“**. **Barvy čísel se mezi
  skicami liší** (často červeně číslo popisné „N. 1“ a černě stavební parcela, jinde naopak; originální mapa a otisk čísla
  popisná nemají). Které je které, urči na každé skice znovu: číslo shodné se stavební parcelou originální mapy je parcela,
  druhé čp. Při záměně čteš celou ves obráceně. Čp. tří sousedních domů porovnej s dnešními (`mapa pk` s adresními body,
  níže): jiná čísla v jiném sledu = dům byl přečíslován. Čti z ní (čísla domů, držitelé), ale výřez nepřikládej do e-mailu, PDF ani
  na web bez souhlasu archivu (`podminky.md`). Přikládej originální mapu nebo pozemkový katastr.
  **Držitel** bývá jménem i číslem („Brabetz … N 11“, Lniště 1827), na vsi i ve městě ale často **jen číslem:
  „N° 22“ = patří majiteli domu čp. 22** (Zruč nad Sázavou 1838 celé náměstí bez jmen). Jméno pak dá písemný operát
  (parcelní protokol), nebo matriky a gruntovní kniha podle čp. **Číslo bez „N°“ (N., N) je zpravidla číslo parcely**,
  ne čp.: pozemková parcela 29 může ležet vedle „N° 29“ a zahrady 22–18 za domy čp. 76–80 (Zruč) vypadají jako „patří
  čp. 22“. Výjimka: na původní skice dokreslené při reambulaci jsou u polí holá **černá** jedno- a dvoumístná čísla
  domů majitelů, kde pozemkové parcely mají čísla čtyřmístná (Lniště: „28“ u pole, čp. 28 roku 1827 ještě nebylo).
  Číslo domu majitele z jiné obce mívá připsanou obec.
- **Pozemkový katastr** (`mapa pk "Osada čp" výstup.jpg`) je georeferencovaný v S-JTSK: sedí na dnešní mapu, takže
  přes RÚIAN budovy jde ztotožnit starou parcelu s dnešním domem, zpravidla do pár metrů. (Posun 60–100 m k SV, který
  tu dřív stál, byl chybou nástroje: výřez se zadával ve WGS 84 a server ho do S-JTSK převedl bez transformace datumu.
  Výřezy z verzí do 0.4.0 proto nemají dům uprostřed.) `mista.py parcely "Osada čp"` vypíše dnešní stavební parcely
  kolem domu s odstupem v metrech, podle jejich čísel dům na mapě najdeš. `mapa pk` navíc vypíše a zakreslí dnešní
  adresní body RÚIAN (`…_adresy.jpg`): na které staré stavební parcele dnešní čp. stojí. **Dům na staré mapě takhle
  vždy ztotožni, než napíšeš, kde stojí** – ne podle čísla parcely nalezeného na skice nebo otisku (stejné číslo může
  mít pozemková parcela jinde ve vsi). Čísla stavebních parcel se často drží od stabilního katastru dodnes. Spojené
  vrstvy `originalni_mapy` a `cisarske_otisky` malé obce ani města (Olomouc) často nepokrývají: bílý obrázek nástroj
  neuloží, vypíše listy a postup `rastry` → `prehled` → `export`.
  Dům na mapě pro čtenáře označ elipsou, a to na všech mapách stejně: `elipsa.py <čistá mapa.jpg> <klíč> cx,cy,a,b,úhel`
  (pixely mapy, elipsa přes celou parcelu, čistou mapu nech v `pracovni/mapy/`), příkaz s čísly do `poznamka` v `mapy.json`.
  U map z `mapa` a `ortofota.py` (S-JTSK, `vyrez` v `mapy.json`) místo čísel `--parcela "st. 12"`: tvar dnešní parcely
  vezme z katastru (WFS ČÚZK), od oka odhadnutá elipsa končí ve dvoře nebo zasáhne souseda. Do popisu mapy
  „Dům je v modré elipse.“
- **Ortofoto z 50. let** (CENIA, většinou 1952–54): `mapa cenia50 "Osada čp" výstup.jpg` – stejný výřez a čísla domů
  jako u PK, rok snímku a citaci vypíše. Pod CC BY, **smí do PDF i na web** s celou citací. Porovnání PK × ortofoto
  ukáže, co z dvora stálo po válce.
- **Reliéf terénu z laserového skenování** (DMR 5G, ČÚZK 2009–2013): `mapa relief "Osada čp" výstup.jpg 250` –
  stínovaný terén bez stromů a domů, stejný výřez a čísla domů jako u PK. Ukáže, co na mapách ani ortofotu není:
  základy zbořených stavení, zaniklé úvozové cesty, meze a plužiny, hráze vypuštěných rybníků, haldy, i pod lesem.
  Porovnej s PK a stabilním katastrem: stopa, která sedí na zaniklou stavbu nebo cestu ze staré mapy, je nález.
  Světlo je od severozápadu, hrany ve stejném směru zmizí. CC BY 4.0, **smí do PDF i na web** („ČÚZK, DMR 5G“).
- **Letecké měřické snímky** (armáda, 30.–60. léta): `cuzk_archiv.py lms "Osada čp" --nahled` vypíše ročníky nad domem
  (třeba 1949, 1952, 1957, 1961) a z každého uloží pracovní náhled do `pracovni/lms/`. Prohlédni je sám, uživatel
  aplikaci Archiv ČÚZK (`?start=lms`) potřebuje jen na detail. Některý ročník ukáže jiné místo nebo jen okraj filmu:
  takový vynech a neber ho jako doklad, že tam nic nestálo. Co hledat:
  kdy přibyla nebo zmizela stavba ve dvoře, sady, a hlavně **kolektivizaci** – úzké pásy polí soukromníků proti
  velkým lánům JZD o pár let později. Ročníky jsou usazené jen přibližně, proti sobě se posouvají o desítky až stovky
  metrů: porovnávej podle návsi a cest, ne podle souřadnic. Do textu napiš, co je na snímku vidět, s citací
  „Letecký měřický snímek <rok>, VGHMÚř Dobruška © MO ČR, Archiv ČÚZK“. **Výřez nepřikládej** (soubor je placený
  a jen pro vlastní potřebu, `podminky.md`). Obrázek z 50. let do výstupu vezmi z ortofota CENIA (výše).
- **Ortofota po letech od 1998** (změny domu v posledních desetiletích: přístavby, zbořené stodoly, nové domy):
  `ortofota.py serie "Osada čp" 100 --zapsat dum` stáhne všechny ročníky archivu ČÚZK nad domem (každý rok se snímkovala
  jen část republiky, u domu bývá ~10 ročníků, do 2001 černobílé) se stejným výřezem a zapíše je do `mapy.json`
  (web je prolíná, „ČÚZK, rok“, CC BY 4.0, smí do PDF). Kraje Jihočeský, Plzeňský, Jihomoravský a Zlínský přidají
  ročníky, které ČÚZK u domu nemá (Jihomoravský okresy od 1996) – **jen ke čtení**, licence krajů není zveřejněná.
  Do textu napiš, co se mezi ročníky změnilo („mezi 2004 a 2007 zmizela stodola ve dvoře“), s citací snímků.
- Ulož výřez se vsí a s domem do `dokumenty/`, pak `vyrez.py` a `data/mapy.json` (zdroj „ČÚZK, Archiv ČÚZK,
  <mapa, signatura, list>“, url = odkaz na list, který vypíše `cuzk_archiv.py export`). Na stránce domu se ukáže
  v galerii, porovnání viz `web.md`.
- Mapy ÚAZK (stabilní katastr, císařské otisky) se smí zveřejnit bez souhlasu a poplatku s citací „Ústřední archiv
  zeměměřictví a katastru“. Indikační skici a archivní letecké snímky ne – viz `podminky.md`. U map z jiných zdrojů
  vždy uveď zdroj. Na neveřejném webu to stačí.

## Sčítání lidu
- Archy jsou **po domech**: hlavička s číslem domu, pak všichni obyvatelé (i výměnkáři, čeledíni, podruzi).
- Na digi.ceskearchivy.cz má každá obec a rok svazek. Číslo snímku domu najdeš listováním (archy jdou podle čp.).
  Portál snímky jen ukazuje, kopírovat je podmínky nedovolují: čte uživatel, ty radíš (`podminky.md`). Na ostatních
  portálech stahuj nástrojem nebo snímek uloží uživatel podle `portaly.md`.
- Sčítání 1857–1880 nemusí být pro každý soudní okres online, 1890–1921 obvykle ano.
- **Brno** (město, předměstí, připojené obce) má vlastní sčítání v Archivu města Brna s rejstříkem jmen po domech:
  `brno_scitani.py dum "Ulice" <číslo>`, `osoby …` (`portaly.md` → Archiv města Brna). 1910 jen v badatelně.
- **Ostrava:** sčítání je podle tehdejšího politického okresu, ne podle dnešního města. Archiv města Ostravy má jen
  1900, 1910 a 1921 obcí okresu Moravská Ostrava (Moravská Ostrava, Přívoz, Vítkovice, Mariánské Hory, Zábřeh,
  Hrabová…); před 1900 SOkA Frýdek-Místek, Slezská Ostrava 1921 SOkA Frýdek-Místek, Svinov SOkA Nový Jičín. Digitalizované
  operáty jsou v Digitální badatelně ZA Opava (`portaly.md`), 1930 a mladší Národní archiv.
- **Údaje o domě a obyvatelé bývají na různých snímcích.** 1910: titulní list s vlastníkem domu, na dalším snímku
  osoby; 1921: sběrný arch domovní → prázdný list → sčítací arch. **Vždy stáhni i 1–3 následující snímky.**
  1857: cizí (čeleď, učni, tovaryši z jiných obcí) bývají jen v souhrnné tabulce cizích (Fremden-Tabelle) za souhrny
  obce, ne na archu domu.
  Vlastníka domu uvádí až 1910 a 1921; v 1890/1900 je „majitel bytu“ = hlava domácnosti, ne vlastník domu.
- Ze sčítání vznikne: událost domu („1890: v domě 9 osob, hospodář Jan Novák, rolník…“), obyvatelé s `r` a podklad
  pro hledání v matrikách (roky narození).

## Matriky podle čísla domu
- Farnost obce před 1918, když ji archivní portál neukáže: mapa farních hranic Čech, Moravy a Slezska od F. Gundackera
  (PDF zdarma: felixgundacker.at → Download → Pfarrgrenzen in Tschechien vor 1918; jen k určení fary, do výstupu ne).
- Od 1784 je u každého zápisu číslo domu. V knize hledej **všechny** zápisy z daného čísla (křty, sňatky, úmrtí).
  Tak poznáš, které rodiny v domě žily a kdy se střídaly (přiženění, prodej).
- Rejstříky jsou podle jmen. U domu proto nejdřív získej jména ze sčítání nebo z gruntovní knihy, pak teprve rejstřík.
- Pomocníkům dej konkrétní knihu, rozsah snímků a číslo domu: „vypiš všechny zápisy z Horní Lhoty čp. 12“.
- Malý domek (domkář, bez polí) v gruntovních knihách panství často není. Začni matrikami podle čísla domu.
  Pak rejstřík knih smluv: některé jsou řazené podle čísla domu, jinak podle jmen. Jména z matrik můžou patřit
  nájemníkům, ne majitelům.

## Obec
- Literatura: vlastivědy okresu, dějiny panství (např. „Geschichte der Herrschaft …“), Sedláček (Hrady, zámky a tvrze;
  Místopisný slovník), Profous (Místní jména v Čechách – původ názvu), Statistický lexikon obcí (počty domů a obyvatel).
  Německé vsi: Heimatbücher, Ortschroniken a Heimatkunde okresu (`heimatbuch.py "Německý název"`, i název okresu;
  starší vydání bývají volně na archive.org, `portaly.md` → Kniha, která není online).
- Do `OBEC_UDALOSTI` se stavem `lit` a `zdroj` (kniha, strana). Údaj z literatury, který jde ověřit v prameni,
  ověř a změň na `doc`.
- Kroniky obce a školy: bývají digitalizované u SOkA (na stejných portálech jako matriky). Čti zápisy o požárech,
  válkách, elektrifikaci a stavbách, často jsou tam i jména a čísla domů.
- Noviny: požáry, dražby („exekuční dražba usedlosti čp. …“), soudní zprávy, převody domů 1900–1938 (`portaly.md` →
  Převody domů v německých novinách).

## Lidé
- Pamětníci a majitelé: kdy a od koho dům koupili, přestavby, staré fotky. Zapiš do `pametnici.md`, stav `fam`.
- Domovní dokumenty (kupní smlouvy, stavební povolení, plány) přečti celé, bývají nejcennější.
