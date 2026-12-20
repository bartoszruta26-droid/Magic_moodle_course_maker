# Pulmonologia 12.7. Pomiar, przekazanie i obliczenie

**Cel:** rozpoznasz źródło pomiaru, odróżnisz kopię od nowej obserwacji i wskażesz dane użyte do obliczenia podsumowania. **Maksimum: 8 pkt.**

## Teoria i przykład rozwiązany

W FHIR R5 `Observation.device` może wskazywać urządzenie wytwarzające pomiar; sama bramka przekazująca wynik nie staje się tym urządzeniem. Pole `Observation.derivedFrom` może odsyłać do obserwacji, z których obliczono wartość. W papierowym modelu czujnik S wygenerował wyniki R1 = 10 i R2 = 14. Telefon tylko je przesłał. Średnia **12** jest podsumowaniem obu obserwacji, więc jej źródłami są R1 i R2, nie telefon. To nie jest trzeci pomiar.

## Zadanie

Kolejne wiersze pochodzą z fikcyjnego dziennika zdalnego monitorowania. Wartości są w jednostkach umownych. Rejestr wprost rozróżnia kopie od nowych obserwacji.

| Wpis | Informacja w dzienniku |
| --- | --- |
| 1 | Urządzenie S-A wytworzyło pomiar O-1 = 24. Telefon T-1 go przesłał. |
| 2 | Bramka B-1 dosłała niezmienioną kopię O-1 = 24. |
| 3 | Urządzenie S-B później wytworzyło osobny pomiar O-2 = 24. Telefon T-1 go przesłał. |
| 4 | Urządzenie S-A wytworzyło osobny pomiar O-3 = 30. Bramka przesłała ten wynik. |
| 5 | Moduł sprawozdawczy utworzył P-1 jako średnią wyłącznie z O-1 i O-3. |

1. Podaj urządzenia pomiarowe O-1, O-2 i O-3. Wyjaśnij rolę T-1 i B-1. **(3 pkt)**
2. Ile niezależnych zdarzeń pomiarowych opisano w dzienniku? Uzasadnij, dlaczego wpisy 2 i 3 należy potraktować inaczej, mimo tej samej wartości. **(3 pkt)**
3. Oblicz P-1 i podaj identyfikatory, które powinny znaleźć się w odnośnikach do obserwacji źródłowych P-1. **(2 pkt)**

Nie rozstrzygaj na podstawie tych liczb o czyimkolwiek zdrowiu.
