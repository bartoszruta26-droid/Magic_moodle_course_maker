# 4.12. Granice informacji a niepewność standardowa w modelu jednostajnym

**Cel:** obliczysz niepewność standardową z dwóch granic, gdy w zadaniu jawnie przyjęto rozkład jednostajny, i rozpoznasz sytuację, w której nie wolno zastosować tego przeliczenia.

## Teoria

Przedział od −a do +a opisuje w modelu granice możliwej wartości względem środka. Jeśli przyjęto model jednostajny, czyli równą gęstość prawdopodobieństwa w całym przedziale, odchylenie standardowe tego rozkładu wynosi a/√3. Ta liczba jest niepewnością standardową rozważanej składowej, a nie połową całego przedziału. Sam zapis granic nie narzuca rozkładu. Jeśli dokument podaje już niepewność standardową, nie należy dzielić jej przez √3 ponownie.

Źródło: [JCGM 100:2008 (GUM), § 4.3.7, równanie 7](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf#page=24).

## Rozwiązany przykład

W fikcyjnym modelu składowa błędu zawiera się między −0,30 a +0,30 jednostki. Przy uzasadnionym w zadaniu modelu jednostajnym połowa szerokości to 0,30, więc niepewność standardowa wynosi 0,30/√3 ≈ 0,17 jednostki. Wartość 0,60 jest pełną szerokością przedziału; podstawienie jej zamiast 0,30 podwoiłoby wynik.

## Zadanie samodzielne

| Fikcyjna karta | Co podano |
|---|---|
| A | Granice −0,60 i +0,60 jednostki, jawnie przyjęty model jednostajny. |
| B | Wartość 0,60 jednostki opisana już jako niepewność standardowa składowej. |
| C | Granice −0,60 i +0,60, brak informacji pozwalających uzasadnić model rozkładu. |

Podaj niepewność standardową tam, gdzie jest określona. Wskaż, o jaką brakującą informację poprosisz dla C. Czy uzyskane wartości są niepewnością całego wyniku?

## Odpowiedź i uzasadnienie

A: 0,60/√3 ≈ 0,35 jednostki. B: pozostaje 0,60 jednostki. C: nie przeliczaj automatycznie; poproś o opis sposobu wyznaczenia granic oraz przyjętego modelu albo wprost o niepewność standardową. Wszystkie liczby dotyczą pojedynczej składowej. Do oceny całego wyniku potrzebny jest jeszcze model łączenia składników.

Przykład jest rachunkowy i nie zawiera danych, progów ani zaleceń klinicznych.
