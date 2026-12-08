"""Kramerius: hledání ve fulltextu (NK nebo jiná knihovna přes Českou digitální knihovnu), text stránky, autoři díla.

Použití:
  kramerius.py 'SOLR_QUERY' [rows]                       – Kramerius NK (API v5)
      např. kramerius.py 'text_ocr:"Jan Novák" AND datum_begin:[1860 TO 1920]'
      Sloupec přístupu: public = volně; private+DNNT = čitelné po přihlášení na ndk.cz (reference/portaly.md → DNNT);
      private+onsite = jen na terminálu v knihovně (nečíst, nejde ani po přihlášení);
      private = jen v knihovně. Filtr datum_begin bere i čísla periodik (v NK mají rok jen v poli rok, nástroj ho přidá).
      Zkomoleniny z OCR (fraktura: B→V, n→u, f→s): slovo~1 = jedno písmeno jinak (~2 nepřidá nic, ve frázi nejde),
      jen u delších slov, nálezy projít a podobné jiné slovo vyloučit NOT (reference/portaly.md → Zkomoleniny).
  kramerius.py 'SOLR_QUERY' [rows] --knihovna vkol|mzk|cuni|…|kvkli|kkvhb|cbvk|svkpk|svkos|vse
      totéž v Krameriu jiné knihovny přes Českou digitální knihovnu (ČDK; pole jako u NK, nástroj je přeloží).
      Přímo na kramerius.vkol.cz, kramerius.cuni.cz… nástroje nesmí (podminky.json) – VKOL dal 403 po 4 dotazech.
      Kód knihovny je ve sloupci „knihovna“ výpisu s --knihovna vse.
      ČDK nemá všechny knihovny: kvkli (KVK Liberec), kkvhb (KK Vysočiny), cbvk (JVK České Budějovice),
      svkpk (SVK Plzeň) a svkos (MSVK Ostrava) se ptají přímo; vse = ČDK i ony.
  kramerius.py 'SOLR_QUERY' [počet] --tituly
      kolik stránek s nálezem má který titul (ČDK včetně NK, bez knihoven mimo ni), nejčastější první; počet titulů výchozí 30.
      Z tisíců nálezů obce ukáže, které noviny a úřední listy stojí za čtení. Přesný název pak do root_title:"…".
  kramerius.py knihy <kmen názvu obce> [další kmen …] [počet]
      knihy (ČDK včetně NK), v jejichž názvu je obec: kmen společný jménu i přídavnému jménu (Žamberk, „Paměti
      žamberské“, Žambersko → žamber), víc kmenů = nebo. Najde místní dějiny, paměti a vlastivědy, které hledání
      ve fulltextu podle jmen a čísel domů mine (stará čísla, OCR). Přístup: public, DNNT (po přihlášení), jen knihovna.
  kramerius.py text <pid> ['regulární výraz']
      OCR text veřejné stránky (z kterékoli knihovny; má-li ji NK, z NK přímo); s výrazem jen okolí nálezů (±300 znaků).
  kramerius.py stranky <uuid> [--pid]
      licence po stránkách: kolik stran knihy (dílu, čísla periodika; u stránky celé knihy) je veřejných, po přihlášení (DNNT) a jen v knihovně,
      a které strany jsou veřejné; --pid ke každé veřejné straně pid pro `text`. Neveřejná kniha mívá veřejné díly
      nebo strany (KVK Liberec: kniha „private“, všech 151 stran „public“; 6. 12. 2026).
  kramerius.py autori <uuid>
      autoři díla z katalogu (MODS přes ČDK) s roky narození a úmrtí a konec ochrany: 1. 1. roku úmrtí
      posledního autora + 71. Licence „public“ v ČDK NEZNAMENÁ volné dílo (plán Olomouce 1946: „public“,
      autor † 1974) – obrázek do výstupu až podle tohohle výpisu (reference/podminky.md, „Kramerius, volné dílo“).
"""
import os, re, sys, json, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8 (cp1250 neumí třeba „→“)
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I nepřidá složku skriptu sama
import slusne; slusne.instaluj()   # společný limit rychlosti k webům archivů (slusne.py)

