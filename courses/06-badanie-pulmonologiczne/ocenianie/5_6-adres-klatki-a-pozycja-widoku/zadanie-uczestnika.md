# 5.6. Adres klatki a pozycja w widoku (8 pkt)

**Cel:** odczytać odsyłacz do klatki z metadanych i odróżnić go od pozycji na liście podglądu.

## Zasada i przykład rozwiązany

W makrze odsyłacza do obrazu numer klatki liczy się od 1 w obrębie wskazanej instancji. W tym ćwiczeniu skrót `X:2` oznacza klatkę 2 instancji X. Numer ten nie oznacza drugiej pozycji w przeglądarce. Jeżeli podgląd pokazuje kolejno `X:3`, `X:2`, `X:1`, odsyłacz `X:1` trafia do trzeciej pozycji, a nie do pierwszej.

## Zadanie samodzielne

Fikcyjny rejestr obejmuje instancję A z 4 klatkami oraz B z 3 klatkami. Widok jest listą wybranych klatek, a nie pełnym wykazem:

| Pozycja widoku | Adres klatki |
|---:|:---|
| 1 | B:2 |
| 2 | A:4 |
| 3 | A:2 |
| 4 | B:1 |

1. Wskaż pozycje dla odsyłaczy A:2 oraz B:2. Dlaczego identyczny numer klatki nie oznacza tego samego adresu?
2. Czy odsyłacz A:1 jest poprawny według rejestru? Czy możesz wskazać jego pozycję w widoku?
3. Czy odsyłacz B:4 jest poprawny według rejestru? Wyjaśnij różnicę między nim a A:1.
4. Użytkownik odwrócił kolejność czterech pozycji bez zmiany ich zawartości. Podaj nową pozycję A:2 i wyjaśnij, czy zmienił się adres DICOM.

Oceniaj wyłącznie fikcyjne metadane. Zadanie nie wymaga obrazów ani wniosków klinicznych.

Źródło: [DICOM PS3.3, C.18.4 Image Reference Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html).
