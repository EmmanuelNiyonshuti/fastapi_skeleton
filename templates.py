FOLDER_STRUCTURE = [
    "README.md",
    {
        "app": [
            "__init__.py",
            "main.py",
            {"core": ["__init__.py", "database.py", "config.py", "security.py"]},
            {"models": ["__init__.py"]},
            {
                "api": [
                    "__init__.py",
                    "dependencies.py",
                    "main.py",
                    {"routes": ["__init__.py"]},
                ],
            },
        ]
    },
    {"tests": ["__init__.py", "conftest.py"]},
]


main_boilerplate = """#FastAPI application entrypoint boilerplate
from fastapi import FastAPI

app = FastAPI()
                    
"""
database_boilerplate = """# engine, session and declarative base boilerplate
#if you are using another orm change this,
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings
# if you are using sqlalchemy without asyncio, use sync compatible driver(change asyncpg to pyscopg2 ) import and use these to create engine and session respectively
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker

async_engine = create_async_engine(
    url=settings.database_url,
)
async_db_session = async_sessionmaker(bind=async_engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass
                    
"""

session_deps_boilerplate = """#asynchronouse database session dependency boilerplate. 
from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import async_db_session


async def get_db() -> Generator[Session, None, None]: # change return type to Session if you are using sync sqlalchemy without asyncio
    async with async_db_session() as async_session:
        yield async_session


SessionDep = Annotated[Session, Depends(get_db)]
"""

config_boilerplate = """from pydantic_settings import BaseSettings
from pydantic import ModelConfigDict
class Settings(BaseSettings):
    # add your settings here
    model_config = ModelConfigDict(env_file=".env")

settings = Settings()
"""

tests_conftest_boilerplate = """# add your test fixtures in this file
"""
