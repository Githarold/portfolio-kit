---
name: add-project
description: 포트폴리오 사이트에 새 프로젝트 케이스 스터디 페이지(projects/<slug>/index.html)와 인라인 SVG 다이어그램을 추가하고 index.html의 Projects 연도별 리스트에 연결한다. 사용자가 "/add-project", "프로젝트 페이지 추가해줘" 등을 요청할 때 사용한다.
---

# /add-project: 새 프로젝트 페이지 추가

## 1. 프로젝트 정보 확인
사용자에게 아래 항목을 확인한다 (이미 자료나 로컬 레포 경로를 주면 직접 읽는다):
- 프로젝트 제목, 시작 연도, 짧은 카테고리 키워드(예: `llm · agents`, `backend · infra`)
- Problem(문제) / Approach(해결 방법) / What broke(막혔던 점 1개) / Result(검증된 정량·정성 결과)
- 기술 스택 3~5개, 공개 가능한 GitHub / 데모 링크 (비공개면 생략)
- 다이어그램으로 강조할 핵심 수치나 구조 (예: 전/후 비교 막대, 아키텍처 윈도우, 지연시간 지표)

## 2. 파일 생성 및 연결
1. `projects/<slug>/index.html` 생성 (기존 프로젝트 페이지의 `<head>`, 테마 버튼, 푸터, `site.js` 구조 그대로 유지).
2. `.art` 안에 `viewBox="0 0 440 280"` 인라인 SVG 작성 (`site.css`의 `.win`, `.inset`, `.rule`, `.bar`, `.bar-a`, `.t1`, `.t2`, `.big`, `.acc` 토큰 클래스만 사용해 라이트/다크 자동 대응).
3. 원하면 `.case` 안에 하이라이트+여백 노트(`.em` + `.hl` + `svg.brk` + `.note`) 1개만 절제해서 넣는다.
4. `index.html`의 `#projects` 안 해당 연도 `<li class="yg">` 그룹(없으면 새 그룹, 최신 연도 위)에 `<a class="row" href="/projects/<slug>/">` 행을 추가한다.
5. 랜딩 행 제목, 페이지 `h1.doc-title`, `<title>`, `og:title`이 정확히 일치하는지 확인한다.

## 3. 확인
- 기밀/내부 IP/개인정보가 포함되지 않았는지 점검하고, `python3 -m http.server 8000`으로 라이트·다크 모드를 확인하도록 안내한다.
