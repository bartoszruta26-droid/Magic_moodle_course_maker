# 5.3. Jeden obraz USG, dwa układy współrzędnych

**Cel:** przeliczyć współrzędne punktu w fikcyjnym regionie dopplerowskim bez mylenia początku regionu z początkiem całego obrazu.

## Teoria

Obraz USG może zawierać osobne kalibracje dla regionów. W obrazie tkanek pozioma oś może opisywać odległość, a w widmie Dopplera czas. DICOM zapisuje położenie początku regionu w pikselach całego obrazu. Współrzędne piksela odniesienia są natomiast przesunięciem od początku regionu i mogą być ujemne. Po znalezieniu piksela odniesienia w całym obrazie różnicę położeń mnożymy przez właściwy przyrost fizyczny i dodajemy wartość fizyczną przypisaną odniesieniu. [DICOM PS3.3, C.8.5.5](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.5.5.html), zwłaszcza §§1.14–1.17.

## Rozwiązany przykład

W statycznym fragmencie wykresu bez zawijania region zaczyna się przy x = 70 w całym obrazie. Względny piksel odniesienia ma x = 10, więc jego położenie w obrazie to 80. Przypisano mu 1,0 s względem początku zapisu, a przyrost osi wynosi +0,02 s/piksel. Punkt o x = 90 leży 10 pikseli dalej: 1,0 + 10 × 0,02 = **1,20 s względem zapisu**, nie o 1:00 na zegarze.

## Zadanie samodzielne

Papierowa makieta ma region widma z początkiem **(120,40)** w całym obrazie oraz piksel odniesienia **(−10,50)** względem tego regionu. Wartości odniesienia to **3,0 s** na osi X i **0 cm/s** na osi Y. Przyrosty wynoszą **+0,01 s/piksel** oraz **−0,5 (cm/s)/piksel**; w obrazie wiersze rosną w dół. Oba punkty A = (150,80) i B = (170,96) leżą w kalibrowanej części widma bez nieciągłości.

1. Podaj położenie piksela odniesienia w całym obrazie, nawet jeśli wypadnie poza regionem.
2. Oblicz pary (czas względny, wartość na osi prędkości) dla A i B.
3. W sąsiednim regionie tkankowym poziomy przyrost wynosi 0,04 cm/piksel. Co oznacza tam odstęp poziomy 20 pikseli? Co oznacza ten sam odstęp między A i B w widmie?

## Odpowiedź i uzasadnienie

1. **(110,90)**, bo (120−10, 40+50). Nie dodajemy przesunięcia do początku całego obrazu wprost, z pominięciem początku regionu.
2. **A: 3,40 s i +5 cm/s** (wiersz 10 powyżej odniesienia). **B: 3,60 s i −3 cm/s** (wiersz 6 poniżej). Ujemny przyrost osi Y zmienia znak przy ruchu w dół.
3. W regionie tkanki to **0,8 cm** w poziomie, w widmie to **0,20 s**. Wzrokowy odstęp w pikselach jest ten sam, ale osie opisują różne wielkości.

Makieta służy wyłącznie czytaniu metadanych. Nie wnioskujemy o rzeczywistym kierunku anatomicznym przepływu ani nie przeliczamy czasu przez nieciągłość wykresu.
