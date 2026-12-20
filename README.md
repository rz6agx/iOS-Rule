# iOS-Rule

Наборы доменных правил для Shadowrocket. В `example.conf` перечисленные сервисы направляются через `PROXY`; остальной трафик завершает `FINAL,DIRECT`. Конфигурация работает в режиме IPv4-only.

## Списки правил

Все ссылки используют фактический регистр имён файлов в этом репозитории.

| Файл | Назначение | Raw URL |
|---|---|---|
| `Claude.list` | Claude и Anthropic | [Claude.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Claude.list) |
| `Copilot.list` | Microsoft Copilot и связанные хосты Bing | [Copilot.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Copilot.list) |
| `Discord.list` | Discord | [Discord.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Discord.list) |
| `Gemini.list` | Хосты приложения Gemini, перечисленные Google | [Gemini.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Gemini.list) |
| `Grok.list` | Grok и xAI | [Grok.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Grok.list) |
| `Instagram.list` | Instagram | [Instagram.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Instagram.list) |
| `OpenAI.list` | OpenAI и ChatGPT | [OpenAI.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/OpenAI.list) |
| `Telegram.list` | Telegram, IPv4 only | [Telegram.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Telegram.list) |
| `Twitter.list` | Twitter / X | [Twitter.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Twitter.list) |
| `Whatsapp.list` | WhatsApp | [Whatsapp.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Whatsapp.list) |
| `Youtube.list` | YouTube | [Youtube.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Youtube.list) |
| `domain_custom.list` | Пользовательские домены | [domain_custom.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/domain_custom.list) |

## Использование

В Shadowrocket добавьте raw URL нужного `.list` как `RULE-SET` и назначьте действие `PROXY`. Для полной конфигурации импортируйте [`example.conf`](https://raw.githubusercontent.com/rz6agx/iOS-Rule/refs/heads/main/example.conf). Последнее правило `FINAL,DIRECT` отправляет напрямую трафик, который не совпал с предыдущими правилами.

Поскольку в конфигурации указан `ipv6 = false`, rule-наборы содержат только IPv4 CIDR. IPv6-префиксы в списки не добавляются.

## Обновление Telegram IPv4 CIDR

Перед обновлением откройте официальный [список CIDR Telegram](https://core.telegram.org/resources/cidr.txt), сохраните дату сверки и сравните IPv4-префиксы с `Telegram.list`. В файл добавляются только IPv4-строки в формате `IP-CIDR,<prefix>,no-resolve`. IPv6-префиксы пропускаются согласно IPv4-only настройке проекта. После обновления проверьте уникальность и валидность CIDR.

## Источники и проверка

В начале каждого `.list` указаны дата и время правки, часовой пояс и источник. Для официальных списков они сопровождаются `VERIFICATION.md`. Сторонний upstream служит источником сравнения и не гарантирует, что каждый адрес эксклюзивно принадлежит одному сервису.

## Лицензия и источники

Проект использует правила из `blackmatrix7/ios_rule_script`; источник указан в заголовках списков. Для этих данных применима GPL-2.0. См. [LICENSE](LICENSE) и [официальный текст GNU GPL v2](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html).
