---
name: setup-site
description: 기존 이력서(PDF/DOCX/LaTeX), career-kit의 profile/master_profile.md, 또는 인터뷰를 바탕으로 portfolio-kit의 모든 HTML 페이지, assets/site.js, og.png를 본인 내용으로 한 번에 세팅한다. 사용자가 "/setup-site", "내 사이트 만들어줘", "포트폴리오 초기 세팅" 등을 요청할 때 사용한다.
---

# /setup-site: 개인 웹사이트 전체 초기 세팅

목표: 사용자의 이력서나 `career-kit` 프로필을 읽어, 이 템플릿의 디자인과 감성을 그대로 유지하면서 **배포 바로 직전 상태**까지 모든 페이지를 완성한다.

## 1. 자료 수집 & 확인 질문 (한 번에 5~6개 이내)
먼저 사용자가 제공한 자료를 읽는다:
- `career-kit`을 같이 쓰고 있다면 `master_profile.md`, `resume/base/resume/*.tex`, 빌드된 PDF 경로를 요청해 읽는다.
- 없다면 기존 이력서(PDF/DOCX), 링크드인 텍스트, 또는 간단한 경력/프로젝트 목록을 받는다.

부족한 항목만 한 번에 모아서 짧게 묻는다:
1. **표시 이름 & 한 줄 소개**: 영문/국문 중 어떤 언어로 할지, 이름과 `.eyebrow` 한 줄.
2. **도메인 & 연락처**: 사용할 도메인(아직 없으면 `yourname.pages.dev`로 임시 설정), 이메일, GitHub/LinkedIn 링크, 거주 도시(푸터 시계용).
3. **공개할 Work & Projects 목록**: 사이트에 올릴 경력·프로젝트 선택 및 공개 가능한 GitHub/데모 링크 (비공개/기밀 프로젝트는 제외하거나 링크 생략).
4. **취향 / 커스터마이징**:
   - 기본 디자인(따뜻한 종이 배경 + 버밀리온 포인트 + 하단 로봇)을 그대로 쓸지, 바꾸고 싶은 포인트(색상, 언어, Papers 페이지 제거 여부, 로봇 대사 등)가 있는지?
5. **PDF 이력서 첨부**: `/resume/` 페이지의 Download PDF 버튼에 연결할 `assets/Resume.pdf` 파일이 있는지?

## 2. 사이트 일괄 생성
답변을 받으면 **확인된 사실만 사용해** 아래 파일들을 일관되게 업데이트한다 (예시 플레이스홀더 `Alex Kim`, `yourdomain.me`, `Example Tech Corp` 등이 한 곳도 남지 않게 한다):

1. **`index.html`**: 이름, eyebrow, 소개 3~4문단(현재 소속 링크에 `.mark` + `svg.scribble`), Work / Projects / More 리스트(연도별 그룹 `.yg`, 최신순), 메타/OG/canonical 태그.
2. **`work/<slug>/index.html`**: 경력별 상세 페이지 생성(기존 `example-*` 폴더 삭제). `resume/index.html`의 Experience 탭과 내용 일치.
3. **`projects/<slug>/index.html`**: 프로젝트별 케이스 스터디 페이지 생성(기존 `example-*` 폴더 삭제). 각 프로젝트의 핵심 구조를 보여주는 **맞춤 인라인 SVG 스테이지(`.art`, `440×280`)**를 CSS 토큰 클래스로 작성.
4. **`resume/index.html`**: `.facts`, `.bio`, 4개 탭(Experience, Education, Skills, Awards) 갱신. PDF가 제공되면 `assets/Resume.pdf`로 복사하고 링크 연결.
5. **`papers/index.html`**: 논문·글·발표가 있으면 채우고, 없으면 `papers/` 폴더를 삭제하고 `index.html`의 More 목록에서도 제거.
6. **`404.html`**: 뒤로가기 이름 및 타이틀 반영.
7. **`assets/site.js`**: 상단 `SITE_CONFIG`의 `timeZone`, `cityLabel`, `contactEmail`, `robotLines` 업데이트.
8. **`assets/img/og.png`**: `python3 scripts/generate_og.py "<이름>" "<부제(선택)>"`를 실행해 공유 미리보기 이미지 생성.
9. *(사용자가 색상/언어 커스텀을 요청한 경우)*: `assets/site.css`의 `:root`와 `:root[data-theme="dark"]` 두 블록 + `assets/img/icon.svg`를 함께 수정.

## 3. 검증 및 안내
1. 남은 플레이스홀더(`Alex Kim`, `yourdomain.me`, `Example Tech`, `your-github`)가 없는지 grep으로 확인한다.
2. 모든 내부 링크(`/work/...`, `/projects/...`, `/resume/`, `/assets/...`)가 실제 존재하는 파일을 가리키는지 확인한다.
3. 사용자에게 로컬 미리보기 명령(`python3 -m http.server 8000`)과 다음 배포 단계(`DEPLOY_GUIDE.md`)를 안내한다.
