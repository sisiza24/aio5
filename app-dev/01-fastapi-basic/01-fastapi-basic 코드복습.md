# 01-fastapi-basic 코드복습

## 학습 방식

빈 파일에서 프로젝트를 만들어 간다고 가정하고 파이썬 개념부터 배운다. 원본 코드는 그대로 두고, 작은 예시와 설명을 채팅에 올린 뒤 한 문제씩 문답한다. 자바스크립트는 학습 범위에서 제외한다.

## 오늘 배운 내용

- 함수 정의와 호출, `return`으로 값을 돌려받는 것과 `print()`로 화면에 출력하는 것의 차이
- 모듈, 패키지, 라이브러리와 `import`, `from ... import ...`
- 클래스, 객체, `__init__`, `self`, 메서드와 `app = FastAPI()`
- 데코레이터로 URL을 함수에 연결하고, 경로 매개변수를 함수에 전달하는 흐름
- 리스트에서 딕셔너리를 하나씩 검색하는 `for` 루프와 들여쓰기
- ID 변환에 실패하면 함수 실행 전에 `422`, ID가 유효하지만 도서가 없으면 `HTTPException`으로 `404`
- Pydantic의 `BookCreate`, `BaseModel` 상속, `Field(ge=1900, le=2100)` 검증
- `POST /books` 요청 본문을 FastAPI가 검증하고 `create_book(book: BookCreate)`에 전달하는 흐름

마지막으로 확인한 답은 출판 연도가 `1899`일 때 검증 오류가 발생한다는 것이다. API 요청에서도 이 입력은 `422`로 처리되고 등록 함수는 실행되지 않는다.

## 다음에 이어갈 질문

검증을 통과해 `create_book()`에 들어왔을 때 `book`은 딕셔너리일까, `BookCreate` 객체일까? `book.model_dump()`가 돌려주는 값의 자료형은 무엇일까?

이 질문에 답한 다음, `routers/books.py`의 아래 줄을 작은 예제로 풀어 본다. `**`로 딕셔너리를 펼치는 방법을 익힌 뒤 ID 생성, 리스트에 추가, `save_books()`로 JSON 파일에 저장하는 순서로 이어간다.

```python
new_book = {"id": new_id, **book.model_dump()}
```