NK_API = "https://kramerius5.nkp.cz/search/api/v5.0/"
NK = NK_API + "search"
CDK = "https://api.ceskadigitalniknihovna.cz/search/api/client/v7.0/"   # Krameria většiny knihoven
CDK_ODKAZ = "https://www.ceskadigitalniknihovna.cz/uuid/"
MIMO_CDK = {"kvkli": ("https://kramerius.kvkli.cz/search/api/client/v7.0/", "https://kramerius.kvkli.cz/uuid/"),
            "kkvhb": ("https://kramerius.kkvysociny.cz/search/api/client/v7.0/", "https://kramerius.kkvysociny.cz/uuid/"),
            "cbvk": ("https://kramerius.cbvk.cz/search/api/client/v7.0/", "https://kramerius.cbvk.cz/uuid/"),
            "svkpk": ("https://kramerius.svkpk.cz/search/api/client/v7.0/", "https://kramerius.svkpk.cz/uuid/"),
            "svkos": ("https://kramerius.msvk.cz/search/api/client/v7.0/", "https://kramerius.msvk.cz/uuid/")}
# Krameria, která v ČDK nejsou (Reichenberger Zeitung: NK 40 ročníků, KVK 79; okresní noviny Velkomeziříčska jen v KK
# Vysočiny, Budweiser Zeitung jen v JVK, Pilsner Zeitung jen v SVK Plzeň; 5. 12. 2026), (API, odkaz).
# Seznam všech: registr.digitalniknihovna.cz. Další knihovnu přidat jen s ověřenými podmínkami a záznamem
# v podminky.json – přímé dotazy některé knihovny blokují (VKOL).
CDK_POLE = {"fedora.model": "model", "root_title": "root.title", "datum_begin": "date_range_start.year",
            "datum_str": "date.str", "dostupnost": "accessibility", "PID": "pid"}   # pole NK (K5) → ČDK (K7)
PID = re.compile(r"uuid:[0-9a-f-]{36}")   # pid jde do adresy API: žádná lomítka ani tečky
# Stránky periodik mají v NK datum_begin 0 a rok jen v poli „rok“: filtr datum_begin by je vyřadil všechny
# (Reichenberger Zeitung: 31 stránek → 0, 5. 12. 2026). ČDK má rok i u periodik v date_range_start.year.
DATUM_BEGIN = re.compile(r"\bdatum_begin:(\[[^\]]*\]|\d+)")
MODS = {"m": "http://www.loc.gov/mods/v3"}
OCHRANA_LET = 70   # § 27 autorského zákona: 70 let po smrti posledního autora, počítá se od 1. 1. dalšího roku


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": slusne.UA}), timeout=90) as r:
        return r.read()


def cdk_dotaz(q):
    """Dotaz s poli Krameria NK přeložený na pole ČDK (Kramerius 7)."""
    return re.sub(r"\b(" + "|".join(map(re.escape, CDK_POLE)) + r"):", lambda m: CDK_POLE[m.group(1)] + ":", q)


def nk_dotaz(q):
    """Dotaz pro NK: filtr datum_begin doplní polem rok, aby nevyřadil stránky periodik."""
    return DATUM_BEGIN.sub(lambda m: f"(datum_begin:{m[1]} OR rok:{m[1]})", q)


