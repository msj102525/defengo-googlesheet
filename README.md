알겠어 👍
아래는 **그대로 `README.md` 파일로 저장해서 git에 올리면 되는 “완성본”**이야.
설명 + 목적 + 구조 + Google 세팅 + 실행 순서까지 **한 파일에 전부 포함**돼 있다.

아무 것도 빼지 말고 **통째로 사용해도 됨**.

---

```md
# Defengo Nogada Batch

## 1. 프로젝트 개요

**Defengo Nogada Batch**는  
Defengo 게임 서버(MySQL DB)에 저장된 플레이 기록을 조회하여,

> **유저별 · 날짜별 Top 5 플레이 기록을 자동으로 집계하고  
> Google Sheet에 정리해주는 배치 스크립트**

입니다.

운영/기획/QA에서 반복적으로 수행하던  
**“DB 접속 → 쿼리 실행 → 엑셀/시트 정리”** 작업을 자동화하기 위해 만들어졌습니다.

---

## 2. 이 프로젝트가 필요한 이유

- 유저 수가 많아질수록 **수동 조회 작업이 비효율적**
- 날짜별로 **상위 기록(Top 5)** 만 필요
- 결과를 **Google Sheet로 공유**해야 함
- 운영 DB는 **SSH Gateway 뒤에 있어 직접 접근 불가**

👉 이 프로젝트는 위 문제를 한 번에 해결합니다.

---

## 3. 프로젝트 동작 방식

1. SSH Gateway를 통해 운영 MySQL DB에 접속
2. 지정한 기간(`START_DATE ~ END_DATE`) 동안
3. Google Sheet에 입력된 `user_id` 목록을 순회
4. 각 유저에 대해
   - 날짜별 최고 기록 기준
   - Top 5 결과 조회
5. 결과를 Google Sheet에
   - 유저 1행
   - 날짜당 5칸씩 가로 방향으로 저장
6. Google Sheets API Quota 초과 방지를 위해
   - **Batch Update 방식으로 한 번에 기록**

---

## 4. 주요 특징

- 🔐 SSH Gateway 경유 DB 접속
- 📊 날짜별 Top 5 (최대 5개, 부족 시 빈칸)
- 📅 날짜 수에 따라 컬럼 자동 확장
- 🧾 Google Sheet 가로 정리 (엑셀 친화적)
- ⚡ Google Sheets API quota 대응 (batch update)
- 🚫 `stop` 행을 만나면 즉시 중단
- 🛡 user_id 누락 / 잘못된 값 자동 스킵

---

## 5. 프로젝트 구조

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

```

---

## 6. 실행 환경

- Python **3.9 ~ 3.11**
- Windows / Linux / macOS
- MySQL 8+
- Google Sheets API 활성화

---

## 7. Google Cloud & Google Sheet 설정 (최초 1회)

### 7-1. Google Cloud 프로젝트 생성
1. https://console.cloud.google.com 접속
2. 새 프로젝트 생성 (예: `defengo-nogada`)
3. 해당 프로젝트 선택

---

### 7-2. Google Sheets API 활성화
1. Google Cloud Console → **APIs & Services**
2. **Library**
3. `Google Sheets API` 검색
4. **Enable**

> 이 단계가 없으면 403 / API disabled 오류 발생

---

### 7-3. Service Account 생성
1. **IAM & Admin → Service Accounts**
2. **Create Service Account**
3. 이름 예: `defengo-sheet-bot`
4. Role: `Editor` (또는 Google Sheets Editor)

---

### 7-4. Service Account Key(JSON) 생성
1. 생성한 Service Account 선택
2. **Keys → Add Key → Create new key**
3. 타입: **JSON**
4. 다운로드

---

### 7-5. JSON 파일 배치
다운로드한 파일을 프로젝트 루트에 배치:

```

defengo-nogada/google_service_account.json

```

---

### 7-6. Google Sheet 공유 (필수)
1. `google_service_account.json` 파일에서 `client_email` 확인
2. 대상 Google Sheet 열기
3. 우측 상단 **공유**
4. 해당 이메일을 **편집자(Editor)** 로 추가

---

## 8. SSH Key 설정

### 8-1. SSH Private Key 위치
예시:

```

D:/doorwinbell/key/ltech-stik-prod.pem

````

### 8-2. Windows 키 권한 설정
```powershell
icacls "D:\doorwinbell\key\ltech-stik-prod.pem" /inheritance:r
````

> SSH 키 파일은 **절대 git에 커밋하지 않습니다**

---

## 9. `.env` 설정

> `.env` 파일은 git에 커밋하지 않습니다

프로젝트 루트에 `.env` 파일 생성:

```env
# MySQL
DB_HOST=db-game.staika.io
DB_PORT=3306
DB_NAME=db_game
DB_USER=ltechfin
DB_PASSWORD=YOUR_DB_PASSWORD

# SSH Gateway
SSH_HOST=net-gw-b.staika.io
SSH_PORT=22
SSH_USER=ubuntu
SSH_KEY_PATH=D:/doorwinbell/key/ltech-stik-prod.pem

# Google Sheet
SPREADSHEET_ID=1OYZdQ1lT4FRIJboM039H670M79hka9SBCxIJmquhJm8
SPREADSHEET_SHEET_NAME=test
SERVICE_ACCOUNT_JSON=google_service_account.json
```

---

## 10. 설치 및 실행 순서 (git clone 이후)

### 10-1. 저장소 클론

```bash
git clone <repository-url>
cd defengo-nogada
```

---

### 10-2. 가상환경 생성

```bash
python -m venv .venv
```

---

### 10-3. 가상환경 활성화 (Windows)

```powershell
.\.venv\Scripts\activate
```

> PowerShell 보안 오류 발생 시:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

---

### 10-4. 패키지 설치

```bash
pip install -r requirements.txt
```

---

### 10-5. DB 연결 테스트 (권장)

```bash
python db_test.py
```

정상 출력:

```text
✔ SSH OK
✔ MySQL 연결 성공
✔ SELECT 1
```

---

### 10-6. 배치 실행

```bash
python main.py
```

---

## 11. Google Sheet 입력 규칙

* **3번째 행부터 처리**
* B열(`user_id`) 기준
* 빈 값 / 숫자 아님 → 자동 skip
* `stop` 입력 시 해당 행에서 즉시 종료

---

## 12. 보안 주의사항

* `.env` 파일 커밋 금지
* `google_service_account.json` 커밋 금지
* `*.pem` SSH 키 커밋 금지

---

## 13. 요약

이 프로젝트는

> **운영 DB → 날짜별 Top 5 집계 → Google Sheet 자동 정리**

를 한 번의 실행으로 처리하는
**실무용 배치 자동화 도구**입니다.

```

