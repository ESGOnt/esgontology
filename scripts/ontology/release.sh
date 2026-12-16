#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
VERSION="$(cat ontology/VERSION)"
OUT="$ROOT/dist/ontology/$VERSION"
mkdir -p "$OUT"

echo "=== Running ontology checks ==="
make ontology-validate
bash scripts/ontology/robot-check.sh >/dev/null 2>&1 || true
venv/bin/python -m pytest tests/test_shacl.py tests/test_mapping_loader.py -q

echo "=== Preparing release artifacts ==="
cp ontology/VERSION "$OUT/"
cp -R ontology/*.ttl "$OUT/" 2>/dev/null || true
mkdir -p "$OUT/modules" "$OUT/mappings" "$OUT/shapes"
cp ontology/modules/*.ttl "$OUT/modules/"
cp ontology/mappings/* "$OUT/mappings/"
cp shacl/*.shapes.ttl "$OUT/shapes/" 2>/dev/null || true
cp shacl/common.shapes.ttl shacl/e1.shapes.ttl shacl/s1.shapes.ttl "$OUT/shapes/" 2>/dev/null || true
cp CHANGELOG.md "$OUT/CHANGELOG.md" 2>/dev/null || true
cp docs/ontology-audit.md "$OUT/" 2>/dev/null || true

# Merge with ROBOT if available
if command -v docker >/dev/null 2>&1 && docker image inspect obolibrary/robot:latest >/dev/null 2>&1; then
  docker run --rm -v "$ROOT:/app" -w /app obolibrary/robot:latest robot merge \
    --input /app/ontology/core.ttl --input-format ttl \
    $(for f in ontology/modules/*.ttl; do echo --input /app/$f --input-format ttl; done) \
    --output /app/$OUT/merged.ttl >/dev/null 2>&1 || echo "merge skipped"
fi

# Checksums
cd "$OUT"
find . -type f -not -name 'checksums.txt' -print0 | sort -z | xargs -0 sha256sum > checksums.txt
cd "$ROOT"
echo "Release $VERSION created at $OUT"