def hledej_nk(q, rows):
    p = {'q': nk_dotaz(q) + ' AND fedora.model:page', 'fl': 'PID,root_title,root_pid,datum_str,details,dostupnost,dnnt,dnnt-labels',
         'rows': rows, 'wt': 'json', 'hl': 'true', 'hl.fl': 'text_ocr', 'hl.fragsize': '250'}
    d = json.loads(get(NK + '?' + urllib.parse.urlencode(p)))
    print('found', d['response']['numFound'])
    hl = d.get('highlighting', {})
    for x in d['response']['docs']:
        h = ' | '.join(hl.get(x['PID'], {}).get('text_ocr', []))[:400].replace('\n', ' ')
        pristup = x.get('dostupnost') or '?'
        stitky = x.get('dnnt-labels')   # dnnt=true platí i pro „covid“ (dnes jen terminál), čitelné je jen „dnnto“
        if pristup == 'private' and ('dnnto' in stitky if stitky else x.get('dnnt')):
            pristup = 'private+DNNT'
        det = str(x['details'][0]).split()[0] if x.get('details') else ''
        print('-', x.get('datum_str'), '|', str(x.get('root_title'))[:60], '| s.', det, '|', x['PID'], '|', pristup)
        if h:
            print('   ', h)


def duvod(e):
    return f"HTTP {e.code}" if isinstance(e, urllib.error.HTTPError) else str(getattr(e, "reason", e))


def neprohledano(kde, e):
    """Varování místo tracebacku: uživatel i Claude musí vědět, které knihovny zůstaly neprohledané."""
    print(f"POZOR: {kde} neodpověděla ({duvod(e)}) – její knihovny zůstaly NEPROHLEDANÉ, nález tam nevyloučen. "
          "Zkus to později.", file=sys.stderr)


def hledej_k7(api, odkaz, q, rows, knihovna=None):
    """Hledání v Krameriu 7 (ČDK nebo knihovna mimo ni). Úryvky ČDK nevrací (HTTP 400), KVK prázdné –
    okolí nálezu ukáže `text <pid> 'výraz'`."""
    q = f"({cdk_dotaz(q)}) AND model:page"
    if knihovna:
        q += f" AND cdk.collection:{re.sub(r'[^a-z0-9_-]', '', knihovna.lower())}"
    p = {"q": q, "fl": "pid,root.title,root.pid,date.str,page.number,licenses.facet,cdk.collection", "rows": rows}
    d = json.loads(get(api + "search?" + urllib.parse.urlencode(p)))
    print("found", d["response"]["numFound"])
    for x in d["response"]["docs"]:
        # pole accessibility v ČDK neplatí (VKOL „onsite“ hlásí public, 13. 11. 2026) – přístup podle licencí
        lic = sorted(set(x.get("licenses.facet") or []))
        pristup = "public" if "public" in lic else ("private+" + "+".join(lic) if lic else "private")
        print("-", x.get("date.str"), "|", str(x.get("root.title"))[:60], "| s.", x.get("page.number", ""), "|", x["pid"],
              "|", pristup, "|", ",".join(x.get("cdk.collection") or []))
    print(f"Odkaz: {odkaz}<pid>. „public“ = čitelné, ne volné dílo: před použitím obrázku kramerius.py autori <pid>.")


def hledej_jinde(q, rows, knihovna):
    """Jiná knihovna: přes ČDK, knihovny mimo ni přímo; vse = obojí. Výpadek jedné nezastaví ostatní."""
    knihovna = knihovna.lower()
    mimo = [(f"Kramerius {k} (mimo ČDK)", *MIMO_CDK[k], None) for k in MIMO_CDK if knihovna in (k, "vse")]
    cdk = [] if knihovna in MIMO_CDK else [("Česká digitální knihovna (ČDK)", CDK, CDK_ODKAZ,
                                             None if knihovna == "vse" else knihovna)]
    chyba = False
    for nazev, api, odkaz, sbirka in cdk + mimo:
        if knihovna == "vse":
            print(f"== {nazev}", flush=True)   # před případné varování na stderr
        try:
            hledej_k7(api, odkaz, q, rows, sbirka)
        except (urllib.error.URLError, TimeoutError) as e:
            neprohledano(nazev, e)
            chyba = True
    if chyba and knihovna not in MIMO_CDK:
        print(f"ČDK navíc nemá všechny knihovny; mimo ni: --knihovna {' / '.join(MIMO_CDK)}.", file=sys.stderr)
    return not chyba


