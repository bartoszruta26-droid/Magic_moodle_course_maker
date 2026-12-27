# 13.1 – Klucz do praktyki „Stan, odpowiedź, opóźnienie”

Sprawdzamy wyłącznie wyniki rachunków w określonych grach papierowych. Nie przypisujemy liczbom wartości fizjologicznych, jednostek medycznych ani zaleceń. Nie oceniamy ludzi, nie bada­my rzeczywistego mechanizmu organizmu, nie projektujemy urządzeń, terapii lub algorytmów podejmowania decyzji klinicznych. Praca nie jest formalnie oceniana. Możliwe są różne sposoby zapisania obliczeń, jeśli pozostają zgodne z zadanymi regułami.

## A. Znak i wielkość odpowiedzi

Dla wszystkich trzech gier korzystamy z równania x_następne = x_bieżące + u, bo dodatkowe d=0. Rozpoczynamy od 6, więc każda odpowiedź jest ujemna w pierwszej turze. Różni się jej wielkość.

| Reguła | x w turze 0 | u w turze 0 | x w turze 1 | u w turze 1 | x w turze 2 |
|---|---:|---:|---:|---:|---:|
| u=-x/3 | 6 | -2 | 4 | -4/3 | 8/3 |
| u=-x | 6 | -6 | 0 | 0 | 0 |
| u=-3x/2 | 6 | -9 | -3 | 9/2 | 3/2 |

Pierwsza reguła daje wartości po dodatniej stronie zera: 6, 4, 8/3. Ich wielkość maleje. Druga w pierwszej turze daje dokładnie 0, a ponieważ kolejna odpowiedź wynosi 0 i nie ma d, stan w drugiej turze również jest zerowy. Trzecia przechodzi na przeciwną stronę, dostarczając -3, następnie 3/2. Bezwzględne odchylenia zmniejszają się z 6 do 3 i następnie 3/2, mimo naprzemiennej zmiany znaku.

Wszystkie trzy reguły dla niezerowego stanu mają odpowiedź skierowaną przeciwnie do jego znaku. Przy stanie zero w drugiej regule odpowiedź także jest zerowa i nie przypisujemy jej kierunku. Właściwy wniosek nie mówi więc, że jeden znak odpowiedzi zawsze daje identyczny przebieg. W tych trzech konkretnych modelach znak jest wspólną cechą, a różnią się wielkość i następstwa. Nie jest to kryterium kliniczne.

## B. Rozłożenie netto na składniki

Każdy z modelowych kroków rozpoczyna się od x=5. Zapis B1 daje 5-3+2=4, B2 daje 5-1+0=4, B3 daje 5+1-2=4. Wszystkie trzy mają identyczne x_następne, a nawet identyczną zmianę netto równą -1.

| Historia | Znak u | Znak d | Suma u+d | Następny stan |
|---|---|---|---:|---:|
| B1 | ujemny | dodatni | -1 | 4 |
| B2 | ujemny | zerowy | -1 | 4 |
| B3 | dodatni | ujemny | -1 | 4 |

Tylko w B1 i B2 odpowiedź u jest skierowana przeciwnie do znaku dodatniego stanu początkowego. W B3 u ma znak dodatni, czyli zgodny ze znakiem x, natomiast dodatkowy wpis d jest ujemny i w modelu końcowa zmiana wynosi -1. 

Czwarty przykład: u=0 i d=-1; stan ponownie wynosi 4. Inne rozwiązanie spełniające u+d=-1 również jest właściwe, o ile jego liczby należą do dopuszczonych w zadaniu papierowych wartości. Nie zdefiniowano tu żadnego dodatkowego ograniczenia. 

Wniosek z obserwacji tylko x=5 i x_następne=4 pozwala obliczyć zmianę netto, ale nie odtworzyć u i d oddzielnie. W przeciwnym razie obydwa składniki miałyby zostać uznane z góry za jedną liczbę, choć w modelu występują jako dwa odrębne pola. Nie wybieramy rozkładu u+d na podstawie intuicji, że jeden składnik powinien być bardziej prawdopodobny. Takiej informacji matematyczna tabela nie zawiera.

## C. Odpowiedź do wcześniejszej wartości

W C0 wartości i odpowiedzi wyglądają następująco:
| Tura | Aktualny x | Wartość użyta do u | u | Następny x |
|---:|---:|---:|---:|---:|
| 0 | 3 | 3 | -3 | 0 |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |

W C1 korzystamy z wcześniej podanej wartości z tury -1, a następnie z wartości sprzed jednej tury przy każdym obliczeniu odpowiedzi. 

| Tura | Aktualny x | Wartość użyta do u | u | Następny x |
|---:|---:|---:|---:|---:|
| 0 | 3 | 0 | 0 | 3 |
| 1 | 3 | 3 | -3 | 0 |
| 2 | 0 | 3 | -3 | -3 |
| 3 | -3 | 0 | 0 | -3 |

W C1 stan tury 2 jest zerem. Jednak odpowiedź w tej turze odnosi się do tury 1, kiedy x wynosiło 3. Z tego względu u=-3 i kolejny stan przechodzi na stronę ujemną. Następna odpowiedź, w turze 3, wynosi 0, bo odnosi się do tury 2. Nie ma sprzeczności z regułą: inny jest indeks użytej liczby. 

