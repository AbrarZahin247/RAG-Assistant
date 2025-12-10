from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # FastAPI
    app_name: str = "RAG Pipeline API"
    debug: bool = True

    # OpenAI
    openai_api_key: str
    openai_embedding_model: str = "text-embedding-3-small"
    openai_chat_model: str = "gpt-4.1-mini"

    # ChromaDB
    chroma_db_dir: str = "./chroma_db"
    chroma_collection_name: str = "documents"

    # Chunking
    max_tokens: int = 1000
    overlap_tokens: int = 200
    tiktoken_encoding: str = "cl100k_base"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
