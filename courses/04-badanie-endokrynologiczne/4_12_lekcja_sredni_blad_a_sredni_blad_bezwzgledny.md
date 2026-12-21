# 4.12. Średni błąd równy zero nie oznacza bezbłędnych odczytów

**Cel:** obliczysz średni błąd ze znakiem i średni błąd bezwzględny względem fikcyjnego wzorca oraz uzasadnisz, kiedy oba opisy są przydatne.

## Teoria

W tym ćwiczeniu błąd pojedynczego odczytu to **wskazanie minus wartość odniesienia**. Dodatni znak oznacza odczyt ponad odniesieniem, ujemny poniżej. Średnia błędów ze znakiem zachowuje kierunek przeciętnej różnicy, ale plusy i minusy mogą się skasować. Średnią błędów bezwzględnych obliczasz, najpierw biorąc wartość bezwzględną każdego błędu. Nie jest to wartość bezwzględna końcowej średniej. Obie miary mają w tym zadaniu te same jednostki co odczyt.

## Przykład rozwiązany

Wzorzec ma wartość 50. Urządzenie A pokazuje **52, 48, 52, 48**, więc błędy to **+2, −2, +2, −2**. Średni błąd wynosi **0**, lecz średni błąd bezwzględny wynosi **2**. Urządzenie B cztery razy pokazuje 50; obie jego średnie wynoszą 0. Sama średnia ze znakiem nie rozróżnia tych serii.

## Zadanie samodzielne

W drugim ćwiczeniu wzorzec ma wartość 30. Stanowisko C daje odczyty **27, 31, 31, 31**, a D **31, 31, 31, 31**.

1. Oblicz obie średnie dla C i D.
2. Które stanowisko wykazuje w tej serii dodatnią przeciętną różnicę? Które ma mniejszy średni błąd bezwzględny?
3. Czy odjęcie średniego błędu C od każdego odczytu sprawi, że wszystkie będą równe wzorcowi?

## Odpowiedź i uzasadnienie

C ma błędy **−3, +1, +1, +1**. Średnia ze znakiem to **0**, a bezwzględna **6/4 = 1,5**. D ma cztery błędy **+1**, więc obie jego średnie wynoszą **1**. D ma dodatnią przeciętną różnicę, a jednocześnie w tej próbie mniejszy średni błąd bezwzględny. Odjęcie 0 nie koryguje odczytów C; nie daje też podstaw do wnioskowania o określonej przyczynie różnic. W rzeczywistym raporcie znaczenie ma również odniesienie, jego niepewność i warunki pomiaru. Tu wszystkie dane są umowne, bez wniosków klinicznych.

Źródła: [JCGM VIM, 2.16 — błąd pomiaru](https://jcgm.bipm.org/vim/en/2.16.html), [Hyndman i Athanasopoulos — sposób obliczania MAE](https://otexts.com/fpp2/accuracy.html).
