#!/usr/bin/env bash
# Synthetic local smoke tests; never contact Moodle.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
source scripts/config.sh
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
printf '# Lesson\n\nBody\n' > "$WORK/lesson.md"
php scripts/converters/md_to_html.php "$WORK/lesson.md" "$WORK/lesson.html"
grep -q '<h1>Lesson</h1>' "$WORK/lesson.html"
cat > "$WORK/questions.yaml" <<'YAML'
questions:
  - type: truefalse
    name: q1
    text: Statement
    answer: true
YAML
php scripts/converters/yaml_to_gift.php "$WORK/questions.yaml" "$WORK/questions.gift"
php scripts/converters/yaml_to_moodle_xml.php "$WORK/questions.yaml" "$WORK/questions.xml"
python3 -m magic_moodle gift-validate "$WORK/questions.gift"
build/bin/build_quiz "$WORK/questions.gift" "$WORK/quiz.xml"
bash scripts/validators/validate_yaml.sh "$WORK/questions.yaml"
bash scripts/validators/validate_accessibility.sh "$WORK"
bash scripts/validators/validate_media.sh "$WORK"
set +e
bash scripts/validators/validate_ethics.sh "$WORK"
status=$?
set -e
test "$status" -eq 2
if php scripts/importers/moodle_api_client.php forbidden; then exit 1; fi
echo 'Legacy wrapper smoke tests passed'
