# -*- coding: utf-8 -*-
"""메인 7개 페이지."""
from data_common import *

def main_pages(c):
    page, md, esc = c["page"], c["md"], c["esc"]
    F, O, GUIDES, DIS = c["F"], c["O"], c["GUIDES"], c["DIS"]
    out = []
    S = F.S

    def sec(k, pool=S):
        h, b = pool[k]
        return f"<h3>{esc(h)}</h3>{md(b)}"

    def guide_list(filter_fn, cls="glist"):
        return f'<ul class="{cls}">' + "".join(f'<li><a href="/guide/{g["slug"]}/"><b>{esc(g["kw"])}</b><span>{esc(g["hook"])}</span></a></li>' for g in GUIDES if filter_fn(g)) + "</ul>"

    region_links = "".join(f'<a href="/guide/{k}-flat-wart/">{v["name"]}</a>' for k, v in REGIONS.items())

    # ------------------------------------------------ HOME
    home_faq = [F.FAQ[k] for k in ["price", "unlimited", "method", "wash", "allergy", "recur", "hanui", "retouch", "parking"]]
    body = f"""
<section class="hero"><div class="wrap">
<p class="eyebrow">INCHEON FLAT WART · 후한의원 인천점</p>
<h1>인천 편평사마귀<br><em>부위 무제한 제거</em> 얼굴 20만 원</h1>
<p class="lead">작고 납작하게 번지는 편평사마귀부터 함께 보이는 쥐젖·비립종까지. 원장이 돌기를 하나씩 구분하고, 레이저와 사율침 중 회복 일정에 맞는 방법으로 제거합니다.</p>
<div class="btns"><a class="btn y" href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약</a><a class="btn w" href="/price/">비용 확인하기</a></div>
<ul class="stats"><li><b>원장 직접</b><span>상담 · 구분 · 시술</span></li><li><b>2가지 방법</b><span>CO2 레이저 · 열 없는 사율침</span></li><li><b>다음 날</b><span>습윤밴드 붙인 채 세안·화장</span></li></ul>
</div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">PRICE</p><h2>편평사마귀가 많다면, 개수보다 부위 무제한으로</h2>
<div class="pcards">
<div class="pc hot"><span>얼굴 · 목 · 골반 중 1부위</span><b>200,000원</b><em>레이저 무제한</em></div>
<div class="pc"><span>몇 개만 신경 쓰인다면</span><b>99,000원</b><em>15개 이하</em></div>
<div class="pc"><span>가슴 · 배 · 등 중 1부위</span><b>300,000원</b><em>레이저 무제한</em></div>
<div class="pc"><span>회복이 빨라야 한다면</span><b>390,000원</b><em>사율침 무제한 · 얼굴 또는 목</em></div>
</div>
<p class="muted">넓고 깊거나 재발이 잦은 경우 2개월 안 리터치 1회 포함 구성(250,000원 / 350,000원)이 있습니다. <a href="/price/">전체 비용안내 →</a></p>
</div></section>

<section class="wrap blk"><p class="eyebrow">AREA</p><h2>얼굴 · 목 · 몸에 작게 퍼지는 편평사마귀, 왜 많아질까요?</h2>
{md(S['why_spread'][1])}
<div class="tri"><div><b>01 얼굴</b><p>이마·볼·관자놀이·턱선에 줄지어 퍼지는 경우가 많습니다.</p><a href="/guide/incheon-face-flat-wart/">얼굴 편평사마귀 →</a></div>
<div><b>02 목</b><p>쥐젖과 섞여 있거나 옷깃이 닿는 자리에 모여 있습니다.</p><a href="/guide/incheon-neck-flat-wart/">목 편평사마귀 →</a></div>
<div><b>03 몸</b><p>가슴·배·등·골반에 넓게 퍼지기도 합니다.</p><a href="/guide/incheon-flat-wart-unlimited/">몸 무제한 →</a></div></div>
</section>

<section class="wrap blk"><p class="eyebrow">CHECK FIRST</p><h2>편평사마귀는 비슷한 돌기와 먼저 구분합니다</h2>
{md(S['lookalike'][1])}
</section>

<section class="band"><div class="wrap"><p class="eyebrow">SPECIAL TREATMENT</p><h2>한 가지 방법으로만 떼지 않습니다</h2>
<div class="two"><div class="mcard"><span>CO2 LASER</span><h3>레이저 무제한</h3><p>병변 높이만큼만 얕게 떼어 냅니다. 개수가 많거나 넓은 부위에 효율적이고 재생은 얼굴 7일, 목 2주 안팎입니다.</p><b>15개 99,000원 · 무제한 200,000원~</b></div>
<div class="mcard"><span>SAEYUL ACUPUNCTURE</span><h3>사율침 무제한</h3><p>가는 침으로 조직만 걷어 내 주변 피부에 열 손상이 없습니다. 재생 약 3일, 피부가 얇거나 일정이 급한 분께.</p><b>얼굴 또는 목 390,000원</b></div></div>
<p><a class="btn sm" href="/treatment/">시술방법 자세히 →</a></p></div></section>

<section class="wrap blk"><p class="eyebrow">AFTER CARE</p><h2>제거한 다음이 더 중요합니다</h2>
<div class="steps"><div><b>세안·화장</b><p>제거한 날 습윤밴드를 붙이고, 다음 날부터 밴드를 붙인 채 가능합니다.</p></div>
<div><b>딱지</b><p>억지로 떼지 말고 저절로 떨어질 때까지. 밴드가 없으면 재생크림으로 촉촉하게.</p></div>
<div><b>자외선</b><p>새살이 덮인 뒤에는 차단제를 매일. 갈색 자국을 줄이는 가장 확실한 방법입니다.</p></div>
<div><b>사우나·술·운동</b><p>약 1주 쉬기. 열과 땀이 붉은기를 키웁니다.</p></div>
<div><b>부위별 회복</b><p>얼굴이 가장 빠르고, 목·가슴·등·골반 순으로 얼굴에서 멀수록 느립니다.</p></div></div>
<p><a class="btn sm" href="/aftercare/">시술 후 관리 전체 보기 →</a></p></section>

<section class="band"><div class="wrap"><p class="eyebrow">REGIONAL GUIDE</p><h2>지역별 편평사마귀 안내</h2>
<p>인천 어디에서 오시든 인천1호선 인천터미널역 2번 출구 앞입니다. 사는 곳에서 오시는 길과 비용을 확인하세요.</p>
<div class="chips">{region_links}</div></div></section>

<section class="wrap blk">{c['faq_html'](home_faq)}</section>
<section class="wrap blk">{c['location_block']('incheon')}</section>
{c['cta_block'](IC['flat'], '편평사마귀 시술 페이지')}"""
    out.append(("/", page("/", "인천 편평사마귀 제거·무제한 비용 | 후한의원 인천점",
                          "인천 편평사마귀 제거, 15개 이하 99,000원·얼굴·목·골반 무제한 200,000원. 원장이 돌기를 구분하고 레이저·사율침으로 제거, 다음 날 세안·화장 가능. 인천터미널역 2번 출구.",
                          body, [c['faq_schema'](home_faq), {"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": SITE_NAME, "inLanguage": "ko-KR", "publisher": {"@id": DOMAIN + "/#clinic"}}])))

    # ------------------------------------------------ SKIN LESIONS
    sl_faq = [O.FAQ_TAG["price"], O.FAQ_MILIA["squeeze"], O.FAQ_SK["cancer"], O.FAQ_SYR["times"], O.FAQ_TAG["thread"], F.FAQ["lookalike"]]
    body = f"""
<section class="hero sm"><div class="wrap"><p class="eyebrow">SKIN LESIONS</p>
<h1>인천 쥐젖 · 비립종 · 검버섯 · 한관종 · 피지선증식증<br><em>15개 9.9만 원 · 부위 무제한 20만 원</em></h1>
<p class="lead">비슷해 보여도 뿌리 모양과 깊이가 모두 다릅니다. 하나씩 구분한 뒤 쥐젖은 뿌리 두께, 비립종은 알갱이 깊이, 검버섯은 두께, 한관종은 깊은 뿌리에 맞춰 정리합니다.</p>
<div class="btns"><a class="btn y" href="{CLINIC['booking']}" target="_blank" rel="noopener">네이버 예약</a><a class="btn w" href="#price">비용 보기</a></div></div></section>
<section class="wrap blk"><div class="lesions">
<div id="skin-tag"><p class="eyebrow">SKIN TAG</p><h2>쥐젖</h2>{md(O.TAG['what'][1])}{md(O.TAG['how'][1])}<p><a href="https://ic.hooclinic.co.kr/clinicPrice/clinicView.php?i=10478" target="_blank" rel="noopener">쥐젖 제거 안내 →</a> · <a href="/guide/songdo-skin-tag-removal-cost/">송도 쥐젖 제거 비용 →</a></p></div>
<div id="milia"><p class="eyebrow">MILIA</p><h2>비립종</h2>{md(O.MILIA['what'][1])}{md(O.MILIA['how'][1])}<p><a href="/guide/bupyeong-milia/">부평 비립종 →</a> · <a href="/guide/songdo-milia-extraction/">송도 비립종 압출 →</a></p></div>
<div id="seborrheic-keratosis"><p class="eyebrow">SEBORRHEIC KERATOSIS</p><h2>검버섯</h2>{md(O.SK['what'][1])}{md(O.SK['how'][1])}{md(O.SK['check'][1])}<p><a href="https://ic.hooclinic.co.kr/clinicPrice/clinicView.php?i=10478" target="_blank" rel="noopener">검버섯 제거 안내 →</a> · <a href="/guide/yeonsu-seborrheic-keratosis-removal/">연수구 검버섯 제거 →</a></p></div>
<div id="syringoma"><p class="eyebrow">SYRINGOMA</p><h2>한관종</h2>{md(O.SYR['what'][1])}{md(O.SYR['how'][1])}<p><a href="https://ic.hooclinic.co.kr/clinicPrice/clinicView.php?i=9314" target="_blank" rel="noopener">한관종 아그네스 안내 →</a> · <a href="/guide/songdo-syringoma-cost/">송도 한관종 비용 →</a></p></div>
<div id="sebaceous-hyperplasia"><p class="eyebrow">SEBACEOUS HYPERPLASIA</p><h2>피지선증식증</h2>{md(O.SEB['what'][1])}{md(O.SEB['how'][1])}<p><a href="https://ic.hooclinic.co.kr/clinicPrice/clinicView.php?i=9318" target="_blank" rel="noopener">피지선증식증 아그네스 안내 →</a> · <a href="/guide/bupyeong-sebaceous-hyperplasia-cost/">부평 피지선증식증 비용 →</a></p></div>
</div></section>
<section class="band"><div class="wrap"><p class="eyebrow">DIFFERENCE</p><h2>비슷해 보여도 다릅니다</h2>{md(S['lookalike'][1])}{md(O.MILIA['vs_syr'][1])}</div></section>
<section class="wrap blk" id="price"><p class="eyebrow">PRICE</p><h2>쥐젖·비립종·검버섯 비용</h2>{c['price_table'](PRICE_GROWTH, '쥐젖·비립종·검버섯 (섞어서 계산)')}{c['price_table'](PRICE_SYR, '한관종 아그네스')}{c['price_table'](PRICE_SEB, '피지선증식증 아그네스')}
<p class="muted">색이 여러 가지로 섞이거나, 모양이 비대칭이거나, 빠르게 커지고 피가 나는 병변은 제거보다 피부과 조직검사로 진단을 먼저 받으시도록 안내합니다.</p></section>
<section class="wrap blk"><h2>쥐젖·비립종·검버섯·한관종 가이드</h2>{guide_list(lambda g: g['group'] in ('tag','milia','sk','syr','seb'))}</section>
<section class="wrap blk">{c['faq_html'](sl_faq)}</section>
{c['cta_block'](IC['tag'], '쥐젖·비립종·검버섯 시술 페이지')}"""
    out.append(("/skin-lesions/", page("/skin-lesions/", "인천 쥐젖·비립종·검버섯·한관종 제거 | 15개 9.9만 원·무제한 20만 원",
                "인천 쥐젖·비립종·검버섯 제거, 섞어서 15개 이하 99,000원·부위 무제한 200,000원. 한관종은 아그네스로 얼굴 전체 무제한. 원장이 하나씩 구분해 병변마다 맞게 정리합니다.",
                body, [c['faq_schema'](sl_faq)], [("HOME", "/"), ("쥐젖·비립종·검버섯", "/skin-lesions/")])))

    # ------------------------------------------------ PRICE
    pr_faq = [F.FAQ[k] for k in ["price", "unlimited", "retouch", "how_many"]] + [O.FAQ_TAG["price"], O.FAQ_SYR["price"]]
    body = f"""
<section class="hero sm"><div class="wrap"><p class="eyebrow">PRICE GUIDE</p>
<h1>편평사마귀 · 쥐젖 비용안내<br><em>15개 9.9만 원 · 부위 무제한 20만 원</em></h1>
<p class="lead">작은 병변이 많다면 부위별 무제한으로, 몇 개뿐이라면 15개 이하로. 고른 부위 안에서는 개수가 늘어도 추가 비용이 없습니다.</p></div></section>
<section class="wrap blk"><h2>편평사마귀</h2>{c['price_table'](PRICE_FLAT, '편평사마귀 제거')}{md(S['cost_calc'][1])}{md(S['unlimited_scope'][1])}</section>
<section class="band"><div class="wrap"><h2>리터치</h2>{md(S['retouch'][1])}</div></section>
<section class="wrap blk"><h2>쥐젖 · 비립종 · 검버섯</h2>{c['price_table'](PRICE_GROWTH, '섞어서 계산')}<p>편평사마귀와 쥐젖이 함께 있는 목은 함께 보고 더 맞는 구성을 말씀드립니다.</p>
<h2>한관종</h2>{c['price_table'](PRICE_SYR, '한관종 아그네스')}<h2>피지선증식증</h2>{c['price_table'](PRICE_SEB, '피지선증식증 아그네스')}</section>
<section class="wrap blk"><h2>지역별 비용 안내</h2>{guide_list(lambda g: g['dis']=='flat' and g['slug'].endswith('-cost'))}</section>
<section class="wrap blk">{c['faq_html'](pr_faq)}</section>
{c['cta_block'](IC['flat'], '편평사마귀 시술 페이지')}"""
    out.append(("/price/", page("/price/", "편평사마귀 비용안내 | 15개 99,000원·무제한 200,000원·사율침 390,000원",
                "편평사마귀 제거 비용: 15개 이하 99,000원, 얼굴·목·골반 무제한 200,000원, 몸 300,000원, 리터치 포함 250,000·350,000원, 사율침 390,000원. 쥐젖·비립종·검버섯 15개 99,000원.",
                body, [c['faq_schema'](pr_faq)], [("HOME", "/"), ("비용안내", "/price/")])))

    # ------------------------------------------------ TREATMENT
    tr_faq = [F.FAQ[k] for k in ["method", "pain", "downtime", "scar", "same_day"]]
    body = f"""
<section class="hero sm"><div class="wrap"><p class="eyebrow">SPECIAL TREATMENT</p>
<h1>편평사마귀 시술방법<br><em>레이저 · 사율침, 병변과 일정에 맞춰</em></h1>
<p class="lead">병변의 크기와 깊이, 개수, 피부 두께, 회복에 쓸 수 있는 시간을 보고 방법을 고릅니다.</p></div></section>
<section class="wrap blk">{sec('methods')}{sec('laser')}{sec('saeyul')}{sec('choose_method')}</section>
<section class="band"><div class="wrap">{sec('process')}{sec('pain')}</div></section>
<section class="wrap blk"><h2>한관종 · 피지선증식증은 아그네스로</h2>{md(O.SYR['how'][1])}{md(O.SYR['co2'][1])}
<h2>쥐젖 · 비립종 · 검버섯은 병변별로</h2><ul><li><b>쥐젖</b>: 잘록한 뿌리 두께에 맞춰 레이저 강도 조절</li><li><b>비립종</b>: 표면을 아주 작게 열어 알갱이만 빼냄</li><li><b>검버섯</b>: 두께에 맞춰 층층이 정리</li></ul></section>
<section class="wrap blk">{sec('doctor')}</section>
<section class="wrap blk">{c['faq_html'](tr_faq)}</section>
{c['cta_block'](IC['flat'], '편평사마귀 시술 페이지')}"""
    out.append(("/treatment/", page("/treatment/", "편평사마귀 시술방법 | 레이저 재생 얼굴 7일·사율침 약 3일",
                "편평사마귀 시술방법: CO2 레이저로 병변 높이만큼 얕게, 사율침으로 열 없이 조직만 걷어 냅니다. 재생 레이저 얼굴 7일·목 2주 안팎, 사율침 약 3일. 한관종은 아그네스.",
                body, [c['faq_schema'](tr_faq)], [("HOME", "/"), ("시술방법", "/treatment/")])))

    # ------------------------------------------------ AFTERCARE
    af_faq = [F.FAQ[k] for k in ["wash", "allergy", "downtime", "sauna", "scar"]]
    body = f"""
<section class="hero sm"><div class="wrap"><p class="eyebrow">AFTER CARE</p>
<h1>편평사마귀 제거 후 관리<br><em>다음 날 세안·화장, 1주는 열·땀 조심</em></h1>
<p class="lead">편평사마귀는 떼는 날보다 떼고 난 뒤 며칠이 더 중요합니다. 제거한 날 습윤밴드(듀오덤)를 붙여 드리고, 다음 날부터 밴드를 붙인 채 세안과 화장을 하실 수 있습니다.</p></div></section>
<section class="wrap blk">{sec('downtime')}{sec('after')}
<div class="tbl"><table><thead><tr><th>시기</th><th>피부 모습</th></tr></thead><tbody>
<tr><td>당일</td><td>작은 상처, 습윤밴드 부착</td></tr><tr><td>다음 날~</td><td>밴드 붙인 채 세안·화장</td></tr>
<tr><td>사율침 약 3일 / 레이저 얼굴 7일·목 2주 안팎</td><td>새살이 덮이고 밴드 졸업</td></tr><tr><td>이후 몇 주~몇 달</td><td>분홍빛·연한 갈색이 점점 옅어짐</td></tr></tbody></table></div>
<p class="muted">같은 시술이라도 얼굴이 가장 빠르고, 목·가슴·등·골반 순으로 얼굴에서 멀수록 회복이 느립니다.</p></section>
<section class="band"><div class="wrap"><h2>상황별 관리법</h2>{guide_list(lambda g: g['group']=='after', 'glist two')}</div></section>
<section class="wrap blk">{c['faq_html'](af_faq)}</section>
{c['cta_block'](IC['flat'], '편평사마귀 시술 페이지')}"""
    out.append(("/aftercare/", page("/aftercare/", "편평사마귀 제거 후 관리 | 세안·화장·딱지·사우나·운동",
                "편평사마귀 제거 후 관리: 습윤밴드 붙인 채 다음 날 세안·화장, 딱지는 저절로, 사우나·음주·운동 약 1주 쉬기, 새살 덮인 뒤 자외선 차단. 상황별 16가지 정리.",
                body, [c['faq_schema'](af_faq)], [("HOME", "/"), ("시술 후 관리", "/aftercare/")])))

    # ------------------------------------------------ GUIDE INDEX
    groups = [("편평사마귀 알아보기", lambda g: g['group'] == 'flat'), ("시술·회복관리", lambda g: g['group'] == 'after')]
    reg_blocks = ""
    for rk, r in REGIONS.items():
        reg_blocks += f"<h3>{r['name']}</h3>" + guide_list(lambda g, rk=rk: g['region'] == rk and g['dis'] == 'flat')
    oth = "".join(f"<h3>{DIS[d]['name']}</h3>" + guide_list(lambda g, d=d: g['group'] == d) for d in ("tag", "milia", "sk", "syr", "seb"))
    body = f"""
<section class="hero sm"><div class="wrap"><p class="eyebrow">TREATMENT GUIDE</p>
<h1>치료가이드<br><em>편평사마귀 · 쥐젖 · 비립종 · 검버섯 · 한관종</em></h1>
<p class="lead">진료실에서 자주 받는 질문을 지역별·상황별로 정리했습니다. 모든 글은 김지원 대표원장이 검토했습니다.</p></div></section>
<section class="wrap blk">{''.join(f'<h2>{n}</h2>' + guide_list(f) for n, f in groups)}</section>
<section class="wrap blk"><h2>지역별 편평사마귀</h2>{reg_blocks}</section>
<section class="wrap blk"><h2>쥐젖 · 비립종 · 검버섯 · 한관종 · 피지선증식증</h2>{oth}</section>
{c['cta_block'](IC['flat'], '편평사마귀 시술 페이지')}"""
    out.append(("/guide/", page("/guide/", "편평사마귀 치료가이드 | 지역별·시술 후 관리 질문 모음",
                "편평사마귀 치료가이드: 인천·구월동·송도·부평·부천 등 지역별 비용과 오시는 길, 세안·화장·사우나 등 시술 후 관리, 쥐젖·비립종·검버섯·한관종 안내.",
                body, None, [("HOME", "/"), ("치료가이드", "/guide/")])))

    # ------------------------------------------------ ABOUT
    career = "".join(f"<li>{esc(x)}</li>" for x in DOCTOR["career"])
    mem = "".join(f"<li>{esc(x)}</li>" for x in DOCTOR["members"])
    body = f"""
<section class="hero sm"><div class="wrap"><p class="eyebrow">ABOUT</p>
<h1>후한의원 인천점<br><em>원장이 직접 구분하고 직접 뗍니다</em></h1>
<p class="lead">후한의원 인천점은 인천 구월동, 인천터미널역 2번 출구 앞에 있는 한의원입니다. 여드름·흉터·색소와 함께 편평사마귀·쥐젖·비립종·검버섯·한관종 같은 피부 돌기를 진료합니다.</p></div></section>
<section class="wrap blk doc" id="doctor"><img src="/static/doctor-portrait.webp" alt="후한의원 인천점 김지원 대표원장" width="320" height="400" loading="lazy">
<div><p class="eyebrow">DOCTOR</p><h2>김지원 대표원장</h2>
<p>헷갈리는 돌기를 먼저 구분하고, 꼭 필요한 것만 필요한 깊이만큼 떼는 것을 원칙으로 합니다. 상담부터 시술까지 원장이 직접 합니다.</p>
<h3>약력</h3><ul>{career}</ul><h3>학회 활동</h3><ul>{mem}</ul>
<p><a href="{CLINIC['info_site']}" target="_blank" rel="noopener">김지원 원장의 피부 이야기 (drjeewon.kr) →</a></p></div></section>
<section class="band"><div class="wrap"><h2>진료 원칙</h2><ol><li>헷갈리는 피부를 먼저 구분합니다.</li><li>원장이 상담부터 시술까지 직접 합니다.</li><li>병변과 일정에 맞는 방법을 고릅니다(레이저·사율침·아그네스).</li><li>자꾸 재발하면 몸 상태도 함께 봅니다.</li><li>꼭 필요한 것만, 순서대로 안내합니다.</li></ol></div></section>
<section class="wrap blk">{c['location_block']('incheon')}</section>
{c['cta_block'](CLINIC['homepage'], '후한의원 인천점 홈페이지')}"""
    out.append(("/about/", page("/about/", "후한의원 인천점 병원소개 | 김지원 대표원장·오시는 길",
                "후한의원 인천점 김지원 대표원장 소개와 오시는 길. 인천 남동구 인하로489번길 4 맨하탄빌딩 3층, 인천터미널역 2번 출구, 롯데백화점 인천점 맞은편. 주차 2시간 지원.",
                body, [c['doctor_schema']()], [("HOME", "/"), ("병원소개", "/about/")])))
    return out
