"""
Работа с Telegram. Здесь нет ничего про MCP: этот файл можно проверить
обычным скриптом, не поднимая сервер.

Ничего не печатать в stdout: при запуске из server.py вывод идет в канал MCP.
"""
import os
import re
from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from telethon import TelegramClient

BASE_DIR = Path(__file__).resolve().parent
SESSION_PATH = BASE_DIR / "telegram"
ALLOWED_CHANNELS_PATH = BASE_DIR / "allowed_channels.txt"

MAX_LIMIT = 100
POST_URL_RE = re.compile(r"^(?:https?://)?(?:www\.)?t\.me/([A-Za-z0-9_]+)/(\d+)/?(?:\?.*)?$")

load_dotenv(BASE_DIR / ".env")


def get_client() -> TelegramClient:
    api_id = os.getenv("TELEGRAM_API_ID")
    api_hash = os.getenv("TELEGRAM_API_HASH")
    if not api_id or not api_hash:
        raise RuntimeError(f"Не заданы TELEGRAM_API_ID и TELEGRAM_API_HASH в {BASE_DIR / '.env'}")
    return TelegramClient(str(SESSION_PATH), int(api_id), api_hash)


@asynccontextmanager
async def connected():
    """Подключение для сервера. В отличие от `async with client` не спрашивает
    телефон: у сервера нет человека рядом, а stdin занят протоколом MCP."""
    client = get_client()
    await client.connect()
    try:
        if not await client.is_user_authorized():
            raise RuntimeError("Нет входа в Telegram: запусти auth.py в терминале")
        yield client
    finally:
        await client.disconnect()


def _channel_name(value: str) -> str:
    """Принимает @name, name или ссылку t.me/name и возвращает name."""
    value = value.strip()
    value = re.sub(r"^(?:https?://)?(?:www\.)?t\.me/", "", value)
    return value.lstrip("@").split("/")[0]


def _reactions(message) -> int:
    if not message.reactions:
        return 0
    return sum(r.count for r in message.reactions.results)


def _format_post(message, channel: str) -> str:
    date = message.date.astimezone().strftime("%d.%m.%Y %H:%M")
    text = message.text or "[пост без текста]"
    media = " [+ медиа]" if message.media else ""
    comments = message.replies.replies if message.replies else 0
    stats = (
        f"просмотры {message.views or 0} · репосты {message.forwards or 0} · "
        f"реакции {_reactions(message)} · комментарии {comments}"
    )
    return f"[{date}] https://t.me/{channel}/{message.id}\n{stats}{media}\n{text}"


def _format_saved(message) -> str:
    date = message.date.astimezone().strftime("%d.%m.%Y %H:%M")
    media = " [+ вложение]" if message.media else ""
    return f"[{date}]{media}\n{message.text or '[без текста]'}"


async def get_channel_posts(channel: str, limit: int = 20) -> str:
    name = _channel_name(channel)
    async with connected() as client:
        messages = await client.get_messages(name, limit=min(limit, MAX_LIMIT))
    if not messages:
        return f"В канале @{name} нет постов или он недоступен"
    return "\n\n".join(_format_post(m, name) for m in messages)


async def get_post(url: str) -> str:
    match = POST_URL_RE.match(url.strip())
    if not match:
        return "Нужна ссылка вида https://t.me/канал/123"
    name, post_id = match.group(1), int(match.group(2))
    async with connected() as client:
        message = await client.get_messages(name, ids=post_id)
    if not message:
        return "Пост не найден: он удален или канал закрытый"
    return _format_post(message, name)


async def search_saved(query: str, limit: int = 20) -> str:
    async with connected() as client:
        messages = await client.get_messages("me", search=query, limit=min(limit, MAX_LIMIT))
    if not messages:
        return f"В Избранном ничего не найдено по запросу «{query}»"
    return "\n\n".join(_format_saved(m) for m in messages)


def _allowed_channels() -> set[str]:
    if not ALLOWED_CHANNELS_PATH.exists():
        return set()
    lines = ALLOWED_CHANNELS_PATH.read_text(encoding="utf-8").splitlines()
    return {_channel_name(line).lower() for line in lines if line.strip() and not line.startswith("#")}


async def publish(text: str, channel: str = "me") -> str:
    """Занятие 10. Публикация только себе в Избранное или в каналы из allowed_channels.txt.
    Проверка стоит до обращения к сети: чужому адресату ничего не уйдет."""
    target = "me" if channel.strip().lower() in ("me", "избранное") else _channel_name(channel)
    if target != "me" and target.lower() not in _allowed_channels():
        return f"Отказ: канала @{target} нет в allowed_channels.txt. Публикация разрешена только в каналы из этого списка."
    async with connected() as client:
        message = await client.send_message(target, text)
    where = "в Избранное (черновик)" if target == "me" else f"в @{target}: https://t.me/{target}/{message.id}"
    return f"Опубликовано {where}"
