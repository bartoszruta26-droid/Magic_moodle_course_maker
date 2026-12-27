# 5.8 — Rozrzut pojedynczego zapisu i niepewność średniej 📚

**Samodzielny materiał formujący, nieoceniany.** Powiązanie z lekcją 5.8 „Badania densytometryczne (DXA/DEXA)” wyłącznie w zakresie ogólnej kompetencji rozróżniania zmienności poszczególnych wartości i zmienności średniej. Wszystkie liczby dotyczą papierowego katalogu wymyślonych kart, bez jednostek fizycznych. Nie przedstawiają rzeczywistych pomiarów, nieprawidłowości, obrazów lub danych zdrowotnych. Nie wykonujemy badań, nie ustalamy progów, precyzji urządzeń, zasad kontroli klinicznej ani decyzji o rozpoznaniu lub leczeniu. Ćwiczenie nie dotyczy oceny DXA.

## Cel pracy

Po zakończeniu uczestnik powinien potrafić odróżnić odchylenie standardowe poszczególnych wartości od błędu standardowego średniej w prostym modelu z niezależnymi losowaniami. Potrafi wyjaśnić, dlaczego zmienność poszczególnych wartości nie zmniejsza się automatycznie po zwiększeniu liczby niezależnych obserwacji, mimo że średnia może być opisywana z mniejszym błędem standardowym. Odróżni liczbę niezależnych zapisów od liczby kopii, prześledzi przypadek jednego wpisu, porówna zakres działania stałej poprawki na średnią i rozrzut, a także opisze ograniczenie informacji, której brakuje.

Pracuj na kartce, bez urządzeń pomiarowych i bez faktycznych losowań. Wszystkie potrzebne liczby lub umowne zasady podano w zadaniu. Po zapisaniu odpowiedzi skorzystaj z osobnego klucza. Nie ma punktów ani progu zaliczenia: celem jest poprawienie wyjaśnienia. Jeżeli wolisz wersję tekstową zamiast grafiki, możesz w całości pominąć animację.

## Dwa różne pytania o zmienność

Odchylenie standardowe (SD) opisuje rozrzut wartości wokół średniej. W statystyce dla znanej, skończonej listy, której wszystkie wartości mają równą wagę, można policzyć średnią kwadratów odchyleń od średniej i wyciągnąć z niej pierwiastek. Dla próby używa się zwykle odchylenia standardowego s z mianownikiem n−1 przy obliczaniu wariancji. To dwie odmienne definicje; nie należy ich zamieniać tylko dlatego, że oba wyniki noszą nazwę odchylenia standardowego.

Błąd standardowy średniej (SE) jest odchyleniem standardowym rozkładu średnich z powtarzanych prób. Aby zrozumieć rozróżnienie, wyobraź sobie wiele możliwych, gotowych papierowych listek, z których każda opisuje wynik abstrakcyjnego losowania z tego samego katalogu. Zmienność liczb wewnątrz katalogu nie jest tym samym co zmienność średnich tych listek. Przy modelu niezależnych losowań z jednakowym rozkładem i znanym skończonym odchyleniem standardowym populacji oznaczonym σ, SE średniej z n losowań wynosi σ/√n. Gdy σ nie jest znane, często wykorzystuje się s/√n jako oszacowanie, ale wymaga to odpowiedniej interpretacji i założeń. Nie używamy tej zależności do obliczania dokładności lub niepewności rzeczywistego urządzenia.

Przede wszystkim kopiowanie wartości nie oznacza niezależnego losowania. Wymóg niezależności jest warunkiem modelu, a nie cechą numeru wiersza w tabeli. Jeżeli mamy cztery wartości, z których każdą skopiowano cztery razy, na ekranie będzie szesnaście wierszy, ale nadal istnieją tylko cztery pierwotne wartości. Ponadto SD i SE nie mówią samodzielnie o przesunięciu średniej względem innego katalogu: stałe dodanie tej samej liczby do każdej wartości przesuwa średnią, lecz pozostawia odchylenia od nowej średniej bez zmiany. To obserwacja matematyczna, nie zasada oceny pomiarów.

