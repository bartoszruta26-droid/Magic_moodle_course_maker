# 5.11. Lewa krawędź obrazu nie musi być lewą stroną badanego

**Cel:** przypiszesz oznaczenie strony do punktu na papierowym obrazie z udokumentowaną orientacją, a przy braku danych pozostawisz stronę nieustaloną.

## Teoria

„Na lewo” może oznaczać położenie na ekranie albo lewą stronę ciała badanego. To dwie różne informacje. Oznaczenia orientacji obrazu wiążą kierunki siatki obrazu z kierunkami anatomicznymi. DICOM rozróżnia m.in. kierunek wzdłuż wiersza od kierunku wzdłuż kolumny. Kierunek R oznacza w tym kontekście kierunek ku prawej stronie badanego, a nie automatycznie prawą krawędź monitora. Po przekształceniu widoku opis kierunków musi być dostosowany do bieżącej prezentacji. Sam wygląd symetrycznej figury nie ujawnia, czy została odwrócona.

## Rozwiązany przykład

Na dwóch fikcyjnych planszach zaznaczono oś środkową modelu. Kropka na A jest dwa pola na lewo od osi na kartce, przy czym lewa krawędź jest oznaczona **R**, prawa **L**. Na B, będącej wiernym odbiciem prezentacji A wraz z położeniem etykiet, lewa krawędź ma **L**, prawa **R**, a kropka jest dwa pola na prawo od osi. Kropka pozostaje po tej samej, **prawej stronie modelu**, choć zmieniła stronę ekranu.

## Ćwiczenie samodzielne

Narysuj trzy paski po pięć pól i zaznacz środkowe pole. Kropkę w C narysuj w czwartym polu od lewej. Lewą krawędź C oznacz L, prawą R. D jest poziomym odbiciem C: przenieś kropkę wraz z etykietami. Na E umieść kropkę w drugim polu od lewej, ale nie wpisuj etykiet ani informacji, z którego widoku pochodzi E.

1. Zapisz numer pola kropki w D. Po której stronie modelu jest w C i D?
2. Zapisz w notatce to, co rzeczywiście można podać dla E.
3. Jak odnotujesz sytuację, w której etykieta widoku jest sprzeczna z wiarygodnym opisem źródłowym?

## Odpowiedź i uzasadnienie

1. W D kropka jest w **drugim** polu od lewej, bo przy odbiciu pięciu pól pozycja 4 przechodzi w 6 − 4 = 2. W C i D pozostaje po **prawej anatomicznej stronie modelu**. Etykieta R zmienia pozycję na kartce razem z kropką.
2. **Drugie pole od lewej na widoku; strona modelu nieustalona.** Bez oznaczeń nie wolno dopisywać L ani R na podstawie położenia ekranowego.
3. Zapisz sprzeczność i wstrzymaj przypisanie strony do czasu weryfikacji obrazu źródłowego i ustawień prezentacji przez pracownię lub osobę uprawnioną. Nie wybieraj po prostu wygodniejszej wersji.

To papierowe ćwiczenie z czytania orientacji, bez interpretacji obrazów pacjentów.

**Źródło:** [DICOM PS3.3, C.7.6.1.1.1: Patient Orientation](https://dicom.nema.org/medical/Dicom/2024e/output/chtml/part03/sect_C.7.6.html#sect_C.7.6.1.1.1), definicja kierunków wiersza i kolumny.
