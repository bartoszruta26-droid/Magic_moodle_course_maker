# 12.8. Jeden próg dla testu a wspólny próg dla grupy testów

**Cel:** zastosować zaplanowaną korektę Bonferroniego oraz odróżnić przekroczenie progu statystycznego od ważności wyniku.

## Teoria

Gdy jeden wniosek ma się opierać na dowolnym spośród kilku testów, ocenianie wszystkich osobno przy 0,05 zwiększa ryzyko co najmniej jednego fałszywego alarmu. W prostej korekcie Bonferroniego dzieli się wcześniej ustalony próg dla całej grupy testów przez ich liczbę. W tym ćwiczeniu test przechodzi, gdy jego dokładne `p` jest **mniejsze** od przydzielonego progu. Sama wartość `p` nie mówi, jak duża albo ważna jest różnica.

## Rozwiązany przykład

Plan dwóch testów przewiduje wspólny próg 0,05. Próg na test wynosi 0,025. Dwie wartości 0,018 i 0,037 są mniejsze od 0,05, ale po korekcie przechodzi tylko pierwsza. Drugiej nie należy usunąć z raportu; należy opisać ją jako niespełniającą zaplanowanego kryterium.

## Samodzielne zadanie (8 pkt)

Fikcyjny projekt porównuje dwa materiały do nauki dokumentowania. Przed zebraniem danych zaplanowano cztery równorzędne testy, wspólny próg 0,05 i równy podział metodą Bonferroniego. Wartości są dokładne, a nie zaokrąglonym wydrukiem.

| Test | Kryterium w symulacji | p |
|---|---|---:|
| A | Rozpoznanie brakującej informacji | 0,007 |
| B | Rozróżnienie czasu zapisu i obserwacji | 0,0125 |
| C | Dobór mianownika | 0,032 |
| D | Zrozumienie ograniczenia wyniku | 0,080 |

1. Oblicz próg na test i wskaż, które testy go spełniają. Uzasadnij odpowiedź dla B.
2. Wskaż, które testy przeszłyby przy osobnych progach 0,05. Wyjaśnij, dlaczego nie wolno po zobaczeniu wyników przeliczyć korekty tylko dla dwóch najniższych wartości.
3. Napisz dwa zdania do raportu: wynik według planu i czego sam wynik statystyczny nie pozwala stwierdzić o wartości materiału.

To ćwiczenie rachunkowe na fikcyjnych danych, nie ocena skuteczności klinicznej.

**Źródło metodologiczne:** [FDA, Multiple Endpoints in Clinical Trials, aneks o metodzie Bonferroniego](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials).
