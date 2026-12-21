# Подключение Apify MCP для сбора данных Instagram (и любых соцсетей)

Через официальный **Apify MCP** агент получает доступ сразу ко всем парсерам Apify Store (Instagram, TikTok, YouTube, Google Maps и др.). Бесплатный тариф Apify дает **$5/мес** без привязки карты — этого хватает на несколько тысяч постов, Reels и комментариев.

## Шаг 1. Получить токен Apify

1. Зарегистрируйтесь бесплатно на https://apify.com (карта не нужна).
2. Откройте https://console.apify.com/settings/integrations и скопируйте **Personal API token**.
3. Впишите его руками в файл `00-ai-config/mcp/.env` (в чат агенту токен не вставляйте!):
   ```env
   APIFY_TOKEN=apify_api_ваш_токен
   ```

## Шаг 2. Конфиг Apify MCP на уровне папки проекта

Сохраните конфиг в `00-ai-config/mcp/apify.json` и подключите к вашему агенту (в корне проекта `.mcp.json` для Claude Code / конфиг проекта для Antigravity и Codex):

### Вариант А — HTTP-сервер с токеном из `.env` (рекомендуемый: работает мгновенно, без Node.js и `npx`)

```json
{
  "mcpServers": {
    "apify": {
      "type": "http",
      "url": "https://mcp.apify.com",
      "headers": {
        "Authorization": "Bearer ${APIFY_TOKEN}"
      }
    }
  }
}
```

### Вариант Б — через CLI с входом в браузере (OAuth) или локальный `npx`

- **Claude Code CLI:**
  ```bash
  claude mcp add --transport http --scope project apify https://mcp.apify.com
  ```
- **Codex CLI:**
  ```bash
  codex mcp add apify --url https://mcp.apify.com
  codex mcp login apify
  ```
- **Запасной локальный вариант (если клиент не поддерживает HTTP MCP):** `npx -y @apify/actors-mcp-server` с `APIFY_TOKEN` в `env`.

## Какие акторы используем на Модуле 2

- **`apify/instagram-scraper`** — основной официальный актор: профили, посты, Reels (включая просмотры / `videoPlayCount`), описания и комментарии.
- **`apify/instagram-comment-scraper`** — прицельный сбор комментариев под конкретными постами/Reels (если нужно вытянуть больше комментариев).

> **Контроль бюджета ($5/мес):** всегда указывайте в промпте разумный лимит (например, 20–30 Reels на аккаунт, до 50 комментариев на пост) — один такой прогон стоит меньше $0.15.
