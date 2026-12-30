"""Keep the generated API client compatible with the project's runtime.

`openapi-python-client` regenerates `impresso/api_client` from scratch, which
wipes any manual edits. This script is run at the end of
`scripts/generate_openapi_client.sh` to restore retry support and use HTTP
status names available on all supported Python versions.
"""

import argparse
import sys
from pathlib import Path

CLIENT_DIR = Path(__file__).resolve().parent.parent / "impresso" / "api_client"

IMPORT_ANCHOR = "from attrs import define, evolve, field\n"
IMPORT_LINE = "from impresso.util.retry import AsyncRetryingClient, RetryingClient\n"

REPLACEMENTS = [
    ("self._client = httpx.Client(", "self._client = RetryingClient("),
    (
        "self._async_client = httpx.AsyncClient(",
        "self._async_client = AsyncRetryingClient(",
    ),
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client_dir", nargs="?", type=Path, default=CLIENT_DIR)
    client_dir = parser.parse_args().client_dir
    client_file = client_dir / "client.py"
    source = client_file.read_text(encoding="utf-8")

    if IMPORT_LINE not in source:
        if IMPORT_ANCHOR not in source:
            print(f"Could not find import anchor in {client_file}", file=sys.stderr)
            return 1
        source = source.replace(IMPORT_ANCHOR, IMPORT_ANCHOR + "\n" + IMPORT_LINE, 1)

    for old, new in REPLACEMENTS:
        if old not in source and new not in source:
            print(f"Could not find {old!r} in {client_file}", file=sys.stderr)
            return 1
        source = source.replace(old, new)

    client_file.write_text(source, encoding="utf-8")
    print(f"Patched {client_file} to use the retrying httpx clients.")

    # Generators running on Python 3.13+ can emit the newer name for HTTP 422.
    for endpoint in (client_dir / "api").rglob("*.py"):
        source = endpoint.read_text(encoding="utf-8")
        compatible = source.replace(
            "HTTPStatus.UNPROCESSABLE_CONTENT", "HTTPStatus.UNPROCESSABLE_ENTITY"
        )
        if compatible != source:
            endpoint.write_text(compatible, encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
