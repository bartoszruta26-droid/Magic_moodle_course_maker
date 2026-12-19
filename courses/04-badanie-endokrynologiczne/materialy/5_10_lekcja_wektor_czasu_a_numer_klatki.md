# 5.10. Numer klatki a czas przy zmiennych odstępach

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Pierwsza klatka a kolejność sygnału](5_10_lekcja_pierwsza_klatka_a_kolejnosc_sygnalu.md).

## Cel

Po lekcji odtworzysz czasy względem pierwszej klatki z wektora odstępów i pokażesz, dlaczego równa różnica numerów klatek nie oznacza równego odstępu czasu.

## Teoria

Numer klatki wskazuje miejsce w sekwencji. W module Cine DICOM pole **Frame Time Vector** (0018,1065) zawiera odstępy w milisekundach od poprzedniej klatki do bieżącej; pierwszy wpis ma wartość zero, bo pierwsza klatka nie ma poprzedniczki. Gdy **Frame Increment Pointer** wskazuje to pole, dodajemy kolejno odstępy. Wynik w ćwiczeniu odnosi się do **pierwszej klatki**, nie do godziny zegarowej, początku badania ani podania znacznika. Zalecana szybkość wyświetlania nie zastępuje wektora czasów pozyskania.

## Przykład rozwiązany

Fikcyjna sekwencja ma wektor **[0, 40, 100, 40] ms**. Czasy względem pierwszej klatki to **0, 40, 140, 180 ms**. Od klatki 1 do 3 mija **140 ms**, a od 2 do 4 mija **180 − 40 = 140 ms**. Inny układ odstępów może dać inne sumy mimo tej samej różnicy numerów: od 2 do 3 w tej sekwencji mija **100 ms**, od 3 do 4 tylko **40 ms**.

## Praktyka samodzielna

Dwie fikcyjne sekwencje po cztery klatki mają następujące wektory:

- A: **[0, 30, 70, 30] ms**,
- B: **[0, 40, 40, 50] ms**.

1. Oblicz względny czas każdej klatki obu zapisów.
2. W obu zapisach zaznaczony symbol pojawia się po raz pierwszy na trzeciej klatce. Czy czas tego odczytu jest identyczny? Czy identyczny jest czas czwartej klatki?
3. Trzecia karta podaje tylko zalecane odtwarzanie **25 klatek/s**, bez metadanych odstępów pozyskania. Czy można z tego potwierdzić, że trzecia klatka została pozyskana 80 ms po pierwszej?

## Odpowiedzi z uzasadnieniem

1. **A:** 0, 30, 100, 130 ms. **B:** 0, 40, 80, 130 ms.
2. Nie dla trzeciej: **100 ms** wobec **80 ms**, różnica **20 ms**. Tak dla czwartej: obie sumy dają **130 ms**. Zbieżność końca sekwencji nie oznacza zbieżności każdej klatki po drodze.
3. **Nie.** 25 klatek/s odpowiada 40 ms między wyświetlanymi klatkami przy równym odtwarzaniu, ale nie dokumentuje czasu pozyskania. W karcie C tego czasu nie ustalono.

Źródło: [DICOM PS3.3, C.7.6.5: Cine Module i Frame Time Vector](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.5.html). Przykładowe sekwencje są fikcyjne, bez obrazów klinicznych lub interpretacji badania.
