"""Založí nový projekt dějin domu / obce ze šablony skillu.

Použití: python3 <skill>/tools/novy_projekt.py <cílová složka> [--bez-webu]

--bez-webu: projekt jen s daty (web/ se nezaloží ani neaktualizuje), třeba když stačí PDF nebo přepisy.

Vytvoří: data/ (prázdné kostry nebo ukázka), web/ (Astro web, ne s --bez-webu), tools/ (kopie nástrojů),
vyrezy/, zdroje/, dokumenty/, pracovni/, CLAUDE.md, .gitignore, .gitattributes (konce řádků LF i na Windows)
a .claude/launch.json (náhled v Claude desktop), v .claude/settings.json hook tools/hlidac.py
(síť k archivům jen přes slusne.py – existující nastavení zůstane).
Existující data nepřepisuje.
Odkazy (symlinky): složky, do kterých nástroj zapisuje (data/, web/ a podsložky šablony, tools/, .claude/), odkazem
být nesmí – nástroj pak skončí dřív, než cokoli změní. Odkazy jinde (pracovni/…, .claude/skills/…) jsou v pořádku.
Aktualizace staršího projektu (znovu spustit na stejnou složku): tools/ se přepíše vždy a soubory webu,
které se liší od nové šablony, taky – jejich staré verze se nejdřív uloží do pracovni/zaloha_web_<datum>/.
"""
import filecmp, json, os, shutil, sys, time
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8 (cp1250 neumí třeba „→“)
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VYNECHAT = ("node_modules", "dist", ".astro", "__pycache__")   # složky šablony, které se nekopírují
# Soubory šablony pod jiným jménem: adresář pluginů Anthropicu nepřijme package.json se „scripts“ ani .npmrc
# od neověřených autorů; v projektu musí mít správné jméno.
PREJMENOVAT = {"package.sablona.json": "package.json", "npmrc.sablona": ".npmrc"}


def copy(src, out):
    if os.path.islink(out):   # nepsat přes symlink mimo projekt
        os.remove(out)
    shutil.copy2(src, out)


def odkazy_v_cilech(dst, s_webem):
    """Složky projektu, do kterých se bude zapisovat a které jsou odkazem jinam (zápis by šel mimo projekt)."""
    cile = [os.path.join(dst, d) for d in ("tools", ".claude")]
    for sub in ("data", "web") if s_webem else ("data",):
        src = os.path.join(SKILL, "template", sub)
        for base, dirs, _ in os.walk(src):
            dirs[:] = [d for d in dirs if d not in VYNECHAT]
            cile.append(os.path.normpath(os.path.join(dst, sub, os.path.relpath(base, src))))
    return [c for c in cile if os.path.islink(c)]


def stejny_text(a, b):
    """Stejný obsah bez ohledu na konce řádků (.sh v projektu má vždy LF, skill na Windows může mít CRLF)."""
    with open(a, "rb") as fa, open(b, "rb") as fb:
        return fa.read().replace(b"\r\n", b"\n") == fb.read().replace(b"\r\n", b"\n")


def copy_tree(src, dst, backup=None):
    """Zkopíruje chybějící soubory. S backup= přepíše i ty, které se liší, a starou verzi uloží do backup/."""
    changed = []
    for base, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in VYNECHAT]
        rel = os.path.relpath(base, src)
        os.makedirs(os.path.join(dst, rel), exist_ok=True)
        for f in files:
            cil = PREJMENOVAT.get(f, f)
            new, out = os.path.join(base, f), os.path.join(dst, rel, cil)
            if not os.path.lexists(out):
                copy(new, out)
            elif backup and (os.path.islink(out) or not filecmp.cmp(new, out, shallow=False)):
                keep = os.path.join(backup, os.path.normpath(os.path.join(rel, cil)))
                os.makedirs(os.path.dirname(keep), exist_ok=True)
                if not os.path.islink(out):
                    shutil.copy2(out, keep)
                copy(new, out)
                changed.append(os.path.normpath(os.path.join(rel, cil)))
    return changed


# $CLAUDE_PROJECT_DIR zůstává na složce, kde session začala, i když se pak přesune do projektu: proto záloha
# tools/ v aktuální složce. Chybějící soubor zamítne srozumitelně (Python by skončil kódem 2 = zamítnutí bez vysvětlení,
# a kde chybí `python`, kódem 127 = hook tiše vypnutý).
HOOK = ('f="$CLAUDE_PROJECT_DIR/tools/hlidac.py"; [ -f "$f" ] || f=tools/hlidac.py; '
        '[ -f "$f" ] || { echo "Hlídač archivů (tools/hlidac.py) není ve složce projektu ani v aktuální složce. '
        'Ukonči Claude Code a spusť ho znovu ze složky projektu." >&2; exit 2; }; '
        'python3 -I "$f" 2>/dev/null || python -I -X utf8 "$f"')   # Windows: python3 bývá nefunkční alias
STARE_HOOKY = ('python3 -I "$CLAUDE_PROJECT_DIR/tools/hlidac.py" 2>/dev/null || '
               'python -I -X utf8 "$CLAUDE_PROJECT_DIR/tools/hlidac.py"',)


