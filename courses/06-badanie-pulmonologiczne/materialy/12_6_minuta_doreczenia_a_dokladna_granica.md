# 12.6. Jedna wyświetlona minuta a dokładny termin

Fikcyjna karta przekazania Z v3 wymaga doręczenia do **12:00:00 włącznie**. Widok logu obcina sekundy, więc etykieta „12:00” obejmuje od 12:00:00 do 12:00:59. W każdym wariancie wersja dokumentu i odbiorca są potwierdzeni; niepewny jest wyłącznie czas.

| Zachowany dowód | Wniosek o terminowości |
| --- | --- |
| Log z sekundami podaje 12:00:00. | Doręczenie na granicy wlicza się do terminu. |
| Zachowała się tylko etykieta „12:00”. | Możliwe jest doręczenie dokładnie na granicy albo po terminie. Nie zaliczaj go jako pewnie terminowego ani jako pewnie spóźnionego. |
| Log z sekundami podaje 12:00:01. | Doręczenie po terminie, mimo tej samej etykiety minutowej. |

**Klucz:** dla terminu porównaj rzeczywistą precyzję dowodu z precyzją granicy. Jeśli termin określono inaczej, np. jako „przed 12:01:00”, decyzja na podstawie etykiety „12:00” mogłaby być inna. Nie zmieniaj reguły terminu, żeby usunąć brak danych. To przykład dokumentowania na fikcyjnej karcie, nie zasada oceny sytuacji klinicznej.

Zobacz też: [Czas doręczenia a godzina wymieniona w treści](12_6_czas_doreczenia_a_czas_w_tresci.md).
