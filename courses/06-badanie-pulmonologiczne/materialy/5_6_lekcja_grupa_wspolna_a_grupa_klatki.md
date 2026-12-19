# 5.6 · Dane wspólne obrazu a dane jednej klatki

**Cel:** w uproszczonym zapisie wieloklatkowym DICOM odczytasz, która informacja dotyczy wszystkich klatek, a która tylko wybranej.

## Teoria

Obiekt DICOM może zawierać wiele klatek obrazu. Grupa funkcyjna służy do zapisania razem danych opisujących jeden aspekt obrazu. W module wieloklatkowym grupę wspólną zapisuje się w `Shared Functional Groups Sequence` (5200,9229), a grupy przypisane poszczególnym klatkom w `Per-Frame Functional Groups Sequence` (5200,9230). Pozycja wpisu w drugiej sekwencji odpowiada pozycji klatki w danych obrazu. Tej samej grupy funkcyjnej nie zapisuje się równocześnie jako wspólnej i przypisanej do klatek. Poprzedni wpis nie jest też wartością domyślną dla następnej klatki.

## Rozwiązany przykład

W fikcyjnym obiekcie TK grupa miar piksela jest wspólna i podaje odstępy 0,8 × 0,8 mm. Oddzielne grupy położenia dla klatek 1 i 2 podają odpowiednio (0, 0, 10) i (0, 0, 12) mm. Klatka 2 ma odstępy pikseli 0,8 × 0,8 mm, lecz jej położenie wynosi (0, 0, 12) mm. Zmieniło się położenie, nie odstępy w obrębie obrazu.

## Zadanie

Karta szkoleniowa opisuje trzy klatki. Wspólna grupa miar piksela zawiera **0,6 × 0,9 mm**. W odczytanym fragmencie grup położenia są: klatka 1 **(0, 0, 7)**, klatka 2 **(0, 0, 9)**, klatka 3 **brak zapisu w pokazanym fragmencie**. Podaj odstępy pikseli i dostępne położenie dla klatek 2 i 3. Następnie oceń próbę dopisania *tej samej grupy miar piksela* również do wpisu klatki 3, z wartościami 0,7 × 0,9 mm. Czy należy traktować to jako zwykłe nadpisanie zapisu wspólnego?

## Odpowiedź i uzasadnienie

Klatki 2 i 3 mają wspólne odstępy **0,6 × 0,9 mm**. Położenie klatki 2 to **(0, 0, 9) mm**. Położenia klatki 3 nie da się ustalić na podstawie pokazanego fragmentu: nie należy kopiować klatki 2 ani założyć kolejnego odstępu 2 mm. Dopisanie tej samej grupy miar także w sekwencji poszczególnych klatek narusza regułę modułu; nie jest prawidłowym nadpisaniem. To przykład interpretacji metadanych, nie oceny obrazu klinicznego.

Źródło: [DICOM PS3.3, C.7.6.16: Multi-frame Functional Groups Module](https://dicom.nema.org/medical/dicom/2026c/output/chtml/part03/sect_C.7.6.16.html).
