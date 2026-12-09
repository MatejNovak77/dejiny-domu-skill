"""Společná pravidla platnosti dat pro kontrola.py a export_web.py (ať obě řeknou totéž).

Jen funkce, nic nespouští. Každá vrací text chyby, nebo None, když je hodnota v pořádku; načtení dat (nacti_*)
vrací dvojici (data, text chyby).
"""
import datetime, json, math, os, re, traceback, unicodedata

BEZPECNY_ODKAZ = re.compile(r"(?i)https?://|/(?!/)|#")   # začátek: web, stránka vlastního webu, kotva


def slugify(text):
    """Adresa stránky domu: bez diakritiky a interpunkce („ev. 3“ → „ev-3“)."""
    t = unicodedata.normalize("NFKD", str(text)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def norm_answer(text):
    """Stejná normalizace jako v prihlaseni.html: bez diakritiky, malá písmena, jen a-z0-9."""
    t = unicodedata.normalize("NFD", str(text))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]", "", t)


def bez_brany(prihlaseni):
    """Web bez přihlašovací brány: výslovně otevřený, nebo bez odpovědi (export pak bránu vypne)."""
    p = prihlaseni if isinstance(prihlaseni, dict) else {}
    return bool(p.get("otevreny")) or not norm_answer(p.get("odpoved", ""))


def neverejne_fotky(dokumenty):
    """Klíče fotek (dokumenty.json), které na web bez brány nesmí: verejne uvedené a jiné než true.
    Chybějící verejne = fotka je vidět (výchozí)."""
    return {str(d.get("img")) for d in dokumenty if "verejne" in d and d["verejne"] is not True}


def chyba_odpovedi(login):
    """Odpověď, ze které normalizace nic nenechá („漢字“, „???“): přihlásit by se nešlo a web by vypadal otevřený."""
    odpoved = (login or {}).get("odpoved")
    if odpoved and not norm_answer(odpoved):
        return (f"prihlaseni.odpoved {str(odpoved)[:30]!r} nemá žádné písmeno a–z ani číslici (diakritika a jiná písma"
                " se odstraňují) – zvol odpověď z latinky nebo čísel")
    return None


# Jistota zvlášť od původu údaje (st): přečtené ze snímku může být nejisté čtením i přiřazením k domu.
VYHRADY = {"cteni": "nejisté čtení", "dum": "k domu přiřazeno nejistě"}


def vyhrady(x):
    """Štítky pro web: [„nejisté čtení“, …] podle polí cteni="nejiste" a dum="nejiste"."""
    return [stitek for pole, stitek in VYHRADY.items() if x.get(pole) == "nejiste"]


def chyby_vyhrad(x):
    """(chyby, upozornění) k polím cteni a dum."""
    chyby = [f"pole '{p}' smí být jen \"nejiste\" (nebo chybět), je tam {x[p]!r}"
             for p in VYHRADY if p in x and x[p] != "nejiste"]
    upozorneni = ["dum=\"nejiste\" bez 'note' – napiš, proč se zápis k domu váže jen nejistě"] \
        if x.get("dum") == "nejiste" and not x.get("note") else []
    return chyby, upozorneni


def tvar_odkazu(url):
    """Adresa tak, jak ji čte prohlížeč, než ji rozloží: bez mezer na krajích, bez tabulátorů a konců řádků uvnitř
    a se zpětným lomítkem jako lomítkem. „/\\cizi.cz“ i „/<tab>/cizi.cz“ jsou pro prohlížeč „//cizi.cz“, tedy cizí server."""
    return re.sub(r"[\t\n\r]", "", str(url or "").strip()).replace("\\", "/")


def _cizi_server(url, tvar, rada):
    if tvar.startswith("//"):
        return f"odkaz {url[:60]!r} vede na cizí server (prohlížeč ho čte jako {tvar[:60]!r}) – {rada}"
    return None


def chyba_odkazu(url):
    """Odkaz na webu smí vést jen na http(s), na stránku webu (/…) nebo na kotvu (#…); javascript:, data: ap. by se
    po kliknutí spustily. Jedno pravidlo pro všechna pole s adresou v kontrole i v exportu."""
    tvar = tvar_odkazu(url)   # prázdný odkaz (i jen mezery) web nevykreslí
    if tvar and not BEZPECNY_ODKAZ.match(tvar):
        return _cizi_server(str(url).strip(), tvar, "napiš celou adresu https://…") or \
            f"odkaz {str(url).strip()[:60]!r} nevede na http(s)://, na stránku webu (/…) ani na kotvu (#…)"
    return None


