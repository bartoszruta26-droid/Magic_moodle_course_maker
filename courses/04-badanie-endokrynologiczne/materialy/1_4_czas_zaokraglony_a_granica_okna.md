# 1.4. Czas zaokrąglony a położenie względem granicy okna

**Cel:** rozpoznać, kiedy etykieta minutowa nie rozstrzyga, do którego przedziału należy znacznik. Fikcyjna karta ma dwa okna: pierwsze kończy się tuż przed 10:15, drugie zaczyna się o 10:15 włącznie. Wyświetlacz zaokrągla do najbliższej minuty, a dokładne pół minuty w górę.

| Rzeczywista godzina w modelu | Widoczna etykieta | Okno według godziny przed zaokrągleniem |
| --- | --- | --- |
| 10:14:45 | 10:15 | Pierwsze. |
| 10:15:00 | 10:15 | Drugie. Granica jest włączona do drugiego okna. |
| 10:15:20 | 10:15 | Drugie. |

**Klucz (4 pkt):** 1 pkt za każdy przypadek i 1 pkt za wniosek: gdy pozostała tylko etykieta 10:15, nie wiadomo, w którym oknie było zdarzenie. Można je przypisać wyłącznie po odzyskaniu dokładniejszego czasu albo jawnie przejść na inną, z góry ustaloną metodę grupowania według etykiet. Nie mieszaj tych metod w jednym zestawieniu.

**Materiał poprzedzający:** [Ta sama jednostka a różna granica czasu](1_4_ta_sama_jednostka_a_granica_okna.md).
