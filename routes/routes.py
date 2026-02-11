from fastapi import APIRouter, Depends, status
import schemas.schema as sch
from db.database import get_db, get_book_or_404
from models.models import Author, Book
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select




router = APIRouter()

@router.post('/add-book' , response_model=sch.BookRead, status_code=status.HTTP_201_CREATED)
async def add_book(book: sch.BookCreate, db: AsyncSession = Depends(get_db)):
 
  new_book = Book(**book.model_dump())
  
  db.add(new_book)
  await db.commit()
  await db.refresh(new_book)


  return new_book



@router.get('/get-book/{id}', response_model=sch.BookRead, status_code=status.HTTP_200_OK)
async def get_book(id:int,book: Book = Depends(get_book_or_404)):

  return book
  
@router.put('/update-book/{id}', response_model=sch.BookRead, status_code=status.HTTP_200_OK)
async def update_book(book_update: sch.BookPartialUpdate, book: Book = Depends(get_book_or_404), db: AsyncSession = Depends(get_db)):
  post_update_dict = book_update.model_dump(exclude_unset=True)
  for key, value in post_update_dict.items():
    setattr(book, key, value)

  db.add(book)
  await db.commit()
  #refreshes new attributes so i can return
  await db.refresh(book)

  return book





  return book
  
@router.get('/books', response_model=list[sch.BookRead], status_code=status.HTTP_200_OK)
async def get_all_book(db = Depends(get_db)):
  query = select(Book)

  result = await db.execute(query)

  book_list = result.scalars().all()

  return book_list
  

@router.delete('/delete-book/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book( db: AsyncSession = Depends(get_db), book:Book = Depends(get_book_or_404)):
  await db.delete(book)
  await db.commit()






