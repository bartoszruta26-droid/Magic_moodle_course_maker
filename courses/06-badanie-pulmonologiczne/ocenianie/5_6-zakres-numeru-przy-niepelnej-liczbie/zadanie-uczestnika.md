# 5.6. Czy numer klatki mieści się w instancji? (8 pkt)

**Cel:** rozróżnić potwierdzone przekroczenie zakresu od sytuacji, w której liczba klatek nie jest w pełni znana.

## Teoria i przykład rozwiązany

W DICOM odsyłacz numeruje klatki we wskazanej instancji od 1. Jeżeli pełne źródło potwierdza N klatek, numer k mieści się w zakresie, gdy 1 ≤ k ≤ N. Nawet przy nieznanym N można czasem rozstrzygnąć wynik: numer 0 jest poza zakresem, a potwierdzona dolna granica N ≥ 4 wystarcza do potwierdzenia numeru 4. Dolna granica N ≥ 4 nie przesądza o numerze 5.

Przykład: dla instancji X pełny dokument potwierdza N = 3. Odsyłacz do klatki 3 mieści się w zakresie; odsyłacz do klatki 4 nie. To ocena numeru, nie dowód wczytania obrazu.

## Zadanie

W fikcyjnym rejestrze wszystkie odsyłacze wskazują właściwą instancję. Dla A potwierdzono dokładnie pięć klatek. Dla B wiarygodny wykaz potwierdza co najmniej trzy klatki, lecz pełna liczba pozostaje nieznana.

| Karta | Instancja | Numer klatki |
|---|---|---:|
| A1 | A | 6 |
| B1 | B | 3 |
| B2 | B | 4 |
| B3 | B | 0 |

1. Dla każdej karty określ, czy numer jest w zakresie, poza zakresem, czy pozostaje to nieustalone. Uzasadnij.
2. Jaki dowód rozstrzygnie B2? Pokaż dwie możliwe pełne liczby klatek i ich skutki dla oceny.
3. Czy poprawny numer B1 oznacza, że klatka została wyświetlona? Co sprawdzisz osobno?

Źródło: [DICOM PS3.3, C.18.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html). Bez obrazów medycznych i danych pacjentów.
