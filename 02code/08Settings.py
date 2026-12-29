from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file = ".env")

    API_KEY :str
    DB_USER_NAME :str
    DB_PASSWORD :str

object =  Settings()
print(object.API_KEY)
print(object.DB_USER_NAME)
print(object.DB_PASSWORD)
