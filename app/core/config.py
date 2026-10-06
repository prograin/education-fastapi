from pydantic_settings import BaseSettings, SettingsConfigDict


class Setting(BaseSettings):
    database_url: str
    jwt_secret_key: str
    jwt_algorithm: str

    model_config = SettingsConfigDict(env_file='.env')


setting = Setting()
