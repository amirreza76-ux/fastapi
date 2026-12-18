import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime,timedelta, timezone

from sqlalchemy.orm import Session
from . import schema,database,models,config
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer


oauth2_scheme=OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY=config.setting.SECRET_KEY
ALGORITHM = config.setting.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = config.setting.ACCESS_TOKEN_EXPIRE_MINUTES

def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp':expire})

    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token:str,credential_exception):

    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id=payload.get('user_id')
       
        if id is None:
            raise credential_exception
        token_data=schema.TokenData(id=id)
    except InvalidTokenError:
        
        raise credential_exception
    return token_data

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(database.get_db)):
    credential_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                       detail=f"could not validatete credentials",
                                         headers={"WWW-Authenticate": "Bearer"})
    token=verify_access_token(token,credential_exception)
    user=db.query(models.User).filter(models.User.id==token.id).first()
    return user
    