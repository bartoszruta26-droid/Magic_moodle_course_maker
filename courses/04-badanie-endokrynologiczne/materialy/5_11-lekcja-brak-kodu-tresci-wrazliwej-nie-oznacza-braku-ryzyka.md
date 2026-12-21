# 5.11. Brak etykiety treści wrażliwej nie oznacza braku takiej treści

**Cel:** w fikcyjnej karcie DICOM porównaj deklarację rozpoznawalnych cech z katalogiem kategorii treści wrażliwych.

## Teoria

`Sensitive Content Code Sequence` (0008,001D) to opcjonalna lista kategorii wskazujących potencjalną treść wrażliwą. Jej brak nie przesądza, czy taka treść występuje. `Recognizable Visual Features` (0028,0302) opisuje osobno, czy sama zawartość wizualna pozwala rozpoznać osobę. Gdy oba pola są obecne, DICOM wskazuje pożądaną zgodność kategorii treści identyfikującej z tym drugim polem. Kategoria wrażliwości ma szerszy zakres niż rozpoznawalność: inne kategorie mogą występować przy `Recognizable Visual Features=NO`.

## Przykład rozwiązany

Fikcyjna karta A ma `Recognizable Visual Features=YES`, a lista kategorii zawiera tylko oznaczenie innego typu, bez `Identifying Content`. To brak zgodności, którą należy wyjaśnić, a nie powód, by zmienić samą flagę na NO. Karta B nie zawiera listy kategorii i nie ma informacji o cechach wizualnych. Oba braki nie potwierdzają bezpieczeństwa udostępnienia. Nie trzeba oglądać żadnych rzeczywistych zdjęć, by rozpoznać te ograniczenia zapisu.

## Ćwiczenie samodzielne

- C ma `Recognizable Visual Features=NO` i inną kategorię wrażliwości, nieidentyfikującą.
- D ma `Recognizable Visual Features=YES` oraz kategorię `Identifying Content`.
- E nie ma żadnego z tych pól.

Wskaż kartę, w której deklaracje są zgodne w sprawie rozpoznawalności, kartę, w której inna kategoria nie stanowi sprzeczności, oraz kartę, której brak pól pozostawia oba pytania otwarte. Czy którakolwiek sama wystarcza do zgody na udostępnienie?

## Odpowiedź i uzasadnienie

W D obie deklaracje wskazują zgodnie na możliwość identyfikacji. W C brak rozpoznawalnych cech nie wyklucza innej kategorii wrażliwości. W E nie ma deklaracji do porównania. Żadna karta sama nie potwierdza zgody ani zakresu uprawnionego dostępu. Ćwiczenie opisuje metadane w katalogu szkoleniowym, bez prawdziwych obrazów i bez badania anonimizacji.

Źródło: [DICOM PS3.3, SOP Common: Sensitive Content Code Sequence](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.html#sect_C.12.1.1.11).
