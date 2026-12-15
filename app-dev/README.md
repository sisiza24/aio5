수정수정수정
# 📚 FastAPI 도서 관리 API 실습

Python과 FastAPI로 도서 관리 API를 만들고, HTTPX로 외부 API를 호출하는 실습 프로젝트입니다.

## ✨ 주요 기능

- 📖 도서를 등록하고 조회·수정·삭제합니다. 제목으로 검색하고, 저자로 필터링하거나 출판 연도로 정렬할 수 있습니다.
- 💬 도서별 리뷰를 등록하고 조회합니다. 리뷰는 서버가 실행되는 동안 메모리에 저장됩니다.
- 🔎 Google Books에서 도서를 검색합니다. `fallback=true`를 지정하면 외부 API 요청 실패 시 샘플 도서 목록을 반환합니다.
- 🌤️ Open-Meteo에서 기본 좌표(위도 `36.8`, 경도 `127.1`)의 현재 기온을 조회합니다.
- 🧪 HTTPX 실습에서 동기·비동기 요청과 응답 처리 방식을 비교합니다.

## 🛠 설치 및 실행

Python 3.10 이상이 필요합니다. 아래 명령으로 저장소를 복제하고 가상 환경에 의존성을 설치합니다.

```bash
git clone https://github.com/sisiza24/aio5.git
cd aio5/app-dev/01-fastapi-basic
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install "fastapi>=0.100" "pydantic>=2" uvicorn httpx python-dotenv
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

**macOS / Linux**

```bash
.venv/bin/python -m pip install "fastapi>=0.100" "pydantic>=2" uvicorn httpx python-dotenv
.venv/bin/python -m uvicorn main:app --reload
```

Google Books 검색을 사용하려면 `01-fastapi-basic/.env`에 API 키를 설정합니다. `EXTERNAL_TIMEOUT`은 Google Books 요청의 대기 시간(초)이며 기본값은 `5.0`입니다.

```dotenv
GOOGLE_BOOKS_API_KEY=your_api_key_here
EXTERNAL_TIMEOUT=5.0
```

## 📝 API 문서

서버를 실행한 뒤 [Swagger UI](http://127.0.0.1:8000/docs)에서 API를 호출하거나 [ReDoc](http://127.0.0.1:8000/redoc)에서 요청·응답 형식을 확인할 수 있습니다.

| 메서드 | 경로 | 기능 |
| --- | --- | --- |
| `GET` | `/health` | 서버 상태 확인 |
| `GET`, `POST` | `/books` | 도서 목록 조회 및 등록 |
| `GET` | `/books/search?keyword=FastAPI` | 제목으로 도서 검색 |
| `GET` | `/books/filter?sort=year` | 출판 연도순으로 도서 조회 |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/books/{book_id}` | 도서 상세 조회, 전체·부분 수정 및 삭제 |
| `POST` | `/books/reviews` | 리뷰 등록 |
| `GET` | `/books/{book_id}/reviews` | 도서별 리뷰 조회 |
| `GET` | `/books/external?keyword=Python&fallback=true` | Google Books 검색 |
| `GET` | `/weather` | 현재 기온 조회 |

## 📂 프로젝트 구성

- [`01-fastapi-basic/`](./01-fastapi-basic/) — 도서 관리 API와 HTML 실습 예제
- [`02-httpx-basic/`](./02-httpx-basic/) — HTTPX 동기·비동기 요청 실습
