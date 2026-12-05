"""Příběh domu jako jedna čtivá stránka bez webu – pro rodinu, do mobilu, k tisku.

Použití (z kořene projektu):
  pribeh_stranka.py [slug] [--slozka] [--sirka N]
      bez slugu data/pribeh.md, se slugem data/pribeh_<slug>.md
      → vystup/pribeh[_slug].html: jeden soubor s vloženými obrázky (pošle se mailem, otevře v mobilu, vytiskne)
      --slozka  → vystup/pribeh[_slug]/index.html + img/*.jpg: lehčí stránka s obrázky zvlášť (na hosting, nebo ji
                  Claude v aplikaci Claude zveřejní jako soukromý Artifact, který majitel nasdílí odkazem)
      --sirka N → delší strana obrázků v px (výchozí 1400 v jednom souboru, 1600 ve složce)

Z markdownu umí: frontmatter (title, lead, obdobi), nadpisy, odstavce, *kurzívu*, **tučné**, odkazy, citace (> …),
seznamy, jednoduché tabulky, obrázky ![popisek](/img/klic.jpg) (i vyrezy/…, zdroje/…; obrázky na řádcích hned
pod sebou = mřížka po dvou) a poznámky pod čarou [^1] → oddíl „Zdroje“ na konci. Odkazy na stránky webu
(/zdroj/<klic>/ ap.) zůstanou jen jako text, web k nim není. Poznámky <!-- … --> vynechá.
Na stránce: obrázek se kliknutím zvětší (šipky, Esc, na mobilu tažení prstem, druhým klikem plná velikost),
tmavý režim podle systému, tisk bez ovládání. Bez sítě; stránka si stáhne jen písmo Alegreya z Google Fonts
(bez internetu použije Georgii). Obrázky zmenší ImageMagick (bez něj vloží originály).
Výstup je soukromá kopie (vystup/ nejde do gitu). Než ji dáš veřejně na web, platí reference/soukromi.md a podminky.md.
"""
import base64, glob, html, json, os, re, shutil, subprocess, sys, tempfile
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import podminky  # noqa: E402
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".gif": "image/gif", ".webp": "image/webp"}

PISMO = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,500;1,400&'
         'family=Alegreya+SC:wght@400;500;700&display=swap">')

