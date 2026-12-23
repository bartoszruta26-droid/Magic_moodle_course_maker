# 5.6 — Dwa zadeklarowane odpowiedniki a sprzeczność mapowania

**Cel:** sprawdzić każdą relację równoważności oddzielnie i odróżnić sprzeczną deklarację od brakującego potwierdzenia. Czas: 10 minut.

## Teoria
DICOM pozwala w `Equivalent Code Sequence` podać kilka kodów uznanych przez system tworzący zapis za odpowiedniki pojęcia. Nie należy traktować liczby pozycji jako głosowania nad poprawnością mapowania. Każdy kod trzeba odczytać we właściwym słowniku i wersji. Jeżeli jeden odpowiednik zachowuje cechę pojęcia, a drugi ją zmienia, nie wolno wnioskować, że cały zestaw jest zgodny. Jeżeli definicji nie ma, to sytuacja nieustalona, a nie wykazana sprzeczność.

## Rozwiązany przykład
Fikcyjne pojęcie P z katalogu A v1: „tryb demonstracyjny ze znacznikiem F”. W sekwencji zadeklarowano dwa odpowiedniki:
- B v2: X — według potwierdzonej definicji również tryb demonstracyjny ze znacznikiem F;
- C v3: Y — według potwierdzonej definicji tryb demonstracyjny bez znacznika F.

Zapisz: P–X zgodne w zakresie tej cechy; P–Y sprzeczne. Pomyślny odczyt X nie rozwiązuje sprzeczności Y. Rozstrzygnięcie nie zależy od kolejności dwóch pozycji.

## Zadanie samodzielne
Ten sam fikcyjny kod P odnoszący się do funkcji wyświetlania na stanowisku szkoleniowym ma trzy zestawy deklaracji.

| Zestaw | Deklaracja P–X | Deklaracja P–Y | Wynik kontroli |
|---|---|---|---|
| A | jest | jest | X zgodny, Y sprzeczny z potwierdzoną definicją P |
| B | jest | jest | X zgodny, wersja Y nieustalona |
| C | jest | brak | X zgodny, niezależnej kontroli Y nie przeprowadzono |

1. Dla każdej relacji podaj oddzielnie: deklaracja jest/nie ma; zgodność potwierdzona/sprzeczna/nieustalona.
2. W którym zestawie udowodniono sprzeczność? Czy w B wolno wpisać tę samą ocenę Y?
3. W A zmieniono kolejność wpisów i ponownie skopiowano X bez nowego dowodu. Czy zmienia to wynik oceny Y?
4. Zaproponuj zapis dla C, który nie sugeruje, że brak deklaracji jest dowodem sprzeczności.

## Odpowiedź i uzasadnienie
- A: P–X deklarowane i potwierdzone; P–Y deklarowane i sprzeczne. Nie zatwierdzać zestawu jako w pełni zgodnego.
- B: P–X deklarowane i potwierdzone; P–Y deklarowane, lecz nieustalone. Brak wersji nie dowodzi sprzeczności.
- C: P–X deklarowane i potwierdzone; P–Y brak deklaracji, zgodność nieustalona.
- Powielony X pozostaje kopią deklaracji, nie rozstrzyga Y. W C prawidłowy zapis: „Y nie wystąpił w deklaracji; jego relacji nie zweryfikowano”.

Źródło: [DICOM PS3.3, sekcja 8.9](https://dicom.nema.org/medical/dicom/2025b/output/chtml/part03/sect_8.9.html), odczyt 23.12.2026. Wszystkie kody są fikcyjne. Nie stosować przykładu do interpretacji rzeczywistych badań; nie używano obrazów medycznych.
