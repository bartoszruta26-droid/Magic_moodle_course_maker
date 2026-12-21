# 4.12. Te same pomiary, inna kolejność

**Cel:** sprawdzisz, jakie informacje o fikcyjnej serii kontrolnej giną po zastąpieniu kolejności odczytów samą średnią i odchyleniem.

## Teoria

Średnia, odchylenie standardowe i histogram pozostają takie same, jeśli ułożymy te same liczby w innej kolejności. Gdy chcemy zobaczyć, czy poziom pomiaru zmienił się w trakcie serii, zapisujemy również numer lub czas każdego odczytu. Wykres przebiegu umieszcza na osi poziomej kolejność, a nie odczyty posortowane od najmniejszego do największego. Widoczny wzorzec jest wskazówką do sprawdzenia warunków pomiaru, nie dowodem konkretnej usterki.

## Rozwiązany przykład

W fikcyjnej kontroli odczyty A to kolejno: 9, 9, 9, 11, 11, 11. W B: 9, 11, 9, 11, 9, 11. Oba zestawy mają średnią 10 i te same wartości z tymi samymi częstościami, więc także to samo odchylenie standardowe. W A pierwsza trójka ma średnią 9, a ostatnia 11: widać skok poziomu między trzecim i czwartym odczytem. W B odczyty zmieniają się naprzemiennie. Ten wzorzec to inna wskazówka niż jednorazowy skok, mimo tej samej średniej.

## Zadanie

Porównaj kolejności C: 7, 7, 10, 10, 13, 13 oraz D: 7, 13, 10, 10, 13, 7. Dla każdej wyznacz średnią ogólną i średnią pierwszej oraz ostatniej pary. Wskaż, gdzie widać uporządkowany wzrost. Czy można z tego ustalić jego przyczynę? Zaproponuj jedno następne sprawdzenie dokumentacji serii.

## Odpowiedź i uzasadnienie

W obu sekwencjach średnia ogólna wynosi 10. W C średnie par to kolejno 7, 10, 13; pierwsza i ostatnia różnią się o 6. W D każda para ma średnią 10. To C pokazuje uporządkowany wzrost, ale nie wiadomo dlaczego. Jedno możliwe sprawdzenie: zestaw numery odczytów z rejestrem zmiany warunków, np. z zapisanym momentem wymiany partii. Samo posortowanie liczb dałoby obu seriom ten sam pozorny wzrost i zniszczyłoby rozróżnienie.

Źródło: [NIST, Run-Sequence Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/runseqpl.htm). Dane są syntetyczne. Ćwiczenie nie określa klinicznych progów jakości.