CSS = """
/* Jeden úzký sloupec jako kniha, obrázky přesahují sloupec, galerie po dvou. Barvy papíru a tmavomodrého inkoustu. */
:root{--bg:#ecebe6;--fg:#23262b;--muted:#5f656b;--line:#cdccc4;--accent:#2c4a6b;--card:#f6f5f1;
 --serif:"Alegreya",Georgia,"Palatino Linotype",serif;--caps:"Alegreya SC","Alegreya",Georgia,serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181c;--fg:#e3e1da;--muted:#9aa0a6;--line:#2d3238;
 --accent:#93b3d6;--card:#1c2025;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#15181c;--fg:#e3e1da;--muted:#9aa0a6;--line:#2d3238;--accent:#93b3d6;--card:#1c2025;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--serif);font-size:19px;line-height:1.68;
 -webkit-font-smoothing:antialiased;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
main{max-width:38em;margin:0 auto;padding-block:3.5em 5em}
header{text-align:center;margin-bottom:3em}
.nad{font-family:var(--caps);letter-spacing:.14em;color:var(--accent);font-size:.9em}
h1{font-family:var(--caps);font-weight:500;font-size:2.6em;line-height:1.1;margin:.25em 0 .4em;letter-spacing:.02em;text-wrap:balance}
.lead{font-style:italic;color:var(--muted);font-size:1.08em;margin:0 auto;max-width:32em;text-wrap:balance}
h2{font-family:var(--caps);font-weight:500;font-size:1.5em;margin:2.6em 0 .9em;text-align:center;line-height:1.25;
 letter-spacing:.03em;text-wrap:balance}
h2::before{content:"";display:block;width:3.2em;height:1px;background:var(--accent);margin:0 auto .9em;opacity:.7}
h3{font-family:var(--caps);font-weight:500;font-size:1.15em;margin:1.8em 0 .6em;letter-spacing:.03em}
p{margin:0 0 1.05em;text-align:justify;hyphens:auto}
h2+p::first-letter{float:left;font-family:var(--caps);font-size:3.3em;line-height:.85;padding:.07em .08em 0 0;color:var(--accent)}
a{color:var(--accent)}
blockquote{margin:1.4em 0;padding:.1em 0 .1em 1.2em;border-left:2px solid var(--accent);font-style:italic;color:var(--muted)}
blockquote p{text-align:left}
hr{border:0;text-align:center;margin:2.2em 0;color:var(--accent)}
hr::after{content:"⁂";font-size:1.2em}
figure{margin:2em -1.5em;background:var(--card);border:1px solid var(--line);padding:.6em .6em .4em}
figure img{display:block;width:100%;max-width:100%;height:auto;cursor:zoom-in}
figure img:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.mrizka{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.8em;margin:2em -1.5em}
.mrizka figure{margin:0}
@media (min-width:1000px){.mrizka{margin:2em -7em}figure{margin:2em -3em}.mrizka figure{margin:0}}
figcaption{font-size:.8em;color:var(--muted);text-align:center;padding:.5em .3em .2em;font-style:italic;line-height:1.45}
ul,ol{padding-left:1.2em}li{margin:.3em 0}
code{font-size:.85em}
.tabulka{overflow-x:auto;margin:1.6em 0}
table{border-collapse:collapse;font-size:.88em;width:100%}
th,td{border-bottom:1px solid var(--line);padding:.35em .6em;text-align:left;vertical-align:top}
th{font-family:var(--caps);font-weight:500;color:var(--accent)}
sup.pozn{font-size:.62em;line-height:0;margin-left:.08em}
sup.pozn a{text-decoration:none;padding:0 .12em}
.zdroje{margin-top:4em;padding-top:1.5em;border-top:1px solid var(--line);font-size:.86em;color:var(--muted)}
.zdroje h2{font-size:1.2em;color:var(--fg)}
.zdroje li{margin:.45em 0;line-height:1.5}
.zdroje .zpet{text-decoration:none;margin-left:.2em}
:target{scroll-margin-top:1.5em}
li:target{color:var(--fg)}
@media (max-width:600px){body{font-size:17.5px}figure,.mrizka{margin:1.5em 0}p{text-align:left}h1{font-size:2.1em}}
.lb{position:fixed;inset:0;z-index:50;background:rgba(10,12,15,.95);display:flex;flex-direction:column;color:#e9e6de;
 padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)}
.lb[hidden]{display:none}
.lb-plocha{flex:1;min-height:0;overflow:auto;display:flex;align-items:center;justify-content:center;padding:3.2em 3.5em .5em}
.lb-plocha img{max-width:100%;max-height:100%;object-fit:contain;cursor:zoom-in;box-shadow:0 4px 30px rgba(0,0,0,.5)}
.lb.velky .lb-plocha{display:block;padding:3.2em 1em .5em}
.lb.velky .lb-plocha img{max-width:none;max-height:none;cursor:zoom-out;margin:auto;display:block}
.lb-popis{font-size:.85em;font-style:italic;text-align:center;padding:.4em 4em 1.2em;line-height:1.45;color:#d6d2c8}
.lb-popis sup{display:none}
.lb-pocet{font-style:normal;color:#9aa0a6;margin-right:.6em;font-variant-numeric:tabular-nums}
.lb button{position:absolute;background:rgba(0,0,0,.4);border:1px solid rgba(255,255,255,.2);color:#f1eee6;font:inherit;
 font-size:1.6em;line-height:1;width:1.9em;height:1.9em;border-radius:50%;cursor:pointer}
.lb button:hover,.lb button:focus-visible{background:rgba(0,0,0,.7);outline:2px solid #93b3d6}
.lb-zavrit{top:calc(.5em + env(safe-area-inset-top,0px));right:calc(.6em + env(safe-area-inset-right,0px))}
.lb-zpet{left:calc(.5em + env(safe-area-inset-left,0px));top:50%;transform:translateY(-50%)}
.lb-dal{right:calc(.5em + env(safe-area-inset-right,0px));top:50%;transform:translateY(-50%)}
@media (max-width:600px){.lb-plocha{padding:3em .3em .3em}.lb-popis{padding:.4em 1em 1em}
 .lb-zpet,.lb-dal{top:auto;bottom:calc(.4em + env(safe-area-inset-bottom,0px));transform:none}}
@media print{.lb{display:none!important}:root{--bg:#fff;--fg:#000;--muted:#333;--card:#fff;--accent:#000}
 body{font-size:11.5pt;padding:0}main{max-width:none;padding:0}figure,.mrizka{margin:1em 0;break-inside:avoid}
 h2{break-after:avoid}a{text-decoration:none}.zdroje .zpet{display:none}}
"""

