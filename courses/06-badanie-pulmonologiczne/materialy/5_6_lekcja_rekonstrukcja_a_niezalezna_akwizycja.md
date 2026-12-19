# Lekcja 5.6. Dodatkowy widok TK nie musi oznaczać nowego pomiaru

**Cel:** Na podstawie fikcyjnego spisu obrazów oddzielisz liczbę widoków od liczby udokumentowanych pozyskań danych.

## Teoria

Z jednego zestawu danych TK można przygotować widoki w różnych płaszczyznach. Taka rekonstrukcja wielopłaszczyznowa (MPR) pokazuje dane inaczej, ale sama w sobie nie jest drugim, niezależnym pozyskaniem obrazu. W dokumentacji DICOM obraz pochodny może zawierać odwołania do obrazów źródłowych. Brak takich odwołań nie rozstrzyga pochodzenia widoku: pole może nie być wypełnione. Tak samo nowa nazwa serii lub dodatkowa miniatura nie zastępują odczytu pochodzenia danych.

## Przykład rozwiązany

Fikcyjna karta ma trzy widoki: pierwotny zestaw A oraz widoki czołowy i strzałkowy oznaczone jako utworzone z A. Są więc **trzy widoki i jedno udokumentowane pozyskanie danych**. Obejrzenie tych samych danych z dwóch stron może pomóc zrozumieć ich geometrię, ale nie jest tym samym co potwierdzenie wyniku w drugim pomiarze.

## Ćwiczenie samodzielne

| Karta | Opis techniczny w papierowej dokumentacji |
|---|---|
| A | Pozyskanie R1 |
| B | Widok czołowy utworzony z R1 |
| C | Widok strzałkowy utworzony z R1 |
| D | Osobno udokumentowane pozyskanie R2 |
| E | Widok w dodatkowej serii; nie zapisano pochodzenia |

1. Ile widoków widać w spisie i ile osobnych pozyskań potwierdzono?
2. Które karty dają różne widoki tych samych danych? Czy podobny zarys na B i C liczy się jako dwa niezależne pomiary?
3. Co można napisać o E bez dopisywania brakującej informacji?

## Odpowiedź i uzasadnienie

1. **Pięć kart, dwa udokumentowane pozyskania: R1 i R2**. Nie wiemy, czy nieopisany E dodaje nowe pozyskanie.
2. **A, B i C** wywodzą się z R1. B i C pomagają zobaczyć inny przekrój, ale nie są niezależnymi pomiarami.
3. „Karta E jest widoczna, jednak pochodzenie danych nie jest ustalone na podstawie spisu”. Nie dopisujemy ani „nowy pomiar”, ani „na pewno z R1”.

[Program kursu](../course.md) · [DICOM PS3.3, General Reference Module: obrazy źródłowe i pochodne](https://dicom.nema.org/medical/dicom/2024b/output/chtml/part03/sect_C.12.4.html). Model papierowy, bez obrazów klinicznych lub interpretacji badania.
