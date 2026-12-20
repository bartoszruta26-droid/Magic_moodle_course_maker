# Lekcja 4.1. Odzysk z ekstrakcji a wpływ tła na sygnał

**Cel:** Z trzech fikcyjnych odczytów obliczysz osobno odzysk z etapu przygotowania i zmianę odpowiedzi wywołaną przez tło próbki.

Uzupełnienie [modułu 4.1](../course.md) i [lekcji o odzysku dodatku](4_1_lekcja_odzysk_dodatku_a_wynik_wyjsciowy.md). To zadanie na kartce, bez próbek, odczynników ani postępowania diagnostycznego.

## Teoria

Słabszy sygnał końcowy sam nie mówi, czy część mierzonego składnika utracono w przygotowaniu, czy sygnał osłabiły inne składniki próbki (matryca). Żeby je rozdzielić w tym modelu, porównujemy trzy odczyty dla tej samej nominalnej ilości dodatku:

- **A:** składnik w czystym roztworze, bez matrycy.
- **B:** składnik dodany do przygotowanej już ślepej próbki; jest w matrycy, ale nie przeszedł przygotowania.
- **C:** składnik dodany przed przygotowaniem; przeszedł ten etap i jest odczytywany w takiej samej matrycy jak B.

**C/B × 100%** szacuje odzysk z przygotowania. **B/A × 100%** pokazuje, jaka część odpowiedzi względem roztworu bez matrycy pozostała w odczycie z matrycą. Przy obu porównaniach przyjmujemy porównywalną objętość końcową, odjęte tło i ten sam sposób odczytu. **C/A** łączy oba efekty, nie rozdziela ich.

## Przykład rozwiązany

A = 100, B = 80, C = 60 jednostek sygnału. Odzysk to **60/80 = 75%**, a odpowiedź w matrycy to **80/100 = 80%**, czyli o 20% słabsza niż w czystym roztworze. Sygnał końcowy to **60%** sygnału A, bo 0,75 × 0,80 = 0,60. Nie należy raportować tych 60% jako samego odzysku.

## Zrób samodzielnie

| Karta | A | B | C |
| --- | ---: | ---: | ---: |
| X | 100 | 100 | 60 |
| Y | 100 | 60 | 60 |
| Z | 100 | brak | 60 |

1. Oblicz oba wskaźniki dla X i Y. Która karta pokazuje stratę podczas przygotowania, a która osłabienie sygnału przez matrycę?
2. Czy w Z można przypisać słabszy odczyt do jednego etapu? Zapisz zdanie, które nadawałoby się do komentarza pod tabelą.

## Odpowiedź i uzasadnienie

1. **X:** odzysk 60%, odpowiedź w matrycy 100%. **Y:** odzysk 100%, odpowiedź w matrycy 60%. W obu przypadkach końcowy sygnał wynosi 60% sygnału bez matrycy, ale przyczyny w modelu są różne.
2. **Z:** „Sygnał końcowy wynosi 60% sygnału bez matrycy; bez kontroli B nie można osobno ocenić odzysku i wpływu matrycy.” Brakującej kontroli nie przyjmujemy jako zera ani nie podstawiamy za nią A.

Wartości w modelu nie są progami akceptacji ani wynikami badań. Źródło definicji porównania odzysku: [ICH M10, sekcja 7.3, publikacja EMA](https://www.ema.europa.eu/en/documents/scientific-guideline/ich-guideline-m10-bioanalytical-method-validation-step-5_en.pdf#page=30). Źródło omawia walidację bioanalityczną, a nie interpretację wyniku konkretnego pacjenta.
