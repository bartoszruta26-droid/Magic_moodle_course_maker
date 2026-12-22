# 5.5. Ile klatek zapisano, a ile razy mierzono punkt danych MR?

**Cel:** odróżnij liczbę zapisanych klatek od parametru powtórzeń akwizycji w fikcyjnym obiekcie Enhanced MR.

## Teoria

`Number of Frames (0028,0008)` liczy klatki w wieloklatkowym obiekcie DICOM. Natomiast w makrze Enhanced MR Averages parametr `Number of Averages (0018,0083)` dotyczy danej klatki i oznacza maksymalną liczbę akwizycji punktu w przestrzeni k, czyli w danych używanych do rekonstrukcji obrazu. Maksimum nie oznacza, że każdy punkt zmierzono tyle razy. Gdy w tym makrze pierwszy składnik `Frame Type` to `ORIGINAL`, parametr jest wymagany; dla innych typów może być podany. Ćwiczenie dotyczy wyłącznie tego makra, nie innych modułów MR.

## Rozwiązany przykład

Nagłówek fikcyjnego obiektu podaje 12 klatek. W danych klatki 3 makro podaje `Number of Averages = 4`. W obiekcie zapisano 12 klatek, a dla klatki 3 największa liczba akwizycji punktu wynosi 4. Nie powstaje stąd liczba 48 zapisanych klatek. Nie wynika też, że wszystkie punkty klatki 3 mierzono czterokrotnie.

## Samodzielna praktyka

Fikcyjny wyciąg zawiera fragment danych trzech klatek z obiektu mającego 8 klatek. Dla każdej pokazano odpowiednie makro lub brak wartości w wyciągu.

| Klatka | Pierwszy składnik Frame Type | Number of Averages w wyciągu |
|---:|---|---:|
| 1 | ORIGINAL | 2 |
| 2 | ORIGINAL | Nie podano |
| 3 | DERIVED | Nie podano |

1. Co wiesz o klatce 1 i liczbie zapisanych klatek?
2. Który brak wymaga sprawdzenia w pełnym zapisie ze względu na warunek DICOM? Czy z każdego braku można wnioskować, że punkt rejestrowano tylko raz?
3. Czy można uzupełnić brakującą wartość liczbą 8 z nagłówka obiektu?

### Odpowiedź i uzasadnienie

Obiekt ma 8 klatek. Dla klatki 1 dwa to maksimum liczby pomiarów punktu danych, nie liczba klatek. Dla klatki 2 należy sprawdzić pełny zapis: przy `ORIGINAL` pole jest wymagane w tym makrze. Brak w częściowym wyciągu nie dowodzi jednak braku w oryginalnym obiekcie. Dla klatki 3 sam brak nie narusza przytoczonego warunku. Żadnego braku nie zamieniamy na 1 ani na 8.

Źródła: [DICOM PS3.3, C.8.13.5.10, MR Averages Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.10.html) oraz [C.7.6.6, Multi-frame Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.6.html). Materiał dotyczy fikcyjnych metadanych, bez obrazów, sterowania skanerem i interpretacji klinicznej.