def adresa_textu(pid, knihovny, api=CDK):
    """Odkud číst OCR stránky. Má-li ji NK, tak přímo z NK: ČDK u díla ve víc knihovnách řídí přístup přísnější kopií
    (Chytilův adresář 1915: NK public, MZK jen po přihlášení → ČDK 403, NK text vydá; 26. 11. 2026)."""
    if "nkp" in knihovny:
        return f"{NK_API}item/{pid}/streams/TEXT_OCR"
    return f"{api}items/{pid}/ocr/text"


def zaznam(api, pid, fl):
    return next(iter(json.loads(get(api + "search?" + urllib.parse.urlencode({"q": f'pid:"{pid}"', "fl": fl})))
                     ["response"]["docs"]), None)


def najdi_pid(pid, fl):
    """(api, záznam) z ČDK, jinak z Krameria mimo ni; (None, None), když ho nemá nikdo."""
    try:
        if x := zaznam(CDK, pid, fl):
            return CDK, x
    except (urllib.error.URLError, TimeoutError) as e:
        neprohledano("Česká digitální knihovna (ČDK)", e)
    for kod, (api, _) in MIMO_CDK.items():
        if x := zaznam(api, pid, fl):
            return api, {**x, "cdk.collection": [kod]}
    return None, None


def dekoduj(b):
    """OCR stránky: některé knihovny ho dávají v UTF-16 (s BOM i bez); čtený jako UTF-8 je rozsypaný
    na znaky s mezerami a otazníky (Paměti žamberské, NK 8. 12. 2026)."""
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return b.decode("utf-16", "replace")
    if len(b) > 1 and b.count(0) > len(b) // 4:   # bez BOM: každý druhý bajt nula
        return b.decode("utf-16-le" if b[1::2].count(0) > b[::2].count(0) else "utf-16-be", "replace")
    return b.decode("utf-8-sig", "replace")


def text(pid, vzor=None):
    api, x = najdi_pid(pid, "pid,cdk.collection")
    if not api:
        sys.exit(f"{pid}: stránku nemá ČDK ani {', '.join(MIMO_CDK)} (nebo ČDK neodpovídá)")
    # stejný pid mívá víc knihoven s různým přístupem (Reichenberger Zeitung: NK jen DNNT, KVK veřejně)
    adresy = [adresa_textu(pid, x.get("cdk.collection") or [], api)] + [f"{a}items/{pid}/ocr/text"
                                                                          for a, _ in MIMO_CDK.values() if a != api]
    for adresa in adresy:
        try:
            t = re.sub(r"\s+", " ", dekoduj(get(adresa)))
            break
        except urllib.error.HTTPError as e:
            if e.code not in (403, 404):
                raise
    else:
        sys.exit(f"{pid}: text stránky není veřejný v žádné knihovně (neveřejné čte uživatel sám, reference/portaly.md → DNNT)")
    if not vzor:
        print(t)
        return
    nalezy = list(re.finditer(vzor, t, re.I))
    for m in nalezy:
        print(f"…{t[max(0, m.start() - 300):m.end() + 300]}…\n")
    print(f"{len(nalezy)} nálezů „{vzor}“ na stránce {pid}")


def rok_umrti(datum):
    """„1843-1903“ → 1903; „1880-“, „nar. 1880“ → None (žije, nebo úmrtí neznámé)."""
    roky = re.findall(r"\b(1[0-9]\d\d|20\d\d)\b", datum or "")
    if len(roky) >= 2 or re.search(r"zem[řr]|†|\bd\.", datum or "", re.I):
        return int(roky[-1]) if roky else None
    return None


