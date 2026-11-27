# CLAUDE.md: Portfolio Kit (미니멀 개인 웹사이트)

이 저장소는 빌드 도구 없이 동작하는 **정적 HTML / CSS / JS 개인 포트폴리오 웹사이트**입니다.
차분한 타이포그래피와 단일 컬럼 레이아웃(550px), 라이트/다크 모드, 절제된 손그림 포인트, 인라인 SVG 프로젝트 스테이지를 특징으로 합니다.

> **처음 세팅할 때**: `.claude/skills/setup-site/SKILL.md` (`/setup-site`)를 따릅니다.
> 사용자가 원하면 기본 양식을 그대로 유지하거나, 색상·언어·섹션·이스터에그를 자유롭게 커스터마이징할 수 있습니다.

## 파일 구조
```
index.html                     랜딩: 이름 + 한 줄 + 소개 문단 + Work / Projects / More 리스트 + 푸터
work/<slug>/index.html         경력별 상세 페이지 (resume/index.html의 Experience 탭과 내용 동기화)
projects/<slug>/index.html     프로젝트 케이스 스터디 (인라인 SVG 스테이지 + dl 상세 설명)
resume/index.html              요약(.facts) + 포커스/관심사(.bio) + 4개 탭(Experience/Education/Skills/Awards) + PDF 다운로드
papers/index.html              논문·기술 글·발표 모음 (필요 없으면 삭제하고 index.html More에서 제거)
404.html                       404 페이지
assets/site.css                공통 스타일 (OKLCH 토큰, 라이트/다크, 애니메이션, 반응형)
assets/site.js                 상단 SITE_CONFIG(도시/시간대/이메일/로봇 대사) + 테마 토글 + 탭 + 카운트업
assets/fonts/Inter-latin.woff2 자체 호스팅 Inter 폰트 (SIL OFL)
assets/img/icon.svg            파비콘 (+ icon-32/192.png, apple-touch-icon.png)
assets/img/og.png              1200×630 공유 미리보기 이미지 (scripts/generate_og.py로 재생성)
assets/Resume.pdf              (사용자가 넣는) 다운로드용 이력서 PDF
scripts/generate_og.py         이름을 받아 assets/img/og.png를 생성
DEPLOY_GUIDE.md                Porkbun 도메인 구매 + Cloudflare Pages 배포 + 무료 이메일 가이드
```

## 로컬 미리보기 (필수)
모든 경로는 루트 절대경로(`/assets/...`, `/projects/foo/`)를 쓰므로 `file://` 대신 로컬 서버로 확인합니다:
```bash
python3 -m http.server 8000
# http://localhost:8000/
```

## 페이지 공통 구조 원칙
템플릿 엔진이 없으므로 각 HTML 페이지는 동일한 `<head>`(title, description, `theme-color`, canonical/OG/Twitter 메타, Inter preload, Caveat 폰트, `site.css`, FOUC 방지 인라인 테마 스크립트), `.theme-toggle` 버튼, `footer.page-foot`, `site.js`를 공유합니다.
- 랜딩 `<title>` / `og:title`: `<이름>` (예: `Alex Kim`)
- 서브 페이지 `<title>` / `og:title`: `<페이지 제목> · <이름>`
- 도메인 변경 시 모든 HTML의 `canonical`, `og:url`, `og:image`를 새 도메인(`https://yourdomain.me/...`)으로 통일합니다.

## 스타일 & 커스터마이징 규칙 (`assets/site.css`)
- **색상 토큰**: `:root` (라이트 기본)와 `:root[data-theme="dark"]` (다크) 두 블록 모두 OKLCH 커스텀 프로퍼티로 정의되어 있습니다. **색상을 바꿀 때는 반드시 두 블록을 함께 수정**하고, 본문 대비(≥4.5:1)를 유지하세요.
- **시그니처 포인트 컬러**: 기본은 vermilion(`--accent`, `--accent-2`) 하나만 절제해서 사용합니다. 사용자가 다른 포인트 컬러(예: 포레스트 그린, 코발트 블루, 딥 퍼플 등)를 원하면 `--accent`, `--accent-2`와 `assets/img/icon.svg`의 stroke 색상을 함께 바꿔줍니다.
- **폰트**: 영문은 자체 호스팅 `Inter` + 손글씨 포인트 `Caveat`. 사용자가 한국어 위주 사이트를 원하면 `Pretendard` CDN을 `--sans`에 `Inter` 바로 뒤에 추가하고, 손글씨 느낌은 유지하거나 깔끔히 조정할 수 있습니다.
- **단일 컬럼**: `--measure: 550px`. 랜딩에 큰 아바타나 히어로 배너를 억지로 넣지 않는 것이 이 템플릿의 핵심 미학입니다(사용자가 명시적으로 원할 때만 추가).
- **절제된 손그림 잉크(`.em`, `.hl`, `svg.brk`, `.note`, `svg.doodle`)**:
  - 페이지당 하이라이트 ≤2개, 여백 노트+괄호 ≤1개, 왼쪽 여백 낙서 ≤1개(+ 하단 로봇)로 절제합니다.
  - 랜딩 페이지에는 현재 직장/소속 링크 아래의 `svg.scribble` 1개만 둡니다.

## 프로젝트 다이어그램 (`.proj .art`)
- 각 프로젝트 페이지 상단 `.art`는 `440×280` `viewBox`의 인라인 SVG 스테이지입니다.
- CSS 클래스(`.win`, `.inset`, `.rule`, `.track`, `.bar`, `.bar-a`, `.t1`, `.t2`, `.big`, `.acc`, `.sub`, `.fill`, `.grow`)를 사용하면 라이트/다크 모드에 자동으로 적응합니다.
- `[data-count="89" data-dec="0"]` 속성을 넣으면 스크롤 진입 시 숫자가 부드럽게 카운트업됩니다.

## 카피 작성 원칙
- 담백하고 구체적으로 1인칭으로 씁니다: **문제 → 막혔던 점 하나 → 해결 및 결과(검증된 수치)**.
- 과장된 형용사, 확인되지 않은 수치, 회사 기밀·내부 IP·포트·토큰·개인정보는 절대 공개 웹사이트에 쓰지 않습니다.

## 배포
- `git push`만으로 Cloudflare Pages(또는 GitHub Pages)에 자동 배포됩니다.
- 배포 전 로컬 서버(`python3 -m http.server 8000`)로 데스크톱/모바일, 라이트/다크 모드를 확인합니다.
