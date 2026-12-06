"""Snímek matriky ve formátu Zoomify (SOA Litoměřice, AHMP Praha) v plném rozlišení – bez prohlížeče a bez cookies.

ZA Opava (images.archives.cz) od listopadu 2026 nástroje nepouští (HTTP 503 hned na první snímek) – snímek odtud
uloží uživatel tlačítkem portálu (reference/portaly.md, ZA Opava).

Použití (z kořene projektu):
  soal_zoomify.py <cesta nebo adresa> <zmenseni> <vystup.jpg>
    cesta     = SOA Litoměřice: část adresy obrázku za „…/CZ-214000010/matriky/“ (konec typicky „….jpg“), vezmi ji jednou
                z prohlížeče: v digitální badatelně otevři snímek a v síťovém provozu najdi požadavek na
                https://images.soalitomerice.cz/ximage/matriky/zoomify/cz/archives/CZ-214000010/matriky/<cesta>/ImageProperties.xml
                (další snímky téže knihy mají stejnou cestu, liší se jen číslem obrázku)
    adresa    = celá adresa obrázku začínající https:// (s „/ImageProperties.xml“ na konci i bez), např.
                https://images.soalitomerice.cz/ximage/matriky/zoomify/cz/archives/CZ-214000010/matriky/<cesta>.jpg
                AHMP: https://digi-images.ahmp.cz/ximage/ahmp/zoomify/cz/archives/CZ-321100010/<fond>/dao/images/<…>.jpg
                (každý snímek má jiný název, adresu dá jen stránka snímku na digi.ahmp.cz – reference/portaly.md, AHMP)
    --oblast x0,y0,x1,y1  (za výstupem) jen dlaždice výřezu v podílech stránky (0–1): šetří server při plném rozlišení
    --rozmer ŠxV  (za výstupem) když ImageProperties.xml vrací 404: rozměr z HTML stránky
                /<badatelna>/showZoomify/<svazek>/<snímek>, atribut zImageProperties WIDTH a HEIGHT
    zmenseni  = 0 plné rozlišení (na čtení a výřez), 1 poloviční (na orientaci), 2 čtvrtinové, každé další půlí;
                3–5 (1–6 dlaždic) jen rozvržení stránky, větší než nejmenší úroveň = nejmenší náhled (1 dlaždice)
ŠETŘIT SERVER: celá stránka v plném rozlišení = ~140 dlaždic. Oddíl a rok najdi zmenšením 2 (~12), zápisy procházej
zmenšením 1 (~42, čísla domů a jména jsou čitelná), přepis jen výřezem --oblast v plném rozlišení (~20–50).
POZOR: aplikace digi.soalitomerice.cz po rychlých požadavcích blokuje (jiný skill hlásí 25–100 kroků). Prohlížečem jen
najdi knihu a cestu k obrázkům, snímky pak stahuj tímto nástrojem po jednom.
"""
import glob, math, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
import concurrent.futures as cf
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8 (cp1250 neumí třeba „→“)
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I nepřidá složku skriptu sama
import slusne; slusne.instaluj()   # společný limit rychlosti k webům archivů (slusne.py)

BASE = "https://images.soalitomerice.cz/ximage/matriky/zoomify/cz/archives/CZ-214000010/matriky/"
HOSTS = ("images.soalitomerice.cz", "digi-images.ahmp.cz")   # jen obrázkové servery archivů (snímky zpracovává ImageMagick)


def magick():
    """Cesta k ImageMagicku; když chybí, skončí hned (před stahováním) srozumitelnou hláškou."""
    m = (shutil.which("magick") or next(iter(sorted(glob.glob(r"C:\Program Files\ImageMagick*\magick.exe"))), None)
         or (os.name != "nt" and shutil.which("convert")))   # ImageMagick 6 bez magick; na Windows je convert.exe jiný program
    if not m:
        sys.exit("Chybí ImageMagick (příkaz magick). Nainstaluj ho (macOS: brew install imagemagick, "
                 "Windows: winget install ImageMagick.ImageMagick a restart Claude Code) a spusť nástroj znovu.")
    return m


def get(url):
    err = None
    for _ in range(3):
        try:
            return urllib.request.urlopen(url, timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 503):   # odmítnutí archivu: další pokus by blokaci jen prodloužil
                host = urllib.parse.urlsplit(url).hostname
                slusne.zablokuj(host, f"HTTP {e.code} na snímek")
                sys.exit(f"{host} odmítl snímek (HTTP {e.code}) – stahování zastaveno a web v brzdě zablokován "
                         "(python3 -I tools/slusne.py stav). Nezkoušej to znovu ani jinak, řekni to uživateli.")
            time.sleep(1)
            err = e
        except Exception as e:
            time.sleep(1)
            err = e
    raise err


