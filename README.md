# iOS-Rule

Domain rule sets for Shadowrocket. The services listed in `example.conf` are routed through `PROXY`; unmatched traffic goes to `FINAL,DIRECT`. The configuration is IPv4-only.

This is a personal rule set maintained for the owner, family and friends; outside use is a fork or an edit after import.

## Rule sets

The links below use the exact filename casing in this repository.

| File | Purpose | Raw URL |
|---|---|---|
| `Claude.list` | Claude and Anthropic | [Claude.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Claude.list) |
| `Copilot.list` | Microsoft Copilot and related Bing hosts | [Copilot.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Copilot.list) |
| `Discord.list` | Discord | [Discord.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Discord.list) |
| `Gemini.list` | Gemini app hosts listed by Google | [Gemini.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Gemini.list) |
| `Grok.list` | Grok, xAI, grok.x.com, grokbot.com, grokipedia.com and grokusercontent.com | [Grok.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Grok.list) |
| `Instagram.list` | Instagram | [Instagram.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Instagram.list) |
| `OpenAI.list` | OpenAI and ChatGPT | [OpenAI.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/OpenAI.list) |
| `Telegram.list` | Telegram, IPv4 only | [Telegram.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Telegram.list) |
| `Twitter.list` | Twitter / X | [Twitter.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Twitter.list) |
| `Whatsapp.list` | WhatsApp | [Whatsapp.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Whatsapp.list) |
| `Youtube.list` | YouTube | [Youtube.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/Youtube.list) |
| `domain_custom.list` | Custom domains | [domain_custom.list](https://raw.githubusercontent.com/rz6agx/iOS-Rule/main/domain_custom.list) |

The `example.conf` profile includes only the rule sets selected for the example configuration; `Discord.list` and `Whatsapp.list` are available for individual use and can be added to a custom configuration as needed.

## Usage

To import the example configuration into Shadowrocket:

1. Open Shadowrocket and go to **Config**.
2. Tap **+** and paste this raw URL:

   ```text
   https://raw.githubusercontent.com/rz6agx/iOS-Rule/refs/heads/main/example.conf
   ```

3. Select the imported configuration and enable it.
4. To update it later, long-press `example.conf` in the list and tap **Update**. Auto-Update can be enabled in the configuration settings.

Rules in `example.conf` use Shadowrocket's built-in `PROXY` policy; no separate `[Proxy]` or `[Proxy Group]` section is required in the file.

To use an individual rule set, add its raw URL in Shadowrocket as a `RULE-SET` and assign it to `PROXY`. The final `FINAL,DIRECT` rule sends traffic that did not match earlier rules directly.

The configuration sets `ipv6 = false`, so rule sets include IPv4 CIDRs only. IPv6 prefixes are intentionally excluded.

## Updating Telegram IPv4 CIDRs

Before updating, check Telegram's [official CIDR list](https://core.telegram.org/resources/cidr.txt), record the verification date, and compare its IPv4 prefixes with `Telegram.list`. Add IPv4 entries using `IP-CIDR,<prefix>,no-resolve`. Skip IPv6 prefixes to keep the repository IPv4-only. Check the resulting CIDRs for validity and duplicates.

## Sources and verification

Each `.list` starts with its edit date and time, timezone, and source. Official-source checks are recorded in `VERIFICATION.md`. Third-party upstream lists are used as comparison sources; they do not guarantee that each address belongs exclusively to one service.

## License and attribution

SPDX-License-Identifier: GPL-2.0-only

Some rule data is derived from [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script); sources are listed in the rule headers. The applicable license is GPL-2.0-only. See [LICENSE](LICENSE) for the full text and the [GNU GPL v2 text](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html).