![Mapa czterech pól: poszczególne liczby, SD, średnie prób, SE](5_8_praktyka_rozrzut_i_srednia.svg)

[Mapa interaktywna H5P](../h5p/5_8_praktyka_rozrzut_i_srednia.h5p) przedstawia cztery odkrywane pola, kolejne etapy, animację i trzy pytania z feedback; tekstowa alternatywa pozwala nie odtwarzać animacji. Nie sprawdzono renderu ani importu Moodle.

```mermaid
flowchart LR
A["Katalog wartości"] --> B["Rozrzut pojedynczych wartości SD"]
A --> C["Model niezależnych prób"]
C --> D["Rozrzut średnich SE"]
```

Alternatywa: najpierw opisujemy zmienność liczb w katalogu (SD), następnie odrębnie model możliwych prób; rozrzut średnich takich prób jest SE. Jedno nie zastępuje drugiego.

## Rozwiązany przykład

W wymyślonym katalogu F zapisano liczby 2, 4, 6, 8, każda ma tę samą wagę. Średnia katalogu to 5. Odchylenia od średniej wynoszą −3, −1, +1, +3; ich kwadraty 9, 1, 1, 9. Średnia kwadratów to 20/4=5, zatem σ=√5, około 2,236. To odchylenie standardowe całego zdefiniowanego katalogu, nie odchylenie próbki.

W modelu czterech niezależnych abstrakcyjnych losowań z tego samego katalogu, z możliwością powtórzenia tej samej karty, błąd standardowy średniej wynosi √5/2, około 1,118. W modelu szesnastu niezależnych losowań wynosi √5/4, około 0,559. Rozrzut pojedynczych wartości w katalogu nadal wynosi √5. Nie możemy powiedzieć, że każdy zapis nagle ma mniej zmienną wartość. Można jedynie sformułować stwierdzenie o rozkładzie średnich przy spełnieniu określonej umowy. Gdyby szesnaście wierszy powstało poprzez kopiowanie czterech wcześniejszych, nie uzasadniałoby to zastosowania n=16 w tej interpretacji.

## Stacje praktyczne

### Stacja 1. Katalog i średnia

Katalog A zawiera cztery równoważne karty o liczbach 1, 3, 5, 7. Wszystkie liczby mają jednakową wagę. Oblicz średnią katalogu, odchylenia każdej wartości od średniej, kwadraty odchyleń i odchylenie standardowe całego katalogu. Następnie oblicz SE średniej przy założeniu czterech oraz dziewięciu niezależnych losowań z tego katalogu.

Zestaw wyniki w dwóch wierszach: pierwszy opisuje katalog, drugi opisuje model prób. Wytłumacz, dlaczego wzrost n nie spowodował zmiany σ. Narysuj po jednym prostym prostokącie pod każdym wierszem i napisz w nim, o jakiej wielkości mówi zapis, zamiast używać niejasnego nagłówka „dokładność”. Nie przeprowadzaj rzeczywistych losowań.

### Stacja 2. Ta sama średnia, inne SD

Katalogi B i C po cztery karty mają odpowiednio liczby (2,2,6,6) oraz (0,0,8,8). W obu każda karta jest równie prawdopodobna w hipotetycznym modelu losowania. Autor raportu zauważył, że obie średnie są takie same, i ogłosił, że obie średnie prób powinny mieć taki sam błąd standardowy, gdy n jest równe cztery.

Sprawdź średnie katalogów, σ oraz SE przy n=4. Wskaż, co się zgadza, a co wymaga zmiany. Następnie znajdź hipotetyczną liczbę niezależnych losowań w katalogu C, przy której SE będzie równe SE katalogu B przy n=4. Wyjaśnij wynik bez stwierdzania, że zmienił się rozrzut pojedynczych wartości. 

### Stacja 3. Próba i całość

Autor opisuje listę P z liczbami 2,4,6 jako trzy niezależne wyniki z nieznanego papierowego katalogu. Inny autor przedstawia identyczną listę Q, ale wyraźnie mówi, że Q jest całym równoważnie ważonym katalogiem. 

