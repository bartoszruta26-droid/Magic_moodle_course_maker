#!/usr/bin/env bash
# Konwencja kursu w repozytorium:
#   * nazwa katalogu:  courses/<NN>-<slug-tytulu>[-<kod-kwalifikacji>]
#       NN  = kolejny wolny numer dwucyfrowy (01, 02, 03, ...)
#       slug= malymi literami, bez polskich znakow, mylniki, max ~55 zn.
#       kod = opcjonalny identyfikator kwalifikacji (np. med10 dla MED.10)
#     Przyklady: 01-prawda-i-natura, 02-wiara-i-rozum,
#                03-kurs-masazysta-med10
#   * sekcje:          sections/<NN>-<slug-tematu>/  (od 00-ogloszenia)
#   * strony:          page-<NN>-<slug-tematu>.md   (NN = numer tematu w module)
#   * quizy/zadania:   quiz-<NN>/..., assignment-<NN>/...
#   * zalaczniki:      label-<NN>-<slug>.md lub podkatalogi (tryb subdirs)
set -euo pipefail
TOC="${1:?uzycie: $0 <spis-tresci.txt> [nazwa-kursu]}"; shift
NAME="${1:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="$SCRIPT_DIR${PYTHONPATH:+:$PYTHONPATH}"

# 1. kolejny wolny numer NN w courses/
NUM=0
for directory in courses/[0-9][0-9]-*/; do
  [[ -d "$directory" ]] || continue
  prefix=${directory#courses/}
  value=$((10#${prefix:0:2}))
  if (( value > NUM )); then NUM=$value; fi
done
NUM=$((NUM + 1))
if (( NUM > 99 )); then
  echo "Brak wolnego dwucyfrowego numeru kursu." >&2
  exit 2
fi
NN=$(printf '%02d' "$NUM")

# 2. slug nazwy kursu (python course_toc.slugify - ta sama funkcja co w generatorach)
if [ -n "$NAME" ]; then
  SLUG=$(python3 -c "import sys; from course_toc import slugify; print(slugify(sys.argv[1], 45))" "$NAME")
else
  SLUG=$(python3 -c "import sys,re; from course_toc import parse_course, slugify; c=parse_course(sys.argv[1]); print(slugify(re.sub(r'(?i)(kwalifikacyjny|kurs|zawodowy|certyfikowanego)', '', c.name), 45))" "$TOC")
fi
if [[ ! "$SLUG" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "Niepoprawny slug kursu." >&2
  exit 2
fi
BASE="courses/${NN}-${SLUG}"
if [[ -e "$BASE" || -L "$BASE" ]]; then
  echo "Katalog kursu już istnieje: $BASE" >&2
  exit 2
fi

# 3. szkic pustych plikow + stuby stron + szablony quizow
python3 "$SCRIPT_DIR"/scaffold_course.py --toc "$TOC" --base "$BASE"
python3 "$SCRIPT_DIR"/gen_page_stubs.py  --toc "$TOC" --base "$BASE"
python3 "$SCRIPT_DIR"/gen_quiz_templates.py --toc "$TOC" --base "$BASE"

# 4. kontrola struktury wzgledem spisu tresci.
# Nie ignoruj bledu: przy set -e skrypt ma zakonczyc sie niepowodzeniem.
python3 "$SCRIPT_DIR"/scaffold_course.py --toc "$TOC" --base "$BASE" --check
echo "Kurs szkicowy gotowy: $BASE"
