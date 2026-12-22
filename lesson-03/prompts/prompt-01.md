# Промпт 1. Создаем субагентов Исследователя и Ревьюера

**Агент:** Claude Code, Google Antigravity или Codex — текст одинаковый.

```text
Скачай образцы субагентов из https://github.com/ivan12uvarovwork-cmd/claude-codex-for-marketing (папка lesson-03/agents/: researcher.md и reviewer.md) и сохрани их в 00-ai-config/agents/ (без привязки к чужому GitHub).
Подключи оба файла в формате моего агента (для Claude Code — свяжи с .claude/agents/, для Antigravity и Codex — пропиши роли и правила вызова в AGENTS.md).
Подтверди, что видишь обе роли, и покажи короткую фразу, как мне их вызывать.
```

**Проверь себя:** в папке `00-ai-config/agents/` лежат `researcher.md` и `reviewer.md`, роли прописаны в настройках вашего агента, и агент подтвердил, что готов запускать их по запросу.
