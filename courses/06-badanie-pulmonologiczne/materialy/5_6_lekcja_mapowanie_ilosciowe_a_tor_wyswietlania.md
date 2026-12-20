# 5.6. Lekcja: mapowanie ilościowe nie jest kolejnym krokiem wyświetlania

**Cel:** wybrać właściwe wejście do ilościowego mapowania DICOM i rozpoznać, kiedy dana próbka jest poza jego zakresem.

## Teoria

Obraz może zawierać zapisane próbki i więcej niż jedną regułę ich przeliczania. `Real World Value Mapping` przelicza **bezpośrednio zapisaną wartość próbki** na wielkość z określoną jednostką. Nie bierze liczby uzyskanej już po `Modality LUT` ani jasności po ustawieniu okna. Konkretne mapowanie określa także, które zapisane wartości obejmuje. Poza zakresem tej pozycji nie ma wyniku z tej reguły; nie oznacza to zera ani nie daje podstaw do ekstrapolacji.

Poniższe liczby to papierowy model torów przetwarzania, nie kompletny plik DICOM, rzeczywiste jednostki TK ani obrazy pacjenta.

## Przykład rozwiązany

Zapisana wartość to **30**. Transformacja modalności na karcie daje **2 × 30 − 20 = 40**. Osobne mapowanie dla zapisanych próbek od 10 do 50 ma wzór **0,5 × próbka + 1**. Wynik ilościowy to **16 jednostek modelu**. Użycie 40 jako wejścia dałoby 21, ale połączyłoby dwa niezależne tory.

## Zadanie do samodzielnego wykonania

Na nowej karcie transformacja modalności to `2 × próbka + 5`. Jedyna pozycja mapowania ilościowego to `3 × próbka − 2` dla zapisanych wartości od **4 do 12 włącznie**.

1. Dla próbki 7 oblicz wyniki obu torów.
2. Dla próbki 12 podaj wynik mapowania ilościowego. Co zapiszesz dla próbki 13?
3. Po zmianie okna obraz wygląda jaśniej. Czy to zmienia wynik ilościowy próbki 7 według tej samej reguły? Uzasadnij.

## Odpowiedź i uzasadnienie

1. Transformacja modalności: **19**. Mapowanie ilościowe: **19**. Zgodność jest tutaj przypadkowa: obie reguły dostają na wejściu 7. Podstawienie wyniku pierwszego toru do drugiego dałoby błędnie 55.
2. **34** dla 12, bo górny punkt należy do zakresu. Dla 13: **brak wartości z tego mapowania**, nie zero i nie 37.
3. **Nie.** Próbka 7 i jej reguła mapowania się nie zmieniły. Okno wpływa na obraz do oglądania, a nie na wynik tej operacji.

**Źródło:** DICOM PS3.3, [C.7.6.16.2.11.1: Real World Value Representation](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.11.1).
