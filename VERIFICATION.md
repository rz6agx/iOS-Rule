# Rule Verification Log

Verification date: 2026-12-20. List headers were updated on 2026-12-24 for translation and metadata cleanup. The configuration is IPv4-only; IPv6 CIDRs are excluded.

## Authoritative source checks

- **Telegram IPv4** — `https://core.telegram.org/resources/cidr.txt`: the source contains 9 IPv4 CIDRs. The current `Telegram.list` includes all 9; the previously missing `91.108.20.0/22` was added. The five official IPv6 prefixes are omitted to keep the repository IPv4-only.
- **Gemini** — `https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/gemini-app-firewall-settings`: `Gemini.list` is based on the official firewall host list. During device testing, exact `*.googleapis.com` hosts did not provide working Gemini access on mobile devices. The list therefore intentionally uses the broad `DOMAIN-SUFFIX,googleapis.com` rule as a tested workaround. Side effect: all `*.googleapis.com` traffic is routed through the proxy, not only Gemini traffic. Other broad suffixes such as `google.com`, `googleusercontent.com`, and `gstatic.com` are not used.
- **OpenAI / ChatGPT** — `https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps`: OpenAI/ChatGPT rules were checked against the published domain list. These are allowlist network recommendations, not a guarantee of exclusive ownership of every domain. Some entries are shared third-party domains (`intercom.io`, `intercomcdn.com`, `sendgrid.net`, `stripe.com`, `cloudflare.com`, `workos.com`) and may affect unrelated services when used as proxy routing rules; the rules are kept as published.
- **JetBrains** — `https://www.jetbrains.com/`: suspected typo `jetbrans.com` corrected to `jetbrains.com`.
- **Grok** — `https://x.ai/grok` and `https://status.x.ai/grok-com`: confirmed service domains `grok.com` and the `x.ai`/API subdomain. `grok.x.com`, `grokbot.com` and `grokipedia.com` are cross-checked against v2fly/domain-list-community `data/xai`; `grokusercontent.com` (auth.grokusercontent.com, serves user-generated Grok content) is taken from the official Grok sign-in domains documentation and is absent from v2fly `data/xai`. Exact hosts such as `auth.grok.com` and `accounts.x.ai` are intentionally not duplicated because they are covered by the `grok.com` and `x.ai` suffixes. No on-device Shadowrocket test is claimed.

## Comparison with upstream rule sets

Copilot, Discord, Instagram, Claude, WhatsApp, YouTube, and Twitter were compared against the Shadowrocket catalog of `blackmatrix7/ios_rule_script` (links are recorded in the headers of the corresponding lists). Only domain rules were taken from upstream; IP data and IPv6 were excluded. This is a third-party aggregated source, not an official service guarantee. Grok was checked against official xAI pages. For `domain_custom.list`, the remaining personal entries have no single authoritative source and are retained without a claim of full accuracy.

This comparison confirms that the addresses are present in the listed sources, but does not guarantee complete service coverage. Shadowrocket routing has not been separately tested on a device.

The upstream `blackmatrix7/ios_rule_script` license is listed on GitHub as GPL-2.0; the project is therefore distributed under GPL-2.0 and includes the full license text rather than retaining the previous unsupported MIT claim.
