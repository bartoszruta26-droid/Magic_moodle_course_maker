# 5.4. Okno wyświetlania TK zmienia jasność, nie wartość HU

[Wróć do rozdziału o tomografii komputerowej](../5_4_tomografia_komputerowa_tk_w_endokrynologii.md)

**Cel:** przewidzisz, jak dwa zakresy wyświetlania zmieniają wygląd tych samych fikcyjnych danych, i odróżnisz jasność na ekranie od liczby w HU.

## Teoria

W poprzedniej lekcji liczba zapisana w pliku była przeliczana na HU. Okno wyświetlania to następny krok: decyduje, jak pokazać wartości na skali jasności. Dwa różne odczyty mogą mieć ten sam odcień, jeśli oba wypadają poza zakresem okna po tej samej stronie. Zmiana okna nie jest ponownym pomiarem. Ani jeden odcień, ani pozorny kontrast w zrzucie ekranu nie wystarczą do odtworzenia wartości źródłowych.

## Przykład rozwiązany

W papierowym modelu ustawiamy jasność od **0 do 100**. Dolnemu krańcowi okna przypisujemy 0, górnemu 100, a pomiędzy nimi jasność rośnie liniowo. Poza krańcami zostaje odpowiednio 0 lub 100. To uproszczona skala ćwiczeniowa, nie ustawienia kliniczne.

Dwie fikcyjne wartości to **70 HU i 90 HU**. W oknie od 0 do 100 otrzymują jasności **70 i 90**. W oknie od 40 do 60 obie trafiają powyżej górnego krańca i dostają jasność **100**. Różnica w danych nadal wynosi **20 HU**; zniknęła tylko z obrazu w tym oknie.

## Ćwiczenie samodzielne

Trzy papierowe pola mają odczyty **25, 40 i 55 HU**. Oblicz jasności dla dwóch okien: A od 10 do 70 oraz B od 30 do 50. Czy liczba odpowiadająca polu 40 HU zmieniła się między obrazami? Czy identyczna jasność tego pola dowodzi, że okna są identyczne?

## Odpowiedź i uzasadnienie

- **Okno A: 25, 50, 75.** Odczyty leżą odpowiednio w ¼, ½ i ¾ zakresu liczącego 60 jednostek.
- **Okno B: 0, 50, 100.** Pierwszy odczyt leży poniżej dolnego krańca, ostatni powyżej górnego, a 40 jest dokładnie w środku.
- Środkowe pole nadal ma **40 HU** i jasność **50** w obu oknach. Jeden punkt wspólny nie oznacza identycznych ustawień: pola 25 i 55 wyglądają inaczej, mimo że ich wartości HU pozostały takie same.

To lekcja o prezentacji fikcyjnych danych. Nie dobiera ustawień do rzeczywistego badania i nie służy do rozpoznawania zmian.

**Źródło:** [DICOM PS3.3, C.11.2, Window Center and Window Width](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.11.2.html).
