#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""鹿走 · 发布流水线

    python3 scripts/luzou.py build            建站并逐回核数（iframe=2、字数、节数）
    python3 scripts/luzou.py figs [lu00N]     渲图＋抽 SVG＋check_fig
    python3 scripts/luzou.py links <N>        现算四条链接（页、图一二、raw）
    python3 scripts/luzou.py publish "<msg>"  build → git → push → 验链
    python3 scripts/luzou.py verify           仅验链（重试）
    python3 scripts/luzou.py new <N>          生成第 N 回母本与图模块骨架
"""
import os, re, sys, json, time, glob, html, subprocess, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
BOOK = os.path.join(ROOT, "book")
SITE = "https://q1z2q3-debug.github.io/daokedao-luzou"
RAW = "https://raw.githubusercontent.com/q1z2q3-debug/daokedao-luzou/main/book/"


def sh(cmd, cwd=ROOT, check=True):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode:
        print(r.stdout, r.stderr)
        raise SystemExit("fail: " + cmd)
    return r.stdout.strip()


# ---------- build ----------
def build(verbose=True):
    sh("python3 scripts/build_site.py")
    rows = []
    for f in sorted(glob.glob(os.path.join(BOOK, "LU*.md"))):
        slug = os.path.basename(f)[:5].lower()
        page = os.path.join(DOCS, "hui", slug + ".html")
        if not os.path.exists(page):
            rows.append((slug, "NO PAGE", 0, 0)); continue
        s = open(page, encoding="utf-8").read()
        ifr = s.count("<iframe")
        secs = s.count('<h2')
        txt = re.sub(r"\s", "", open(f, encoding="utf-8").read())
        n = len(re.sub(r"[\s#>|（）()]", "", txt))
        flag = "" if (ifr == 2 and n >= 5400) else "  ← 需看"
        rows.append((slug, "%d字" % n, secs, ifr, flag))
    if verbose:
        for r in rows:
            print("  %-7s %-7s 節%2s 圖%d%s" % r)
    bad = [r for r in rows if len(r) > 4 and r[4]]
    if bad:
        print("  注意：%d 回未达体例（iframe 须 2、字数 ≥ 5,400）" % len(bad))
    return rows


# ---------- figs ----------
def figs(mods=None):
    names = mods or [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(ROOT, "scripts", "figs", "*.py")))]
    for m in names:
        print(sh("python3 scripts/render_fig.py " + m))
        for key in re.findall(r'"([a-z0-9\-]+)": ', open(os.path.join(ROOT, "scripts", "figs", m + ".py"), encoding="utf-8").read().split("FIGS = ")[-1]):
            p = os.path.join(DOCS, "assets", "fig", key + ".html")
            if not os.path.exists(p):
                print("  missing", key); continue
            s = open(p, encoding="utf-8").read()
            svg = s[s.find("<svg"):s.find("</svg>") + 6]
            tmp = "/tmp/%s.svg" % key
            open(tmp, "w", encoding="utf-8").write(svg)
            r = subprocess.run(["python3", "scripts/check_fig.py", tmp], cwd=ROOT, capture_output=True, text=True)
            print("  " + r.stdout.strip())


# ---------- links ----------
def links(n):
    slug = "lu%03d" % n
    md = glob.glob(os.path.join(BOOK, "LU%03d-*.md" % n))
    name = os.path.basename(md[0]) if md else "LU%03d-第N回.md" % n
    out = {
        "页": "%s/hui/%s.html" % (SITE, slug),
        "圖一": "%s/assets/fig/%s-a-sanwu.html" % (SITE, slug),
        "圖二": "%s/assets/fig/%s-b-sanshi.html" % (SITE, slug),
        "源文": RAW + urllib.parse.quote(name),
        "閱讀版": "%s/book.html" % SITE,
    }
    for k, v in out.items():
        print("%-4s %s" % (k, v))
    return out


# ---------- verify ----------
def probe(u, tries=6, gap=8):
    for i in range(tries):
        try:
            r = urllib.request.urlopen(u, timeout=20)
            return r.getcode()
        except Exception:
            time.sleep(gap)
    return "ERR"


def verify(n=None):
    if n:
        urls = list(links(n).values())
    else:
        urls = [SITE + "/", SITE + "/book.html"]
    ok = True
    for u in urls:
        c = probe(u)
        print(c, u)
        ok = ok and c == 200
    return ok


# ---------- publish ----------
def publish(msg):
    build()
    sh("git add -A")
    r = subprocess.run("git diff --cached --quiet", shell=True, cwd=ROOT)
    if r.returncode != 0:
        sh('git commit -q -m "%s"' % msg.replace('"', "'"))
        sh("git push -q origin main")
        print("  pushed:", sh("git log --oneline -1"))
    else:
        print("  no change to commit")
    time.sleep(50)
    verify()


# ---------- new ----------
CN40 = ["一","二","三","四","五","六","七","八","九","十","十一","十二","十三","十四","十五","十六","十七","十八","十九","二十","二十一","二十二","二十三","二十四","二十五","二十六","二十七","二十八","二十九","三十","三十一","三十二","三十三","三十四","三十五","三十六","三十七","三十八","三十九","四十"]

TITLES = {1:("中阳里","亭长之妻泽中见龙"),2:("雍齿据丰","丰不守"),3:("项梁会薛","牧羊人立为楚王"),4:("定陶","雨十日"),5:("斩宋义","帐中一刀"),6:("高阳","踞床洗足"),7:("峣关","三百面旗"),8:("约法","三章"),9:("夜驰","四十里"),10:("鸿门","四向四命"),11:("拥盾","半个时辰"),12:("戏下","十九人"),13:("烧栈道","王不留行"),14:("夜追","月下有跑的人"),15:("登坛","一拜"),16:("挑齐赵","一封书"),17:("三齐","田荣"),18:("彭城","五十六万"),19:("荥阳","甬道"),20:("破魏","木罂"),21:("纪信","假王车"),22:("背水","一万人"),23:("下齐","郦生"),24:("龙且","潍水"),25:("假王","蹑足"),26:("广武","分我一杯羹"),27:("鸿沟","中分天下"),28:("垓下","四面"),29:("乌江","一匹马"),30:("定天下","共尉"),31:("称帝","氾水"),32:("徙楚王","云梦"),33:("封功臣","十八侯"),34:("白登","七日"),35:("和亲","一女"),36:("未央","新宫"),37:("淮阴","钟室"),38:("彭越","醢"),39:("英布","番阳"),40:("大风","四百年")}


def new(n):
    slug = "lu%03d" % n
    t = TITLES.get(n, ("待題", "待題"))
    name = "LU%03d-第%s回-%s.md" % (n, CN40[n-1], t[0])
    path = os.path.join(BOOK, name)
    if os.path.exists(path):
        print("exists", path); return
    open(path, "w", encoding="utf-8").write(
        "# 第%s回　%s　%s\n\n> 卷二 鴻門　|　年月　|　回格：勢平·名隱·言曲\n\n## 一　%s\n\n（正文）\n\n## 史按\n\n（所據卷次、虛構處）\n\n## 一問\n\n（不答）\n"
        % (CN40[n-1], t[0], t[1], t[1]))
    print("write", path)


if __name__ == "__main__":
    a = sys.argv[1:]
    cmd = a[0] if a else "build"
    if cmd == "build":
        build()
    elif cmd == "figs":
        figs(a[1:] or None)
    elif cmd == "links":
        links(int(a[1]))
    elif cmd == "verify":
        verify(int(a[1]) if len(a) > 1 else None)
    elif cmd == "publish":
        publish(a[1] if len(a) > 1 else "update")
    elif cmd == "new":
        new(int(a[1]))
    else:
        print(__doc__)
