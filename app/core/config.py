from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
	API_V1_STR: str = "/v1"
	PROJECT_NAME: str = "NovaCart"
	DATABASE_URL: str = "sqlite:///./app.db"

	model_config = SettingsConfigDict(
		env_file=".env",
		env_file_encoding="utf-8",
		extra="ignore",
	)


settings = Settings()
