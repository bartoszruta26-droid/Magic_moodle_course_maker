# 5.11. Wartość piksela a indeks palety kolorów

**Cel:** wyznaczysz pozycję w tablicy kolorów DICOM dla wartości wewnątrz i poza zakresem palety.

## Teoria

W prostym obrazie DICOM o interpretacji `PALETTE COLOR` jedna zapisana liczba na piksel wskazuje pozycję w trzech tablicach składowych: czerwonej, zielonej i niebieskiej. Trzy liczby w deskryptorze palety opisują liczbę pozycji, pierwszą wartość odwzorowaną i liczbę bitów na wpis. Pierwszy wpis nie musi odpowiadać wartości piksela 0. Zacznij od odjęcia pierwszej wartości odwzorowanej, licząc pozycje od zera. Jeśli wynik jest ujemny, użyj pierwszej pozycji; jeśli wykracza poza koniec, ostatniej. Dotyczy to zwykłego `PALETTE COLOR` w tym przykładzie, nie uzupełniającej palety, dla której dolna granica ma odrębną regułę.

## Rozwiązany przykład

W fikcyjnej tablicy `(3,10,16)` są trzy pozycje, pierwsza odpowiada wartości 10, a wpis przechowuje 16 bitów. Wartość 11 ma pozycję 1, czyli drugi wpis. Wartość 8 trafi do pierwszego wpisu, a 16 do ostatniego. Różne wartości pikseli mogą więc zostać pokazane tym samym kolorem.

## Zadanie

Druga fikcyjna paleta ma deskryptor `(4,20,16)`. Podaj pozycje liczone od zera dla wartości 18, 20, 21, 23 i 24. Które różne wartości dostaną ten sam kolor z powodu ograniczenia do granic tablicy? Czy taki sam kolor dowodzi równości liczb zapisanych w obrazie?

## Odpowiedź i uzasadnienie

Pozycje to kolejno 0, 0, 1, 3 i 3. W parze 18 i 20 pierwsza wartość jest poniżej zakresu; w parze 23 i 24 druga wartość jest ponad zakresem. Obie pary używają tego samego wpisu w swoich granicach, więc sam podgląd nie dowodzi równości liczb źródłowych. W ramach tego zadania nie przeliczamy wartości na jednostkę kliniczną i nie interpretujemy obrazów pacjentów.

Źródło: [DICOM PS3.3, Palette Color Lookup Table Descriptor](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.3.html#sect_C.7.6.3.1.5).
