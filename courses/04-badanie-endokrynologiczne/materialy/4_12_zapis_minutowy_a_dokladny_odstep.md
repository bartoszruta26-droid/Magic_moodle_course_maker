# 4.12. Zapis do pełnej minuty a dokładny odstęp

**Cel:** ustalić, czy z widocznych godzin można obliczyć dokładny odstęp. W fikcyjnym modelu zegar zapisuje tylko godziny i minuty, zawsze pomijając sekundy bez zaokrąglania w górę. To ćwiczenie o dokumentacji, nie interpretacja oznaczeń.

| Widoczne godziny | Przykładowy przebieg zgodny z zapisem | Wniosek |
| --- | --- | --- |
| 09:00 → 09:00 | 09:00:10 → 09:00:40 | Ten sam zapis nie dowodzi równoczesności: tu minęło 30 s. |
| 09:00 → 09:01 | 09:00:59 → 09:01:00 albo 09:00:00 → 09:01:59 | Sąsiednie oznaczenia minut mogą odpowiadać odstępom 1 s lub 119 s; nie dowodzą dokładnie 60 s. |
| 09:00 → 09:01, dostępny log z sekundami | Log podaje 09:00:20 → 09:01:20. | Dokładne 60 s można odczytać z logu sekundowego, nie z etykiet minutowych. |

**Klucz (4 pkt):** 1 pkt za każdy przypadek i 1 pkt za zapisanie reguły wyświetlania wymaganej do interpretacji. Jeżeli nie znamy reguły ani dokładniejszego źródła, nie dopisujemy sekund do widocznych etykiet.

**Materiał poprzedzający:** [Kolejność wpisów bez godzin a seria ze znanymi odstępami](4_12_kolejnosc_a_znane_odstepy.md).