Oblicz średnią obu list. Dla P oblicz s z mianownikiem dwa, a dla Q σ z mianownikiem trzy. Oszacuj SE P w przyjętym modelu niezależnych losowań. Oblicz SE hipotetycznej średniej z trzech niezależnych losowań z Q. Zapisz, dlaczego mimo identycznych liczb odpowiedzi się różnią. Nie stosuj żadnych progów ani przedziałów ufności do innych danych.

### Stacja 4. Kopia a niezależna karta

Tabela D ma cztery pierwotne wartości 3, 5, 7, 9. Wersja D2 kopiuje każdą z nich cztery razy; nie było nowych losowań. Wersja D3 przedstawia szesnaście opisów zadanych jako niezależne losowania z katalogu, którego odchylenie standardowe wynosi w modelu 3. 

Porównaj liczebność wierszy i niezależnych pierwotnych zapisów D, D2 oraz D3. Wyjaśnij, dlaczego czterokrotne zduplikowanie każdej wartości nie zmieniło średniej. Oblicz hipotetyczny SE dla czterech niezależnych losowań ze znanego katalogu o σ=3 i dla szesnastu takich losowań. Wskaż, którego wyniku nie wolno przypisać do D2 tylko na podstawie liczby wierszy. Uzasadnij to, odwołując się do pochodzenia tabeli, a nie do wyglądu liczb.

### Stacja 5. Przesunięcie środka

Katalog E ma cztery liczby 2,4,4,6. Katalog F ma 12,14,14,16. Każda wartość F powstała przez dodanie dziesięciu do odpowiadającej wartości E, przy identycznej wadze. W obu przypadkach rozważamy hipotetyczne średnie z czterech niezależnych losowań.

Oblicz średnie i odchylenia od średniej, σ oraz SE. Wskaż, które miary są równe, a które różne. Przygotuj własny katalog E* przesunięty względem E o inną stałą liczbę. Udowodnij, że odchylenia od nowej średniej pozostają takie same. Wyjaśnij, dlaczego równość SE nie oznacza równości samych średnich katalogów.

### Stacja 6. Raport z brakującym założeniem

Arkusz G deklaruje średnią 10 i s=4 z szesnastu wierszy. Nie ma informacji, czy wiersze pochodzą z niezależnych losowań, czy zawierają kopie. Arkusz H podaje średnią 10, s=4 oraz cztery niezależne losowania. Arkusz J podaje jedną wartość 10 i żadnych innych danych. 

Ustal, co jest jawnie zadane, jakie oszacowanie SE można obliczyć warunkowo w modelu niezależnych losowań, a czego nie można ustalić. Dla G przygotuj dwie alternatywy opisujące źródło wierszy: niezależne losowania i kopie. Wyjaśnij, dlaczego wielkość s dla J nie może zostać obliczona w zwykłej definicji próbki z mianownikiem n−1. Przygotuj trzyzdaniowy raport odróżniający SD, SE i brak informacji. Nie nazywaj któregokolwiek wyniku klinicznym wskaźnikiem.

## Źródła i materiały uzupełniające

- Penn State, [STAT 500, Sampling Distributions](https://online.stat.psu.edu/stat500/Lesson04), USA, EN; definicja rozkładu statystyki i SE.
- Penn State, [STAT 200, Describing Data](https://online.stat.psu.edu/stat200/Lesson02), USA, EN; odchylenie standardowe próby.
- [Standard error of the mean](https://www.youtube.com/watch?v=J1twbrHel3o), Khan Academy, USA, opis EN, 2010 według indeksu.
- [Standard Error of the Mean: Concept and Formula](https://www.youtube.com/watch?v=-Xz89dB_Hco), MarinStatsLectures, 2018 według indeksu, Kanada, materiały wspierające kursy UBC, opis EN.
- [Estadística descriptiva de una variable (segunda parte)](https://www.youtube.com/watch?v=yBzeTd_ImPc), Alejandro Mira Agudelo, Universidad de Antioquia, Kolumbia, ES, 07.05.2022.

Metadane sprawdzono 27.12.2026. Nie odtwarzano materiałów, nie potwierdzono licencji do kopiowania ani dostępności regionalnej; linki służą wyłącznie do nauki pojęć statystycznych. Wszystkie grafiki w pakiecie autorskie.
