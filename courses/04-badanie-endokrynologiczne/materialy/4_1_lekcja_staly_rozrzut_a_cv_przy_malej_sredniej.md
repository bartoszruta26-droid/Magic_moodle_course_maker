# Moduł 4.1. Ten sam rozrzut, inny współczynnik zmienności

**Cel:** policzyć współczynnik zmienności i odróżnić zmianę skali względnej od zmiany rozrzutu w jednostkach pomiaru.

## Teoria

Odchylenie standardowe s opisuje rozrzut w tych samych jednostkach co pomiar. Współczynnik zmienności `CV = 100% × s/średnia` opisuje rozrzut względem wielkości średniej. Jest interpretowalny dla wielkości z naturalnym zerem i dodatnią średnią. Gdy średnia jest mała, nawet przy tym samym s wynik procentowy może być duży lub wrażliwy na niewielką zmianę średniej. Przy średniej równej zero tego ilorazu nie obliczamy. Dla każdej trójki stosujemy tu odchylenie standardowe z próby, z dzielnikiem n − 1.

## Rozwiązany przykład

Dwie serie ćwiczeniowe to **98, 100, 102** oraz **18, 20, 22** w tych samych umownych jednostkach. W obu s = 2, bo wartości leżą 2 jednostki poniżej i powyżej średniej. Średnie to 100 i 20, więc CV wynosi odpowiednio **2%** i **10%**. Druga seria nie ma większego rozrzutu bezwzględnego; ten sam rozrzut jest większy względem jej własnego poziomu.

## Zadanie samodzielne

Porównaj serie P: **0, 2, 4**, oraz Q: **1, 3, 5**. Policz średnią, s i CV. Następnie model zmienia jednostkę na dziesięć razy mniejszą, więc każdą liczbę mnożysz przez 10. Co dzieje się ze średnią, odchyleniem standardowym i CV dla P? Czy dla serii odchyleń od punktu odniesienia **−2, 0, 2** wolno podać CV = 0%?

## Odpowiedź i uzasadnienie

- P: średnia **2**, s **2**, CV **100%**.
- Q: średnia **3**, s **2**, CV **ok. 66,7%**. To zmiana mianownika, nie bezwzględnego rozrzutu.
- Po zmianie jednostki P ma średnią **20** i s **20** w nowych jednostkach; stosunek pozostaje ten sam, więc CV to nadal **100%**.
- Seria −2, 0, 2 ma średnią 0, więc CV jest **nieokreślony**, a nie 0%. Można wciąż podać s = 2 i zaznaczyć, że chodzi o odchylenia od punktu odniesienia.

Źródło: [NIST Dataplot, Coefficient of Variation](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/coefvari.htm). Przykłady nie ustanawiają progów jakości laboratorium i nie opisują wyników pacjentów.
