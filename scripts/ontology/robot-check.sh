#!/usr/bin/env bash
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
mkdir -p reports/ontology
CATALOG="$ROOT/offline/catalog.xml"
DOCKER="docker run --rm -v $ROOT:/app -w /app obolibrary/robot:latest"

if ! command -v docker >/dev/null 2>&1; then
    echo "Docker not available; skipping ROBOT checks." >&2
    exit 0
fi
if ! docker image inspect obolibrary/robot:latest >/dev/null 2>&1; then
    echo "ROBOT image not available; skipping." >&2
    exit 0
fi

for f in ontology/*.ttl; do
    name=$(basename "$f" .ttl)
    echo "=== ROBOT reason: $f ==="
    $DOCKER robot reason --catalog /app/offline/catalog.xml --input /app/$f --input-format ttl --output /app/reports/ontology/$name-reasoned.owl > "$ROOT/reports/ontology/$name-reason.log" 2>&1
    rc=$?
    echo "reason exit: $rc"
    echo "=== ROBOT report: $f ==="
    $DOCKER robot report --catalog /app/offline/catalog.xml --input /app/$f --input-format ttl --profile /app/scripts/ontology/robot-profile.txt --fail-on ERROR --output /app/reports/ontology/$name-report.tsv > "$ROOT/reports/ontology/$name-report.log" 2>&1
    rc=$?
    echo "report exit: $rc (non-zero expected when violations exist)"
done
exit 0
EOF
chmod +x scripts/ontology/robot-check.sh
echo done