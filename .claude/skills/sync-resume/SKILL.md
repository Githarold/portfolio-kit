---
name: sync-resume
description: career-kit 또는 새 이력서 PDF/LaTeX 소스의 변경사항을 웹사이트의 resume/index.html, work/*/index.html, assets/Resume.pdf에 동기화한다. 사용자가 "/sync-resume", "이력서 업데이트 반영해줘" 등을 요청할 때 사용한다.
---

# /sync-resume: 이력서 변경사항 웹사이트 동기화

## 1. 원본 확인
- 사용자가 지정한 `career-kit` 경로(예: `../career-kit/resume/base/` 및 빌드된 PDF) 또는 새 이력서 파일을 읽는다.
- 현재 웹사이트의 `resume/index.html`, `work/*/index.html`, `index.html`과 차이점을 비교한다.

## 2. 동기화
1. `resume/index.html`: `.facts` 요약과 Experience / Education / Skills / Awards 탭 내용을 최신 이력서와 일치시킨다.
2. `work/<slug>/index.html`: 변경된 경력 bullet을 반영하고, 새 직장이 생겼으면 새 `work/<slug>/index.html` 생성 + `index.html` Work 리스트 상단에 추가한다.
3. PDF 파일이 있으면 `assets/Resume.pdf`를 최신본으로 교체한다.
4. 기밀/익명화 규칙(고객사명 등)이 공개 웹사이트 기준에 맞는지 한 번 더 확인한다.

## 3. 보고
- 변경된 파일과 요약 diff를 보고하고, `git push` 전 로컬 미리보기를 안내한다.