def autori_z_mods(xml):
    """[(jméno, data, role)] a rok vydání z MODS (první záznam)."""
    koren = ET.fromstring(xml)
    mods = koren if koren.tag.endswith("}mods") else koren.find("m:mods", MODS)
    if mods is None:
        return [], None
    out = []
    for n in mods.findall("m:name", MODS):
        jmeno = ", ".join(p.text.strip() for p in n.findall("m:namePart", MODS) if p.text and p.get("type") != "date")
        datum = " ".join(p.text.strip() for p in n.findall("m:namePart[@type='date']", MODS) if p.text)
        role = ", ".join(r.text.strip() for r in n.findall("m:role/m:roleTerm", MODS) if r.text)
        if jmeno:
            out.append((jmeno, datum, role))
    vydano = next((v.text for v in mods.iter(f"{{{MODS['m']}}}dateIssued") if v.text), None)
    return out, vydano


def konec_ochrany(autori, vydano):
    """(rok, kdy je dílo volné – 1. 1. toho roku – nebo None, vysvětlení)."""
    if not autori:
        m = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", vydano or "")
        if not m:
            return None, "autor ani rok vydání v katalogu nejsou – ověř v katalogu knihovny"
        return int(m.group(1)) + OCHRANA_LET + 1, "autor v katalogu není: anonymní dílo je chráněné 70 let od zveřejnění – ověř, že autor opravdu neznámý (mapy: kreslič, vydavatel)"
    roky = [rok_umrti(d) for _, d, _ in autori]
    znamy = max((r for r in roky if r), default=None)
    if None in roky and not (znamy and znamy + OCHRANA_LET + 1 > time.localtime().tm_year):
        return None, "u někoho chybí rok úmrtí (žije, nebo neznámý) – dohledej ho (Wikidata, NK autority), do té doby chráněné"
    return znamy + OCHRANA_LET + 1, f"autor zemřel {znamy}" + (", u dalšího rok úmrtí chybí (může být i déle)" if None in roky else "")


def autori(pid):
    api, x = najdi_pid(pid, "pid,root.pid,root.title,model,date.str,licenses,accessibility,cdk.collection")
    if not api:
        sys.exit(f"{pid} v České digitální knihovně ani v {', '.join(MIMO_CDK)} není")
    koren = x.get("root.pid") or pid
    print(f"{x.get('root.title')} ({x.get('date.str') or '?'}), {koren}, knihovna {','.join(x.get('cdk.collection') or [])}, "
          f"přístup {x.get('accessibility')}, licence {','.join(x.get('licenses') or []) or '–'}")
    seznam, vydano = autori_z_mods(get(f"{api}items/{koren}/metadata/mods"))
    if not seznam and koren != pid:   # příloha nebo svazek s vlastními autory
        seznam, vydano2 = autori_z_mods(get(f"{api}items/{pid}/metadata/mods"))
        vydano = vydano or vydano2
    for jmeno, datum, role in seznam:
        print(f"  {jmeno}{f' ({datum})' if datum else ' (data v katalogu nejsou)'}{f' – {role}' if role else ''}")
    rok, proc = konec_ochrany(seznam, vydano)
    if rok is None:
        print(f"Volné dílo: NEOVĚŘENO – {proc}.")
    elif rok <= time.localtime().tm_year:
        print(f"Volné dílo od 1. 1. {rok} ({proc}). Do zdroje „Kramerius, volné dílo“ a citace: název, rok, autor, "
              "knihovna, trvalý odkaz " + trvaly_odkaz(api, koren))
    else:
        print(f"CHRÁNĚNÉ do 31. 12. {rok - 1} ({proc}): obrázek do výstupu ne, jen fakta s citací.")
    print("Katalog bývá neúplný (kreslič, spoluautor mapy): projdi i titulní list nebo tiráž.")


VEREJNE = "licenses.facet:public"
DNNT = f"licenses.facet:(dnnto OR dnntonline) AND -{VEREJNE}"   # čitelné po přihlášení na ndk.cz
MAX_STRAN = 3000   # víc má jen periodikum: všechny strany vypíše jen pro jeho číslo


def poradi(x):
    """Pořadí strany v knize: díl, pak pořadí v dílu. page.index se opakuje, když je díl naskenovaný dvakrát
    (KVK Liberec, 6. 12. 2026), rels_ext_index.sort ne."""
    return x.get("own_parent.pid") or "", x.get("rels_ext_index.sort", -1)


