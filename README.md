# Portfolio Kit — 미니멀 개인 웹사이트 스타터

빌드 도구도, 프레임워크도, 서버 비용도 없는 **순수 HTML / CSS / JS 개인 포트폴리오 템플릿**입니다.
차분한 타이포그래피(자체 호스팅 Inter), 라이트/다크 모드 전환, 손그림 포인트와 이스터에그, 탭형 웹 이력서(PDF 다운로드 포함), 프로젝트 케이스 스터디 페이지를 그대로 복제해 **내 내용으로 5분 만에** 만들 수 있습니다.

- **커리어 관리 워크스페이스([career-kit](https://github.com/Githarold/career-kit))와 찰떡궁합**: `career-kit`에 만들어 둔 `profile/master_profile.md`와 이력서 PDF를 넘겨주면 Claude가 웹사이트 전체를 자동으로 채워줍니다.
- **마음대로 커스터마이징 가능**: 포인트 컬러, 섹션 구성, 언어(영문/국문), 하단 이스터에그까지 Claude에게 말 한마디로 바꿀 수 있습니다.

---

## 빠른 시작 (5분)

### 1) 저장소 복제
GitHub에서 **Use this template → Create a new repository**로 내 저장소를 만든 뒤 클론합니다 (또는 ZIP 압축 해제).

### 2) 로컬 미리보기
루트 절대경로(`/assets/...`)를 사용하므로 파일 더블클릭 대신 로컬 서버로 확인합니다:
```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 열기
```

### 3) 내 내용으로 채우기 (Claude Code 추천)
이 폴더에서 Claude Code를 열고 아래 명령을 입력하세요:
```text
/setup-site
```
기존 이력서(PDF/DOCX), `career-kit`의 `profile/master_profile.md`, 또는 간단한 소개만 알려주면:
- `index.html`, `work/*/index.html`, `projects/*/index.html`, `resume/index.html` 전체를 본인 내용으로 생성
- `assets/site.js`의 도시/시간대/이메일/로봇 대사 자동 반영
- `assets/img/og.png` (카톡·슬랙·링크드인 공유 썸네일) 자동 생성

*(Claude.ai 웹/앱을 쓰신다면 `CLAUDE.md`와 기존 이력서를 채팅에 올리고 "이 양식대로 내 HTML 파일들 만들어줘"라고 요청해도 됩니다.)*

### 4) 커스터마이징 (선택)
기본 양식 그대로 써도 좋고, 원하면 Claude에게 자유롭게 요청하세요:
- *"포인트 컬러를 주황(vermilion) 대신 딥그린으로 바꿔줘"*
- *"전체 페이지를 한국어 위주로 바꿔줘"*
- *"Papers 메뉴는 빼고 Projects에 사이드 프로젝트 하나 더 추가해줘"*
- *"하단 로봇 이스터에그 대사를 내 스타일로 바꿔줘"*

### 5) 도메인 구매 & Cloudflare 무료 배포
👉 **[`DEPLOY_GUIDE.md`](DEPLOY_GUIDE.md)**에 **Porkbun 도메인 구매 → Cloudflare DNS → Cloudflare Pages 자동 배포 → `hi@내도메인.me` 무료 이메일 세팅**까지 처음부터 끝까지 정리되어 있습니다.

---

## 파일 구조
```text
index.html                     # 메인 랜딩 (소개 + Work / Projects / More 리스트 + 푸터)
work/<slug>/index.html         # 경력 상세 페이지 (이력서 Experience 탭과 동기화)
projects/<slug>/index.html     # 프로젝트 케이스 스터디 (인라인 SVG 다이어그램 + Problem/Approach/Result)
resume/index.html              # 웹 이력서 (요약 + Experience/Education/Skills/Awards 탭 + PDF 다운로드)
papers/index.html              # 논문/글 목록 (필요 없으면 제거 가능)
404.html                       # 404 페이지
assets/site.css                # 전체 스타일 (OKLCH 토큰, 라이트/다크, 반응형, 손그림 애니메이션)
assets/site.js                 # 테마 토글, 시계, 로봇 이스터에그, 이력서 탭, 숫자 카운트업
assets/fonts/Inter-latin.woff2 # 자체 호스팅 Inter 폰트 (SIL OFL)
assets/img/icon.svg            # 손그림 루프 파비콘
assets/img/og.png              # 1200x630 SNS 공유 미리보기 (scripts/generate_og.py로 생성)
scripts/generate_og.py         # 내 이름으로 og.png 자동 생성 스크립트
DEPLOY_GUIDE.md                # 도메인(Porkbun) + Cloudflare Pages + 무료 이메일 완전 가이드
CLAUDE.md                      # Claude용 디자인 시스템·카피·수정 규칙
.claude/skills/                # /setup-site, /add-project, /sync-resume 스킬
```

## 일상 업데이트 명령어 (Claude Code)
- `/setup-site` — 초기 전체 사이트 생성 (이력서 또는 `career-kit` 연동)
- `/add-project` — 새 프로젝트 케이스 스터디 페이지 + 인라인 SVG 스테이지 추가
- `/sync-resume` — 새 이력서 PDF 및 `/resume/` 탭·`/work/` 페이지 동기화

## 라이선스
- 템플릿 코드: MIT
- Inter 폰트: SIL Open Font License (`assets/fonts/Inter-OFL.txt`)
