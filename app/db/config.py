
from pydantic_settings import BaseSettings, SettingsConfigDict


class ConfigBase(BaseSettings):

    model_config = SettingsConfigDict(
            env_file = '.env',
            env_file_encoding = "utf-8",
            extra = "ignore",
            )

    db_user:str
    db_pass:str
    db_host:str
    db_port:str
    db_name:str

    @property
    def database_url(self):
        return f'postgresql+asyncpg://{self.db_user}:{self.db_pass}@{self.db_host}:{self.db_port}/{self.db_name}'

    
settings = ConfigBase()