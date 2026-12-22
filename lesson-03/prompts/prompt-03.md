# Промпт 3. Копируем 5 скилов модуля в проект

**Агент:** Claude Code, Google Antigravity или Codex — текст одинаковый.

```text
Скопируй 5 навыков из https://github.com/ivan12uvarovwork-cmd/claude-codex-for-marketing (папка lesson-03/skills/: dnk-klienta, jtbd-analysis, product-funnel, offer-builder, content-plan) в 00-ai-config/skills/ и свяжи с папкой навыков моего агента (Claude Code: .claude/skills, Antigravity / Codex: .agents/skills).
Привязку к чужому GitHub не делай. Подтверди списком, что видишь все 5 новых навыков, и кратко напиши по 1 строке, за что отвечает каждый.
```

**Проверь себя:** в `00-ai-config/skills/` появились все 5 папок навыков, агент их видит — теперь применяем их шаг за шагом, начиная с `dnk-klienta`.
