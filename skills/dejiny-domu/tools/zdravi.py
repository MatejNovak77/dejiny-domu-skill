"""Kontrola portálů: funguje každý nástroj ještě proti živému portálu?

Archivy mění adresy a API bez ohlášení. Nástroj spustí každý nástroj na pevném, známém svazku (čtení + jeden malý
snímek) v dočasné složce – do dat projektu nesahá – a vypíše, co funguje a co ne.

Použití (z kořene projektu i ze složky skillu):
  zdravi.py                 všechny kontroly (~50 požadavků, pár minut)
  zdravi.py --rychle        bez stahování snímků
  zdravi.py --jen trebon,aron
                            jen vybrané portály (názvy viz výpis)
Portály, které nástrojům stahování nedovolují (tools/podminky.json), se vypíšou jako „vynecháno“.
Návratový kód 1 = aspoň jedna kontrola selhala. Selže-li portál, zkus to za chvíli znovu (výpadky bývají krátké);
trvá-li chyba, změnilo se API – oprav nástroj a zapiš to do poznamky_pro_skill.md.
"""
import glob, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I nepřidá složku skriptu sama
import slusne; slusne.instaluj()   # společný limit rychlosti k webům archivů (slusne.py)

TOOLS = os.path.dirname(os.path.abspath(__file__))
PY = [sys.executable, "-I", "-X", "utf8"]

