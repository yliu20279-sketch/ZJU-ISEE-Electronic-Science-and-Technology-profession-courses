"""Offline preflight: validate dependencies, the actual database, and endpoint syntax."""

import argparse
import importlib.metadata
import json
import os
from pathlib import Path
import sys
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--skip-endpoint', action='store_true', help='Only for local tests; normal startup always checks the endpoint.')
    args = parser.parse_args()
    if sys.version_info[:2] != (3, 12):
        raise ValueError('Python 3.12 is required for this tested dependency set.')
    print('PASS Python:', sys.version.split()[0])
    for line in (ROOT / 'requirements.txt').read_text(encoding='utf-8-sig').splitlines():
        if not line or line.startswith('#'):
            continue
        package, expected = line.split('==', 1)
        actual = importlib.metadata.version(package)
        if actual != expected:
            raise ValueError(f'Dependency {package}: expected {expected}, found {actual}. Run setup.ps1.')
    from dotenv import load_dotenv
    from fastmcp.tools import ToolResult  # Verify the API the server actually imports.
    from mcp.types import CallToolResult, TextContent
    from desk_database import configured_database_and_aliases

    print('PASS pinned dependencies and MCP APIs')
    load_dotenv(ROOT / '.env', override=False)
    database, aliases = configured_database_and_aliases()
    if os.environ.get('DESK_DB_PATH'):
        print('NOTE DESK_DB_PATH overrides database_path in desk_config.json.')
    # Query all current states so malformed or duplicate hidden records are caught.
    # Inspect every row, including unknown states that normal filtered queries
    # would otherwise omit (e.g. a teammate storing ObjectStatus.VISIBLE).
    all_objects = database._select('ORDER BY object_id')
    if len({obj['class_name'] for obj in all_objects}) != len(all_objects):
        raise ValueError('Duplicate class_name records violate the one-object-per-class contract.')
    current_objects = database.list_objects()['objects']
    states = {state: sum(obj['state'] == state for obj in all_objects)
              for state in ('VISIBLE', 'OCCLUDED', 'LOST')}
    print('PASS read-only database:', database.path)
    print('PASS current records:', json.dumps(states), 'aliases:', len(aliases))
    for label, objects in (('default desktop list', current_objects), ('all remembered objects', all_objects)):
        payload = json.dumps({'objects': objects}, ensure_ascii=False, separators=(',', ':'))
        response = CallToolResult(content=[TextContent(type='text', text=payload)], isError=False)
        size = len(response.model_dump_json(by_alias=True, exclude_none=True).encode('utf-8'))
        print(f'INFO {label}: estimated MCP result {size} bytes')
        if size > 1024:
            print('WARNING result exceeds the original 1024-byte guideline; validate the cloud limit with the real item count. No truncation is performed.')
    if not args.skip_endpoint:
        endpoint = os.environ.get('MCP_ENDPOINT', '').strip()
        try:
            parsed = urlsplit(endpoint)
            valid = (parsed.scheme == 'wss' and bool(parsed.hostname)
                     and bool(parse_qs(parsed.query).get('token', [''])[0])
                     and '\\' not in endpoint and not any(c.isspace() for c in endpoint))
        except ValueError:
            valid = False
        if not valid:
            raise ValueError('Set MCP_ENDPOINT in .env to the complete wss:// endpoint from the intended Xiaozhi agent. Do not escape it with backslashes.')
        print('PASS endpoint syntax (token not displayed; authentication/network not tested)')
    print('READY: local checks passed. Cloud connection is confirmed only by fresh runtime logs.')


if __name__ == '__main__':
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    try:
        main()
    except Exception as exc:
        # Avoid displaying endpoint values or a traceback containing credentials.
        if type(exc).__name__ == 'DatabaseQueryError':
            message = str(exc)
        elif isinstance(exc, ValueError):
            message = str(exc)
        elif isinstance(exc, importlib.metadata.PackageNotFoundError):
            message = 'Missing dependency. Run setup.ps1.'
        else:
            message = f'Configuration check failed ({type(exc).__name__}). Check configuration and run setup.ps1.'
        print('FAIL:', message, file=sys.stderr)
        sys.exit(1)
