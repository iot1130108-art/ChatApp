import os
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import DateTime, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


def database_url() -> str:
    """Use Render Postgres when available and SQLite for local development."""
    url = os.getenv("DATABASE_URL", "sqlite:///./chat.db")
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


DATABASE_URL = database_url()
engine_options = {"connect_args": {"check_same_thread": False}} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, **engine_options)


class Base(DeclarativeBase):
    pass


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    message: Mapped[str] = mapped_column(String(500))
    reply: Mapped[str] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MessageRequest(BaseModel):
    message: str


class MessageResponse(BaseModel):
    success: bool
    reply: str


def create_reply(message: str) -> str:
    normalized = message.lower()
    if "hello" in normalized:
        return "Hello! 很高興收到你的訊息。"
    if "python" in normalized:
        return "Python 是建置 FastAPI 後端的好選擇。"
    if "render" in normalized:
        return "Render Postgres 會保存這個聊天範例的訊息紀錄。"
    return f"你輸入的是：{message}"


@app.get("/")
def home():
    return {"message": "Backend is running!"}


@app.get("/api/messages")
def list_messages():
    with Session(engine) as session:
        messages = session.scalars(select(ChatMessage).order_by(ChatMessage.id.desc()).limit(50)).all()
        return [
            {"id": item.id, "message": item.message, "reply": item.reply, "created_at": item.created_at}
            for item in reversed(messages)
        ]


@app.post("/api/message", response_model=MessageResponse)
def receive_message(data: MessageRequest):
    message = data.message.strip()
    reply = create_reply(message)

    with Session(engine) as session:
        session.add(ChatMessage(message=message, reply=reply))
        session.commit()

    return {"success": True, "reply": reply}
