from pydantic_settings import BaseSettings,SettingsConfigDict

class Setting(BaseSettings):
    database_hostname:str
    database_port:str
    database_password:str
    database_name:str
    database_username:str
    SECRET_KEY:str
    ALGORITHM : str
    ACCESS_TOKEN_EXPIRE_MINUTES:int

    model_config=SettingsConfigDict(env_file='.env')


setting=Setting()
