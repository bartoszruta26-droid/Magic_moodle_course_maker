# 1.3. Średnie stężenie a średnie zajęcie receptorów

**Cel:** w fikcyjnym modelu obliczysz średnie zajęcie receptorów i sprawdzisz, kiedy podstawienie średniego stężenia daje inną liczbę.

## Teoria

W prostym modelu równowagi dla jednego ligandu udział zajętych miejsc wynosi `f(C) = C/(K + C)`, gdzie C jest stężeniem wolnego ligandu, a K stałą dysocjacji w tych samych jednostkach. Krzywa nie jest prostą: ten sam wzrost stężenia zmienia zajęcie bardziej w dolnej części zakresu niż blisko nasycenia. Jeżeli każdy odcinek utrzymuje się dostatecznie długo, by w modelu traktować go jako osobną równowagę, oblicz zajęcie dla każdego odcinka, a potem średnią ważoną czasem. Dla szybkich wahań założenie o natychmiastowej równowadze może być niewłaściwe.

## Rozwiązany przykład

W modelu K = 4 nM. Stałe C = 4 nM daje zajęcie 4/8 = 50%. Drugi przebieg ma C = 0 przez połowę czasu oraz C = 8 nM przez pozostałą połowę. Średnie stężenie też wynosi 4 nM, lecz średnie zajęcie to (0 + 8/12)/2 = 1/3, około 33,3%. Podstawienie średniego stężenia dałoby 50%, czyli inną wielkość.

## Zadanie

Porównaj stałe 4 nM z naprzemiennymi 2 i 6 nM o równym czasie trwania. Nadal przyjmij K = 4 nM i osobną równowagę w każdym odcinku.
1. Podaj średnie stężenie w obu przebiegach.
2. Oblicz średnie zajęcie w przebiegu zmiennym i jego różnicę względem przebiegu stałego.
3. Czy z tych wartości można odczytać odpowiedź tkanki?

## Odpowiedź i uzasadnienie

1. Oba średnie stężenia wynoszą 4 nM.
2. Zajęcie wynosi odpowiednio 2/6 = 1/3 i 6/10 = 3/5. Średnia to 7/15, około 46,7%. Przebieg stały daje 50%, więc różnica wynosi około 3,3 punktu procentowego. Najpierw przeliczono stężenia na udziały, dopiero potem uśredniono wyniki.
3. Nie. Model nie uwzględnia czasu wiązania, zmian liczby receptorów ani tego, jak zajęcie przekłada się na sygnał komórki. To ćwiczenie rachunkowe, a nie zalecenie dotyczące rzeczywistego hormonu, dawki lub terapii.
