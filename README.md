# incheonwart.co.kr

후한의원 인천점 편평사마귀·쥐젖·비립종·검버섯·한관종 안내 사이트.

- `python3 build.py` → `dist/` (메인 7페이지 + 치료가이드 155페이지, sitemap.xml, robots.txt, CNAME)
- 병원 정보·가격·지역: `data_common.py` / 페이지 목록: `plan.py`
- 본문: `data_flat.py`, `data_other.py`, `data_other_intents.py`, `data_aftercare.py`, 메인: `pages_main.py`
- 네이버·구글 소유확인 메타: `config.json`의 `verify`
- push 하면 GitHub Actions가 빌드해서 GitHub Pages로 배포
