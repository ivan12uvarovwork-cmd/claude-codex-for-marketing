"""
MCP-сервер: тонкая обертка над telegram_client.py.

Каждая функция с @mcp.tool() становится инструментом. Агент видит только
имя функции, описание в тройных кавычках и типы параметров. Кода он не видит.

Ничего не печатать в stdout: по нему идет сам протокол MCP.
"""
from mcp.server.fastmcp import FastMCP

import telegram_client as tg

mcp = FastMCP("tg-marketing")


@mcp.tool()
async def tg_get_channel_posts(channel: str, limit: int = 20) -> str:
    """Последние посты публичного Telegram-канала со статистикой: дата, ссылка,
    просмотры, репосты, реакции, комментарии и текст поста. Используй для анализа
    каналов конкурентов: что заходит, какие рубрики, как часто публикуют.
    channel — @имя, имя или ссылка t.me/имя. limit — сколько постов, до 100, по умолчанию 20."""
    return await tg.get_channel_posts(channel=channel, limit=limit)


@mcp.tool()
async def tg_get_post(url: str) -> str:
    """Один пост публичного Telegram-канала по ссылке вида https://t.me/канал/123,
    со статистикой и текстом. Используй, когда пользователь дал ссылку на конкретный пост."""
    return await tg.get_post(url=url)


@mcp.tool()
async def tg_search_saved(query: str, limit: int = 20) -> str:
    """Поиск по Избранному (Saved Messages) пользователя: там он хранит идеи,
    референсы, ссылки на чужие посты и заметки для контента.
    query — слово или фраза для поиска. limit — сколько сообщений, до 100."""
    return await tg.search_saved(query=query, limit=limit)


# Занятие 10: раскомментируй вместе с промптом tg-6.
# @mcp.tool()
# async def tg_publish(text: str, channel: str = "me") -> str:
#     """Опубликовать пост в Telegram. По умолчанию channel="me": черновик в Избранное,
#     чтобы пользователь посмотрел текст. В канал публикуй, только если пользователь
#     явно назвал канал и согласовал текст. Разрешены только каналы из allowed_channels.txt."""
#     return await tg.publish(text=text, channel=channel)


if __name__ == "__main__":
    mcp.run(transport="stdio")
