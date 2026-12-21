# Moduł 5.6. Obraz DICOM: rozmiar komórki nie wyznacza znaku piksela

**Cel:** odczytać całkowitą wartość piksela z liczby użytych bitów i deklaracji znaku, nie z najwyższego bitu całej komórki.

## Teoria

`Bits Allocated` opisuje rozmiar komórki, a `Bits Stored` liczbę bitów zawierających wartość próbki. W bieżącej specyfikacji, dla omawianych danych całkowitych, `High Bit = Bits Stored − 1`. Przy `Pixel Representation = 0` wartość jest bez znaku. Przy `Pixel Representation = 1` używa kodu uzupełnień do dwóch i to `High Bit` pełni rolę bitu znaku. O bitach niewykorzystanych nie zakładamy, że są zerami albo kopią znaku.

Prosty rachunek: odczytaj tylko N zapisanych dolnych bitów jako liczbę u. Dla zapisu ze znakiem, jeśli u ≥ 2^(N−1), odejmij 2^N. Dopiero po tym etapie można zastosować osobne przekształcenie modalności, jeśli przewidziano je dla obrazu.

## Rozwiązany przykład

Komórka ma 16 bitów, ale próbka tylko 12, z `High Bit = 11`. Zapisane komórki `0x0FFF` i `0xAFFF` mają te same dolne 12 bitów: `0xFFF` = 4095. Gdy deklaracja jest bez znaku, oba wyniki to **4095**; ze znakiem oba wyniki to **−1**, bo 4095 − 4096 = −1. Górna cyfra komórki nie zmienia tej próbki.

## Zadanie samodzielne

W drugim syntetycznym pliku komórka ma 16 bitów, `Bits Stored = 10`, `High Bit = 9` i `Pixel Representation = 1`. Odczytaj próbki z komórek `0xF200` i `0xF1FF`. Co by się zmieniło dla deklaracji bez znaku? Czy same liczby przesądzają, że odczyty są w jednostkach HU?

## Odpowiedź i uzasadnienie

Po zachowaniu 10 dolnych bitów mamy odpowiednio **512** i **511**. Bit znaku jest ustawiony dla 512, więc przy zapisie ze znakiem otrzymujemy **−512** i **511**. Bez znaku wyniki wyniosłyby **512** i **511**. Same wartości zapisane nie potwierdzają skali HU: potrzebny jest jeszcze opis właściwego przekształcenia i jednostek w danym obrazie.

Źródło: [DICOM PS3.5, §8.1.1, Pixel Data Encoding](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/chapter_8.html#sect_8.1.1). Komórki są fikcyjnymi liczbami, nie danymi obrazu osoby.
