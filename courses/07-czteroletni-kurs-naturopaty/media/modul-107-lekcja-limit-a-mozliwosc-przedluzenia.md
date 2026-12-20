# Moduł 107. Ostrzeżenie o końcu czasu to nie zawsze możliwość przedłużenia

**Cel:** sprawdzić, czy fikcyjny formularz do ćwiczeń daje uczestnikowi realną kontrolę nad nałożonym limitem czasu.

## Teoria

WCAG 2.2, kryterium 2.2.1, opisuje między innymi trzy sposoby obsługi limitu narzuconego przez treść. Można pozwolić wyłączyć limit przed rozpoczęciem. Można pozwolić ustawić go przed rozpoczęciem w zakresie sięgającym co najmniej dziesięciokrotności wartości domyślnej. Można też ostrzec przed końcem i pozwolić przedłużyć czas prostą czynnością: na reakcję trzeba dać co najmniej 20 sekund, a przedłużenie udostępnić co najmniej dziesięć razy. To alternatywne ścieżki, nie trzy wymagania jednocześnie.

W zadaniu szybkość nie jest celem nauczania: to zwykły formularz, nie wydarzenie w czasie rzeczywistym i żaden wyjątek nie zachodzi.

## Przykład rozwiązany

Formularz domyślnie trwa **3 minuty**. Przed rozpoczęciem można ustawić od **3 do 30 minut**. Maksimum jest dziesięć razy większe od ustawienia domyślnego, więc ten wariant spełnia sprawdzany warunek regulacji przed startem. Nie musi dodatkowo przechodzić próby przedłużania w trakcie, aby spełnić to konkretne kryterium.

## Zadanie do samodzielnego wykonania

Wersje A, B i C nie pozwalają wyłączyć ani zmienić limitu przed startem. Wszystkie pozwalają reagować jednym dostępnym przyciskiem „Potrzebuję więcej czasu”. Porównaj tylko ścieżkę przedłużania:

| Wersja | Ile sekund od ostrzeżenia do końca | Ile razy można przedłużyć |
|---|---:|---:|
| A | 25 | 8 |
| B | 15 | 12 |
| C | 20 | 10 |

Wskaż wersję, która przechodzi tę próbę, i zaproponuj najmniejszą zmianę liczbową potrzebną w każdej z pozostałych wersji.

## Odpowiedź i uzasadnienie

- **A nie przechodzi:** 25 sekund wystarcza, ale trzeba umożliwić jeszcze dwa przedłużenia, do **10**.
- **B nie przechodzi:** 12 przedłużeń wystarcza, ale ostrzeżenie powinno pozostawiać co najmniej **20 sekund**, czyli pięć więcej.
- **C przechodzi tę próbę:** osiąga oba minima. W prawdziwym projekcie sprawdź jeszcze, czy ostrzeżenie da się zauważyć i czy można uruchomić przycisk bez myszy. Sama tabela nie jest audytem całej dostępności.

**Źródło:** W3C WAI, [WCAG 2.2, 2.2.1: możliwość regulacji czasu](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html).
