from collections.abc import AsyncGenerator
from fastapi import FastAPI, Depends, HTTPException, Form, UploadFile, File
from datetime import datetime, timezone
import uuid
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, relationship
class Base(DeclarativeBase):
    pass   
DB_URL = "sqlite+aiosqlite:///./db.db"
class Post(Base):
    __tablename__ = "posts"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    caption = Column(Text)
    url = Column(String, nullable=False)  # can't be null 
    filetype = Column(String, nullable=False)
    filename = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))  # Modern timezone-aware
# 3. ENGINE (Connection Pool)
engine = create_async_engine(DB_URL, echo=True)
# 4. SESSION MAKER (Factory)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)
# 5. TABLE CREATOR
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Post.metadata.create_all)
        # 6. SESSION PROVIDER
async def asyncsession() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session