def pridej_hook(dst):
    """Hook tools/hlidac.py do .claude/settings.json projektu (síť k archivům jen přes slusne.py).
    Existující nastavení zůstane, hook se přidá jen jednou; starý příkaz z dřívější verze nahradí."""
    path = os.path.join(dst, ".claude", "settings.json")
    if os.path.islink(path):   # sdílené nastavení jinde – nepřepisovat
        print(f"POZOR: {path} je odkaz jinam – hook hlidac.py nepřidán (přidej ho tam ručně)")
        return
    try:
        cfg = json.load(open(path, encoding="utf-8-sig")) if os.path.exists(path) else {}
    except ValueError:
        print(f"POZOR: {path} není platný JSON – hook hlidac.py nepřidán (oprav soubor a spusť znovu)")
        return
    pre = cfg.setdefault("hooks", {}).setdefault("PreToolUse", [])
    hooky = [h for m in pre for h in m.get("hooks", []) if "hlidac.py" in h.get("command", "")]
    stare = [h for h in hooky if h["command"] in STARE_HOOKY]
    for h in stare:
        h["command"] = HOOK
    if hooky and not stare:
        return
    if not hooky:
        pre.append({"matcher": "Bash|WebFetch", "hooks": [{"type": "command", "command": HOOK, "timeout": 60}]})
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main():
    s_webem = "--bez-webu" not in sys.argv[1:]
    args = [a for a in sys.argv[1:] if a != "--bez-webu"]
    if len(args) != 1 or args[0].startswith("-"):
        sys.exit(__doc__)
    dst = os.path.abspath(os.path.expanduser(args[0]))
    odkazy = odkazy_v_cilech(dst, s_webem)
    if odkazy:
        sys.exit("Projekt nezměněn: tyhle složky jsou odkazem jinam a zápis by šel mimo projekt:\n"
                 + "\n".join(f"  {os.path.relpath(c, dst)} → {os.path.realpath(c)}" for c in odkazy)
                 + "\nNahraď je skutečnými složkami (obsah zkopíruj) a spusť znovu.")
    os.makedirs(dst, exist_ok=True)
    copy_tree(os.path.join(SKILL, "template", "data"), os.path.join(dst, "data"))
    changed = []
    if s_webem:
        web = os.path.join(dst, "web")
        backup = os.path.join(dst, "pracovni", "zaloha_web_" + time.strftime("%Y%m%d-%H%M%S"))
        changed = copy_tree(os.path.join(SKILL, "template", "web"), web, backup if os.path.isdir(web) else None)
    tools = os.path.join(dst, "tools")
    os.makedirs(tools, exist_ok=True)
    zaloha_nastroju = os.path.join(dst, "pracovni", "zaloha_tools_" + time.strftime("%Y%m%d-%H%M%S"))
    upravene = []
    for f in os.listdir(os.path.join(SKILL, "tools")):
        if f.endswith((".py", ".sh", ".json")) and f != "novy_projekt.py":   # .json: podminky.json
            new, out = os.path.join(SKILL, "tools", f), os.path.join(tools, f)
            if os.path.isfile(out) and not os.path.islink(out) and not stejny_text(new, out):
                os.makedirs(zaloha_nastroju, exist_ok=True)   # vlastní úprava (nebo starší verze) – nepřijde nazmar
                shutil.copy2(out, os.path.join(zaloha_nastroju, f))
                upravene.append(f)
            copy(new, out)   # nástroje vždy aktualizovat
            if f.endswith(".sh"):   # skill naklonovaný na Windows (core.autocrlf) má CRLF – Git Bash by skript nespustil
                p = os.path.join(tools, f)
                data = open(p, "rb").read()
                if b"\r\n" in data:
                    open(p, "wb").write(data.replace(b"\r\n", b"\n"))
    for d in ("vyrezy", "zdroje", "dokumenty", "pracovni"):
        os.makedirs(os.path.join(dst, d), exist_ok=True)
    os.makedirs(os.path.join(dst, ".claude"), exist_ok=True)
    for name in ("CLAUDE.md", ".gitignore", ".gitattributes", "poznamky_pro_skill.md", os.path.join(".claude", "launch.json")):
        out = os.path.join(dst, name)
        if not os.path.lexists(out):
            copy(os.path.join(SKILL, "template", name), out)
    pridej_hook(dst)
    copy(os.path.join(SKILL, "VERZE"), os.path.join(dst, ".skill_verze"))   # SKILL.md podle něj nabídne aktualizaci
    print("Projekt připraven:", dst)
    if upravene:
        print(f"Nástroje aktualizovány ({len(upravene)}). Předchozí verze jsou v {zaloha_nastroju} – "
              "pokud jste některý upravovali, převezměte úpravu ze zálohy.")
    if changed:
        print(f"Web aktualizován na novou šablonu ({len(changed)} souborů). Původní verze jsou v {backup}:")
        for f in changed:
            print("  web/" + f)
        print("Pokud jste vzhled webu upravovali, převezměte úpravy ze zálohy (vlastní bloky patří do web/src/doplnky/, ty aktualizace nepřepíše). Pak `npm ci` a `npm run data` ve web/.")


if __name__ == "__main__":
    main()
