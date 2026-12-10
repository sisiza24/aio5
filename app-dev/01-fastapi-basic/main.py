from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles # 추가
from pydantic import BaseModel, Field
from fastapi import status

app = FastAPI() # class 값을 생성
app.mount("/static", StaticFiles(directory="static"), name="static") # 추가

# 리스트 추가(딕셔너리형) 리스트

books = [
    {"id": 1, "title": "파이썬 입문", "author": "김철수", "year": 2021},
    {"id": 2, "title": "FastAPI 실전", "author": "이영희", "year": 2023},
    {"id": 3, "title": "파이썬 웹개발", "author": "김철수", "year": 2022},
    {"id": 4, "title": "데이터 분석 기초", "author": "박민수", "year": 2020},
    {"id": 5, "title": "FastAPI로 배우는 백엔드", "author": "이영희", "year": 2024},]

class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    author: str = Field(min_length=1, max_length=50)
    year: int = Field(ge=1900, le=2100)

class BookResponse(BookCreate):
    id: int    

@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED) 
def create_book(book: BookCreate):
    new_id = max([b["id"] for b in books], default=0) + 1
    # new_book = {"id": new_id, "title": book.title, "author": book.author, "year": book.year}
    new_book = {"id": new_id, **book.model_dump()}
    books.append(new_book)
    return new_book

@app.get("/") # @는 데코레이터(Decorator, 장식자), 기존함수에 추가적 기능부여
def read_root(): # 기능추가
    return {"message": "FastAPI) 첫 서버"}

@app.get("/health")
def health(): # 기능추가
    # print('hello') 터미널에서 출력확인
    return {"status": "ok"}

@app.get("/info")
def info(): # 기능추가
    return {"name": "도서 관리 API", "version": "0.1.0"}

@app.get('/books') 
def list_books():
    return books

@app.get("/books/search")
def search_books(keyword: str = ""):
    if not keyword:
        return books
    return [b for b in books if keyword in b["title"]]

# return [b for b in books if keyword in b["title"]] 은 아래와 같음

# result = []
# for b in books:
#     if keyword in b["title"]:
#         result.append(b)
# return result

# 여러 쿼리 파라미터를 조합한다.
@app.get("/books/filter")
def filter_books(author: str = "", sort: str = ""):
    result = books
    if author:
        result = [b for b in result if b["author"] == author]
    if sort == "year":
        result = sorted(result, key=lambda b: b["year"])
    return result

# # 테스트. 직접 입력받기
# @app.get("/books/page")
# def page_books(skip: int, limit: int):
#     return books[skip: skip + limit]

 # 실습 6.
@app.get("/books/page")
def page_books(skip: int = 0, limit: int = 2):
    return books[skip: skip + limit]
    # 경로파라미터
@app.get('/books/{book_id}')
def read_book(book_id: int):
    for book in books:
        if book['id'] == book_id:
            return book
    return {'error': 'not found'}