#!/usr/bin/env python3
"""Static checks for iOS-Rule Shadowrocket rule sets."""
from pathlib import Path
import ipaddress
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
errors = []
files = sorted(ROOT.glob('*.list'))
if len(files) != 12:
    errors.append(f'expected 12 .list files, found {len(files)}')
seen_files = {p.name for p in files}
seen_global = {}
valid_types = {'DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-KEYWORD', 'IP-CIDR'}
domain_re = re.compile(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z')

for path in files:
    raw = path.read_bytes()
    text = raw.decode('utf-8', errors='replace')
    if raw.startswith(b'\xef\xbb\xbf'):
        errors.append(f'{path.name}: UTF-8 BOM')
    if b'\r' in raw:
        errors.append(f'{path.name}: CR/CRLF found')
    if '\t' in text:
        errors.append(f'{path.name}: tab found')
    if any(line.rstrip(' \t') != line for line in text.splitlines()):
        errors.append(f'{path.name}: trailing whitespace')
    if '[oai_citation:' in text:
        errors.append(f'{path.name}: citation artifact found')
    if not re.search(r'^# Updated: \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC\+03:00$', text, re.M):
        errors.append(f'{path.name}: missing timestamp header')
    if not re.search(r'^# Source: .+', text, re.M):
        errors.append(f'{path.name}: missing source header')
    local = set()
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith('#'):
            continue
        fields = [part.strip() for part in stripped.split(',')]
        kind = fields[0]
        if kind not in valid_types:
            errors.append(f'{path.name}:{number}: unsupported directive {kind}')
            continue
        if len(fields) < 2 or not fields[1]:
            errors.append(f'{path.name}:{number}: missing rule value')
            continue
        value = fields[1].lower()
        if kind == 'IP-CIDR':
            try:
                network = ipaddress.ip_network(value, strict=True)
                if network.version != 4:
                    errors.append(f'{path.name}:{number}: IPv6 not allowed in IPv4-only lists')
            except ValueError as exc:
                errors.append(f'{path.name}:{number}: invalid IPv4 CIDR ({exc})')
        elif kind != 'DOMAIN-KEYWORD' and not domain_re.fullmatch(value):
            errors.append(f'{path.name}:{number}: invalid domain {value}')
        key = (kind, value)
        if key in local:
            errors.append(f'{path.name}:{number}: duplicate rule {kind},{value}')
        local.add(key)
        if key in seen_global:
            print(f'NOTE: duplicate across lists {seen_global[key]} and {path.name}: {kind},{value}')
        else:
            seen_global[key] = path.name

config = ROOT / 'example.conf'
conf = config.read_text(encoding='utf-8')
urls = re.findall(r'RULE-SET,(https?://[^,]+),', conf)
refs = [Path(urlparse(url).path).name for url in urls]
for name in refs:
    if name not in seen_files:
        errors.append(f'example.conf: missing referenced rule file {name}')
readme = (ROOT / 'README.md').read_text(encoding='utf-8')
for name in sorted(seen_files):
    if f'`{name}`' not in readme:
        errors.append(f'README.md: inventory missing {name}')
if not re.search(r'^FINAL,DIRECT\s*$', conf, re.M):
    errors.append('example.conf: FINAL,DIRECT missing')
if not re.search(r'^ipv6\s*=\s*false\s*$', conf, re.M | re.I):
    errors.append('example.conf: IPv4-only setting missing')
if not (ROOT / 'LICENSE').is_file():
    errors.append('LICENSE missing')

if errors:
    print('\n'.join('ERROR: ' + item for item in errors))
    sys.exit(1)
print(f'OK: {len(files)} rule lists, {len(refs)} config references; no syntax/format issues found.')
