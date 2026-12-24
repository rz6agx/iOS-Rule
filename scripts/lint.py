#!/usr/bin/env python3
"""Static validator for iOS-Rule Shadowrocket rule sets."""
from pathlib import Path
import ipaddress
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
errors = []
notes = []

files = sorted(ROOT.glob('*.list'))
if not files:
    errors.append('no .list files found')

seen_files = {p.name for p in files}
seen_global = {}
valid_types = {'DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-KEYWORD', 'IP-CIDR'}
domain_re = re.compile(
    r'(?=.{1,253}$)'
    r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*'
    r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z'
)
keyword_re = re.compile(r'[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?\Z')

for path in files:
    raw = path.read_bytes()
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError as exc:
        errors.append(f'{path.name}: invalid UTF-8 ({exc})')
        continue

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
    suffix_rules = set()
    exact_rules = []

    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith('#'):
            continue

        fields = [part.strip() for part in stripped.split(',')]
        kind = fields[0]
        if kind not in valid_types:
            errors.append(f'{path.name}:{number}: unsupported directive {kind}')
            continue

        expected_fields = 3 if kind == 'IP-CIDR' else 2
        if len(fields) != expected_fields:
            if kind == 'IP-CIDR' and len(fields) == 2:
                errors.append(f'{path.name}:{number}: IP-CIDR requires no-resolve')
            else:
                errors.append(
                    f'{path.name}:{number}: expected {expected_fields} fields, got {len(fields)}'
                )
            continue
        if not fields[1]:
            errors.append(f'{path.name}:{number}: missing rule value')
            continue

        value = fields[1].lower()
        if kind == 'IP-CIDR':
            if fields[2] != 'no-resolve':
                errors.append(f'{path.name}:{number}: IP-CIDR requires no-resolve')
            try:
                network = ipaddress.ip_network(value, strict=True)
                if network.version != 4:
                    errors.append(
                        f'{path.name}:{number}: IPv6 not allowed in IPv4-only lists'
                    )
                key = (kind, str(network))
            except ValueError as exc:
                errors.append(f'{path.name}:{number}: invalid IPv4 CIDR ({exc})')
                continue
        elif kind == 'DOMAIN-KEYWORD':
            if not keyword_re.fullmatch(value):
                errors.append(f'{path.name}:{number}: invalid domain keyword {value}')
                continue
            key = (kind, value)
        else:
            if not domain_re.fullmatch(value):
                errors.append(f'{path.name}:{number}: invalid domain {value}')
                continue
            key = (kind, value)
            if kind == 'DOMAIN-SUFFIX':
                suffix_rules.add(value)
            elif kind == 'DOMAIN':
                exact_rules.append((number, value))

        if key in local:
            errors.append(f'{path.name}:{number}: duplicate rule {kind},{value}')
        local.add(key)

        if key in seen_global:
            notes.append(
                f'duplicate across lists {seen_global[key]} and {path.name}: {kind},{value}'
            )
        else:
            seen_global[key] = path.name

    for number, value in exact_rules:
        for suffix in sorted(suffix_rules):
            if value == suffix or value.endswith('.' + suffix):
                notes.append(
                    f'{path.name}:{number}: DOMAIN,{value} is shadowed by '
                    f'DOMAIN-SUFFIX,{suffix} in the same list'
                )
                break

config = ROOT / 'example.conf'
conf = config.read_text(encoding='utf-8')
urls = re.findall(r'RULE-SET,(https?://[^,]+),', conf)
refs = [Path(urlparse(url).path).name for url in urls]
seen_refs = set()
for name in refs:
    if name not in seen_files:
        errors.append(f'example.conf: missing referenced rule file {name}')
    if name in seen_refs:
        errors.append(f'example.conf: duplicate RULE-SET reference {name}')
    seen_refs.add(name)

readme = (ROOT / 'README.md').read_text(encoding='utf-8')
for name in sorted(seen_files):
    if f'`{name}`' not in readme:
        errors.append(f'README.md: inventory missing {name}')

if not re.search(r'^FINAL,DIRECT\s*$', conf, re.M):
    errors.append('example.conf: FINAL,DIRECT missing')
if not re.search(r'^ipv6\s*=\s*false\s*$', conf, re.M | re.I):
    errors.append('example.conf: IPv4-only setting missing')

license_path = ROOT / 'LICENSE'
if not license_path.is_file():
    errors.append('LICENSE missing')
else:
    license_text = license_path.read_text(encoding='utf-8', errors='replace')
    if (
        'GNU GENERAL PUBLIC LICENSE' not in license_text
        or 'Version 2, June 1991' not in license_text
    ):
        errors.append('LICENSE: full GPL-2.0 text missing')

for note in notes:
    print(f'NOTE: {note}')

if errors:
    print('\n'.join('ERROR: ' + item for item in errors))
    sys.exit(1)
print(
    f'OK: {len(files)} rule lists, {len(refs)} config references; '
    'no syntax/format issues found.'
)
