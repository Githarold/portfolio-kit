# 도메인 구매부터 Cloudflare 배포·이메일 세팅까지 (완전 가이드)

개인 웹사이트를 **연 1~2만 원(도메인 비용만, 호스팅·HTTPS·이메일 모두 0원)**으로 띄우는 전체 과정입니다.
> 도메인을 아직 사지 않았더라도 **Step 3부터 먼저 시작**하면 `yourname.pages.dev` 무료 주소로 즉시 배포할 수 있고, 나중에 도메인만 붙이면 됩니다.

---

## 전체 구조 한눈에 보기

| 역할 | 서비스 | 비용 |
|---|---|---|
| 도메인 구매 | **Porkbun** (추천) 또는 Cloudflare Registrar | 연 약 $10–$18 (`.me` / `.dev` / `.com`) |
| DNS & SSL(HTTPS) | **Cloudflare** (Free 플랜) | 무료 |
| 웹사이트 호스팅 & 자동 배포 | **Cloudflare Pages** (GitHub 연동) | 무료 (무제한 대역폭) |
| 커스텀 이메일 (`hi@내도메인.me`) | **Cloudflare Email Routing** → 내 Gmail 전달 | 무료 |
| 방문자 통계 *(선택)* | **Cloudflare Web Analytics** | 무료 |

---

## Step 1. 도메인 구매하기 (Porkbun 기준)

가비아·후이즈 같은 국내 업체보다 **Porkbun**을 추천하는 이유: 갱신 가격이 투명하고, **WHOIS 개인정보 보호(Privacy)**가 무료로 기본 포함됩니다.

