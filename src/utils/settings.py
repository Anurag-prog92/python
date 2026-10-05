
# Import Pydantic settings functionality
from pydantic_settings import BaseSettings, SettingsConfigDict


# Create our application settings class
# BaseSettings allows Pydantic to read values from environment variables/.env
class Settings(BaseSettings):

    # Configure how the Settings class should read configuration
    model_config = SettingsConfigDict(
        
        # Read values from the .env file
        env_file=".env",

        # Ignore extra variables in .env that aren't defined below
        extra="ignore"
    )

    # Database connection string
    # The value will be loaded from DB_CONNECTION in .env
    DB_CONNECTION: str


# Create an instance of the Settings class
# This loads the values from .env
settings = Settings()