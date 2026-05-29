import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


context = os.getenv("context", "local_emulator")

load_dotenv(f".env.{context}")
load_dotenv(".env.credentials")


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=None, extra="ignore", case_sensitive=False)

    context: str = context
    timeout: int = 10

    browserstack_username: str
    browserstack_access_key: str
    browserstack_url: str = "https://hub-cloud.browserstack.com/wd/hub"

    bstack_android_device: str = ""
    bstack_android_version: str = ""
    bstack_android_app: str = ""

    bstack_ios_device: str = ""
    bstack_ios_version: str = ""

    local_device_name: str = ""


config = Config()