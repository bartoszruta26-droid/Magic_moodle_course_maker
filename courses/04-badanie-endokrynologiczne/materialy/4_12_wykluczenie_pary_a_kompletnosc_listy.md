# Moduł 4.12 — Wykluczenie znanej pary nie potwierdza kompletności listy

**Fikcyjna karta dokumentacji laboratoryjnej.** Okna to **A = [16,0; 16,2)** i **B = [16,1; 16,3)**, w sekundach. Początek wliczamy, koniec wyłączamy. Odzyskana lista wiąże znacznik X z dwiema parami: (A, 16,2 s) albo (B, 16,2 s). Pierwsza para wypada poza oknem; druga do niego należy. Niezależny ślad wyklucza parę (A, 16,2 s) dla X.

| Co wiadomo o liście alternatyw? | Co wolno zapisać po wykluczeniu? |
|---|---|
| Lista jest kompletna i dotyczy właściwego X. | Zostaje (B, 16,2 s). X był w przypisanym oknie. |
| Odzyskano tylko część listy. | Wiemy, że jedyna pozostała **znana** para mieści się w oknie. Nie gwarantujemy przynależności we wszystkich możliwościach. |
| Odzyskano brakującą parę (B, 16,3 s) i potwierdzono kompletność. | W B możliwa jest chwila wewnątrz lub poza oknem. 16,3 s jest wyłączonym końcem. |

**Pytanie.** Czy wykluczenie pierwotnej pary może zostać cofnięte tylko dlatego, że lista okazała się niekompletna?

**Klucz:** nie. Kompletność i poprawne wykluczenie to osobne ustalenia. W ostatnim wariancie nowa para daje drugi wynik, ale nie przywraca wykluczonej pary A. Jest to ćwiczenie o dokumentacji, nie interpretacji klinicznej.

Zobacz też: [Jak oceniać powiązane pary okna i czasu](4_12_powiazane_pary_okna_i_czasu.md).
