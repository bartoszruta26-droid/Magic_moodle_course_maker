# 5.11. Kontur na obrazie a obszar w obliczeniu

**Cel:** na podstawie maski rozpoznasz, z których pikseli policzono średnią, nawet gdy dwa widoki mają ten sam obrys. Wszystkie liczby pochodzą z fikcyjnych plansz, nie z obrazów pacjentów.

## Teoria

Kontur wskazuje brzeg. Maska obszaru wskazuje wszystkie piksele, które mają wejść do obliczenia. W tym ćwiczeniu jedynka oznacza „uwzględnij piksel”, a zero „pomiń piksel”, nie „dodaj wartość zero”. Średnią liczymy, dzieląc sumę uwzględnionych wartości przez liczbę jedynek.

W module DICOM Overlay Plane osobna nakładka może reprezentować grafikę (`G`) albo obszar zainteresowania (`R`, ROI). W nakładce ROI jedynki wskazują piksele należące do obszaru. Jeżeli nakładka graficzna zaznacza tylko brzeg i dołączono do niej statystyki ROI, odnoszą się one do pikseli pod brzegiem, a nie do jego wnętrza. Sam wygląd obrysu nie wystarcza do ustalenia, jak konkretny program liczył średnią.

## Rozwiązany przykład

Na planszy A osiem pól brzegowych ma wartość 10, a środek ma wartość 42. Pozycje są te same w obu odczytach.

- Maska brzegu: jeden w każdym z ośmiu pól obwodu, zero w środku. Średnia: `80 ÷ 8 = 10`.
- Maska całego kwadratu: dziewięć jedynek. Średnia: `122 ÷ 9 ≈ 13,56`.

Różnica nie wymaga zmiany planszy. To dwa obliczenia na różnych zbiorach pól.

## Samodzielna praktyka

Na planszy B suma wartości ośmiu pól brzegu wynosi 96, a środkowe pole ma wartość 24. Oblicz średnią dla obu masek. Potem uzasadnij, czy sam zrzut ekranu z narysowanym kwadratem i bez danych maski pozwala ustalić, której średniej użyto.

### Odpowiedź i uzasadnienie

Dla brzegu `96 ÷ 8 = 12`. Dla całego kwadratu `(96 + 24) ÷ 9 = 120 ÷ 9 ≈ 13,33`. Obrys na zrzucie nie rozstrzyga, czy środek uwzględniono. W dokumentacji ćwiczenia poproś o maskę, liczbę uwzględnionych pól lub sposób wykonania obliczenia. Liczby z planszy nie są wynikiem klinicznym.

Źródło: [DICOM PS3.3, C.9.2.1.1–C.9.2.1.2: typ nakładki i statystyki ROI](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.9.2.html).