def rozsahy(stranky):
    """Veřejné strany po dílech jako souvislé úseky: [(název dílu, [(první, poslední)])]."""
    dily = {}
    for x in sorted(stranky, key=poradi):
        useky = dily.setdefault(x.get("own_parent.pid"), (x.get("own_parent.title") or "?", []))[1]
        if useky and poradi(x)[1] == poradi(useky[-1][1])[1] + 1:
            useky[-1][1] = x
        else:
            useky.append([x, x])
    return [(nazev, [(a.get("page.number") or "?", b.get("page.number") or "?") for a, b in useky])
            for nazev, useky in dily.values()]


def stranky(pid, s_pid=False):
    api, x = najdi_pid(pid, "pid,root.pid,root.title,model,date.str,licenses,cdk.collection")
    if not api:
        sys.exit(f"{pid} v České digitální knihovně ani v {', '.join(MIMO_CDK)} není")
    koren = x.get("root.pid") or pid
    if x.get("model") == "page":   # stránka z hledání: počítat celou knihu
        pid, x = koren, zaznam(api, koren, "pid,root.pid,root.title,date.str,licenses,cdk.collection") or x
    # díl nebo číslo periodika: jen jeho strany (ČDK neumí hvězdičku na začátku, pid_paths:*uuid* = HTTP 500)
    q = f'{"root.pid" if pid == koren else "own_parent.pid"}:"{pid}" AND model:page'
    p = {"q": q, "rows": "0", "facet": "true", "facet.query": [VEREJNE, DNNT]}
    d = json.loads(get(api + "search?" + urllib.parse.urlencode(p, doseq=True)))
    celkem, fq = d["response"]["numFound"], d["facet_counts"]["facet_queries"]
    verejne, dnnt = fq[VEREJNE], fq[DNNT]
    print(f"{x.get('root.title')} ({x.get('date.str') or '?'}), {pid}, knihovna {','.join(x.get('cdk.collection') or [])}, "
          f"licence záznamu {','.join(x.get('licenses') or []) or '– (neveřejný)'}")
    if not celkem:
        sys.exit(f"{pid}: přímo pod ním žádné strany nejsou – zadej uuid knihy, dílu nebo čísla periodika (ne ročníku)")
    print(f"stran {celkem}: veřejných {verejne}, po přihlášení na ndk.cz (DNNT) {dnnt}, jen v knihovně {celkem - verejne - dnnt}")
    if verejne < celkem:
        kod = next((k for k, (a, _) in MIMO_CDK.items() if a == api), (x.get("cdk.collection") or ["vse"])[0])
        print(f"Neveřejné strany se slovem (čísla stran uživateli do knihovny; DNNT čtecí list z dnnt.py): kramerius.py "
              f"'root.pid:\"{koren}\" AND text_ocr:Slovo' 50 --knihovna {kod}")
    if not verejne:
        return
    p = {"q": f"{q} AND {VEREJNE}", "fl": "pid,page.number,rels_ext_index.sort,own_parent.pid,own_parent.title", "rows": MAX_STRAN}
    docs = json.loads(get(api + "search?" + urllib.parse.urlencode(p)))["response"]["docs"]
    print("Veřejné strany (text: kramerius.py text <pid>; obrázek až po kramerius.py autori):")
    if s_pid:
        for x in sorted(docs, key=poradi):
            print(f"  {x.get('own_parent.title') or '?'} | s. {x.get('page.number') or '?'} | {x['pid']}")
    else:
        for nazev, useky in rozsahy(docs):
            print(f"  {nazev}: s. " + ", ".join(a if a == b else f"{a}–{b}" for a, b in useky))
    if verejne > len(docs):
        print(f"Vypsáno {len(docs)} z {verejne}: zadej uuid čísla periodika.")


