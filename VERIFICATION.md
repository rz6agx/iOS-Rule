# Журнал проверки адресов

Дата проверки: 2026-12-20. Списки имеют общий заголовок `Updated: 2026-12-20 19:16 UTC+03:00` — локальное время пакетной правки. Конфигурация IPv4-only; IPv6 CIDR не включаются.

## Проверки по авторитетным источникам

- **Telegram IPv4** — `https://core.telegram.org/resources/cidr.txt`: источник содержит 9 IPv4 CIDR. Текущий `Telegram.list` содержит все 9; добавлен отсутствовавший `91.108.20.0/22`. Пять официальных IPv6-префиксов пропущены согласно требованию проекта.
- **Gemini** — `https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/gemini-app-firewall-settings`: `Gemini.list` использует указанные в документации точные хосты, без широких `google.com`, `googleapis.com`, `googleusercontent.com` и `gstatic.com` суффиксов.
- **OpenAI / ChatGPT** — `https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps`: правила OpenAI/ChatGPT сверены с опубликованным перечнем доменов. Это рекомендации для allowlist сетевого доступа, не гарантия эксклюзивного владения каждым доменом.
- **JetBrains** — `https://www.jetbrains.com/`: предполагаемая опечатка `jetbrans.com` исправлена на `jetbrains.com`.
- **Grok** — `https://x.ai/grok` и `https://status.x.ai/grok-com`: подтверждены сервисные домены `grok.com` и `x.ai`/API поддомен.

## Сверка с upstream rule sets

Copilot, Discord, Instagram, Claude, WhatsApp, YouTube и Twitter сравнивались с каталогами Shadowrocket проекта `blackmatrix7/ios_rule_script` (ссылки записаны в заголовках соответствующих списков). Из upstream использованы доменные правила; IP данные и IPv6 исключены. Это сторонний агрегированный источник, а не официальная гарантия сервиса. Grok проверен по официальным xAI страницам. Для `domain_custom.list` остальные личные записи не имеют единого авторитетного источника и сохранены без утверждения о полной актуальности.

Сверка подтверждает принадлежность/наличие адресов в перечисленных источниках, но не обещает полноту покрытия сервисов. Маршрутизация Shadowrocket на устройстве отдельно не тестировалась.

Лицензия upstream `blackmatrix7/ios_rule_script` указана на GitHub как GPL-2.0; поэтому в проект добавлена ссылка на GPL-2.0, а не сохраняется прежнее необоснованное заявление о MIT.