def chyba_adresy_menu(url):
    """Položka menu.navic vede jen na stránku tohoto webu: /… (ne //…, ne http(s)://, ne #)."""
    tvar = tvar_odkazu(url)
    if not tvar.startswith("/") or tvar.startswith("//"):
        return _cizi_server(str(url or "").strip(), tvar, "položka menu vede jen na stránku tohoto webu (/…)") \
            or "adresa musí začínat / (stránka tohoto webu)"
    return None


def chyba_polohy(x):
    """lat a lon buď obě chybí, nebo jsou obě čísla v rozsahu. Jen jedna nebo text rozbije export a mapy."""
    lat, lon = x.get("lat"), x.get("lon")
    if lat is None and lon is None:
        return None
    if lat is None or lon is None:
        return f"má jen {'lat' if lon is None else 'lon'} – doplň i {'lon' if lon is None else 'lat'}, nebo smaž obě"
    for nazev, v, mez in (("lat", lat, 90), ("lon", lon, 180)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or abs(v) > mez:
            return f"{nazev} {v!r} není číslo v rozsahu ±{mez} (zapiš číslo bez uvozovek, např. 49.41)"
    return None


def chyby_adres_domu(klice):
    """Klíče domů, které dají stejnou adresu stránky („12a“ a „12á“, na webu by zůstal jen jeden) nebo žádnou („?“)."""
    podle = {}
    for k in klice:
        podle.setdefault(slugify(k), []).append(str(k))
    return [f"domy {', '.join(ks)}: stejná adresa stránky /dum/{s}/, na webu by zůstal jen jeden – přejmenuj klíč" if s
            else f"dům {', '.join(ks)}: klíč bez písmen a číslic nedá adresu stránky"
            for s, ks in podle.items() if len(ks) > 1 or not s]


def cislo_domu(klic, d):
    """Zobrazené číslo domu: pole `cp`, chybí-li, klíč (klíč = čp. je výchozí zápis)."""
    return str(d.get("cp") or klic)


def chyby_cisel_domu(D):
    """(chyby, upozornění): `cp` a `cast` jen text; dva domy se stejným číslem ve stejné části obce bez období v `cisla`."""
    chyby, podle = [], {}
    for k, d in D.items():
        chyby += [f"dům {k}: pole '{p}' piš jako text (\"12\"), ne {type(d[p]).__name__}"
                  for p in ("cp", "cast") if p in d and not isinstance(d[p], str)]
        podle.setdefault((cislo_domu(k, d), str(d.get("cast") or "")), []).append(k)
    upozorneni = [f"domy {', '.join(map(str, ks))}: stejné čp. {cp}{f' ({cast})' if cast else ''} – jiná část obce? Doplň"
                  " 'cast'. Nový dům na místě starého? Doplň oběma 'cisla' s obdobím (reference/data.md)"
                  for (cp, cast), ks in podle.items() if len(ks) > 1 and not all(D[k].get("cisla") for k in ks)]
    return chyby, upozorneni


def jpeg_rozmery(d):
    """(šířka, výška) z hlavičky JPEG, None když to JPEG není."""
    if d[:3] != b"\xff\xd8\xff":
        return None
    i = 2
    while i + 9 <= len(d) and d[i] == 0xFF:
        znacka, delka = d[i + 1], int.from_bytes(d[i + 2:i + 4], "big")
        if 0xC0 <= znacka <= 0xCF and znacka not in (0xC4, 0xC8, 0xCC):   # SOF: rozměry obrázku
            return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
        i += 2 + delka
    return None


def rozmery_obrazku(cesta):
    """(šířka, výška) JPEG souboru, None když chybí nebo to JPEG není."""
    try:
        with open(cesta, "rb") as f:
            return jpeg_rozmery(f.read())
    except FileNotFoundError:
        return None


def vyrez_sjtsk(bbox):
    """Pole `vyrez` mapy stažené z mapového serveru v S-JTSK (bbox v metrech)."""
    return {"crs": "EPSG:5514", "bbox": [round(v, 1) for v in bbox]}


def chyba_vyrezu(v):
    """Pole `vyrez` mapy: {"crs": "EPSG:5514", "bbox": [x0, y0, x1, y1]}, x0 < x1 a y0 < y1. Chybí = v pořádku."""
    if v is None:
        return None
    b = v.get("bbox") if isinstance(v, dict) else None
    cisla = isinstance(b, list) and len(b) == 4 and all(
        isinstance(c, (int, float)) and not isinstance(c, bool) and math.isfinite(c) for c in b)
    if not (cisla and b[0] < b[2] and b[1] < b[3] and isinstance(v.get("crs"), str) and v["crs"]):
        return (f"vyrez {str(v)[:80]!r} má být {{\"crs\": \"EPSG:5514\", \"bbox\": [x0, y0, x1, y1]}}"
                " s x0 < x1 a y0 < y1 (vypíše ho cuzk_archiv.py mapa, ipr_praha.py ho zapíše sám)")
    return None


def skupiny_map(mapy):
    """{skupina: [mapy]} jen se dvěma a více mapami – jedna mapa nemá s čím se porovnat."""
    podle = {}
    for m in mapy:
        if m.get("skupina"):
            podle.setdefault(m["skupina"], []).append(m)
    return {g: ms for g, ms in podle.items() if len(ms) > 1}


PRESNOST_VYREZU = 0.01   # rohy a poměr stran smí ujet o 1 % šířky výřezu (3 m u 300 m)


def proc_neprolinat(mapy, vyrezy):
    """Proč mapy jedné skupiny nejde prolínat (web je dá vedle sebe), None = jde.

    mapy mají platný nebo chybějící `vyrez`, vyrezy = složka s obrázky map pro web.
    Stejný výřez je jen předpoklad: mapa může mít polohové chyby nebo zachycovat plán místo skutečnosti.
    """
    bez = [m["img"] for m in mapy if not m.get("vyrez")]
    if bez:
        return f"bez pole 'vyrez': {', '.join(bez)}"
    vzor = mapy[0]["vyrez"]["bbox"]
    tolerance = PRESNOST_VYREZU * (vzor[2] - vzor[0])
    for m in mapy:
        v = m["vyrez"]
        if v["crs"] != mapy[0]["vyrez"]["crs"] or any(abs(a - b) > tolerance for a, b in zip(v["bbox"], vzor)):
            return f"{m['img']} má jiný výřez než {mapy[0]['img']}"
        r = rozmery_obrazku(os.path.join(vyrezy, m["img"] + ".jpg"))
        pomer_vyrezu = (v["bbox"][2] - v["bbox"][0]) / (v["bbox"][3] - v["bbox"][1])
        if r and abs(r[0] / r[1] / pomer_vyrezu - 1) > PRESNOST_VYREZU:
            return f"{m['img']}: obrázek {r[0]}×{r[1]} px nemá poměr stran výřezu (oříznutý?)"
    return None


DATUM = re.compile(r"\b(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})\b")


def nemozna_data(text):
    """Přesně zapsaná data, která v kalendáři nejsou (31. 2. 1900). Přibližná („kolem 1900“, „1890?“) neřeší."""
    spatne = []
    for m in DATUM.finditer(str(text)):
        d, mes, r = map(int, m.groups())
        try:
            datetime.date(r, mes, d)
        except ValueError:
            spatne.append(m.group(0))
    return spatne


def obracene_rozpeti(text):
    """Rozpětí „1860–1795“ zapsané pozpátku."""
    m = re.fullmatch(r"\s*(\d{4})\s*[–-]\s*(\d{4})\s*", str(text or ""))
    return bool(m) and obraceny_interval(*m.groups())


def obraceny_interval(od, do):
    """Obě meze jsou holé letopočty a začátek je po konci (1900 → 1800). Nejisté meze („?“, „asi 1800“) nechá být."""
    od, do = str(od or "").strip(), str(do or "").strip()
    return bool(re.fullmatch(r"\d{4}", od) and re.fullmatch(r"\d{4}", do) and int(od) > int(do))


# Načtení datových souborů. Rozbitý soubor ohlásí místo (soubor, řádek, sloupec, ukázka řádku) česky,
# ať chybu opraví i člověk bez programování. Vrací (data, None), nebo (None, text chyby); chybějící soubor JSON
# vrátí default, chybějící domy.py vyhodí OSError (volající ví, jak radit).

PREKLADY_CHYB = [   # (začátek anglické zprávy Pythonu nebo modulu json, česky)
    ("Expecting ',' delimiter", "chybí čárka mezi položkami"),
    ("Expecting ':' delimiter", "chybí dvojtečka za názvem klíče"),
    ("Expecting property name enclosed in double quotes", "čekám název klíče v dvojitých uvozovkách (nebo je před } čárka navíc)"),
    ("Expecting value", "chybí hodnota (nebo je před ] či } čárka navíc)"),
    ("Unterminated string", "neuzavřené uvozovky"),
    ("unterminated string", "neuzavřené uvozovky"),
    ("unterminated triple-quoted string", "neuzavřené trojité uvozovky"),
    ("Invalid control character", "v textu je zalomení řádku nebo tabulátor – v JSON ho zapiš jako \\n"),
    ("Invalid \\escape", "neplatné zpětné lomítko – v textu ho zapiš jako \\\\"),
    ("Extra data", "za koncem dat je ještě další text"),
    ("Illegal trailing comma", "čárka navíc před ] nebo }"),
    ("invalid syntax. Perhaps you forgot a comma?", "chybí čárka mezi položkami"),
    ("unexpected indent", "odsazení navíc"),
    ("unindent does not match", "odsazení nesedí s řádky nad ním"),
    ("unmatched", "závorka navíc"),
    ("closing parenthesis", "závorky k sobě nesedí"),
    ("was never closed", "závorka se nikde nezavírá"),
    ("invalid character", "neplatný znak (třeba typografické uvozovky „“ místo \"\")"),
    ("name '", "neznámé jméno – nechybí kolem textu uvozovky?"),
    ("not UTF-8", "soubor není v kódování UTF-8 – ulož ho jako UTF-8"),
]


def _cesky(zprava):
    return next((cs for en, cs in PREKLADY_CHYB if en in zprava), "chyba zápisu")


def _misto(cesta):
    return "/".join(cesta.replace("\\", "/").split("/")[-2:])    # data/domy.py


def hlaska_chyby_souboru(cesta, text, radek, sloupec, zprava):
    """Hláška o rozbitém souboru: kde, česky co, původní zpráva (pro Clauda) a řádek se stříškou pod sloupcem."""
    hl = f"CHYBA: {_misto(cesta)} nejde načíst – řádek {radek}" + (f", sloupec {sloupec}" if sloupec else "") \
        + f": {_cesky(zprava)} ({zprava})"
    radky = text.splitlines()
    if 1 <= radek <= len(radky):
        if radek > 1:    # chybějící čárka nebo uvozovka bývá na konci předchozího řádku, chyba se ukáže až na dalším
            hl += f"\n  {radek - 1:>5} | {_vystrih(radky[radek - 2], len(radky[radek - 2]) + 1)[0]}"   # konec řádku
        r, s = _vystrih(radky[radek - 1], sloupec or 1)
        hl += f"\n  {radek:>5} | {r}"
        if sloupec:
            hl += f"\n  {'':>5} | {' ' * (s - 1)}^"
    return hl + "\nOprav to místo v souboru a spusť nástroj znovu."


def _vystrih(r, s, sirka=100):
    """Dlouhý řádek (popis, text události) zkrátí na okolí sloupce s; vrátí text a sloupec v něm."""
    r = r.replace("\t", " ")
    s = max(1, min(s, len(r) + 1))
    if len(r) <= sirka:
        return r, s
    od = max(0, min(s - sirka // 2, len(r) - sirka))
    return ("…" if od else "") + r[od:od + sirka] + ("…" if od + sirka < len(r) else ""), s - od + (1 if od else 0)


def _precti_text(cesta):
    with open(cesta, "rb") as f:
        raw = f.read()
    try:
        return raw.decode("utf-8-sig"), None
    except UnicodeDecodeError as e:
        radek = raw.count(b"\n", 0, e.start) + 1
        sloupec = e.start - (raw.rfind(b"\n", 0, e.start) + 1) + 1
        text = raw.decode("utf-8", errors="replace")
        return None, hlaska_chyby_souboru(cesta, text, radek, sloupec, f"not UTF-8: {e.reason}")


def nacti_json(cesta, default):
    """Datový soubor JSON (data/*.json)."""
    if not os.path.exists(cesta):
        return default, None
    text, chyba = _precti_text(cesta)
    if chyba:
        return None, chyba
    try:
        return json.loads(text), None
    except json.JSONDecodeError as e:
        return None, hlaska_chyby_souboru(cesta, text, e.lineno, e.colno, e.msg)


def nacti_domy(cesta):
    """data/domy.py – spustí ho (exec) a vrátí jeho jmenný prostor (OBEC, OBEC_UDALOSTI, D, ISSUES)."""
    text, chyba = _precti_text(cesta)
    if chyba:
        return None, chyba
    ns = {}
    try:
        exec(compile(text, cesta, "exec"), ns)
    except SyntaxError as e:            # i IndentationError
        return None, hlaska_chyby_souboru(cesta, text, e.lineno or 0, e.offset, e.msg)
    except Exception as e:  # noqa: BLE001 – za běhu (NameError u textu bez uvozovek, TypeError…)
        ramce = [r for r in traceback.extract_tb(e.__traceback__) if r.filename == cesta]
        radek = ramce[-1].lineno if ramce else 0
        colno = getattr(ramce[-1], "colno", None) if ramce else None   # od Pythonu 3.11, počítá od 0
        return None, hlaska_chyby_souboru(cesta, text, radek, None if colno is None else colno + 1,
                                          f"{type(e).__name__}: {e}")
    return ns, None
