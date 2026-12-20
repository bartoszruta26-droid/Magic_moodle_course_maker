# 12.4. Dłuższe okno wykrywalności zmienia skład wykrytych przypadków

**Cel:** odróżnij udział przypadków wolno rozwijających się w całej populacji od ich udziału wśród wykrytych w jednej rundzie. **Punktacja:** 8 punktów.

## Teoria i przykład
Jeśli stan rozwija się wolno, może pozostawać wykrywalny bez objawów przez dłuższy czas. Jedna runda przesiewu ma wtedy większą szansę na trafienie w ten okres. Wśród wykrytych może być zatem więcej przypadków wolno rozwijających się niż w całej grupie rzeczywistych przypadków. To nazywamy błędem doboru związanym z długością okna wykrywalności (*length bias*). Nie jest to to samo co liczenie przeżycia od wcześniejszej daty rozpoznania.

Przykład: w fikcyjnej populacji jest 40 przypadków z długim oknem i 40 z krótkim. Runda wykrywa odpowiednio 30 i 10. Udział długiego okna wynosi 40/80 = 50% w całej grupie przypadków, a 30/40 = 75% wśród wykrytych.

## Zadanie
Drugi fikcyjny program ma następujące dane. Klasyfikację przypadków znamy z niezależnego zestawienia użytego tylko w ćwiczeniu.

| Rodzaj przypadku | W całej grupie przypadków | Wykryte w jednej rundzie |
| --- | ---: | ---: |
| Długie okno | 60 | 45 |
| Krótkie okno | 90 | 15 |

1. Oblicz odsetek wykrytych osobno w obu rodzajach przypadków.
2. Oblicz udział długiego okna w całej grupie przypadków oraz wśród wykrytych. Podaj różnicę w punktach procentowych.
3. Oceń twierdzenie: „Większość wykrytych miała długie okno, więc większość wszystkich przypadków też miała długie okno”.
4. Czy te liczby same dowodzą, że runda zmniejszyła umieralność lub że każdy wykryty przypadek z długim oknem był nadrozpoznaniem?

Źródło: [NCI, What Cancer Screening Statistics Really Tell Us, rozdział o length bias](https://www.cancer.gov/about-cancer/screening/research/what-screening-statistics-mean). Dane są fikcyjne; nie są szacunkiem skuteczności rzeczywistego programu.
