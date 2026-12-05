#why lru_cache is used
# @lru_cache is a decorator that caches the result of a function so that when the function is called again with the same arguments, the cached result is returned instead of recomputing it. This can improve performance for functions that are called frequently with the same inputs. In this case, it is used to cache the configuration settings loaded from environment variables, so that they are only loaded once and reused for subsequent calls.
# it will be saved in the memory and will not be reloaded again and again, it will be used from the memory
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


#BaseSettings---- Designed for centralized configuration management, allowing you to define settings that can be loaded from environment variables, .env files, or other sources. It provides a convenient way to manage application configuration in a structured manner.
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra='ignore',
    )

    aws_access_key_id: str = ''
    aws_secret_access_key: str = ''
    aws_default_region: str = 'ap-southeast-2'
    s3_bucket: str = ''

    bedrock_embed_model: str = 'amazon.titan-embed-text-v2:0'
    bedrock_chat_model: str = 'amazon.nova-lite-v1:0'
    embed_dim: int=1024
    max_upload_byte: int = 10485760  # 10MB

    pinecone_api_key: str = ''
    pinecone_index_host: str = 'atlas-enterprise-ai-index'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    pinecone_ready_timeout: int=180
    min_relevance:float=0.25
    hitl_enabled:bool=True
    memory_turns:int=6

    database_url: str = ''

    rius_api_key: str = ''
    rius_service_name: str = ''
    rius_disabled: bool = False
    rius_capture_content: bool =False


@lru_cache
def settings() -> Settings:
    return Settings()

