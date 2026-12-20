# 1.6. Lekcja: poprawne zero nie potwierdza całej skali

**Cel:** w fikcyjnej karcie kontroli odróżnić błąd zera od błędu skali i wyjaśnić, co sprawdza pojedynczy punkt.

Uzupełnienie [modułu o sprzęcie](../1_6_sprzet_i_materialy_diagnostyczne.md). To papierowy model wskaźnika w jednostkach umownych, nie procedura regulacji sprzętu medycznego.

## Teoria

W prostym liniowym modelu wskazanie może być przesunięte o stałą liczbę albo zmieniać się za szybko lub za wolno w stosunku do wartości odniesienia. Pierwszą różnicę widać już przy zerze. Drugą ujawnia porównanie, o ile wzrasta wskazanie, gdy rośnie wartość odniesienia. Wyzerowanie jest rodzajem regulacji: ma ustawić wskazanie zerowe dla zerowej wartości. To nie jest pełne wzorcowanie, które ustala zależność między wartościami odniesienia a wskazaniami z uwzględnieniem niepewności.

## Przykład rozwiązany

Na papierowej karcie wartości odniesienia to **0, 10, 20**, a wskaźnik pokazuje **2, 12, 22**. Każdy punkt jest zawyżony o 2, ale kolejne wskazania zwiększają się o 10, tak samo jak wartości odniesienia. W tym modelu odjęcie 2 daje **0, 10, 20**. Inny wskaźnik, **0, 12, 24**, zaczyna od poprawnego zera, ale rośnie po 12 zamiast po 10. Samo sprawdzenie zera nie ujawni tej rozbieżności.

## Zadanie do samodzielnego wykonania

Dwie karty mają te same poziomy odniesienia: **0, 5, 10**.

1. Wskaźnik A pokazuje **1, 6, 11**. Podaj różnicę w każdym punkcie i określ, który problem widać w modelu.
2. Wskaźnik B pokazuje **0, 6, 12**. Podaj różnicę w każdym punkcie. Czy poprawne zero wystarcza do zaakceptowania przebiegu skali?
3. Na trzeciej karcie jest tylko punkt **0 → 0**. Sformułuj jeden wniosek, który wolno zapisać, i jeden, którego zapis nie uzasadnia.

## Odpowiedź i uzasadnienie

1. **+1, +1, +1.** Stałe przesunięcie, bez widocznego błędu przyrostu w tych punktach: oba przyrosty wynoszą 5.
2. **0, +1, +2.** Nie. Wskazanie rośnie po 6, a wartość odniesienia po 5. Na podstawie zera nie da się tego wykryć.
3. Wolno powiedzieć, że w danym zapisie zero odpowiada zeru. Nie wolno stwierdzić, że skala jest poprawna poza zerem albo że sprzęt przeszedł pełną kontrolę.

**Źródła terminologiczne:** JCGM VIM, [2.39: wzorcowanie](https://jcgm.bipm.org/vim/en/2.39.html), [3.11: regulacja układu pomiarowego](https://jcgm.bipm.org/vim/en/3.11.html).
