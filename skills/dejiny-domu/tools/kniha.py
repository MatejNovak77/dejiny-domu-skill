"""Kniha, která není online: kde ji půjčit a jestli je její obsah (seznam kapitol) k nahlédnutí.

Použití:
  kniha.py "<název knihy>" ["<autor>"]
Knihovny.cz (souborný katalog českých knihoven, API): rok | název | autor | místo vydání | knihovny, které ji mají.
Katalog DNB (Německá národní knihovna): rok | název | odkaz, a „obsah PDF“, když DNB naskenovala obsah knihy
(jen u části titulů, hlavně novějších). Z obsahu poznáš, jestli kniha má kapitolu o obci nebo domech
a na kterých stranách: uživatel pak objedná kopii jen těch stran.
Knihovny.cz chtějí 30 s mezi dotazy (robots.txt): nástroj čeká sám, ptej se jen na knihy, které opravdu potřebuješ."""
import json, os, sys, urllib.error, urllib.parse, urllib.request
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I nepřidá složku skriptu sama
import slusne; slusne.instaluj()   # společný limit rychlosti (slusne.py)
import heimatbuch

KNIHOVNY_API = "https://www.knihovny.cz/api/v1/search"
KNIHOVNY_ZAZNAM = "https://www.knihovny.cz/Record/"
POLE = ("id", "title", "authors", "publicationDates", "placesOfPublication", "dedupIds")
NEJVIC = 20
DNB_NEJVIC = 5
SOUBORNY_KATALOG = "caslin"   # Souborný katalog ČR: záznam bez knihovny, kde kniha fyzicky je
BEZ_KNIHOVNY = "jen Souborný katalog ČR (aleph.nkp.cz ukáže knihovny)"


def knihovny_dotaz(nazev):
    parametry = [("lookfor", nazev), ("type", "Title"), ("limit", NEJVIC)] + [("field[]", p) for p in POLE]
    return f"{KNIHOVNY_API}?{urllib.parse.urlencode(parametry)}"


def autori(zaznam):
    a = zaznam.get("authors") or {}
    jmena = []
    for role in ("primary", "secondary", "corporate"):
        jmena += list(a.get(role) or [])   # slovník {jméno: role} nebo prázdný seznam
    return ", ".join(jmena)


def knihovny_zaznamu(zaznam):
    """Kódy knihoven ze sloučených záznamů (vkol.SVK01-… → vkol), bez souborného katalogu."""
    kody = []
    for i in zaznam.get("dedupIds") or [zaznam.get("id", "")]:
        kod = i.split(".", 1)[0]
        if kod and kod != SOUBORNY_KATALOG and kod not in kody:
            kody.append(kod)
    return kody


def radek_knihovny(z):
    rok = ", ".join(z.get("publicationDates") or []) or "?"
    misto = " ".join(z.get("placesOfPublication") or []).rstrip(" :")
    return " | ".join([rok, z.get("title", ""), autori(z), misto,
                       "knihovny: " + (", ".join(knihovny_zaznamu(z)) or BEZ_KNIHOVNY),
                       KNIHOVNY_ZAZNAM + z.get("id", "")])


def obsah_url(idn):
    return f"{heimatbuch.ODKAZ}{idn}/04"


def ma_obsah(idn):
    """Má DNB k titulu naskenovaný obsah?"""
    try:
        with urllib.request.urlopen(urllib.request.Request(obsah_url(idn), method="HEAD"),
                                    timeout=30) as r:
            return r.headers.get_content_type() == "application/pdf"
    except urllib.error.HTTPError:
        return False


def dnb_dotaz(nazev, autor=""):
    q = f'tit="{nazev}"'
    return f'{q} and per="{autor}"' if autor else q


def main(argv):
    if not argv or argv[0] in ("-h", "--help") or len(argv) > 2:
        sys.exit(__doc__)
    nazev, autor = argv[0], (argv[1] if len(argv) > 1 else "")
    with urllib.request.urlopen(knihovny_dotaz(nazev), timeout=60) as r:
        data = json.load(r)
    zaznamy = [z for z in data.get("records") or [] if autor.lower() in autori(z).lower()]
    od_autora = f" od autora {autor}" if autor else ""
    print(f"Knihovny.cz: {data.get('resultCount', 0)} s tímto názvem, vypsáno {len(zaznamy)}{od_autora}")
    for z in zaznamy:
        print("  " + radek_knihovny(z))
    knihy, celkem = heimatbuch.knihy_z_odpovedi(heimatbuch.sru(dnb_dotaz(nazev, autor)))
    print(f"DNB: {celkem}{f', vypsáno {min(len(knihy), DNB_NEJVIC)}' if celkem > DNB_NEJVIC else ''}")
    for k in knihy[:DNB_NEJVIC]:
        obsah = f" | obsah PDF: {obsah_url(k['idn'])}" if k["idn"] and ma_obsah(k["idn"]) else ""
        print(f"  {k['rok'] or '?'} | {k['nazev']} | {heimatbuch.ODKAZ}{k['idn']}{obsah}")
    print("Půjčit: knihovna z výpisu, jinak meziknihovní výpůjčka (MVS) v místní knihovně; kopie jen potřebných "
          "stran bývá rychlejší. Kód knihovny = začátek adresy záznamu (vkol = Vědecká knihovna v Olomouci).")


if __name__ == "__main__":
    main(sys.argv[1:])
