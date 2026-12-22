# 5.6. Energia obrazu źródłowego a typ wyniku (8 pkt)

**Cel:** Zinterpretuj wybrane metadane wieloenergetycznego CT bez przypisywania typu na podstawie samej liczby keV. Pracujesz na fikcyjnej tabeli, nie na obrazach ani danych pacjentów.

## Teoria
Dla obrazu VMI pole `Monoenergetic Energy Equivalent (0018,937C)` opisuje równoważną energię obrazu. Jeśli obraz VMI posłużył jako źródło obrazu typu `MAT_REMOVED` lub `MAT_MODIFIED`, obecne pole może opisywać energię źródłowego VMI, a nie zmieniać typu obrazu wynikowego. Typ odczytujemy z właściwego miejsca dla obiektu albo ramki.

## Przykład rozwiązany
Ramka Enhanced CT ma `Frame Type` z `MAT_REMOVED` w pozycji 5, potwierdzone źródło VMI 62 keV i pole (0018,937C) równe 62. W notatce zapisz „MAT_REMOVED; źródło VMI 62 keV”, nie „ramka VMI 62 keV”.

## Zadanie
W tabeli podano wyłącznie informacje istotne dla tego ćwiczenia. „Brak w wyciągu” nie oznacza braku w pełnym obiekcie.

| Rekord | Gdzie odczytano typ | Wartość | Energia w wyciągu | Potwierdzone źródło VMI |
|---|---|---|---|---|
| A | CT Image, Image Type, pozycja 4 | VMI | 73 keV | nie dotyczy |
| B | Enhanced CT, Frame Type, pozycja 5 | MAT_MODIFIED | 73 keV | 73 keV |
| C | Enhanced CT, Frame Type, pozycja 5 | VMI | brak w wyciągu | nie dotyczy |

1. Opisz A: typ i rolę wartości energii.
2. Opisz B: typ i rolę identycznej liczby; wyjaśnij, czy A i B mają ten sam typ.
3. Dla C podaj, czego brakuje do oceny warunku energii i co oznaczałby brak wymaganej wartości w kompletnych metadanych.
4. Zastąp regułę „jeśli zawiera keV, oznacz jako VMI” dwuetapową kontrolą. Wskaż granicę wniosku, nawet jeśli warunek energii jest spełniony.

Źródło: [DICOM PS3.3, C.8.15.3.12](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html).
