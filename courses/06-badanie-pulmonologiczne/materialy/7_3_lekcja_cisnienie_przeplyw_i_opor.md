# 7.3. To samo ciśnienie nie oznacza tego samego oporu

[Wróć do programu kursu, rozdział 7.3](../course.md) · Czas: około 12 minut.

## Cel
Obliczysz opór w prostym modelu krążenia płucnego i wyjaśnisz, dlaczego samo ciśnienie na wejściu nie wystarcza do wyniku.

## Teoria
Wyobraź sobie układ z wejściem, wyjściem i przepływem. Najpierw odejmij ciśnienie na wyjściu od ciśnienia na wejściu. Następnie tę różnicę podziel przez przepływ. W obliczeniu płucnego oporu naczyniowego (PVR) rolę tych trzech danych pełnią średnie ciśnienie w tętnicy płucnej (mPAP), ciśnienie zaklinowania w tętnicy płucnej (PAWP) i pojemność minutowa serca (CO). Jeżeli ciśnienia są w mmHg, a przepływ w L/min, wynik jest w jednostkach Wooda (WU), czyli mmHg/(L/min).

## Przykład rozwiązany
W modelu A zapisano 24 mmHg na wejściu, 12 mmHg jako ciśnienie odniesienia i 4 L/min przepływu. Różnica wynosi 12 mmHg, a opór w tym modelu: 12 ÷ 4 = **3 WU**. W modelu B przy obu takich samych ciśnieniach, ale 6 L/min, opór wynosi **2 WU**. Nie wynika z tego, że w rzeczywistym organizmie sama zmiana przepływu wywoła identyczną zmianę oporu: porównujemy tylko dwa gotowe zestawy danych.

## Praktyka samodzielna

| Zapis modelu | Ciśnienie wejściowe (mmHg) | Ciśnienie odniesienia (mmHg) | Przepływ (L/min) |
| --- | ---: | ---: | ---: |
| C | 25 | 10 | 5 |
| D | 25 | 15 | 5 |
| E | 25 | brak odczytu | 5 |

1. Oblicz opór dla C i D. Który element odpowiada za różnicę?
2. Ktoś wpisał dla E wynik 5 WU, dzieląc 25 przez 5. Co pominął?
3. W którym wierszu zmiana samej wartości ciśnienia na wejściu nie byłaby potrzebna, by pokazać różnicę między C i D? Uzasadnij jednym zdaniem.

## Odpowiedzi z uzasadnieniem

1. **C: 3 WU; D: 2 WU.** Przepływ i ciśnienie wejściowe są takie same. Ciśnienie odniesienia zmienia licznik: odpowiednio 15 i 10 mmHg.
2. **Brakuje ciśnienia odniesienia.** Nie zastępujemy go zerem, więc PVR dla E nie da się ustalić z tych danych.
3. **W żadnym z nich nie trzeba zmieniać ciśnienia wejściowego.** Różnicę widać już po uwzględnieniu obu ciśnień w liczniku.

To obliczenia na fikcyjnych danych, bez klasyfikowania chorób czy używania progów. Rzeczywisty odczyt interpretuje wykwalifikowany zespół po sprawdzeniu jakości pomiarów i pełnego kontekstu klinicznego.

Źródło wzoru: [Wytyczne ESC/ERS, tabela 11: wielkości mierzone i obliczane](https://academic.oup.com/eurheartj/article/43/38/3618/6673929).