# (portál, popis, příkaz, regex ve výstupu, výstupní obrázek nebo None)
# Pevná id: když portál svazek přečísluje, kontrola selže – to je taky zpráva (odkazy v datech projektů přestanou platit).
KONTROLY = [
    ("trebon", "hledání místa", ["trebon.py", "misto", "Chyšky"], r"407376 \| Chyšky", None),
    ("trebon", "svazky místa", ["trebon.py", "svazky", "407376"], r"^4250 \|", None),
    ("trebon", "snímek", ["trebon.py", "snimek", "4250", "5", "{out}", "nahled"], r"digi\.ceskearchivy\.cz/4250/5", "tr.jpg"),
    ("aron", "hledání svazků", ["aron_search.py", "Holice", "", "500"], r"0dfa5da8-0b8f-49f4-bc13-c2ea70fd100c", None),
    ("aron", "info svazku", ["aron_img.py", "0dfa5da8-0b8f-49f4-bc13-c2ea70fd100c", "info"], r"scans: [1-9]", None),
    ("aron", "snímek", ["aron_img.py", "0dfa5da8-0b8f-49f4-bc13-c2ea70fd100c", "3", "2", "{out}"], r"full size", "ar.jpg"),
    ("portafontium", "knihy fary", ["portafontium.py", "fara", "dolni-bela"], r"^dolni-bela-17 \|", None),
    ("portafontium", "snímek", ["portafontium.py", "snimek", "dolni-bela-17", "5", "{out}", "nahled"], r"odkaz:", "pf.jpg"),
    ("ebadatelna", "matriky lokality", ["ebadatelna.py", "matriky", "Kounice - obec Kounice - okres Nymburk"], r"^4293 \|", None),
    ("ebadatelna", "snímek", ["ebadatelna.py", "snimek", "4293", "5", "{out}", "nahled"], r"soapraha\.cz/d/4293/5", "eb.jpg"),
    ("ahmp", "snímek (katalog jen v prohlížeči)", ["soal_zoomify.py", "https://digi-images.ahmp.cz/ximage/ahmp/zoomify/cz/archives/"
     "CZ-321100010/NAD-156/dao/images/0293/f88b926d7f49c402adc28ae5ccd4d3e6.jpg", "3", "{out}"], r" 750 500$", "ah.jpg"),
    ("mza", "knihy obce", ["mza.py", "matriky", "1269"], r"^3090 \| 3212 \|", None),
    ("mza", "info knihy", ["mza.py", "info", "3090"], r"snímků: 270", None),
    ("mza", "snímek", ["mza.py", "snimek", "3090", "50", "{out}", "nahled"], r"detail/3090\?image=", "mz.jpg"),
    ("policie", "hledání přihlášek", ["policie_prihlasky.py", "Kolar", "Josef"], r"záznamů", None),
    ("cuzk", "listy stabilního katastru", ["cuzk_archiv.py", "listy", "49.5234,14.4301"], r"TAB082018300", None),
    ("cuzk", "mladší řady a III. vojenské mapování", ["cuzk_archiv.py", "rady", "48.8300,14.6200"], r"1673 D1_21__4453-6", None),
    ("cuzk", "export listu", ["cuzk_archiv.py", "export", "skici", "195567", "{out}", "0,0,1,1", "400"], r"400×", "cz.jpg"),
    ("ruian", "adresa v RÚIAN", ["mista.py", "ruian", "Karlova 190/1"], r"k\. ú\. Staré Město", None),
    ("osm", "hledání v OpenStreetMap", ["mista.py", "hledej", "Chyšky, Písek"], r"lat=49\.5", None),
    ("ipr", "starý plán Prahy", ["ipr_praha.py", "serie", "50.0870,14.4207", "80", "300", "--jen", "herget_1791"],
     r"OK\s+herget_1791", "pracovni/ipr/herget_1791_r80_300px_*.jpg"),
    ("ortofota", "ortofoto ČÚZK", ["ortofota.py", "serie", "48.8300,14.6200", "50", "200", "--jen", "cuzk_2023"],
     r"OK\s+cuzk_2023", "pracovni/ortofota/cuzk_2023_r50_200px_*.jpg"),
    ("geolab", "listy starých map", ["geolab.py", "listy", "2vm-mo"], r"^O_10_I\s+11811×9752", None),
    ("geolab", "výřez listu", ["geolab.py", "export", "2vm-mo", "O_10_I", "{out}", "0.185,0.80,0.32,0.885", "--redukce", "2"],
     r"Citace: II\. vojenské mapování, Morava, list O_10_I", "gl.jpg"),
    ("kramerius", "fulltext", ["kramerius.py", 'text_ocr:"Chyšky"', "1"], r"^found [1-9]", None),
    ("kramerius", "JVK Č. Budějovice (mimo ČDK)", ["kramerius.py", "text_ocr:Malsching", "1", "--knihovna", "cbvk"], r"^found [1-9]", None),
    ("kramerius", "KK Vysočiny (mimo ČDK)", ["kramerius.py", "text_ocr:Velkomeziříčsko", "1", "--knihovna", "kkvhb"], r"^found [1-9]", None),
    ("kramerius", "MSVK Ostrava (mimo ČDK)", ["kramerius.py", "text_ocr:Kravařsko", "1", "--knihovna", "svkos"], r"^found [1-9]", None),
    ("kramerius", "SVK Plzeň (mimo ČDK)", ["kramerius.py", "text_ocr:Pilsen", "1", "--knihovna", "svkpk"], r"^found [1-9]", None),
    ("kramerius", "KVK Liberec (mimo ČDK)", ["kramerius.py", "text_ocr:Gablonz", "1", "--knihovna", "kvkli"], r"^found [1-9]", None),
    ("dnnt", "hledání v tisku", ["dnnt.py", "hledej", 'text_ocr:"Chyšky"', "--max", "1"], r"nalezeno [1-9]", None),
    ("anno", "rakouské noviny", ["anno.py", "Chischka", "1880", "1890", "1"], r"ANNOP_", None),
    ("pamatky", "památky obce", ["pamatky.py", "Lniště"], r"^  680990 \| boží muka", None),
    ("pamatky", "detail památky", ["pamatky.py", "detail", "680990"], r"k\. ú\. Mohuřice", None),
    ("narp", "archivní fondy", ["narp.py", "Slavče", "3"], r"d8e1f538-559e-44e8-b781-b5b3377be52b", None),
    ("valecne_hroby", "pomník padlých", ["valecne_hroby.py", "obec", "Slavče"], r"Jakub Bícha, \* 1881", None),
    ("hroby", "hřbitovní pasport", ["hroby.py", "najdi", "Brod nad Dyjí"], r"projekt 353", None),
    ("esbirky", "předměty obce", ["esbirky.py", "Lniště"], r"^  63291100 \|.*Madona ze Lniště", None),
    ("esbirky", "detail předmětu", ["esbirky.py", "detail", "63291100"], r"^Název: Madona ze Lniště", None),
    ("seidel", "zákazníci ateliéru", ["seidel.py", "Slavče"], r"302010301100010120001", None),
    ("ddb", "obrázky obce", ["ddb.py", "Rumburk", "Rumburg", "1910-1910"], r"Rumburg\. Markt \| Rumburg \| Postkarte \| Deutsche Fotothek \| PDM", None),
    ("brno_encyklopedie", "Encyklopedie Brna", ["brno_encyklopedie.py", "Poděbradova", "5"], r"Orlovna \| Poděbradova 5/156", None),
    ("heimatbuch", "Heimatbücher obce", ["heimatbuch.py", "Bleiswedel"], r"1966 \| Bleiswedel im Sudetenland : Ein Heimatbuch", None),
    ("kniha", "kde je kniha (Knihovny.cz)", ["kniha.py", "Der politische Bezirk Kaplitz", "Cechner"], r"Cechner, 1857-1942 \| .*knihovny: .*nkp", None),
    ("kniha", "obsah knihy (DNB)", ["kniha.py", "Führer durch das Pfinzgaumuseum"], r"obsah PDF: https://d-nb\.info/940446766/04", None),
    ("europeana", "obrázky obce", ["europeana.py", "Rumburk", "Rumburg", "1861-1861"], r"Stadtgeschichtliches_Museum_Leipzig_Z0006673 \| 1861", None),
    ("zanikleobce", "zaniklá místa u obce", ["zanikleobce.py", "Štítina", "--km", "1"], r"^  4131 \| Štítina \| hrad", None),
    ("zanikleobce", "detail místa", ["zanikleobce.py", "detail", "9459"], r"č\.p\.96 a 97", None),
    ("commons", "staré obrázky obce", ["commons.py", "Rumburk", "1773-1773", "--kategorii", "3"], r"Eckarth 1773 02 Rumburg\.jpg", None),
    ("akon", "pohlednice obce", ["akon.py", "Prachatice", "--km", "1"], r"^  AK010_332 \|", None),
    ("industrial", "průmyslové stavby", ["industrial.py", "Beroun"], r"^  762 \| Měšťanský", None),
    ("veduty", "veduty obce", ["veduty.py", "Telč"], r"uuid:1dd4cb48-2693-4276-8108-d2228024ec75", None),
    ("veduty", "mapy podle polohy", ["veduty.py", "mapy", "48.80", "14.62"], r"^Mapy, které místo zakreslují .*: [1-9]", None),
    ("translokace", "seznam plánů", ["translokace.py", "Bečov nad Teplou"], r"^  1 \| Bečov nad Teplou", None),
    ("translokace", "detail plánu", ["translokace.py", "detail", "1"], r"^archiv: Národní archiv", None),
    ("ares", "firmy v domě", ["rejstrik.py", "Nové Město", "1700"], r"^  00023272 \|", None),
    ("ares", "veřejný rejstřík", ["rejstrik.py", "detail", "18629733"], r"^Stav: AKTIVNI", None),
    ("brno", "sčítání Brna", ["brno_scitani.py", "dum", "Kröna", "75", "1880"], r"^1880 \| Kröna 75 \| osob 32", None),
]
# Portály bez pevného svazku (cestu k obrázku dává jen prohlížeč): jen „server odpovídá“
DOSTUPNOST = [
    ("soal", "obrázkový server SOA Litoměřice", "https://images.soalitomerice.cz/ximage/matriky/zoomify/"),
    ("matricula", "Matricula", "https://data.matricula-online.eu/"),
]


