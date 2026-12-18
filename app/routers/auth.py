from .. import models, oauth2,schema,database,utils
from fastapi import FastAPI, HTTPException,status,Response,Depends,APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..database import get_db

router=APIRouter(tags=['Login'])


@router.post('/login',response_model=schema.Token)
def login(authentication_user:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email==authentication_user.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail=f" invalid credintial")
    
    if not utils.verify(authentication_user.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail=f" invalid credintial")

    access_token=oauth2.create_access_token(data={"user_id":user.id})

    return {"access_token": access_token, "token_type": "bearer"}