def tituly(q, pocet):
    """Nálezy po titulech přes ČDK: v NK je root_title rozdělený na slova, facet by vrátil slova místo názvů."""
    p = {"q": f"({cdk_dotaz(q)}) AND model:page", "rows": 0, "facet": "true", "facet.field": "root.title",
         "facet.limit": pocet, "facet.mincount": 1}
    try:
        d = json.loads(get(CDK + "search?" + urllib.parse.urlencode(p)))
    except (urllib.error.URLError, TimeoutError) as e:
        neprohledano("Česká digitální knihovna (ČDK)", e)
        return False
    print("found", d["response"]["numFound"])
    f = d["facet_counts"]["facet_fields"]["root.title"]   # Solr: plochý seznam titul, počet, titul, …
    for titul, n in zip(f[::2], f[1::2]):
        print(f"{n:7} | {titul}")
    return True


def knihy(kmeny, pocet):
    """Knihy s obcí v názvu: titles.search v ČDK je dělený na slova, kmen* chytí i přídavné jméno."""
    kmeny = [re.sub(r"[^\w-]", "", k.lower()) for k in kmeny]
    if not all(kmeny):
        sys.exit("knihy: zadej kmen názvu obce, např. kramerius.py knihy žamber")
    q = "(" + " OR ".join(f"titles.search:{k}*" for k in kmeny) + ") AND model:monograph"
    p = {"q": q, "fl": "pid,title.search,date.str,licenses.facet", "rows": pocet, "sort": "date_range_start.year asc"}
    try:
        d = json.loads(get(CDK + "search?" + urllib.parse.urlencode(p)))
    except (urllib.error.URLError, TimeoutError) as e:
        neprohledano("Česká digitální knihovna (ČDK)", e)
        return False
    print("found", d["response"]["numFound"])
    for x in d["response"]["docs"]:
        lic = set(x.get("licenses.facet") or [])
        pristup = "public" if "public" in lic else ("DNNT" if lic & {"dnnto", "dnntonline"} else "jen knihovna")
        print("-", x.get("date.str") or "?", "|", str(x.get("title.search"))[:110], "|", x["pid"], "|", pristup)
    print(f"Odkaz: {CDK_ODKAZ}<pid>. Dějiny domů po číslech hledej v knize: 'root_title:\"<název>\" AND text_ocr:<čp. nebo jméno>'.")
    return True


def trvaly_odkaz(api, pid):
    return next((odkaz for a, odkaz in MIMO_CDK.values() if a == api), CDK_ODKAZ) + pid


def main(a):
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if a[0] in ("text", "autori", "stranky"):
        if len(a) < 2 or not PID.fullmatch(a[1]):
            sys.exit(f"{a[0]}: zadej pid ve tvaru uuid:xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx")
        if a[0] == "stranky":
            stranky(a[1], "--pid" in a[2:])
        elif a[0] == "text":
            text(a[1], a[2] if len(a) > 2 else None)
        else:
            autori(a[1])
        return
    if a[0] == "knihy":
        kmeny = a[1:]
        pocet = kmeny.pop() if kmeny and kmeny[-1].isdigit() else "50"
        if not knihy(kmeny, pocet):
            sys.exit(1)
        return
    if "--tituly" in a:
        a = [x for x in a if x != "--tituly"]
        if not a:
            sys.exit("--tituly: chybí dotaz, např. kramerius.py 'text_ocr:Obec' --tituly")
        if not tituly(a[0], a[1] if len(a) > 1 else "30"):
            sys.exit(1)
        return
    knihovna = None
    if "--knihovna" in a:
        i = a.index("--knihovna")
        if i + 1 >= len(a):
            sys.exit("--knihovna: chybí kód (vkol, mzk, cuni… nebo vse)")
        knihovna = a[i + 1]
        a = a[:i] + a[i + 2:]
    q, rows = a[0], a[1] if len(a) > 1 else '30'
    if knihovna:
        if not hledej_jinde(q, rows, knihovna):
            sys.exit(1)
    else:
        hledej_nk(q, rows)


if __name__ == "__main__":
    main(sys.argv[1:])
