# Lekcja 5.6. Powiększenie obrazu a rozmiar fizyczny na ekranie

**Cel:** Na dwóch fikcyjnych ekranach obliczysz, jak ten sam obraz zajmuje różną szerokość w milimetrach, i wyjaśnisz, kiedy tryb prezentacji określa liczbę pikseli, a kiedy rozmiar fizyczny.

Uzupełnienie [modułu 5.6](../course.md). Pracujemy na pasku z kwadratową siatką, nie na obrazie pacjenta.

## Teoria

DICOM rozróżnia trzy sposoby prezentacji. **MAGNIFY** określa proporcję pikseli wyświetlanych do źródłowych w jednym wymiarze; dla kwadratowych pikseli mnożnik 2 daje po dwa piksele ekranu na każdą oś, czyli cztery na pole jednego piksela źródłowego. **TRUE SIZE** określa fizyczny odstęp na ekranie zgodnie z wartością Presentation Pixel Spacing, o ile ekran odwzorowuje tę skalę prawidłowo. **SCALE TO FIT** dopasowuje obszar do dostępnego okna z zachowaniem proporcji. Nie oznacza stałej liczby milimetrów.

Nie utożsamiaj skali prezentacji z pomiarem w danych źródłowych. Wartość Presentation Pixel Spacing może różnić się od Pixel Spacing obrazu.

## Przykład rozwiązany

Pasek obejmuje **40 odstępów** między środkami pikseli. W MAGNIFY z mnożnikiem 2 odcinek zajmuje 80 odstępów ekranowych. Na ekranie o kroku 0,25 mm to **20 mm**, a przy kroku 0,125 mm **10 mm**. Przy TRUE SIZE i odstępie prezentacji 0,5 mm oczekujemy **20 mm** na obu ekranach: potrzeba odpowiednio 80 i 160 odstępów ekranowych.

## Zrób samodzielnie

Pasek obejmuje 30 odstępów. Ekrany A i B mają kroki odpowiednio 0,2 mm i 0,1 mm.

1. W trybie MAGNIFY z mnożnikiem 3 oblicz szerokość w milimetrach na obu ekranach.
2. Przy TRUE SIZE i odstępie prezentacji 0,4 mm oblicz szerokość oraz liczbę odstępów ekranowych dla A i B.
3. Czy samo ustawienie SCALE TO FIT wystarczy do podania szerokości w milimetrach?

## Odpowiedź i uzasadnienie

1. 30 × 3 = 90 odstępów ekranowych na obu ekranach. Na A to **18 mm**, na B **9 mm**.
2. 30 × 0,4 = **12 mm** na obu ekranach. A potrzebuje **60** odstępów (12 ÷ 0,2), a B **120** (12 ÷ 0,1).
3. **Nie.** Bez dostępnego obszaru, proporcji i fizycznej skali wyświetlacza nie da się ustalić końcowej szerokości. Żaden z przykładów nie pozwala obliczyć wielkości zmiany w rzeczywistym badaniu.

**Źródło:** [DICOM PS3.3, C.10.4: Displayed Area Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.4.html).
