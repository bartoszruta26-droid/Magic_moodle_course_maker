# 5.5. Lekcja: odstęp między klatkami a czas zbierania danych

**Cel:** odróżnić chwilę rozpoczęcia klatki od czasu zbierania danych tej klatki i od pola opisującego cały wieloklatkowy obraz.

## Teoria

W module DICOM Cine pole **Frame Time** (0018,1063) podaje nominalny odstęp w milisekundach. Gdy **Frame Increment Pointer** wskazuje to pole, początek klatki n wypada w chwili **Frame Delay + (n − 1) × Frame Time**, mierzonej względem Content Time. **Actual Frame Duration** (0018,1242) opisuje czas pozyskiwania danych pojedynczej klatki, również w milisekundach. **Effective Duration** (0018,0072) mówi o czasie faktycznego pozyskiwania danych dla całego obrazu wieloklatkowego i jest wyrażone w sekundach. Dwa ostatnie pola są opcjonalne: ich brak nie oznacza zera. Same odstępy między początkami nie mówią, przez jaką część tych odstępów zbierano dane.

## Przykład rozwiązany

Fikcyjna karta ma pięć klatek, Frame Delay 0 ms, Frame Time 50 ms, Actual Frame Duration 10 ms i Effective Duration 0,050 s. Początki pierwszej i piątej klatki są od siebie oddalone o 4 × 50 = **200 ms**. Pozyskiwanie danych jednej klatki trwa **10 ms**, a w całym obrazie według zapisanego pola **50 ms**. Ta ostatnia liczba akurat jest równa jednemu odstępowi między klatkami, ale opisuje co innego.

## Zadanie do samodzielnego wykonania

Karta B ma cztery klatki, Frame Delay 20 ms i Frame Time 40 ms, wskazany przez Frame Increment Pointer. Actual Frame Duration wpisano jako 6 ms. Pola Effective Duration nie zapisano.

1. Oblicz początek czwartej klatki względem Content Time i odstęp od początku pierwszej klatki.
2. Ile trwa pozyskiwanie danych pojedynczej klatki według karty?
3. Czy w przepisanym opisie można podać 0 s lub 0,120 s jako odczyt Effective Duration?

## Odpowiedź i uzasadnienie

1. **140 ms** od Content Time (20 + 3 × 40) i **120 ms** od początku pierwszej klatki.
2. **6 ms**. Nominalne 40 ms to odstęp, a nie czas pozyskiwania klatki.
3. **Nie.** Tego pola nie zapisano. 0,120 s oznacza w tym przykładzie odstęp od początku pierwszej do początku ostatniej klatki, nie odczyt czasu pozyskiwania całego obrazu.

Źródło: [DICOM PS3.3, moduł Cine, C.7.6.5](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.5.html). Przykłady to wymyślone metadane; nie służą do wyznaczania ekspozycji ani interpretacji wyniku badania.
