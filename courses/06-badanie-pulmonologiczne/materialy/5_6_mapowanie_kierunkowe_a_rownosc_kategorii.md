# 5.6. Mapowanie kierunkowe a odwracalne znaczenie kodu

**Cel:** rozpoznasz utratę szczegółu przy mapowaniu węższego pojęcia na szersze i pokażesz, dlaczego odwrotne mapowanie nie zawsze jest rozstrzygalne.

## Teoria

DICOM Equivalent Code Sequence służy wyrażeniu równoważnych znaczeń bez zmiany cech pojęcia. FHIR R5 ConceptMap rozróżnia między innymi `equivalent`, `source-is-narrower-than-target` oraz `source-is-broader-than-target`. Jeżeli w fikcyjnym katalogu pojęcie węższe należy do szerszej kategorii, mapowanie do kategorii może być użyteczne przy zliczaniu, ale nie pozwala odtworzyć konkretnego podtypu. Odwrócenie kierunku zmienia relację węższy/szerszy. Równoważność semantyczna nie oznacza, że w dwóch katalogach istnieją identyczne identyfikatory.

## Rozwiązany przykład

Katalog A ma dwa rozłączne tryby szkoleniowego podglądu: P – podgląd ze znacznikiem F, Q – podgląd bez F. Katalog B ma wyłącznie X – dowolny podgląd szkoleniowy (w obu trybach). P→X i Q→X są mapowaniami węższego pojęcia na szersze. Jeżeli eksport z A zawiera 3 P i 2 Q, w B możemy zliczyć 5 X. Jeżeli otrzymamy wyłącznie 5 X, nie znamy podziału na P i Q. Nie należy deklarować P i X jako równoważnych w sekwencji wymagającej zachowania cechy F.

## Zadanie samodzielne

Fikcyjna wersja katalogu zawiera:

| Kod źródłowy | Definicja | Liczba demonstracji |
|---|---|---:|
| R | Podgląd z siatką | 4 |
| S | Podgląd bez siatki | 3 |
| T | Tryb tekstowy | 2 |

W katalogu docelowym U oznacza podgląd z siatką lub bez siatki, V oznacza tryb tekstowy. Założenie: R i S są rozłączne, a podane definicje są kompletne w zakresie ćwiczenia.

1. Wskaż relacje R→U, S→U, T→V według terminologii FHIR ConceptMap. Jak nazwać kierunek U→R?
2. Oblicz liczby U i V po mapowaniu.
3. Jeżeli pracujesz tylko z docelowym wykazem 7 U i 2 V, czy możesz odtworzyć liczby R i S? Podaj dwa różne możliwe rozkłady.
4. Którą relację można w tym modelu określić jako równoważną, a które nie zachowują szczegółowości wymaganej przez Equivalent Code Sequence?

## Odpowiedź i uzasadnienie

R→U oraz S→U: source-is-narrower-than-target, U→R: source-is-broader-than-target. T→V: equivalent według przyjętych pełnych definicji. U = 4+3=7, V=2. Z samego 7 U wiemy jedynie, że R+S=7; np. (4,3) i (5,2) spełniają warunek, więc podział nie jest jednoznaczny. R–U i S–U tracą cechę obecności lub braku siatki; nie są równoważne dla tego ćwiczenia. T–V zachowuje zdefiniowane znaczenie, lecz w rzeczywistych dokumentach nadal trzeba zweryfikować słownik i wersję.

Źródła: [FHIR R5 ConceptMapRelationship](https://hl7.org/fhir/R5/valueset-concept-map-relationship.html) i [DICOM PS3.3 2025b, §8.9](https://dicom.nema.org/medical/dicom/2025b/output/chtml/part03/sect_8.9.html). Kody są fikcyjne; nie używano obrazów ani danych klinicznych.
