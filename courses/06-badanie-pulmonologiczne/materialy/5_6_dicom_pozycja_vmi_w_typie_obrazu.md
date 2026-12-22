# 5.6. Na której pozycji szuka się VMI w metadanych TK?

**Cel:** sprawdzisz właściwą pozycję znacznika VMI w klasycznym CT i Enhanced CT, zanim ocenisz obecność energii obrazu.

## Teoria

`Image Type` (0008,0008) i `Frame Type` (0008,9007) mogą mieć po kilka wartości w ustalonej kolejności. Dla reguły dotyczącej wirtualnego obrazu monoenergetycznego (VMI) DICOM wskazuje **czwartą** wartość `Image Type` w klasycznym CT Image. W Enhanced CT sprawdza **piątą** wartość `Image Type` dla obrazu albo **piątą** `Frame Type` dla klatki. Gdy odpowiednia pozycja to `VMI`, standard wymaga sekwencji charakterystyk wieloenergetycznych (0018,9364) oraz pola energii równoważnej (0018,937C). Sama obecność napisu „VMI” w dowolnym miejscu nie jest tym testem.

## Rozwiązany przykład

W fikcyjnym klasycznym CT, z którego widzimy pełne wymagane metadane, kolumna „Image Type [4]” zawiera `VMI`, a pole (0018,937C) zawiera 68 keV w odpowiedniej sekwencji. Ten konkretny warunek jest spełniony. Dla fikcyjnej klatki Enhanced CT, której „Frame Type [5]” zawiera `VMI`, brak (0018,937C) w pełnym obiekcie oznacza niespełnienie tego warunku. W żadnym przypadku nie oceniliśmy pozostałych reguł zgodności ani jakości obrazu.

## Ćwiczenie samodzielne

Trzy fikcyjne przypadki pokazują wyłącznie wymienione kolumny. Oceń stosowanie warunku VMI, nie cały format.

| Przypadek | Zakres | Widoczne pole | Widoczność energii obrazu |
|---|---|---|---|
| A | Pełny klasyczny CT Image | `Image Type[4] = VMI` | 74 keV w wymaganej sekwencji |
| B | Pełna klatka Enhanced CT | `Frame Type[5] = VMI` | sekwencja jest, pola 0018,937C brak |
| C | Skrócony widok klatki Enhanced CT | tylko `Frame Type[4]`; napis „VMI” w tytule serii | nie pokazano sekwencji ani piątej wartości |

Gdzie można potwierdzić spełnienie reguły? Gdzie potwierdzisz brak? Czego potrzebujesz w przypadku C?

## Odpowiedź i uzasadnienie

A spełnia sprawdzany warunek: klasyczny obiekt ma VMI na pozycji 4 oraz energię 74 keV w odpowiedniej sekwencji. W B warunek jest aktywny na podstawie pozycji 5, ale w pełnej klatce brakuje wartości energii. W C opis serii i czwarta wartość nie zastępują piątej. Potrzebne są pełne metadane, w tym właściwe pole typu i sekwencja cech dla rozpatrywanej klatki. Nie wyliczaj energii z tytułu, numeru klatki ani danych detektora.

To ćwiczenie z fikcyjnymi metadanymi. Nie służy do ustalania rozpoznania ani do wyboru parametrów badania.

**Źródło:** [DICOM PS3.3: Multi-energy CT Characteristics Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.15.3.12.html).
