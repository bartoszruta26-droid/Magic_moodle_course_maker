# Lekcja 1.3. Ten sam iloraz wentylacji i perfuzji, inne dopasowanie miejscowe

**Cel:** Na dwóch fikcyjnych obszarach płuc rozróżnisz wskaźnik dla całości od dopasowania powietrza i przepływu krwi w każdym obszarze.

Uzupełnienie [modułu 1.3](../course.md). Rysujemy pola z dwiema strzałkami. Wszystkie liczby są umowne i nie opisują pacjenta.

## Teoria

Wentylacja pęcherzykowa (V) to dopływ świeżego powietrza, a perfuzja (Q) to przepływ krwi. W prostym modelu wymiana wymaga, by obie strzałki docierały do tego samego obszaru. Iloraz (suma V)/(suma Q) opisuje całość, ale nie pokazuje tego rozmieszczenia.

Brak wentylacji przy zachowanej perfuzji to model skrajnego przecieku (V/Q = 0). Wentylacja bez perfuzji to skrajna pęcherzykowa przestrzeń martwa. W takim polu Q = 0, więc nie podajemy skończonego ilorazu przez dzielenie przez zero.

## Przykład rozwiązany

Obszar A: V = 2 i Q = 2. Obszar B: V = 2 i Q = 2. Łącznie V/Q wynosi 4/4 = 1. Jeśli zamiast tego damy A wartości V = 0 i Q = 4, a B wartości V = 4 i Q = 0, łączny iloraz nadal wyniesie 1. Jednak w drugim modelu żadna para strzałek nie spotyka się w tym samym obszarze.

## Zrób samodzielnie

| Plansza | Pole A: V / Q | Pole B: V / Q |
| --- | --- | --- |
| X | 3 / 3 | 1 / 1 |
| Y | 0 / 3 | 4 / 1 |

1. Oblicz łączny V/Q dla X i Y. Najpierw zsumuj osobno wentylację i perfuzję.
2. Oblicz V/Q każdego pola Y. Które pole jest przykładem skrajnego przecieku, a które ma wentylację większą od perfuzji, lecz nie jest skrajną przestrzenią martwą?
3. Czy z samego łącznego V/Q da się rozpoznać, która plansza ma nierównomierne dopasowanie? Dlaczego?

## Odpowiedź i uzasadnienie

1. **X: (3 + 1)/(3 + 1) = 1. Y: (0 + 4)/(3 + 1) = 1.**
2. **Y, pole A: 0/3 = 0**, model skrajnego przecieku. **Y, pole B: 4/1 = 4**. Perfuzja nie jest zerowa, więc nie jest to model skrajnej przestrzeni martwej.
3. Nie. Iloraz z sum nie zachowuje informacji o tym, gdzie przepływa powietrze i gdzie płynie krew. Wartość 1 jest wspólna dla obu plansz, mimo że ich pola zachowują się inaczej.

**Źródło pojęcia rozkładu V/Q:** [Wagner, Saltzman i West (1974), praca teoretyczna o rozkładach wentylacji i perfuzji](https://pubmed.ncbi.nlm.nih.gov/4826323/). Model papierowy nie służy do określania rozpoznania ani wyliczania utlenowania krwi.
