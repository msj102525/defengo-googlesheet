# 📄 `README.md`

```md
# Defengo Nogada Batch

Defengo 게임 데이터(DB)를 조회하여  
**유저별 · 날짜별 Top5 기록을 Google Sheet에 자동으로 정리하는 배치 스크립트**입니다.

- SSH Gateway 경유 MySQL 접속
- 날짜별 Top5 (최대 5개, 부족 시 빈칸)
- Google Sheet 가로 방향 저장
- Google Sheets API quota 대응 (batch update)
- `stop` 행을 만나면 자동 중단

---

## 📁 프로젝트 구조

```

defengo-nogada/
├── main.py                # 메인 실행 파일
├── db.py                  # SSH / DB / Google Sheet 연결
├── query.py               # SQL 관리
├── config.py              # 환경변수 로딩
├── db_test.py             # DB 연결 테스트
├── requirements.txt       # Python 의존성
├── .env                   # 환경변수 (git 제외)
└── google_service_account.json  # Google 인증 파일 (git 제외)

````

---

## ⚙️ 실행 환경

- Python **3.9 ~ 3.11**
- Windows / Linux / macOS
- MySQL 8+
- Google Sheets API 활성화

---

## 🔐 `.env` 설정

> ❗ `.env` 파일은 **git에 커밋하지 않습니다**

프로젝트 루트에 `.env` 파일을 생성하고 아래 내용을 채워주세요.

```env
# =========================
# MySQL (Gateway 뒤)
# =========================
DB_HOST=db-game.staika.io
DB_PORT=3306
DB_NAME=db_game
DB_USER=ltechfin
DB_PASSWORD=YOUR_DB_PASSWORD

# =========================
# SSH Gateway
# =========================
SSH_HOST=net-gw-b.staika.io
SSH_PORT=22
SSH_USER=ubuntu
SSH_KEY_PATH=D:/doorwinbell/key/ltech-stik-prod.pem

# =========================
# Google Sheet
# =========================
SPREADSHEET_ID=1OYZdQ1lT4FRIJboM039H670M79hka9SBCxIJmquhJm8
SPREADSHEET_SHEET_NAME=test
SERVICE_ACCOUNT_JSON=google_service_account.json
````

---

## 🔑 Google Sheet 인증 설정

### 1️⃣ Service Account 생성

* Google Cloud Console → IAM & Admin → Service Accounts
* Key 생성 → **JSON 다운로드**

### 2️⃣ 파일 배치

```
defengo-nogada/google_service_account.json
```

### 3️⃣ 시트 공유 (필수)

* JSON 파일 내 `client_email` 확인
* 해당 이메일을 **Google Sheet 편집자(Editor)** 로 공유

### 4️⃣ Google Sheets API 활성화

* Google Cloud Console → APIs & Services
* **Google Sheets API → Enable**

---

## 📦 설치 방법

### 1️⃣ 저장소 클론

```bash
git clone <repository-url>
cd defengo-nogada
```

### 2️⃣ 가상환경 생성 및 활성화

```bash
python -m venv .venv
.\.venv\Scripts\activate   # Windows
```

### 3️⃣ 패키지 설치

```bash
pip install -r requirements.txt
```

---

## 🔍 DB 연결 테스트 (권장)

```bash
python db_test.py
```

성공 시:

```text
✔ SSH OK
✔ MySQL 연결 성공
✔ SELECT 1
```

---

## ▶ 실행 방법

```bash
python main.py
```

### 동작 방식

* Google Sheet **3번째 행부터** 읽음
* B열(`user_id`) 기준 처리
* 값이 비어있거나 숫자가 아니면 skip
* `stop`을 만나면 즉시 종료
* 날짜 × 5칸씩 가로로 데이터 저장
* Google Sheet **batch update**로 quota 방어

---

## 📊 Google Sheet 예시

| nickname | user_id | 12-15-1 | 12-15-2 | 12-15-3 | 12-15-4 | 12-15-5 | 12-16-1 | ... |
| -------- | ------- | ------- | ------- | ------- | ------- | ------- | ------- | --- |
| PeynRPX  | 163684  | 45      | 42      |         |         |         | 50      | ... |

---

## 🛑 중단 방법

Google Sheet의 `user_id` 컬럼에 아래 값 입력:

```
stop
```

→ 해당 행에서 배치 즉시 종료

---

## ⚠️ 주의사항

* `.env`, `*.pem`, `google_service_account.json` 은 **절대 커밋 금지**
* Google Sheets API quota 초과 방지를 위해 batch update 사용
* DB / Sheet 접근 권한은 반드시 사전 확인

---

## ✅ 요약

* 실무용 배치 스크립트
* 안전한 SSH + DB 접근
* Google Sheet 자동 정리
* 재실행/대량 데이터에도 안정적

````


