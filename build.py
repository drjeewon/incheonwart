# -*- coding: utf-8 -*-
"""incheonwart.co.kr 정적 사이트 생성기. python3 build.py → dist/"""
import json, os, re, shutil, html, hashlib
from data_common import *
import data_flat as F
import data_other as O
import data_other_intents as OI
from data_aftercare import AFTERCARE
from plan import *

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
esc = html.escape

# ---------------------------------------------------------------- markdown-lite
def inline(t):
    t = esc(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    return t

def md(text):
    out, lines = [], text.strip().split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i].strip()
        if not ln:
            i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells):
                    rows.append(cells)
                i += 1
            h = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:]); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i].strip()):
                items.append(re.sub(r"^\d+\. ", "", lines[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("|", "- ")) and not re.match(r"\d+\. ", lines[i].strip()):
            para.append(lines[i].strip()); i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)

def seed(s):
    return int(hashlib.md5(s.encode()).hexdigest(), 16)

# ---------------------------------------------------------------- layout
NAV = [("/", "편평사마귀"), ("/skin-lesions/", "쥐젖·비립종·검버섯"), ("/price/", "비용안내"),
       ("/treatment/", "시술방법"), ("/aftercare/", "시술 후 관리"), ("/guide/", "치료가이드"), ("/about/", "병원소개")]

CLINIC_ID = DOMAIN + "/#clinic"
DOCTOR_ID = DOMAIN + "/about/#doctor"

def clinic_schema():
    days = {"월·화·목·금": ["Monday", "Tuesday", "Thursday", "Friday"], "토요일": ["Saturday"]}
    return {
        "@type": ["MedicalClinic", "LocalBusiness"], "@id": CLINIC_ID, "name": CLINIC["name"],
        "url": DOMAIN + "/", "telephone": CLINIC["tel"], "image": DOMAIN + "/static/og-text.jpg",
        "medicalSpecialty": "Dermatology", "priceRange": "₩99,000~",
        "address": {"@type": "PostalAddress", "streetAddress": CLINIC["street"], "addressLocality": CLINIC["locality"],
                    "addressRegion": CLINIC["region"], "addressCountry": "KR"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Thursday", "Friday"], "opens": "11:00", "closes": "20:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday"], "opens": "10:00", "closes": "15:00"}],
        "sameAs": [CLINIC["place"], CLINIC["instagram"], CLINIC["blog"], CLINIC["kakao"], CLINIC["homepage"], CLINIC["info_site"]],
        "areaServed": [r["name"] for r in REGIONS.values()],
    }

def doctor_schema():
    return {"@type": "Person", "@id": DOCTOR_ID, "name": DOCTOR["name"], "jobTitle": DOCTOR["title"],
            "worksFor": {"@id": CLINIC_ID}, "url": DOMAIN + "/about/",
            "memberOf": [{"@type": "Organization", "name": m} for m in DOCTOR["members"]],
            "sameAs": [CLINIC["info_site"] + "doctor/"]}

def page(path, title, desc, body, schema=None, crumbs=None, og_title=None):
    url = DOMAIN + path
    graph = [clinic_schema()]
    if schema:
        graph += schema
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(crumbs)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = "".join(f'<a href="{u}"{" class=on" if (u == path or (u != "/" and path.startswith(u))) else ""}>{n}</a>' for u, n in NAV)
    verify = "".join(f'<meta name="{k}" content="{v}">' for k, v in VERIFY.items() if v)
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(og_title or title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/static/og-text.jpg">
<meta property="og:locale" content="ko_KR">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7f2ec">
{verify}
<link rel="icon" href="/static/favicon.ico">
<link rel="apple-touch-icon" href="/static/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,500&display=swap">
<link rel="stylesheet" href="/static/style.css?v={CSS_V}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="hd"><div class="wrap hd-in">
<a class="logo" href="/"><b>편평사마귀</b><span>후한의원 인천점</span></a>
<nav class="gnb">{nav}</nav>
<a class="hd-cta" href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약</a>
<button class="menu" aria-label="메뉴" onclick="document.body.classList.toggle('open')"><i></i><i></i><i></i></button>
</div></header>
<main>
{body}
</main>
{footer()}
<div class="dock"><a href="tel:{CLINIC['tel']}">전화</a><a href="{CLINIC['kakao']}" target="_blank" rel="noopener">카톡 상담</a><a class="b" href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약</a></div>
</body>
</html>
"""

def footer():
    rows = "".join(f"<li><b>{a}</b> {b}</li>" for a, b in CLINIC["hours"])
    reg = " · ".join(f'<a href="/guide/{k}-flat-wart/">{v["name"]} 편평사마귀</a>' for k, v in REGIONS.items())
    return f"""<footer class="ft"><div class="wrap">
<div class="ft-grid">
<div><p class="ft-name">{CLINIC['name']}</p>
<p>대표원장 {DOCTOR['name']} · 한의원<br>{CLINIC['addr']}<br>{CLINIC['subway']} · {CLINIC['landmark']}<br>대표전화 <a href="tel:{CLINIC['tel']}">{CLINIC['tel']}</a></p></div>
<div><p class="ft-name">진료시간</p><ul class="hours">{rows}</ul></div>
<div><p class="ft-name">바로가기</p><p><a href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약</a> · <a href="{CLINIC['place']}" target="_blank" rel="noopener">네이버 플레이스</a> · <a href="{CLINIC['kakao']}" target="_blank" rel="noopener">카카오톡 상담</a><br><a href="{CLINIC['homepage']}" target="_blank" rel="noopener">후한의원 인천점 홈페이지</a> · <a href="{CLINIC['info_site']}" target="_blank" rel="noopener">김지원 원장 피부 이야기</a> · <a href="{CLINIC['instagram']}" target="_blank" rel="noopener">인스타그램</a></p></div>
</div>
<p class="ft-reg">{reg}</p>
<p class="ft-note">후한의원 인천점은 한의원입니다. 이 사이트의 내용은 일반적인 안내이며, 시술 방법과 회복 기간, 비용은 진료 후 개인 상태에 따라 달라질 수 있습니다. 가격은 VAT 포함 기준이며 변경될 수 있습니다.</p>
</div></footer>"""

def cta_block(ic_url, ic_label):
    return f"""<section class="cta"><div class="wrap">
<p class="eyebrow">CONSULTATION</p>
<h2>내 피부라면 어떤 방법이 맞을까요?</h2>
<p>편평사마귀인지 다른 돌기인지, 몇 개인지, 어느 부위인지에 따라 맞는 구성이 달라집니다. 원장이 직접 보고 말씀드립니다.</p>
<div class="btns"><a class="btn y" href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약하기</a><a class="btn w" href="{CLINIC['kakao']}" target="_blank" rel="noopener">카카오톡 상담</a><a class="btn o" href="{ic_url}" target="_blank" rel="noopener">{ic_label}</a></div>
</div></section>"""

def price_table(rows, title="가격표"):
    tr = "".join(f"<tr><td><b>{esc(a)}</b><small>{esc(b)}</small></td><td class=pr>{esc(c)}</td></tr>" for a, b, c in rows)
    return f'<div class="ptable"><table><caption>{esc(title)}</caption><tbody>{tr}</tbody></table></div>'

def location_block(rk=None):
    r = REGIONS.get(rk) if rk else None
    head = f"{r['name']}에서 오시는 길" if r and rk != "incheon" else "오시는 길"
    route = f"<p>{esc(r['route'])}</p><p class=muted>{esc(r['note'])}</p>" if r else ""
    rows = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in CLINIC["hours"])
    return f"""<section class="loc" id="location"><h2>{head}</h2>
{route}
<div class="loc-card"><p class="addr"><b>{CLINIC['name']}</b><br>{CLINIC['addr']}<br>{CLINIC['subway']} · {CLINIC['landmark']}</p>
<table class="hours-t">{rows}</table>
<p class="muted">주차: {CLINIC['parking']}</p>
<p><a class="btn sm" href="{CLINIC['place']}" target="_blank" rel="noopener">네이버 지도에서 보기</a> <a class="btn sm y" href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약</a></p></div>
</section>"""

def faq_html(faqs):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    return f'<section class="faq"><h2>자주 묻는 질문</h2>{items}</section>'

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def review_box():
    return f"""<div class="review"><img src="/static/doctor.webp" alt="김지원 대표원장" width="44" height="44" loading="lazy">
<p><span>MEDICAL REVIEW</span><b>{DOCTOR['name']} 대표원장 검토</b> · 후한의원 인천점 · 최종 업데이트 {UPDATED_TEXT}</p></div>"""

# ---------------------------------------------------------------- guide registry
GUIDES = []   # dict(slug, kw, title, desc, h1, answer, sections[(h2, body_html)], faqs, group, region, dis, label, ic)

def tidy(s):
    return re.sub(r"\s+", " ", s).strip()

def fill(t, R):
    return tidy(t.replace("{R}", R))

def add_guide(**g):
    GUIDES.append(g)

def flat_sections(keys):
    return [(F.S[k][0], md(F.S[k][1])) for k in keys]

def make_flat_regional():
    for rk, intents in FLAT_PLAN.items():
        R = REGIONS[rk]["name"]
        for it in intents:
            cfg = FLAT_INTENTS[it]
            slug = f"{rk}-flat-wart" + (f"-{it}" if it else "")
            if it in ("face", "neck", "eye"):
                slug = f"{rk}-{it}-flat-wart"
            sd = seed(slug)
            import random
            rnd = random.Random(sd)
            core = cfg["secs"][:3]
            rest = [k for k in F.S if k not in core]
            picks = rnd.sample(cfg["extra"], min(1, len(cfg["extra"]))) + rnd.sample([k for k in rest if k not in cfg["extra"]], 3)
            picks = [k for k in dict.fromkeys(picks) if k not in core]
            rnd.shuffle(picks)
            keys = core + picks
            kw = fill(cfg["kw"], R)
            answer = cfg["answer"] + " " + region_sentence(rk)
            intro = F.REGION_INTRO[sd % len(F.REGION_INTRO)].replace("{R}", R)
            faq_keys = cfg["faq"][:2] + rnd.sample([k for k in F.FAQ if k not in cfg["faq"][:2]], 4)
            add_guide(slug=slug, kw=kw, hook=cfg["hook"], h1=fill(cfg["h1"], R), answer=answer, intro=intro,
                      sections=flat_sections(keys), faqs=[F.FAQ[k] for k in faq_keys if k != "allergy"] + [F.FAQ["allergy"]] + region_faq(rk),
                      group="region", region=rk, dis="flat", label=cfg["label"], ic=("편평사마귀 제거 안내", IC["flat"]))

def region_sentence(rk):
    r = REGIONS[rk]
    if rk == "incheon":
        return "인천1호선 인천터미널역 2번 출구 앞, 롯데백화점 인천점 맞은편에 있습니다."
    if rk in ("guwol", "terminal"):
        return f"{r['name']}에서는 걸어서 오실 수 있는 거리이며, 롯데백화점 인천점 맞은편 맨하탄빌딩 3층에 있습니다."
    return f"{r['name']}에서는 " + r["route"].split(".")[0].replace(f"{r['name']}에서는 ", "").replace(f"{r['name']}는 ", "") + "."

def region_faq(rk):
    r = REGIONS[rk]
    if rk in ("incheon",):
        return [("어디에 있나요?", f"{CLINIC['addr']}, {CLINIC['subway']} 앞입니다. {CLINIC['landmark']}입니다.")]
    return [(f"{r['name']}에서 가려면 어떻게 가나요?", r["route"])]

def make_flat_general():
    for slug, it, over in FLAT_GENERAL:
        cfg = dict(FLAT_INTENTS[it]); cfg.update(over)
        keys = cfg["secs"] + [e for e in cfg["extra"][:2] if e not in cfg["secs"]]
        kw = fill(cfg["kw"], "")
        h1 = fill(cfg["h1"], "")
        add_guide(slug=slug, kw=kw, hook=cfg["hook"], h1=h1, answer=cfg["answer"], intro="",
                  sections=flat_sections(keys), faqs=[F.FAQ[k] for k in cfg["faq"]] + [F.FAQ["allergy"], F.FAQ["hours"]],
                  group="flat", region=None, dis="flat", label=cfg["label"], ic=("편평사마귀 제거 안내", IC["flat"]))
    for t in FLAT_TOPICS:
        add_guide(slug=t["slug"], kw=t["kw"], hook=t["hook"], h1=t["h1"], answer=t["answer"], intro="",
                  sections=flat_sections(t["secs"]), faqs=[F.FAQ[k] for k in t["faq"]],
                  group="flat", region=None, dis="flat", label=t["kw"], ic=("편평사마귀 제거 안내", IC["flat"]))

POOLS = {"tag": (O.TAG, O.FAQ_TAG), "milia": (O.MILIA, O.FAQ_MILIA), "sk": (O.SK, O.FAQ_SK), "syr": (O.SYR, O.FAQ_SYR), "seb": (O.SEB, O.FAQ_SEB)}
IC_OF = {"tag": ("쥐젖·비립종·검버섯 제거 안내", IC["tag"]), "milia": ("쥐젖·비립종·검버섯 제거 안내", IC["tag"]),
         "sk": ("쥐젖·비립종·검버섯 제거 안내", IC["tag"]), "syr": ("한관종 아그네스 안내", IC["syr"]), "seb": ("피지선증식증 아그네스 안내", IC["seb"])}

def make_other():
    for d, regions in OTHER_PLAN.items():
        pool, fq = POOLS[d]
        D = DIS[d]["name"]
        for rk, intents in regions.items():
            R = REGIONS[rk]["name"]
            for it in intents:
                slug = f"{rk}-{DIS[d]['slug']}" + (f"-{it}" if it else "")
                h1, ans = OI.h1_answer(d, it, D, R + " ")
                if rk != "incheon":
                    ans += " " + region_sentence(rk)
                import random
                rnd = random.Random(seed(slug))
                keys = list(OI.SECS[d][it])
                rest = [k for k in pool if k not in keys]
                if rest:
                    keys.append(rnd.choice(rest))
                tail = keys[1:]; rnd.shuffle(tail); keys = keys[:1] + tail
                for gk in rnd.sample(list(O.GEN), 2):
                    keys.insert(rnd.randint(1, len(keys)), "G:" + gk)
                secs = []
                for k in keys:
                    if k.startswith("G:"):
                        h, t = O.GEN[k[2:]]
                        secs.append((h, md(t.replace("{D}", D)))); continue
                    if k.startswith("F:"):
                        secs.append((F.S[k[2:]][0], md(F.S[k[2:]][1])))
                    else:
                        secs.append((pool[k][0], md(pool[k][1])))
                fk = list(OI.FAQS[d]); rnd.shuffle(fk)
                faqs = [fq[k] for k in fk[:4]] + region_faq(rk)
                intro = rnd.choice(O.OTHER_INTRO).replace("{R}", R).replace("{D}", D)
                add_guide(slug=slug, kw=fill(OTHER_INTENTS[it]["kw"].replace("{D}", D), R), hook=OI.HOOK[d][it],
                          h1=tidy(h1), answer=tidy(ans), intro=intro, sections=secs, faqs=faqs, group=d, region=rk, dis=d,
                          label=OTHER_INTENTS[it]["label"], ic=IC_OF[d])

def make_aftercare():
    for a in AFTERCARE:
        secs = [(h, md(b)) for h, b in a["sections"]]
        faqs = list(a["faq"]) + [F.FAQ["wash"] if "washing" not in a["slug"] else F.FAQ["sauna"], F.FAQ["downtime"]]
        if a["slug"].startswith("flat") and "duoderm" not in a["slug"]:
            faqs.append(F.FAQ["allergy"])
        add_guide(slug=a["slug"], kw=a["kw"], hook=a["hook"], h1=a["h1"], answer=a["answer"], intro="",
                  sections=secs, faqs=faqs, group="after", region=None, dis="flat" if a["slug"].startswith("flat") else "tag",
                  label=a["kw"].replace("편평사마귀 제거 후 ", ""), ic=("편평사마귀 제거 안내", IC["flat"]))

# ---------------------------------------------------------------- guide page render
def related_cards(g):
    if g["region"]:
        same = [x for x in GUIDES if x["region"] == g["region"] and x["dis"] == g["dis"] and x["slug"] != g["slug"]]
        if len(same) < 5:
            same += [x for x in GUIDES if x["region"] == "incheon" and x["dis"] == g["dis"] and x["slug"] != g["slug"] and x not in same]
    elif g["group"] == "after":
        same = [x for x in GUIDES if x["group"] == "after" and x["slug"] != g["slug"]]
        s = seed(g["slug"]) % max(1, len(same))
        same = same[s:] + same[:s]
    else:
        same = [x for x in GUIDES if x["group"] == g["group"] and x["slug"] != g["slug"]]
    same = same[:5]
    head = (f"{REGIONS[g['region']]['name']} {DIS[g['dis']]['name'] if g['dis'] in DIS else '편평사마귀'}, 함께 확인할 {len(same)}가지" if g["region"]
            else f"함께 확인할 {len(same)}가지")
    cards = "".join(f'<a class="card" href="/guide/{x["slug"]}/"><span>0{i+1}</span><b>{esc(x["label"])}</b><em>{esc(x["hook"])}</em><i>자세히 보기 →</i></a>' for i, x in enumerate(same))
    return f'<section class="rel"><p class="eyebrow">{"REGIONAL GUIDE" if g["region"] else "GUIDE"}</p><h2>{esc(head)}</h2><div class="cards">{cards}</div></section>', same

def near_links(g):
    if not g["region"]:
        return ""
    out = []
    for n in REGIONS[g["region"]]["near"]:
        k = NAME2SLUG.get(n)
        if not k:
            continue
        cand = f"{k}-{'flat-wart' if g['dis']=='flat' else DIS[g['dis']]['slug']}"
        if any(x["slug"] == cand for x in GUIDES):
            out.append(f'<a href="/guide/{cand}/">{n} {"편평사마귀" if g["dis"]=="flat" else DIS[g["dis"]]["name"]}</a>')
    return f'<p class="near">가까운 지역 안내: {" · ".join(out)}</p>' if out else ""

def price_for(dis):
    if dis == "flat":
        return price_table(PRICE_FLAT, "편평사마귀 제거 비용 (후한의원 인천점)")
    if dis == "syr":
        return price_table(PRICE_SYR, "한관종 아그네스 비용 (후한의원 인천점)")
    if dis == "seb":
        return price_table(PRICE_SEB, "피지선증식증 아그네스 비용 (후한의원 인천점)")
    return price_table(PRICE_GROWTH, "쥐젖·비립종·검버섯 제거 비용 (후한의원 인천점)")

def render_guide(g):
    title = f"{g['kw']} | {g['hook']}"
    sents = re.split(r"(?<=[다요])\.\s+", tidy(g["answer"]))
    desc = f"{g['kw']}, {g['hook']}."
    for st in sents:
        st = st.rstrip(".") + "."
        if len(desc) + len(st) + 1 > 125:
            break
        desc += " " + st
    path = f"/guide/{g['slug']}/"
    grp_name = {"region": "지역별 편평사마귀", "flat": "편평사마귀 알아보기", "after": "시술·회복관리",
                "tag": "쥐젖", "milia": "비립종", "sk": "검버섯", "syr": "한관종", "seb": "피지선증식증"}[g["group"]]
    rel_html, rel = related_cards(g)
    body_secs = "".join(f"<section class=art><h2>{esc(h)}</h2>{b}</section>" for h, b in g["sections"])
    intro = f"<p class=intro>{esc(g['intro'])}</p>" if g["intro"] else ""
    loc = location_block(g["region"] or "incheon")
    body = f"""<article class="guide wrap">
<nav class="bc"><a href="/">HOME</a> / <a href="/guide/">치료가이드</a> / <span>{grp_name}</span></nav>
<p class="eyebrow">TREATMENT GUIDE · {esc(g['kw'])}</p>
<h1>{esc(g['h1'])}</h1>
{review_box()}
<div class="answer"><p class="tag">30초 핵심답변</p><p>{esc(g['answer'])}</p></div>
{rel_html}
<section class="pricebox"><p class="eyebrow">PRICE GUIDE</p><h2>{esc(g['kw'])} 비용 한눈에</h2>{price_for(g['dis'])}
<p class="muted">고른 부위 안에서는 개수가 늘어도 추가 비용이 없습니다. 정확한 구성은 진료 후 안내합니다.</p>
<p><a class="btn sm" href="/price/">전체 비용안내</a> <a class="btn sm o" href="{g['ic'][1]}" target="_blank" rel="noopener">{esc(g['ic'][0])}</a></p></section>
{intro}
{body_secs}
{loc}
{near_links(g)}
{faq_html(g['faqs'])}
<section class="src"><h2>참고 자료</h2><ul>{sources(g['dis'])}</ul></section>
</article>
{cta_block(g['ic'][1], g['ic'][0])}"""
    schema = [
        {"@type": "MedicalWebPage", "@id": DOMAIN + path + "#page", "url": DOMAIN + path, "name": title, "description": desc,
         "inLanguage": "ko-KR", "lastReviewed": UPDATED, "reviewedBy": {"@id": DOCTOR_ID}, "about": {"@type": "MedicalCondition", "name": DIS[g["dis"]]["name"] if g["dis"] in DIS else "편평사마귀"},
         "isPartOf": {"@id": DOMAIN + "/#site"}},
        {"@type": "Article", "headline": g["h1"][:110], "description": desc, "datePublished": UPDATED, "dateModified": UPDATED,
         "author": {"@id": DOCTOR_ID}, "publisher": {"@id": CLINIC_ID}, "mainEntityOfPage": DOMAIN + path, "image": DOMAIN + "/static/og-text.jpg"},
        doctor_schema(), faq_schema(g["faqs"]),
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/guide/{x['slug']}/", "name": x["kw"]} for i, x in enumerate(rel)]},
    ]
    crumbs = [("HOME", "/"), ("치료가이드", "/guide/"), (g["kw"], path)]
    return path, page(path, title, desc, body, schema, crumbs)

def sources(dis):
    S = {
        "flat": [("Warts and verrucas - NHS", "https://www.nhs.uk/conditions/warts-and-verrucas/"), ("Viral warts - DermNet", "https://dermnetnz.org/topics/viral-wart"), ("Wound dressings - DermNet", "https://dermnetnz.org/cme/wound-healing/wound-dressings")],
        "tag": [("Skin tags - NHS", "https://www.nhs.uk/conditions/skin-tags/"), ("Skin tags - DermNet", "https://dermnetnz.org/topics/skin-tag")],
        "milia": [("Milium, milia - DermNet", "https://dermnetnz.org/topics/milia")],
        "sk": [("Seborrhoeic keratosis - DermNet", "https://dermnetnz.org/topics/seborrhoeic-keratosis"), ("지루각화증 - 대한피부과학회", "https://www.derma.or.kr/new/general/disease.php")],
        "seb": [("Sebaceous hyperplasia - DermNet", "https://dermnetnz.org/topics/sebaceous-hyperplasia")],
        "syr": [("Syringoma - DermNet", "https://dermnetnz.org/topics/syringoma"), ("Syringomas Treated by Intralesional Insulated Needles - Annals of Dermatology 2010", "https://doi.org/10.5021/ad.2010.22.3.367")],
    }
    return "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{esc(n)}</a></li>' for n, u in S.get(dis, S["flat"]))

# ---------------------------------------------------------------- main pages
from pages_main import main_pages

VERIFY = {}
CSS_V = "1"

def write(path, content):
    fp = os.path.join(DIST, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(DIST, path.lstrip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    global VERIFY, CSS_V
    cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    VERIFY = cfg.get("verify", {})
    CSS_V = hashlib.md5(open(os.path.join(ROOT, "static/style.css"), "rb").read()).hexdigest()[:8]
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "static"), os.path.join(DIST, "static"))
    make_flat_regional(); make_flat_general(); make_other(); make_aftercare()
    slugs = [g["slug"] for g in GUIDES]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    urls = []
    for g in GUIDES:
        p, c = render_guide(g); write(p, c); urls.append(p)
    ctx = dict(page=page, md=md, esc=esc, price_table=price_table, location_block=location_block, faq_html=faq_html,
               faq_schema=faq_schema, cta_block=cta_block, review_box=review_box, doctor_schema=doctor_schema, GUIDES=GUIDES,
               F=F, O=O, DIS=DIS)
    for p, c in main_pages(ctx):
        write(p, c); urls.insert(0, p)
    write("/404.html", page("/404.html", "페이지를 찾을 수 없습니다 | 후한의원 인천점", "요청하신 페이지가 없습니다.",
          '<section class="wrap guide"><h1>페이지를 찾을 수 없습니다</h1><p><a class="btn" href="/">처음으로</a> <a class="btn o" href="/guide/">치료가이드</a></p></section>'))
    # sitemap / robots / CNAME
    sm = "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    write("/CNAME", DOMAIN.replace("https://", "") + "\n")
    for k, v in cfg.get("verify_files", {}).items():
        write("/" + k, v)
    rss = "".join(f"<item><title>{esc(g['kw'])} | {esc(g['hook'])}</title><link>{DOMAIN}/guide/{g['slug']}/</link><guid>{DOMAIN}/guide/{g['slug']}/</guid><description>{esc(g['answer'])}</description></item>" for g in GUIDES)
    write("/rss.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{esc(SITE_NAME)}</title><link>{DOMAIN}/</link><description>인천 편평사마귀·쥐젖·비립종·검버섯·한관종 치료가이드</description>{rss}</channel></rss>\n')
    print(f"built {len(urls)} pages ({len(GUIDES)} guides)")

if __name__ == "__main__":
    main()
