# 7.1. Wspólna poprawka nie zawsze zwiększa zakres różnicy

**Cel:** sprawdzisz, kiedy wspólne przesunięcie zera znosi się przy porównaniu dwóch fikcyjnych odczytów i kiedy nadal wpływa na znak różnicy.

## Teoria

Porównując A i B przy tym samym przepływie, liczymy A − B. Jeśli z modelu wiadomo, że do obu wartości dodaje się dokładnie tę samą poprawkę c, to (A + c) − (B + c) = A − B. Nie wolno jednak zakładać, że dowolne dwa odczyty z jednego przyrządu mają identyczne poprawki. Jeżeli ten sam składnik działa z inną wagą albo błędy są odrębne, trzeba uwzględnić to w rachunku.

## Rozwiązany przykład

W fikcyjnym modelu A = 11, B = 9 w tych samych jednostkach. Jeśli ta sama addytywna poprawka c, pomiędzy −2 i +2, dotyczy obu liczb, różnica pozostaje **+2**. Jeśli natomiast do A i B mogą wejść osobne poprawki z tego zakresu, możliwa różnica to od (11 − 2) − (9 + 2) do (11 + 2) − (9 − 2), czyli **od −2 do +6**. W pierwszym modelu znak jest rozstrzygnięty, w drugim nie. To dwa różne założenia, nie dwie metody dla tych samych danych wejściowych.

## Ćwiczenie samodzielne

Przy innym przepływie fikcyjne odczyty to A = 13 i B = 14. W pierwszym wariancie modelu poprawka c jest taka sama dla A i B. W drugim model mówi A + 2c i B + c, gdzie c mieści się między −2 a +2. Policz możliwą różnicę w obu przypadkach. Czy wspólne źródło poprawki gwarantuje tutaj zachowanie znaku?

## Odpowiedź i uzasadnienie

W pierwszym wariancie c znosi się i różnica to **−1**. W drugim różnica wynosi **−1 + c**, więc mieści się w **[−3, 1]**. To samo źródło nie gwarantuje zniesienia, ponieważ współczynniki są różne. Jeśli znak jest potrzebny do wniosku o przecięciu krzywych, w drugim modelu ten odczyt sam go nie potwierdza.

**Źródło kontekstu metrologicznego:** [JCGM 100:2008 (GUM), §5.2: skorelowane wielkości wejściowe](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf#page=33). Używamy prostego modelu przedziałowego na danych fikcyjnych, nie wyznaczamy progu klinicznego.
