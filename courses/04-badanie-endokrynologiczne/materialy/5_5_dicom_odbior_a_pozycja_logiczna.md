# 5.5. Kolejność odbioru a numery logiczne klatek

**Cel:** ustalić pozycje logiczne klatek w jednej grupie DICOM bez traktowania kolejności dostawy jako kolejności obrazu.

## Teoria

Obraz wieloklatkowy może zostać podzielony na kilka instancji należących do jednej konkatenacji. `Concatenation UID` identyfikuje grupę, a `Concatenation Frame Offset Number` liczy poprzedzające klatki od zera. W tym ćwiczeniu lokalne klatki liczymy od 1: pozycja logiczna to przesunięcie plus numer lokalny. Kolejność w dzienniku odbioru mówi, który pakiet dotarł wcześniej. Nie zastępuje przesunięcia ani nie mówi, kiedy wykonano obrazowanie.

## Przykład rozwiązany

Jeżeli najpierw nadejdzie instancja z przesunięciem 3 i dwiema klatkami, zajmuje pozycje 4 i 5. Gdy potem nadejdzie część z przesunięciem 0 i trzema klatkami tej samej grupy, zajmuje pozycje 1–3. Obecność wszystkich pięciu pozycji nie zależy od tego, która część przyszła wcześniej. Przed nadejściem drugiej części można opisać jedynie to, co dotąd otrzymano.

## Ćwiczenie samodzielne

Fikcyjna grupa G według niezależnego wykazu ma składać się z 9 klatek. Dziennik odbioru zawiera:

| Kolejność odbioru | Instancja | Grupa | Przesunięcie | Liczba klatek |
|---:|:---|:---|---:|---:|
| 1 | C | G | 6 | 3 |
| 2 | A | G | 0 | 2 |
| 3 | X | H | 2 | 4 |
| 4 | B | G | 2 | 4 |

1. Co dokładnie otrzymano dla G po trzecim zapisie dziennika? Czy X uzupełnia brakujące pozycje G?
2. Zapisz poprawną kolejność instancji i pozycji dla G po czwartym zapisie.
3. Czy z poprawnej kolejności logicznej wynika czas wykonania klatki 3?

## Odpowiedź i uzasadnienie

Po trzecim zapisie dla G są pozycje 1, 2, 7, 8, 9. Pozycje 3–6 nadal nie są dostępne w otrzymanym zestawie G; X należy do H, więc nie uzupełnia G mimo pasującego przesunięcia. Po czwartym zapisie kolejność logiczna to A (1–2), B (3–6), C (7–9). Pokrycie 1–9 jest zgodne z wykazem, ale numer logiczny nie podaje czasu wykonania klatki 3.

Źródło: [DICOM PS3.3, C.7.6.16](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Litery zastępują rzeczywiste identyfikatory; nie używano obrazów medycznych.
