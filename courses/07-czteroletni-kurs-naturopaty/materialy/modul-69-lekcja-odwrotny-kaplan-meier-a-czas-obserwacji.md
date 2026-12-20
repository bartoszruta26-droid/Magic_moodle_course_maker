# Moduł 69. Mediana czasu do zdarzenia a mediana możliwej obserwacji

**Cel:** na tej samej fikcyjnej tabeli odróżnij medianę czasu do zdarzenia od mediany potencjalnego czasu obserwacji.

## Teoria

W zwykłej metodzie Kaplana–Meiera krzywa opada, gdy wystąpi badane zdarzenie. Zakończenie obserwacji bez tego zdarzenia nie obniża krzywej: dana osoba przestaje jedynie być liczona w kolejnych krokach. W odwrotnej metodzie Kaplana–Meiera zachowujemy czasy, ale zamieniamy role zapisów. Krzywa opada przy zakończeniu obserwacji bez zdarzenia, natomiast wystąpienie badanego zdarzenia zamyka obserwację potencjalnego dalszego czasu. To odpowiedź na inne pytanie, nie dowód skuteczności programu.

W przykładach bez remisów każdy spadek to pomnożenie dotychczasowej wartości przez (n − 1)/n, gdzie n to liczba osób jeszcze w tabeli tuż przed danym czasem. Mediana to pierwszy czas, kiedy krzywa osiąga 0,50 lub mniej. Gdy nie osiąga 0,50, podajemy, że mediany nie osiągnięto.

## Rozwiązany przykład

W fikcyjnym badaniu warsztatów obserwowano czas do rezygnacji. Pięć osób zakończyło udział w analizie tak:

| Tydzień | Odnotowany koniec |
| ---: | --- |
| 1 | Rezygnacja |
| 2 | Rezygnacja |
| 4 | Koniec obserwacji bez rezygnacji |
| 6 | Koniec obserwacji bez rezygnacji |
| 8 | Koniec obserwacji bez rezygnacji |

Zwykła krzywa po dwóch rezygnacjach wynosi (4/5) × (3/4) = **0,60**. Nie spada już do 0,50, więc mediany czasu do rezygnacji nie osiągnięto. Odwrotna krzywa w tygodniu 4 spada do 2/3, a w tygodniu 6 do (2/3) × (1/2) = 1/3. Mediana potencjalnej obserwacji wynosi **6 tygodni**. Zwykła mediana pięciu zapisanych czasów wynosi 4 i nie zastępuje żadnego z tych dwóch wyników.

## Zadanie samodzielne

Nowa tabela ma kolejno: tydzień 2 — koniec obserwacji bez rezygnacji; tydzień 3 — rezygnacja; tydzień 5 — koniec bez rezygnacji; tydzień 7 — rezygnacja; tydzień 9 — koniec bez rezygnacji. Oblicz obie mediany. Czy późniejsza mediana odwrotna oznacza, że uczestnicy rzadziej rezygnowali?

## Odpowiedź i uzasadnienie

Zwykła krzywa to 3/4 po tygodniu 3 i (3/4) × (1/2) = 0,375 po tygodniu 7. Mediana czasu do rezygnacji to **7 tygodni**. Odwrotna krzywa wynosi 4/5 po tygodniu 2 i (4/5) × (2/3) = 8/15 po tygodniu 5, wciąż powyżej 0,50. Po ostatnim zakończeniu obserwacji w tygodniu 9 spada do zera, więc mediana potencjalnej obserwacji to **9 tygodni**. Ta druga liczba podsumowuje długość obserwacji, a nie częstość rezygnacji ani efekt warsztatów.

## Źródło i zakres

[Schemper i Smith, „A note on quantifying follow-up in studies of failure time”](https://pubmed.ncbi.nlm.nih.gov/8889347/) oraz [dokumentacja pakietu prodlim, funkcja followup](https://cran.r-project.org/web/packages/prodlim/prodlim.pdf#page=15). To ćwiczenie bez remisów i bez rzeczywistych danych; przy ocenie rzeczywistego badania należy także sprawdzić, dlaczego i u kogo kończyła się obserwacja.
