
from .. import schemas,models,utils
from fastapi import Depends, FastAPI,Response,status,HTTPException,APIRouter
from sqlalchemy.orm import Session
from ..database import engine,get_db
from typing import List
from .. import oauth2

router=APIRouter(
prefix='/posts',
tags=['Posts']
)

@router.get ('/',response_model=List[schemas.Post])
def get_posts(db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    
    # cursor.execute(''' SELECT * FROM posts''') # just executing sql queires
    # posts=cursor.fetchall()
    posts=db.query(models.Post).all()
    return posts

@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_Posts(post:schemas.PostCreate,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute('''INSERT INTO posts (title,content,published) VALUES (%s, %s, %s) RETURNING *''',(post.title,post.content,post.published))
    # new_post=cursor.fetchone()
    # conn.commit()
    print(current_user.email)
    new_post=models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get ('/{id}',response_model=schemas.Post)
def get_posts(id:int,db: Session = Depends(get_db),urrent_user:int=Depends(oauth2.get_current_user)):
    posts=db.query(models.Post).filter(models.Post.id==id).first()
    # cursor.execute(''' SELECT * FROM posts WHERE id =%s ''',(id,)) # just executing sql queires
    # posts=cursor.fetchone()
    if not posts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with {id} not found")
    if posts:
        print(posts)
        return posts
    
@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute(''' DELETE FROM posts WHERE id=(%s) RETURNING *''',(id,))
    # deleted_post=cursor.fetchone()
    delete_post=db.query(models.Post).filter(models.Post.id==id)
    if not delete_post:
        raise HTTPException(status=status.HTTP_404_NOT_FOUND,
                   
                            detail=f"post with {id} is not present.")
    if delete_post:
        # print(delete_post)
        # conn.commit()
        delete_post.delete(synchronize_session=False)
        db.commit()
        return delete_post


@router.put('/{id}',status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_Posts(updated_post:schemas.PostCreate,id:int,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute('''Update  posts 
    #                SET title=%s, content=%s, published=%s
    #                where id=%s 
    #                 RETURNING *''',(post.title,post.content,post.published,id))
    # new_post=cursor.fetchone()
    # conn.commit()
    post_query=db.query(models.Post).filter(models.Post.id==id)
    new_post=post_query.first()
    if not new_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with {id} cannot be found. Please enter a valid id.")
    else:   
        post_query.update(updated_post.dict(),synchronize_session=False)
        db.commit()
        return post_query.first()