def je_jpeg(path):
    """path smí obsahovat * (jméno souboru závisí na výstupu nástroje, např. ipr_praha.py)."""
    path = next(iter(glob.glob(path)), path)
    try:
        with open(path, "rb") as f:
            return f.read(3) == b"\xff\xd8\xff" and os.path.getsize(path) > 5000
    except OSError:
        return False


def server_odpovida(url):
    req = urllib.request.Request(url, headers={"User-Agent": slusne.UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return True, str(r.status)
    except urllib.error.HTTPError as e:   # 404 na kořeni obrázkového serveru je v pořádku – server žije
        return e.code < 500, str(e.code)
    except OSError as e:
        return False, str(getattr(e, "reason", e))
    except SystemExit as e:   # slusne.py: web zablokovaný nebo 403 na první dotaz – kontrola má pokračovat dál
        return False, str(e)[:80]


def main():
    args = sys.argv[1:]
    if "-h" in args or "--help" in args:
        sys.exit(__doc__)
    rychle = "--rychle" in args
    jen = None
    if "--jen" in args:
        i = args.index("--jen")
        jen = set(args[i + 1].split(",")) if i + 1 < len(args) else set()
    portaly = {k[0] for k in KONTROLY} | {k[0] for k in DOSTUPNOST}
    if jen is not None and not jen <= portaly:
        sys.exit(f"Neznámý portál: {', '.join(sorted(jen - portaly))}. Známé: {', '.join(sorted(portaly))}")

    tmp = tempfile.mkdtemp(prefix="dejiny_zdravi_")
    selhalo = 0
    try:
        os.makedirs(os.path.join(tmp, "data"))
        open(os.path.join(tmp, "data", "STAV.md"), "w").close()   # nástroje jinak odmítnou běžet mimo projekt
        shutil.copytree(TOOLS, os.path.join(tmp, "tools"), ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(tmp, "out"))
        for portal, popis, cmd, vzor, obr in KONTROLY:
            if (jen is not None and portal not in jen) or (rychle and obr):
                continue
            out = os.path.join("out", obr) if obr and "/" not in obr else obr
            cmd = [c.replace("{out}", out or "") for c in cmd]
            cmd = ["bash", "tools/" + cmd[1], *cmd[2:]] if cmd[0] == "bash" else [*PY, "tools/" + cmd[0], *cmd[1:]]
            t = time.time()
            try:
                p = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", timeout=180)
                vystup = p.stdout + p.stderr
                ok = p.returncode == 0 and re.search(vzor, p.stdout, re.M) is not None
                if ok and obr and not je_jpeg(os.path.join(tmp, out)):
                    ok, vystup = False, f"obrázek {obr} chybí nebo není JPEG\n" + vystup
            except subprocess.TimeoutExpired:
                ok, vystup = False, "vypršel čas (180 s)"
            radky = [r for r in vystup.strip().splitlines() if r.strip()]
            if not ok and "potřebuje API klíč" in vystup:   # klíč si uživatel nevyžádal – to není porucha
                print(f"—     {portal:13} {popis:28} vynecháno (chybí API klíč, reference/portaly.md)")
                continue
            if not ok and "PODMÍNKY:" in vystup:   # portál nástrojům stahování nedovoluje (podminky.json) – to není porucha
                print(f"—     {portal:13} {popis:28} vynecháno (podmínky portálu, reference/podminky.md)")
                continue
            print(f"{'OK   ' if ok else 'CHYBA'} {portal:13} {popis:28} {time.time() - t:5.1f} s")
            if not ok:
                selhalo += 1
                for r in radky[-3:]:
                    print("      ", r[:200])
        for portal, popis, url in DOSTUPNOST:
            if jen is not None and portal not in jen:
                continue
            ok, kod = server_odpovida(url)
            print(f"{'OK   ' if ok else 'CHYBA'} {portal:13} {popis:28} (jen dostupnost, {kod})")
            selhalo += not ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{'Vše funguje.' if not selhalo else f'Selhalo: {selhalo}.'}")
    sys.exit(1 if selhalo else 0)


if __name__ == "__main__":
    main()
