# 4.12. Strome wskazanie nie wystarcza do ustalenia granicy wykrycia

**Cel:** obliczysz czułość układu pomiarowego na zadanym odcinku i rozpoznasz, jakich informacji brakuje do oceny wykrywalności.

## Teoria

Według VIM czułość układu pomiarowego to iloraz zmiany wskazania i odpowiadającej jej zmiany wielkości mierzonej. Gdy porównujesz odcinek krzywej, wynik dotyczy tego odcinka. Granica wykrycia to inne pojęcie: zależy od przyjętej procedury i dopuszczonych prawdopodobieństw błędnego stwierdzenia obecności albo nieobecności. Nawet większa zmiana wskazania nie rozstrzyga, czy przy małych wartościach sygnał da się odróżnić od tła. Nie myl tutaj czułości układu z czułością diagnostyczną.

## Rozwiązany przykład

W papierowym modelu zwiększenie wartości wejściowej z 10 do 15 zmienia wskazanie układu A z 30 na 50, a B z 20 na 30. Ilorazy wynoszą 20/5 = 4 i 10/5 = 2 jednostki wskazania na jednostkę wejścia. A daje większą zmianę wskazania na tym odcinku. Nie podano powtórzeń przy małych wejściach ani przy braku sygnału, więc nie da się ustalić, który układ ma niższą granicę wykrycia.

## Zadanie

W fikcyjnym modelu podniesiono wejście z 4 do 8. Wskazanie X wzrosło z 11 do 23, a Y z 9 do 17. Oblicz oba ilorazy. Czy z tych czterech wskazań wynika, że X daje mniej fałszywych wykryć? Zapisz, jakiej informacji trzeba szukać w dokumentacji, nie projektując badania laboratoryjnego.

## Odpowiedź i uzasadnienie

X: **(23 − 11)/4 = 3**. Y: **(17 − 9)/4 = 2**. X jest czulszy na porównanym odcinku, ale cztery wskazania nie określają częstości fałszywych wykryć. Szukaj opisu rozrzutu wskazań w tle i przy małych wartościach wraz z regułą decyzji i jej przyjętymi wymaganiami dotyczącymi błędów. Bez tych informacji nie podawaj granicy wykrycia ani wniosku o badaniu osoby.

Źródła: JCGM VIM [4.12: czułość układu](https://jcgm.bipm.org/vim/en/4.12.html) oraz [4.18: granica wykrycia](https://jcgm.bipm.org/vim/en/4.18.html). Wszystkie liczby są fikcyjne.