Jeżeli uczestnik obliczy u na podstawie stanu aktualnego zamiast poprzedniego, jego wynik może odpowiadać C0, ale nie C1. Informacja zwrotna powinna wskazać konkretne pole i indeks: „W turze 2 użyto stanu z tury 1”. Nie uznajemy późniejszej zmiany za dowód, że u od początku było dodatnim sprzężeniem, w sensie już zdefiniowanych znaków. W modelu mogła być odpowiedzią o znaku przeciwnym do starszej karty, lecz nie do stanu aktualnego. To różne relacje.

## D. Przebieg i końcowy punkt

D1 składa się z zapisów 4,2,1,0. Różnice sąsiednich stanów: -2, -1, -1. Bezwzględne wartości stanów to 4,2,1,0; największa w tym fragmencie to 4. Nie wystąpiła bezpośrednia zmiana strony z dodatniej na ujemną lub odwrotnie. D2 zapisuje 4,-6,3,0. Różnice: -10, +9, -3. Bezwzględne stany to 4,6,3,0, a maksymalna wartość wynosi 6. Przy ustalonym w zadaniu rozróżnieniu znaków stwierdzamy dwa przejścia: dodatni→ujemny na pierwszym kroku, ujemny→dodatni na drugim. Ostatnie zero nie jest znakiem przeciwnym do wartości dodatniej.

| Model | Różnice | Największa wartość bezwzględna | Przejścia znaków |
|---|---|---:|---:|
| D1 | -2,-1,-1 | 4 | 0 |
| D2 | -10,9,-3 | 6 | 2 |

Obie końcowe wartości są zerowe, obie mają tę samą zmianę netto z pierwszego do ostatniego stanu, ale ich pośrednie położenia są odmienne. Nie można z równości samych końców odtworzyć historii. Przy porównaniu różnic można wskazać, że w D2 niektóre zmiany miały większą wartość bezwzględną niż w D1, choć całkowita zmiana początku do końca jest taka sama. Nadal nie wiadomo, w jakim stopniu każdy krok wynikał z u albo z d. Do tego potrzebna byłaby odrębna informacja, analogicznie do stacji B.

## E. Do czego odnosi się odpowiedź?

W E1 stan wynosi 2, u=-2, więc odpowiedź sama w sobie znosi aktualny stan. Jednak dodatkowy wpis d=3 sprawia, że wynik końcowy równy jest 2-2+3=3. Nie jest zerem. W E2 stan aktualny wynosi 3, ale użyta do obliczenia u liczba to wcześniej zapisane 2. Odpowiedź -2 nie znosi 3; d=0, zatem następny stan to 3-2=1. 

| Karta | Aktualny | Użyty do odpowiedzi | u | d | Następny |
|---|---:|---:|---:|---:|---:|
| E1 | 2 | 2 | -2 | 3 | 3 |
| E2 | 3 | 2 | -2 | 0 | 1 |

Projektant pomylił odpowiedź z całkowitym skutkiem oraz dawny wpis z aktualnym. Poprawiona formuła brzmi: „E1 zawiera odpowiedź znoszącą bieżące x, lecz dodatkowy wpis daje następny stan 3. E2 zawiera odpowiedź wyznaczoną ze starszej wartości, a po jej dodaniu do aktualnego stanu wynik wynosi 1”. W pierwszej turze położenie zwiększa się mimo ujemnego u, dlatego nie wystarczy spojrzeć wyłącznie na kierunek odpowiedzi. W drugiej turze stan zmniejsza się, ale nie osiąga zera. Żaden wynik nie ma znaczenia praktycznego dla zdrowia; wszystkie są liczbami w jednej grze.

## F. Przykład niepełnego zapisu

Możliwe poprawne uzupełnienie monotoniczne: 4,2,1,0. Wtedy różnice wynoszą -2,-1,-1. Uzupełnienie niemonotoniczne: 4,2,5,0. Różnice -2,+3,-5. Obie listy pozostają zgodne z jawnie podanymi indeksami 0,1,3. Nie można więc wykazać na podstawie zachowanego fragmentu monotoniczności pełnej historii. Jeśli autor zapisze ponadto wartość w turze 2, może stwierdzić, które z tych dwóch konkretnych uzupełnień jest niezgodne z nowymi danymi.

Stan 0 w turze 3 sam w sobie nie określa tury 4. Nie podano pełnej reguły albo przyszłego wpisu d. Nawet przy hipotetycznej odpowiedzi u=0 w turze 3 inna wartość d mogłaby w modelu dać niezerowy następny stan. Poprawny raport: „W widocznych turach 0,1,3 x wynosi odpowiednio 4,2,0; wartość w turze 2 nie została zachowana. Monotoniczności całego fragmentu ani dalszego stanu nie ustalono”. Jest to informacja o papierowym materiale, a nie osąd, jak mógł zachować się układ biologiczny.

## Samoocena bez punktów

Dla każdego zadania wybierz status „wyjaśniam samodzielnie”, „potrzebuję jeszcze przykładu” lub „pozostaje nierozstrzygnięte”. Nie zliczaj statusów jako oceny osoby. 

| Stacja | Co sprawdzić |
|---|---|
| A | kierunek u oraz wielkość skutku |
| B | zmiana netto i dwa składniki |
| C | poprawny indeks użytego stanu |
| D | historia vs punkt końcowy |
| E | aktualny stan i dodatkowy wpis |
| F | brak wartości i warunkowość wniosku |

Podstawa teoretyczna: [OpenStax Homeostasis](https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis), tylko ogólny kontekst terminologiczny, pełna bibliografia w [zadaniu](13_1_praktyka_stan_odpowiedz_opoznienie.md). Nie stosujemy tych reguł do rzeczywistych zjawisk klinicznych.