JS = """
(function(){
  var obr=[].slice.call(document.querySelectorAll('figure img'));
  if(!obr.length) return;
  var lb=document.createElement('div'); lb.className='lb'; lb.hidden=true;
  lb.setAttribute('role','dialog'); lb.setAttribute('aria-label','Zvětšený obrázek');
  lb.innerHTML='<div class="lb-plocha"><img alt=""></div><div class="lb-popis"></div>'+
    '<button class="lb-zavrit" aria-label="Zavřít">×</button><button class="lb-zpet" aria-label="Předchozí">‹</button>'+
    '<button class="lb-dal" aria-label="Další">›</button>';
  document.body.appendChild(lb);
  var plocha=lb.querySelector('.lb-plocha'), img=plocha.querySelector('img'), popis=lb.querySelector('.lb-popis'), i=0;
  function ukaz(n){
    i=(n+obr.length)%obr.length; lb.classList.remove('velky');
    img.src=obr[i].currentSrc||obr[i].src; img.alt=obr[i].alt;
    var fc=obr[i].closest('figure').querySelector('figcaption');
    popis.innerHTML='<span class="lb-pocet">'+(i+1)+' / '+obr.length+'</span>'+(fc?fc.innerHTML:'');
  }
  function otevri(n){ukaz(n); lb.hidden=false; document.body.style.overflow='hidden'; lb.querySelector('.lb-zavrit').focus();}
  function zavri(){lb.hidden=true; document.body.style.overflow=''; if(obr[i]) obr[i].focus();}
  obr.forEach(function(o,n){
    o.tabIndex=0;
    o.addEventListener('click',function(){otevri(n);});
    o.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();otevri(n);}});
  });
  lb.querySelector('.lb-zavrit').onclick=zavri;
  lb.querySelector('.lb-zpet').onclick=function(e){e.stopPropagation();ukaz(i-1);};
  lb.querySelector('.lb-dal').onclick=function(e){e.stopPropagation();ukaz(i+1);};
  img.addEventListener('click',function(e){e.stopPropagation();lb.classList.toggle('velky');});
  plocha.addEventListener('click',function(e){if(e.target===plocha) zavri();});
  document.addEventListener('keydown',function(e){
    if(lb.hidden) return;
    if(e.key==='Escape') zavri(); else if(e.key==='ArrowLeft') ukaz(i-1); else if(e.key==='ArrowRight') ukaz(i+1);
  });
  var x0=null;
  plocha.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
  plocha.addEventListener('touchend',function(e){
    if(x0===null||lb.classList.contains('velky')) return;
    var dx=e.changedTouches[0].clientX-x0; x0=null;
    if(Math.abs(dx)>50) ukaz(i+(dx<0?1:-1));
  });
})();
"""


def magick():
    """ImageMagick 7 (`magick`), na Linuxu i IM6 (`convert`); na Windows je convert.exe jiný program."""
    return (shutil.which("magick") or next(iter(sorted(glob.glob(r"C:\Program Files\ImageMagick*\magick.exe"))), None)
            or (os.name != "nt" and shutil.which("convert")))


def bez_poznamek_pro_clauda(md):
    return re.sub(r"<!--.*?-->\n?", "", md, flags=re.S)