1. [porkbun.com](https://porkbun.com) 회원가입 및 로그인
2. 검색창에 원하는 도메인 검색:
   - 개인 포트폴리오 인기 확장자: **`.me`** (예: `minsu.me`), **`.dev`** (예: `minsu.dev`), **`.com`**
   - ⚠️ **주의**: 첫 해 할인가보다 **갱신가(Renewal Price)**를 꼭 확인하세요. (보통 `.com` ~$11/년, `.dev` ~$13/년, `.me` ~$18/년 수준)
3. 장바구니(Cart) → 결제 화면에서 확인:
   - **WHOIS Privacy**: 무료 포함 여부 확인 (기본 켜짐)
   - **Auto-Renew**: 1년 뒤 만료 방지를 위해 켜두는 것을 권장
   - 결제: 해외결제 가능 카드(VISA/Mastercard) 또는 PayPal
4. 결제 완료 후 **Account → Domain Management**에 내 도메인이 보이면 완료!

> **대안: Cloudflare Registrar**
> 처음부터 Cloudflare에서 도메인을 바로 살 수도 있습니다 (원가 판매, 마진 0%). 다만 `.me` 등 일부 ccTLD는 지원하지 않으므로, `.com`/`.dev`라면 Cloudflare Registrar도 좋은 선택입니다.

---

## Step 2. Cloudflare 무료 계정 생성 & 도메인 연결 (DNS)

도메인 관리(DNS), 무료 HTTPS, 무료 호스팅(Pages), 무료 이메일 포워딩을 모두 Cloudflare 한 곳에서 처리하기 위해 네임서버를 Cloudflare로 넘깁니다.

1. [dash.cloudflare.com](https://dash.cloudflare.com) 회원가입 (무료)
2. 대시보드 우측 상단 **Add a domain** (또는 **Onboard a domain**) 클릭
3. 구매한 도메인 입력 (예: `yourdomain.me`) → **Free ($0)** 플랜 선택
4. Cloudflare가 **2개의 네임서버 주소**를 보여줍니다 (예시):
   - `alice.ns.cloudflare.com`
   - `bob.ns.cloudflare.com`
5. **Porkbun으로 돌아가서 네임서버 교체**:
   - **Domain Management** → 내 도메인 클릭 → **Authoritative Nameservers** 옆 `Edit` 클릭
   - 기존 Porkbun 네임서버를 모두 지우고, Cloudflare가 준 2개 주소를 입력 → **Submit**
6. Cloudflare로 돌아와 **Continue / Check nameservers now** 클릭
7. 보통 **5~15분**(최대 몇 시간) 뒤 Cloudflare 대시보드 상태가 **Active**로 바뀌고 이메일 알림이 옵니다.

---

## Step 3. Cloudflare Pages로 웹사이트 무료 배포하기

이 사이트는 **빌드 과정 없는 순수 정적 HTML/CSS/JS**라서 설정이 1분이면 끝납니다.

1. GitHub에서 이 템플릿의 **Use this template** → 내 저장소 생성 (예: `my-site`, Public 또는 Private 모두 가능)
2. 내 정보로 HTML 수정 후 GitHub에 `git push` *(Claude Code의 `/setup-site`로 3분 만에 자동 생성 가능)*
3. Cloudflare 대시보드 왼쪽 메뉴 → **Compute (Workers & Pages)** → **Create** → **Pages** 탭 → **Import an existing Git repository**
4. GitHub 계정 연동 후 방금 만든 저장소(`my-site`) 선택
5. 빌드 설정은 아래처럼 **비워둡니다** (핵심!):
   - **Project name**: `my-site` (무료 주소가 `my-site.pages.dev`가 됩니다)
   - **Production branch**: `main`
   - **Framework preset**: `None`
   - **Build command**: *(비워둠)*
   - **Build output directory**: `/` *(또는 비워둠)*
6. **Save and Deploy** 클릭 → 10~20초 뒤 `https://my-site.pages.dev`로 사이트가 열립니다!
7. 이제부터는 코드를 고치고 **`git push`만 하면 15초 안에 자동으로 사이트가 업데이트**됩니다.

---

## Step 4. 내 도메인(`yourdomain.me`) 연결하기

1. Cloudflare Pages → 방금 만든 프로젝트(`my-site`) → **Custom domains** 탭
2. **Set up a custom domain** 클릭 → `yourdomain.me` 입력 → **Continue → Activate domain**
   - DNS 레코드(CNAME)와 무료 HTTPS 인증서가 **자동으로 생성**됩니다.
3. *(선택)* `www.yourdomain.me`도 똑같이 추가해두면 `www`로 들어오는 방문자도 정상 접속됩니다.
4. 1~5분 뒤 `https://yourdomain.me`에 접속해 자물쇠(HTTPS)와 사이트가 정상 표시되는지 확인합니다.
5. `index.html` 및 각 페이지의 `canonical` / `og:url` / `og:image` 주소가 `https://yourdomain.me/...`로 되어 있는지 확인하세요.

---

## Step 5. 무료 커스텀 이메일 (`hi@yourdomain.me`) 만들기

이력서와 웹사이트에 `hi@yourdomain.me` 같은 개인 도메인 이메일을 쓰면 훨씬 프로페셔널해 보입니다. **Cloudflare Email Routing**으로 완전 무료로 쓸 수 있습니다.

### 1) 수신 설정 (Cloudflare)
1. Cloudflare 대시보드 → 내 도메인(`yourdomain.me`) 선택 → 왼쪽 메뉴 **Email → Email Routing**
2. **Get started** 클릭 → **Destination address**에 실제로 받아볼 본인 Gmail 주소 입력 → Gmail로 온 인증 메일 클릭
3. **Routing rules** 설정:
   - **Custom address**: `hi` (`hi@yourdomain.me`) → **Action**: Send to an email → 내 Gmail 선택
   - *(추천)* 하단 **Catch-all address**를 켜두면 `resume@yourdomain.me`, `hello@yourdomain.me` 등 어떤 이름으로 와도 전부 내 Gmail로 들어옵니다.
4. Cloudflare가 MX / TXT(SPF) DNS 레코드를 자동 추가할지 물으면 **Add records and enable** 클릭 → 완료!
5. 다른 메일 계정에서 `hi@yourdomain.me`로 테스트 메일을 보내 내 Gmail로 잘 들어오는지 확인하세요.

### 2) *(선택)* Gmail에서 `hi@yourdomain.me`로 답장 보내기
수신만 해도 충분하지만, `hi@yourdomain.me` 주소로 직접 회신하고 싶다면:
1. Google 계정 → 보안 → **2단계 인증 켜기** → **앱 비밀번호(App passwords)** 생성 (16자리)
2. Gmail 우측 상단 톱니바퀴 → 모든 설정 보기 → **계정 및 가져오기 → 다른 주소에서 메일 보내기 → 다른 이메일 주소 추가**
3. 이름과 `hi@yourdomain.me` 입력 (`별칭으로 처리` 체크 유지)
4. SMTP 서버: `smtp.gmail.com` / 포트 `587` (TLS) / 사용자 이름: 본인 Gmail 주소 / 비밀번호: 방금 만든 16자리 앱 비밀번호
5. `hi@yourdomain.me`로 도착한 인증 링크를 클릭하면 이제 Gmail에서 발신 주소를 골라 답장할 수 있습니다!

---

## Step 6. *(선택)* 무료 방문자 통계 — Cloudflare Web Analytics

쿠키 배너 없이 깔끔하게 페이지뷰만 보고 싶다면:
1. Cloudflare Pages → 내 프로젝트 → **Metrics** 또는 왼쪽 메뉴 **Analytics & Logs → Web Analytics**
2. 도메인 추가 후 제공되는 `<script ... data-cf-beacon='{"token": "..."}'></script>` 1줄을 각 HTML의 `</body>` 바로 위에 붙여넣으면 끝입니다.

---

## 부록 A. 도메인 비용 없이 완전 무료(0원)로 시작하는 2가지 방법
1. **Cloudflare Pages 무료 주소**: Step 1~2를 건너뛰고 Step 3만 진행하면 `https://my-site.pages.dev` 무료 주소로 바로 운영할 수 있습니다.
2. **GitHub Pages 무료 주소**: 저장소 이름을 `<본인GitHubID>.github.io`로 만들고, GitHub **Settings → Pages → Source: Deploy from a branch (`main` / `/ (root)`)**로 설정하면 `https://<본인GitHubID>.github.io`로 무료 배포됩니다.

## 부록 B. 자주 겪는 문제 (FAQ)
- **로컬에서 `index.html`을 더블클릭(`file://`)했더니 스타일이 깨져요!**
  - 모든 경로가 `/assets/...` 루트 절대경로라서 그렇습니다. 터미널에서 `python3 -m http.server 8000`을 실행하고 브라우저에서 `http://localhost:8000/`으로 여세요.
- **도메인을 연결했는데 사이트가 안 열려요 (`ERR_NAME_NOT_RESOLVED`)**
  - 네임서버 변경 직후엔 전파에 5~30분(드물게 몇 시간) 걸립니다. Cloudflare 대시보드에서 도메인 상태가 **Active**인지 먼저 확인하세요.
- **OG 공유 이미지(카톡/슬랙/링크드인 미리보기)가 안 바뀌어요**
  - `assets/img/og.png`를 본인 이름으로 재생성(`python3 scripts/generate_og.py "Your Name"`)한 뒤 push하세요. 카톡/링크드인은 캐시가 남으므로 공유 디버거에서 캐시 초기화를 누르면 바로 반영됩니다.
