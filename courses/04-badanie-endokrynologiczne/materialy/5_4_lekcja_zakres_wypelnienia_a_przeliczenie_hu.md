# 5.4. Zakres wypełnienia rozpoznaj przed przeliczeniem piksela na HU

**Cel:** W obrazie testowym odróżnisz piksele wypełnienia od próbek obrazu, także gdy mają podobne liczby po przeliczeniu.

## Teoria

Pole DICOM `Pixel Padding Value` oznacza zapisaną wartość używaną jako wypełnienie, np. poza użytecznym polem obrazu. Jeśli użyto również `Pixel Padding Range Limit`, oba końce i wszystkie wartości między nimi należą do zakresu wypełnienia. Porównanie dotyczy **liczb zapisanych**, przed przekształceniami. Wypełnienie nie staje się pomiarem fizycznym tylko dlatego, że można do jego kodu zastosować wzór przeliczenia. Z drugiej strony ciemny piksel lub niska liczba po przeliczeniu nie wystarcza do nazwania piksela wypełnieniem.

## Rozwiązany przykład

W fikcyjnym obrazie zakres wypełnienia to 0–10 włącznie, a użyteczne próbki przelicza się jako x − 1000 HU. Dla zapisanych wartości 0, 5, 10, 12 i 1000 pierwsze trzy pozycje są wypełnieniem, 12 oznacza **−988 HU**, a 1000 oznacza **0 HU**. Nie dopisujemy trzech sztucznych liczb do średniej użytecznych próbek.

## Zadanie samodzielne

W drugim obrazie zakres wypełnienia to 30–40 włącznie, a przeliczenie prawidłowych próbek ma postać 2x − 30 HU. Masz zapisane wartości 18, 30, 31, 40 i 41. Które usuniesz przed rachunkiem? Policz wartości pozostałych. Czy prawidłowy wynik pomiaru, który wypadałby liczbowo między 30 i 40 HU, można skreślić na podstawie tego zakresu wypełnienia?

### Odpowiedź i uzasadnienie

Usuwamy z porównania **30, 31 i 40** na skali zapisanej. Pozostałe wartości to **6 i 52 HU**. Nie usuwamy prawidłowej próbki tylko dlatego, że po przeliczeniu jej liczba wypadałaby między 30 i 40 HU. Podany przedział opisuje kody wejściowe tego obrazu, a nie zakres wartości w HU.

Źródło: [DICOM PS3.3, C.7.5: Pixel Padding Value i Pixel Padding Range Limit](https://dicom.nema.org/medical/DICOM/current/output/chtml/part03/sect_C.7.5.html). Przykładowe dane nie pochodzą z badania pacjenta i nie służą do rozpoznania.