def frontmatter(text):
    """--- klíč: hodnota --- na začátku → (slovník, zbytek textu)."""
    m = re.match(r"\ufeff?---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)(.*)", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for k, v in re.findall(r"^([A-Za-z_]\w*):[ \t]*(.*)$", m.group(1), re.M):
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
            v = v[1:-1]
        meta[k] = v
    return meta, m.group(2)


def vyber_poznamky(body):
    """Vyjme definice poznámek pod čarou ([^x]: text, pokračování odsazené) → (text bez nich, {x: text})."""
    defs, out, akt = {}, [], None
    for radek in body.split("\n"):
        m = re.match(r"\[\^([^\]\s]+)\]:[ \t]?(.*)$", radek)
        if m:
            akt = m.group(1)
            defs[akt] = m.group(2).strip()
        elif akt and radek[:1] in (" ", "\t") and radek.strip():
            defs[akt] += " " + radek.strip()
        else:
            akt = None
            out.append(radek)
    return "\n".join(out), defs


def bez_znacek(s):
    """Prostý text pro alt a title: bez poznámek pod čarou, odkazů a hvězdiček."""
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[*`]", "", s).strip()


class Stranka:
    """Markdown příběhu → HTML. `obrazek(cesta)` vrátí src obrázku, nebo None (obrázek chybí)."""

    def __init__(self, obrazek):
        self.obrazek = obrazek
        self.poradi, self.cisla, self.odkazu = [], {}, {}

    # --- řádek textu ---
    def _pozn(self, m):
        x = m.group(1)
        if x not in self.cisla:
            self.poradi.append(x)
            self.cisla[x] = len(self.poradi)
        n = self.cisla[x]
        self.odkazu[x] = self.odkazu.get(x, 0) + 1
        return f'<sup class="pozn"><a href="#pozn-{n}" id="ref-{n}-{self.odkazu[x]}">{n}</a></sup>'

    @staticmethod
    def _odkaz(m):
        text, url = m.group(1), html.unescape(m.group(2))
        if re.match(r"(https?:|mailto:)", url, re.I):
            return f'<a href="{html.escape(url)}">{text}</a>'
        return text   # stránka webu (/zdroj/…, /dum/…) nebo jiný odkaz, který mimo web nevede nikam

    def inline(self, s, poznamky=True):
        s = html.escape(s, quote=False)
        if poznamky:
            s = re.sub(r"\[\^([^\]\s]+)\]", self._pozn, s)
        # adresa smí mít jednu úroveň závorek (Wikipedie: …/Lhota_(okres_Pelhřimov))
        s = re.sub(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)(?:\s+\"[^\"]*\")?\)", self._odkaz, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\*([^*\n]+?)\*", r"<em>\1</em>", s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        return s

    # --- bloky ---
    def figura(self, cesta, popisek):
        src = self.obrazek(cesta)
        if not src:
            return ""
        alt = html.escape(bez_znacek(popisek))
        cap = f"<figcaption>{self.inline(popisek)}</figcaption>" if popisek.strip() else ""
        return f'<figure><img src="{html.escape(src)}" alt="{alt}" loading="lazy" decoding="async">{cap}</figure>'

    def tabulka(self, radky):
        bunky = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
        hlava, telo = bunky(radky[0]), [bunky(r) for r in radky[2:]]
        th = "".join(f"<th>{self.inline(c)}</th>" for c in hlava)
        tr = "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>" for r in telo)
        return f'<div class="tabulka"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

    def seznam(self, radky, cislovany):
        polozky = []
        for r in radky:
            m = re.match(r"\s*(?:[-*+]|\d+[.)])\s+(.*)", r)
            if m:
                polozky.append(m.group(1).strip())
            elif polozky:
                polozky[-1] += " " + r.strip()
        tag = "ol" if cislovany else "ul"
        return f"<{tag}>" + "".join(f"<li>{self.inline(p)}</li>" for p in polozky) + f"</{tag}>"

    def blok(self, blok):
        radky = [r.rstrip() for r in blok.split("\n") if r.strip()]
        if not radky:
            return []
        m = re.match(r"(#{1,6})\s+(.*?)\s*#*$", radky[0])
        if m:
            u = 2 if len(m.group(1)) <= 2 else 3
            return [f"<h{u}>{self.inline(m.group(2))}</h{u}>"] + self.blok("\n".join(radky[1:]))
        obr = [re.fullmatch(r"\s*!\[(.*)\]\((\S+?)(?:\s+\"[^\"]*\")?\)\s*", r) for r in radky]
        if all(obr):
            bunky = [b for b in (self.figura(o.group(2), o.group(1)) for o in obr) if b]
            return ['<div class="mrizka">' + "".join(bunky) + "</div>"] if len(bunky) > 1 else bunky
        if len(radky) == 1 and re.fullmatch(r"\s*([-*_])(\s*\1){2,}\s*", radky[0]):
            return ["<hr>"]
        if all(r.lstrip().startswith(">") for r in radky):
            text = " ".join(re.sub(r"^\s*>\s?", "", r) for r in radky)
            return [f"<blockquote><p>{self.inline(text)}</p></blockquote>"]
        if len(radky) >= 2 and radky[0].lstrip().startswith("|") and re.fullmatch(r"\s*\|?[\s:|-]+\|?\s*", radky[1]):
            return [self.tabulka(radky)]
        if re.match(r"\s*[-*+]\s+", radky[0]):
            return [self.seznam(radky, False)]
        if re.match(r"\s*\d+[.)]\s+", radky[0]):
            return [self.seznam(radky, True)]
        return [f"<p>{self.inline(' '.join(r.strip() for r in radky))}</p>"]

    def telo(self, body):
        out = []
        for blok in re.split(r"\n[ \t]*\n", body.strip()):
            out.extend(self.blok(blok))
        return "\n".join(out)

    def zdroje(self, defs):
        if not self.poradi:
            return ""
        polozky = []
        for x in self.poradi:
            n = self.cisla[x]
            text = self.inline(defs[x], poznamky=False) if x in defs else "(text poznámky chybí)"
            polozky.append(f'<li id="pozn-{n}">{text} <a class="zpet" href="#ref-{n}-1" aria-label="Zpět do textu">↩</a></li>')
        return '<section class="zdroje"><h2>Zdroje</h2><ol>' + "".join(polozky) + "</ol></section>"


def stranka(md, obrazek, nad=""):
    """Celý dokument: (html, Stranka) – Stranka nese poznámky, na které text odkazuje."""
    meta, body = frontmatter(bez_poznamek_pro_clauda(md))
    body, defs = vyber_poznamky(body)
    st = Stranka(obrazek)
    obsah = st.telo(body)
    zdroje = st.zdroje(defs)
    st.defs = defs
    st.nepouzite = [x for x in defs if x not in st.cisla]
    titulek = meta.get("title") or "Příběh domu"
    nad = " · ".join(x for x in (nad, meta.get("obdobi", "")) if x)
    hlavicka = ("<header>" + (f'<div class="nad">{html.escape(nad)}</div>' if nad else "")
                + f"<h1>{st.inline(titulek, poznamky=False)}</h1>"
                + (f'<p class="lead">{st.inline(meta["lead"], poznamky=False)}</p>' if meta.get("lead") else "") + "</header>")
    doc = ('<!doctype html><html lang="cs"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
           f"<title>{html.escape(bez_znacek(titulek))}</title>{PISMO}<style>{CSS}</style></head>"
           f"<body><main>{hlavicka}\n{obsah}\n{zdroje}</main><script>{JS}</script></body></html>")
    return doc, st


def soubor_obrazku(cesta):
    """Cesta z markdownu → soubor v projektu (/img/x.jpg = vyrezy/x.jpg, jak ho ukazuje web), nebo None."""
    c = re.split(r"[?#]", cesta)[0].lstrip("/")
    if c.startswith("img/"):
        c = "vyrezy/" + c[4:]
    plna = os.path.normpath(os.path.join(ROOT, c))
    if not plna.startswith(os.path.normpath(ROOT) + os.sep) or not os.path.isfile(plna):
        return None
    return plna


class Obrazky:
    """Zmenší obrázky do `slozka` (jednou každý) a vrátí img/<jméno>, nebo data: URI při vložení do stránky."""

    def __init__(self, slozka, sirka, vlozit):
        self.slozka, self.sirka, self.vlozit = slozka, sirka, vlozit
        self.mg = magick()
        self.hotove, self.jmena, self.chybi = {}, set(), []
        self.podminky = []   # (klíč, zpráva) obrázků, které archiv bez souhlasu nedovoluje zveřejnit, nebo s nejistým zdrojem

    def __call__(self, cesta):
        if re.match(r"https?://", cesta, re.I):
            return cesta
        plna = soubor_obrazku(cesta)
        if not plna:
            self.chybi.append(cesta)
            return None
        if plna in self.hotove:
            return self.hotove[plna]
        klic = os.path.splitext(os.path.basename(plna))[0]
        stav, zprava = podminky.posoud_obrazek(ROOT, klic)
        if stav != "ok":
            self.podminky.append((klic, zprava))
        zaklad = re.sub(r"[^\w.-]", "_", os.path.splitext(os.path.basename(plna))[0])
        jmeno, n = zaklad + ".jpg", 1
        while jmeno in self.jmena:
            n += 1
            jmeno = f"{zaklad}_{n}.jpg"
        cil = os.path.join(self.slozka, jmeno)
        if self.mg:
            subprocess.run([self.mg, plna, "-resize", f"{self.sirka}x{self.sirka}>", "-background", "#ffffff",
                            "-alpha", "remove", "-quality", "74", "-strip", "-interlace", "Plane", cil], check=True)
            mime = "image/jpeg"
        else:   # bez ImageMagicku originál
            jmeno = zaklad + os.path.splitext(plna)[1].lower()
            cil = os.path.join(self.slozka, jmeno)
            shutil.copyfile(plna, cil)
            mime = MIME.get(os.path.splitext(plna)[1].lower(), "image/jpeg")
        self.jmena.add(jmeno)
        if self.vlozit:
            with open(cil, "rb") as f:
                src = f"data:{mime};base64," + base64.b64encode(f.read()).decode()
        else:
            src = "img/" + jmeno
        self.hotove[plna] = src
        return src


def main(argv):
    if not os.path.exists(os.path.join(ROOT, "data", "STAV.md")):
        sys.exit(f"pribeh_stranka.py: {ROOT} není složka projektu (chybí data/STAV.md). "
                 "Spusť projektovou kopii z kořene projektu: python3 -I tools/pribeh_stranka.py …")
    slozka, sirka, slug, i = False, None, "", 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            print(__doc__)
            return
        if a == "--slozka":
            slozka = True
        elif a == "--sirka" and i + 1 < len(argv) and argv[i + 1].isdigit():
            sirka, i = int(argv[i + 1]), i + 1
        elif re.fullmatch(r"[a-z0-9-]+", a) and not slug:
            slug = a
        else:
            sys.exit(f"Neznámý argument: {a}\n{__doc__}")
        i += 1
    jmeno = "pribeh" + (f"_{slug}" if slug else "")
    src = os.path.join(ROOT, "data", jmeno + ".md")
    if not os.path.exists(src):
        jsou = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "data", "pribeh*.md")))
        sys.exit(f"Chybí data/{jmeno}.md. Příběhy v projektu: {', '.join(jsou) or 'žádné'}")
    sirka = sirka or (1600 if slozka else 1400)
    vystup = os.path.join(ROOT, "vystup")
    os.makedirs(vystup, exist_ok=True)
    if not os.path.exists(os.path.join(vystup, ".gitignore")):   # soukromé kopie nejdou do gitu ani ve starších projektech
        with open(os.path.join(vystup, ".gitignore"), "w", encoding="utf-8") as f:
            f.write("*\n")
    nad = ""
    try:
        with open(os.path.join(ROOT, "data", "web.json"), encoding="utf-8-sig") as f:
            nad = json.load(f).get("nazev", "") or ""
    except (OSError, ValueError):
        pass
    with open(src, encoding="utf-8-sig") as f:
        md = f.read()
    with tempfile.TemporaryDirectory() as tmp:
        if slozka:
            cil_dir = os.path.join(vystup, jmeno)
            shutil.rmtree(cil_dir, ignore_errors=True)
            os.makedirs(os.path.join(cil_dir, "img"))
            obr = Obrazky(os.path.join(cil_dir, "img"), sirka, vlozit=False)
            cil = os.path.join(cil_dir, "index.html")
        else:
            obr = Obrazky(tmp, sirka, vlozit=True)
            cil = os.path.join(vystup, jmeno + ".html")
        doc, st = stranka(md, obr, nad)
    with open(cil, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    if not obr.mg:
        print("Pozor: chybí ImageMagick (magick), obrázky jsou vložené v původní velikosti.")
    for c in obr.chybi:
        print(f"Pozor: obrázek {c} v projektu není – na stránce chybí.")
    for klic, zprava in obr.podminky:
        print(f"Pozor: obrázek {klic} – {zprava}")
    if obr.podminky:
        print("Stránku s těmito obrázky dej jen rodině, ne na veřejný web (reference/podminky.md).")
    for x in st.nepouzite:
        print(f"Pozor: poznámka [^{x}] má text, ale v příběhu na ni nic neodkazuje.")
    for x in st.poradi:
        if x not in st.defs:
            print(f"Pozor: odkaz [^{x}] nemá text poznámky.")
    velikost = sum(os.path.getsize(os.path.join(dp, fn)) for dp, _, fns in os.walk(os.path.dirname(cil)) for fn in fns) \
        if slozka else os.path.getsize(cil)
    print(f"Hotovo: {os.path.relpath(cil, ROOT)} ({velikost / 1e6:.1f} MB, obrázků {len(obr.hotove)}, poznámek {len(st.poradi)}).")
    print("Soukromá kopie (vystup/ nejde do gitu). Na veřejný web jen podle reference/soukromi.md a podminky.md.")


if __name__ == "__main__":
    main(sys.argv[1:])
