# 5.5. MR: schemat akwizycji a liczba obrazów w eksporcie

**Cel:** rozpoznasz, jaką informację daje pole MR Acquisition Type, i czego nie można wywnioskować z liczby obrazów.

## Teoria

W klasycznym module MR DICOM `MR Acquisition Type (0018,0023)` opisuje schemat kodowania danych. `2D` oznacza jeden kierunek kodowania częstotliwości i jeden fazy. `3D` oznacza jeden kierunek częstotliwości i dwa kierunki fazy. To informacja o sposobie pozyskania danych, a nie licznik gotowych obrazów w eksporcie. DICOM oznacza to pole jako typ 2: element ma być obecny, ale może nie mieć wartości, jeśli informacja jest niedostępna. Nie zastępuj pustej wartości domysłem na podstawie liczby obrazów.

## Rozwiązany przykład

W dwóch fikcyjnych eksportach są po 48 obrazów. Pierwszy zapis ma `MR Acquisition Type = 2D`, drugi `3D`. Liczba wyświetlanych obrazów jest taka sama, lecz zapisany schemat akwizycji jest różny. Nie ma sprzeczności: te dwie informacje opisują różne rzeczy.

## Zadanie

W fikcyjnym eksporcie A są 32 obrazy i wpis `3D`. W B są 64 obrazy, lecz element `MR Acquisition Type` nie ma wartości. Co możesz wpisać o liczbie obrazów i kodowaniu w obu eksportach? Czy wolno uznać B za akwizycję 3D tylko dlatego, że ma więcej obrazów?

## Odpowiedź i uzasadnienie

A: **32 obrazy, schemat akwizycji oznaczony jako 3D**. B: **64 obrazy, schemat akwizycji niepodany**. Większa liczba obrazów nie mówi, ile kierunków kodowania fazy użyto, i sama nie dowodzi lepszej jakości obrazu. Ćwiczenie dotyczy opisów fikcyjnych plików, nie ustawień skanera ani rozpoznania.

Źródła: [DICOM PS3.3, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4) i [DICOM PS3.5, elementy typu 2](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/sect_7.4.3.html).
