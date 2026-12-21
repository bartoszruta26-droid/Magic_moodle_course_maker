# 1.6. Zerowanie licznika to nie odwrócenie przepływu

**Cel:** obliczysz przyrost z fikcyjnego licznika objętości przed zerowaniem i po nim, a przy braku odczytu tuż przed zerowaniem podasz to, co wiadomo, zamiast wymyślać dokładną sumę.

## Teoria

Stanowisko szkoleniowe zlicza tylko objętość płynącą w zadanym kierunku. W obrębie jednej serii jego licznik może rosnąć albo pozostać bez zmian. Zerowanie zmienia wskazanie licznika, nie cofa przepływu. Przyrost dla odcinka bez zerowania to stan końcowy minus początkowy. Jeżeli w środku odcinka wyzerowano licznik, trzeba policzyć osobno część przed resetem i po nim. Po zsumowaniu otrzymujesz mierzoną objętość w jednym kierunku, nie bilans objętości w obie strony.

## Przykład rozwiązany

Na początku ćwiczenia licznik pokazał 90 ml. Bezpośrednio przed zerowaniem pokazał 150 ml, po wyzerowaniu 0 ml, a na końcu 35 ml. Przyrost wynosi **(150 − 90) + (35 − 0) = 95 ml**. Odjęcie 90 od ostatniego stanu dałoby −55 ml, co w tym modelu jest błędem rachunkowym, nie dowodem przepływu wstecznego.

## Zadanie samodzielne

Zapisano kolejno: początek 100 ml, ostatni odczyt przed zerowaniem 140 ml, potwierdzone zerowanie do 0 ml, koniec 25 ml. Odczyt 140 ml nie pochodzi z chwili bezpośrednio przed zerowaniem; pomiędzy nimi przepływ mógł nadal trwać.

1. Jaki najmniejszy całkowity przyrost wynika z zapisu?
2. Jaki byłby całkowity przyrost, gdyby dodatkowy wpis potwierdził 170 ml bezpośrednio przed zerowaniem?
3. Co należy zanotować, jeśli dodatkowego wpisu nie ma?

## Odpowiedź i uzasadnienie

Zaobserwowana część przed zerowaniem to co najmniej 40 ml; po nim licznik zarejestrował 25 ml. Dolna granica to **65 ml**. Przy dopisanym, rzeczywiście zmierzonym stanie 170 ml wynik byłby **95 ml**. Bez takiego wpisu zapisz „co najmniej 65 ml; brak końcowego odczytu przed zerowaniem”. Sam reset nie pokazuje ani utraconego przyrostu, ani kierunku przepływu. To model ćwiczeniowy, nie instrukcja obsługi przyrządu medycznego.

Źródło pojęcia: [Prometheus, różnica między licznikiem narastającym a wskaźnikiem bieżącym](https://prometheus.io/docs/concepts/metric_types/#counter).
