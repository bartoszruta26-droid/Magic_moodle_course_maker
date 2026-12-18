# Zadanie Moodle · 5.4. Numer obrazu a położenie przekroju

[Spis kursu](../course.md) · Zadanie otwarte · 8 punktów

## Cel i teoria

Ułożysz fikcyjne, równoległe przekroje według położenia zamiast numerów, a przy braku danych zaznaczysz granicę wniosku. Numer obrazu pomaga go wskazać, ale nie jest współrzędną. W DICOM położenie i orientację opisują odpowiednie pola geometrii. W tym modelu orientacja jest wspólna, a położenie podano już jako współrzędną **s** wzdłuż tej samej osi prostopadłej do przekrojów. Ani numer, ani sama współrzędna bez opisu osi nie mówi, która strona rysunku jest bliżej głowy.

## Rozwiązany przykład

Karta X ma numer 2 i s = 18 mm, a karta Y numer 9 i s = 12 mm. W porządku rosnącego s najpierw jest Y, potem X. Ich płaszczyzny leżą 6 mm od siebie (18 − 12). Liczba 9 − 2 = 7 dotyczy numerów kart, nie odległości.

## Zadanie dla uczestnika

Wszystkie podane współrzędne są na tej samej umownej osi. Jej zwrot względem anatomii nie został podany.

| Karta | Numer obrazu | s (mm) |
| --- | ---: | ---: |
| A | 11 | 24 |
| B | 12 | 12 |
| C | 13 | 20 |
| D | 14 | brak |

1. Ułóż karty A–C rosnąco według położenia. Napisz, dlaczego sortowanie według numerów daje inny porządek.
2. Oblicz odległości między sąsiednimi płaszczyznami w tej kolejności. Czy zmierzono jednakowe odstępy?
3. Czy można wskazać miejsce D w porządku przestrzennym? Czy można ustalić, która z A–C jest bliżej głowy? Wskaż osobno brakującą informację do każdej decyzji.
4. Popraw zdanie „12 i 13 to sąsiednie numery, więc odstęp wynosi 1 mm”.

## Klucz z uzasadnieniem

1. **B → C → A**, bo **12 < 20 < 24**. Numery uporządkowałyby karty A → B → C, ale nie kodują położenia na osi.
2. **B–C: 8 mm**, **C–A: 4 mm**. Odstępy w tym zestawie nie są jednakowe. Nie ustalamy z tego grubości przekrojów ani przyczyny różnicy.
3. D nie ma podanej współrzędnej. Dla A–C znamy kolejność na osi s, ale nie wiemy, który zwrot odpowiada kierunkowi ku głowie. To dwie różne luki.
4. „Numery 12 i 13 odsyłają do kart B i C. Ich położenia to 12 oraz 20 mm, więc w tym modelu odstęp wynosi 8 mm.”

## Kryteria oceny

| Kryterium | Punkty |
| --- | ---: |
| Prawidłowa kolejność i rozróżnienie jej od numeracji | 2 |
| Dwa obliczenia oraz stwierdzenie, że odstępy są różne | 2 |
| Dwie odrębne luki i ich konsekwencje | 2 |
| Poprawiony zapis z wyraźnie wskazaną podstawą 8 mm | 2 |

W każdej pozycji 1 punkt za poprawne ustalenie i 1 za uzasadnienie lub drugi element. Nie używa się skanów ani danych pacjentów. Ćwiczenie zakłada równoległe płaszczyzny we wspólnym układzie i nie jest instrukcją sortowania rzeczywistej serii ani interpretacji klinicznej.

Źródła: [DICOM PS3.3, C.7.6.2 Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.2.html) i [AAPM TG 248, rozróżnienie numeracji i geometrii](https://www.aapm.org/pubs/reports/RPT_248.pdf).