def urovne(W, H, T):
    """Rozměry úrovní Zoomify od nejmenší (jedna dlaždice) po plné rozlišení."""
    dims, w, h = [], W, H
    while True:
        dims.append((w, h))
        if w <= T and h <= T:
            return dims[::-1]
        w, h = (w + 1) // 2, (h + 1) // 2


def uroven(dims, red):
    """Index úrovně pro zmenšení red; větší zmenšení, než kniha má, dá nejmenší náhled.
    Záporný index by vzal plné rozlišení se špatnými čísly dlaždic."""
    return max(0, len(dims) - 1 - red)


def main():
    volby = {}   # --rozmer ŠxV (ZAO pozemkové knihy: ImageProperties.xml chybí), --oblast x0,y0,x1,y1 (jen dlaždice výřezu)
    for k in ("--rozmer", "--oblast"):
        if k in sys.argv:
            i = sys.argv.index(k); volby[k] = sys.argv[i + 1]; del sys.argv[i:i + 2]
    rozmer = volby.get("--rozmer")
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    arg = sys.argv[1].strip().removesuffix("/ImageProperties.xml").strip("/")
    base = arg if arg.startswith("http") else BASE + arg
    slusne.podminky.zkontroluj_stahovani(base, "obr")   # zakázaný portál (ZA Opava) s návodem dřív než obecná hláška níže
    if urllib.parse.urlsplit(base).scheme != "https" or urllib.parse.urlsplit(base).hostname not in HOSTS:
        sys.exit(f"Adresa musí být https:// na serveru archivu ({', '.join(HOSTS)}), ne {base[:80]}")
    red, out = int(sys.argv[2]), sys.argv[3]
    MAGICK = magick()
    if rozmer:
        (W, H), T = map(int, rozmer.lower().split("x")), 256
    else:
        x = get(base + "/ImageProperties.xml").decode()
        W, H, T = (int(re.search(fr'{k}="(\d+)"', x).group(1)) for k in ("WIDTH", "HEIGHT", "TILESIZE"))
    dims = urovne(W, H, T)
    counts = [math.ceil(a / T) * math.ceil(b / T) for a, b in dims]
    L = uroven(dims, red)
    w, h = dims[L]
    nx, ny = math.ceil(w / T), math.ceil(h / T)
    start = sum(counts[:L])
    x0, y0, x1, y1 = map(float, volby.get("--oblast", "0,0,1,1").split(","))   # podíly šířky a výšky stránky
    tx = range(int(x0 * w) // T, min(nx, math.ceil(x1 * w / T)))
    ty = range(int(y0 * h) // T, min(ny, math.ceil(y1 * h / T)))
    slusne.strop_dlazdic(len(tx) * len(ty), base)
    d = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out)))
    try:   # dočasnou složku uklidit i při výpadku sítě nebo chybě ImageMagicku
        def tile(yx):
            y, xx = yx
            g = (start + y * nx + xx) // 256
            f = os.path.join(d, f"{y:03d}_{xx:03d}.jpg")
            with open(f, "wb") as fh:
                fh.write(get(f"{base}/TileGroup{g}/{L}-{xx}-{y}.jpg"))
        vlaken = 4   # 4 souběžně: několikrát rychlejší, server nezatěžuje víc než 4 prohlížeče
        with cf.ThreadPoolExecutor(vlaken) as ex:
            list(ex.map(tile, [(y, xx) for y in ty for xx in tx]))
        # řádky dlaždic +append, pak řádky pod sebe -append (montage na ImageMagicku 7.1.2 padá bez písma);
        # krátká jména (cwd=d) a po řádcích: celá stránka v jednom příkazu by na Windows přesáhla limit příkazové řádky
        rows = []
        for y in ty:
            rows.append(f"row{y:03d}.miff")   # MIFF zachová vlastnosti JPEG (podvzorkování barev)
            subprocess.run([MAGICK, *[f"{y:03d}_{xx:03d}.jpg" for xx in tx], "+append", rows[-1]], check=True, cwd=d)
        if len(tx) < nx or len(ty) < ny:   # výřez: okraje dlaždic stačí, ořez na celou stránku by nic neudělal
            w, h = min(w, tx[-1] * T + T) - tx[0] * T, min(h, ty[-1] * T + T) - ty[0] * T
        subprocess.run([MAGICK, *rows, "-append", "-crop", f"{w}x{h}+0+0", "+repage", "-quality", "88",
                        os.path.abspath(out)], check=True, cwd=d)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print(out, w, h)


if __name__ == "__main__":
    main()
