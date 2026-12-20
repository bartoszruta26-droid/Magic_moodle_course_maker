# 5.5. Enhanced MR: typ całego obrazu a typ jednej klatki

Moduł 5 · Rezonans magnetyczny · 10 minut  
[Wróć do programu](../course.md)

**Cel:** odróżnisz zbiorcze oznaczenie wieloklatkowego obiektu od informacji o pochodzeniu pikseli pojedynczej klatki.

## Teoria

W DICOM Enhanced MR atrybut `Image Type` (0008,0008) podsumowuje obiekt, a `Frame Type` (0008,9007) opisuje pojedynczą klatkę. Dla pierwszej pozycji `ORIGINAL` i `DERIVED` odnoszą się do pochodzenia pikseli. Jeśli pierwsze wartości klatek są różne, pierwsza wartość zbiorcza to `MIXED`. Nie jest to typ, który należy wpisać w pierwszym polu każdej klatki. Druga pozycja `PRIMARY` nie rozstrzyga, czy pierwsza to `ORIGINAL`, czy `DERIVED`. W tabelach pokazano tylko dwie pozycje, nie pełne metadane DICOM.

## Przykład rozwiązany

Obiekt ma dwie klatki. Pierwsze pozycje ich `Frame Type` to `ORIGINAL` i `DERIVED`. Zbiorcza pierwsza pozycja `Image Type` jest więc **`MIXED`**. Jeżeli pytanie dotyczy tylko klatki 2, właściwy odczyt to **`DERIVED`**. Mieszany typ obiektu nie przesądza o jakości żadnej klatki.

## Zrób samodzielnie

W obu zestawach druga pozycja dla każdej klatki to `PRIMARY`. Dokumentacja podaje:

| Zestaw | Klatka 1, pozycja 1 | Klatka 2, pozycja 1 | Klatka 3, pozycja 1 |
|---|---|---|---|
| A | DERIVED | DERIVED | DERIVED |
| B | ORIGINAL | DERIVED | ORIGINAL |

1. Podaj pierwsze dwie pozycje `Image Type` dla A i B.
2. Ktoś oznaczył wszystkie klatki B jako `ORIGINAL`, ponieważ druga pozycja to `PRIMARY`. Który odczyt trzeba poprawić i dlaczego?
3. Jeżeli dla innego obiektu w wyciągu widzisz jedynie `Image Type` rozpoczynające się od `MIXED`, czy z tego wyciągu dowiesz się, jaki typ ma klatka 1?

**Odpowiedź:** A: **`DERIVED`, `PRIMARY`**. B: **`MIXED`, `PRIMARY`**. W B klatka 2 ma `DERIVED`, niezależnie od wartości `PRIMARY` w drugiej pozycji. Z samego zbiorczego `MIXED` nie ustalisz typu klatki 1; potrzebny jest odczyt jej `Frame Type`.

Dane są syntetyczne. Ćwiczenie dotyczy metadanych, nie wyboru sekwencji ani interpretacji klinicznej. Źródło: [DICOM PS3.3, C.8.16.1: Image Type and Frame Type](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.16.html#sect_C.8.16.1).
