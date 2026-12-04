# Audyt układu kursów
Stan źródłowy: 0e9fcf60ac5b1ffbb30d494a61c02dcd096a62ef (drzewo kompletne).
- 01 Prawda i Natura: puste course.yaml i dwie konfiguracje sekcji; częściowa treść i puste zasoby.
- 02 Wiara i Rozum: puste course.yaml i section.yaml, jedna strona.
- MED.10: 13 niepustych konfiguracji sekcji; dwuletnia naturopatia: 35. To nie jest potwierdzenie kompletności merytorycznej.
- Endokrynologia (74 teksty), neurologia (143), pulmonologia (10), czteroletnia naturopatia (12), katecheza (15): konspekty i źródła, bez course.yaml i sections. Liczby dotyczą tej gałęzi, nie aktywnych gałęzi redakcyjnych.
- basic-course: dwa puste YAML; templates/gift (2), templates/moodle-xml (6), templates/schemas (3) zawierają puste szablony. Nie używać jako gotowych generatorów MBZ.
Nowy basic-course jest wczytywalny, ale publikacja blokowana. Dwa stare szkice mają metadane i sekcje z istniejącymi treściami; puste quizy, multimedia i nieobsługiwane typy pozostają do opracowania. Pięć konspektów ma pliki course-preparation.yaml i katalogi robocze, bez sztucznego course.yaml — generowanie do oddzielnego katalogu przez draft_pipeline z jawnie wybranymi modułami. Audyt: python -m magic_moodle.course_layout courses.
