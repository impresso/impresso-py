#!/bin/sh
set -eu

repo_root=$(CDPATH= cd "$(dirname "$0")/.." && pwd)
generator_dir="$repo_root/scripts/openapi_generator"
client_dir="$repo_root/impresso/api_client"

mkdir -p "$repo_root/tmp"
staging_dir=$(mktemp -d "$repo_root/tmp/openapi.XXXXXX")
trap 'rm -rf "$staging_dir"' EXIT

generator_poetry() {
  env -u VIRTUAL_ENV -u CONDA_PREFIX POETRY_VIRTUALENVS_CREATE=true \
    POETRY_VIRTUALENVS_IN_PROJECT=true poetry -C "$generator_dir" "$@"
}

generator_poetry install --no-root --no-interaction
generator_poetry run openapi-python-client \
  generate \
  --url http://localhost:3030/swagger.json \
  --config "$repo_root/.apigen.yml" \
  --output-path "$staging_dir/generated"

generated_client="$staging_dir/generated/api_client"
python "$repo_root/scripts/patch_generated_client.py" "$generated_client"

if [ -d "$client_dir" ]; then
  mv "$client_dir" "$staging_dir/previous"
fi
if ! mv "$generated_client" "$client_dir"; then
  if [ -d "$staging_dir/previous" ] && ! mv "$staging_dir/previous" "$client_dir"; then
    trap - EXIT
    printf 'Previous client saved at %s\n' "$staging_dir/previous" >&2
  fi
  exit 1
fi
