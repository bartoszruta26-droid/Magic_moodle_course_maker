# Moduł 107. Duży obrys nie wystarczy, jeśli jego zmiana jest mało widoczna

**Cel:** sprawdzić w uproszczonej makiecie jednocześnie pole i kontrast wskaźnika fokusu klawiatury.

## Teoria

[WCAG 2.2, kryterium 2.4.13 Focus Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html) jest na poziomie AAA. Dla widocznego wskaźnika klawiatury sprawdza się, czy pole spełniające wymagany kontrast jest co najmniej tak duże jak pole obwodu o grubości 2 pikseli CSS wokół elementu bez fokusu. Kontrast ma wynosić co najmniej 3:1 **między tymi samymi pikselami przed fokusem i po jego uzyskaniu**. Nie wystarczy porównać obrysu z sąsiednim tłem tylko w widoku po uzyskaniu fokusu. Jest to również inne pytanie niż „czy przy przewijaniu inny element zasłania fokus?”.

Ćwiczenie zakłada wskaźnik zaprojektowany przez autora. Kryterium ma wyjątki dla niektórych wskaźników pochodzących z przeglądarki; nie oceniamy ich tutaj.

## Rozwiązany przykład

W makiecie pole odniesienia wynosi 180 px² CSS. Obrys zmienia 220 px², ale na 70 px² kontrast zmiany wynosi tylko 2:1, a na pozostałych 150 px² wynosi 4:1. Do porównania z 180 liczymy 150, nie 220. Wynik nie przechodzi tego sprawdzenia, choć obrys jest duży.

## Samodzielne zadanie

Dla wszystkich wariantów pole odniesienia wynosi **180 px² CSS**. Poniższe obszary są rozłączne. Współczynniki dotyczą tych samych współrzędnych przed fokusem i po nim.

| Wariant | Fragment o wyższym kontraście | Pozostały fragment |
|---|---|---|
| A | 160 px² przy 4:1 | 50 px² przy 2:1 |
| B | 190 px² przy 3:1 | 20 px² przy 1,5:1 |
| C | 150 px² przy 7:1 | 0 px² |

1. Oblicz kwalifikujące się pole w każdym przypadku.
2. Wskaż wariant spełniający oba warunki w tej symulacji.
3. Czy samo podniesienie kontrastu fragmentu C z 7:1 do 8:1 rozwiązuje problem? Podaj konkretną poprawkę.

## Odpowiedź i uzasadnienie

1. **A: 160; B: 190; C: 150 px² CSS.** Fragmenty o zmianie poniżej 3:1 nie zwiększają kwalifikującego się pola.
2. **Tylko B.** Kontrast równy 3:1 już się liczy, a 190 jest nie mniejsze niż 180.
3. **Nie.** C brakuje pola, nie kontrastu. Można rozszerzyć wskaźnik tak, by dodać co najmniej 30 px² CSS o zmianie 3:1 lub większej w warunkach tej makiety, a następnie sprawdzić rzeczywiste widoki fokusu.

To zadanie z interpretacji kryterium, nie wynik audytu konkretnej strony, przeglądarki lub Moodle.
