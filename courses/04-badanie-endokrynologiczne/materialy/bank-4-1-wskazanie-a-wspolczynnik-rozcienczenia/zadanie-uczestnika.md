# 4.1 · Odczyt w zakresie nie wystarcza do wyniku

**Cel:** przeliczysz stężenie w fikcyjnym modelu i odróżnisz poprawne obliczenie od podstawy do raportowania. **8 pkt.** To symulacja arkusza, bez próbek, parametrów hormonów i decyzji klinicznych.

## Teoria i przykład

W tym modelu stężenie przed rozcieńczeniem to odczyt próbki rozcieńczonej pomnożony przez współczynnik zapisany w arkuszu. Wynik liczbowy przyjmujemy tylko wtedy, gdy odczyt mieści się w zakresie pomiarowym, współczynnik jest znany i metoda została sprawdzona dla tego współczynnika. Metoda fikcyjna nie stosuje automatycznego przeliczenia. [ICH M10, rozdział 3.2.7](https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-m10-bioanalytical-method-validation-step-5_en.pdf) ilustruje zasadę oceny wpływu rozcieńczenia na dokładność i precyzję; jest to źródło bioanalityczne, nie instrukcja oznaczania hormonów w gabinecie.

Przykład: zakres odczytu to 5–20 jednostek umownych, a współczynnik 4 jest dopuszczony. Odczyt 12 oznacza 12 × 4 = 48 jednostek przed rozcieńczeniem. Wynik 48 nie musi leżeć w zakresie **odczytu** aparatu: zakres 5–20 dotyczy próbki po zmianie warunków.

## Zadanie

W fikcyjnym arkuszu zakres odczytu wynosi **8–24 jednostki włącznie**, a metoda dopuszcza wyłącznie współczynniki **2 i 4**. Odczyty nie są jeszcze przeliczone.

| Wiersz | Odczyt | Zapisany współczynnik |
|---|---:|---:|
| A | 24 | 4 |
| B | 12 | 8 |
| C | 7 | 2 |
| D | 18 | brak danych |

1. Dla każdego wiersza podaj pewny wynik liczbowy według założeń albo wskaż, dlaczego na podstawie tych danych nie wolno go podać. (4 pkt)
2. Ktoś wpisuje „96” dla obu wierszy A i B, bo iloczyny są równe. Wyjaśnij różnicę między tymi przypadkami. (2 pkt)
3. Zaproponuj dwa konkretne pola obok odczytu, które arkusz powinien zachować, aby inna osoba mogła potwierdzić decyzję z wiersza D i uniknąć powtórnego przeliczenia. (2 pkt)
