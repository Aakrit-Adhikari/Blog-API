from .. import schemas,models,utils
from fastapi import Depends, FastAPI,Response,status,HTTPException,APIRouter
from sqlalchemy.orm import Session
from ..database import engine,get_db
from typing import List

router=APIRouter(
    prefix='/users',
    tags=['Users']
                 )

@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_user(user:schemas.UserCreate,db: Session = Depends(get_db)):

   # hash the password
   hashed_password=utils.hash(user.password)
   user.password=hashed_password
   new_user=models.User(**user.dict())
   db.add(new_user)
   db.commit()
   db.refresh(new_user)
   return new_user  



# get info of specific user
@router.get('/{id}',response_model=schemas.UserOut)
def get_user(id:int,db: Session = Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id).first()
    print("user",user)
    if  user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with {id} does'nt exist.")
    return user

@router.get('/',response_model=List[schemas.UserOut])
def get_users(db: Session = Depends(get_db)):
    users=db.query(models.User).all()
    return users    