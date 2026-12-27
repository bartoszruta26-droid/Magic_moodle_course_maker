# 🧩 NIEOPERACYJNA SPECYFIKACJA H5P — dwie wskazówki

W kursie nie znaleziono zweryfikowanego zgodnego lokalnego wzorca H5P. Nie jest to gotowy plik .h5p. W przyszłości można opracować interaktywny obraz z punktami odkrywania, etapami i pytaniami po potwierdzeniu bibliotek.

Zasoby własne: [SVG](3_7_praktyka_dwie_wskazowki.svg) i [GIF](3_7_praktyka_dwie_wskazowki_etapy.gif) (cztery odsłaniane fazy, bez dźwięku, bez migotania, bez pętli). Pełny odpowiednik tekstowy stanowi [lekcja](3_7_praktyka_dwie_wskazowki.md).

| ekran | działanie | poprawny wybór i feedback | inna ścieżka |
|---|---|---|---|
| 1. Karty L/R | odsłoń obie karty K1, sprawdź ID | K1 wspólne, można porównać | „wystarczy jedna karta”: brakuje odniesienia |
| 2. Pierwszy wymiar | oblicz DT | 7−4=3, nie określa DP | „−3”: sprawdź kolejność odejmowania |
| 3. Drugi wymiar | oblicz DP | 5−9=−4, znak odmienny od DT | „+4”: wróć do konwencji R−L |
| 4. Brak pR | zakryj pR, zapisz parę | (3,?), DT obliczalne | „(3,0)”: brak nie jest zerem |

W przyszłej realizacji: sterowanie poprzedni/następny, każdy punkt otwierany niezależnie, klawiaturowe odpowiedniki oraz statyczna tabela pozwalająca wykonać wszystkie polecenia bez animacji. Brak oceny i licznika czasu. Nie generuj dźwięku, nie zbieraj danych ani nie wykonuj badań. Zadanie końcowe: stacja E z osobnym kluczem. GIF jest rzeczywistym zasobem wizualnym, lecz nie działającą interakcją. Nie przeprowadzono importu ani renderu Moodle.