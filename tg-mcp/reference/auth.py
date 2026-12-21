"""
Одноразовый вход в Telegram. Запускает человек в терминале, а не агент:
Telegram спросит номер телефона и код, ответить может только владелец телефона.

    uv run python auth.py
"""
import asyncio

from telegram_client import get_client


async def main() -> None:
    async with get_client() as client:
        me = await client.get_me()
        print(f"Вошли как: {me.first_name} (@{me.username or 'без username'})")


if __name__ == "__main__":
    asyncio.run(main())
