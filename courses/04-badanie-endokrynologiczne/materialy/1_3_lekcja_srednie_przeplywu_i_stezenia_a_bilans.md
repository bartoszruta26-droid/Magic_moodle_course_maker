# 1.3. Najpierw połącz przepływ z różnicą stężeń z tego samego czasu

**Cel:** obliczyć transport netto w dwóch kolejnych okresach i wyjaśnić, dlaczego przemnożenie oddzielnych średnich może dać inny wynik.

## Teoria

W prostym bilansie wejścia i wyjścia przy takim samym przepływie przez oba przekroje obliczamy dla danego okresu strumień netto **J = Q·(Cᵢₙ − Cₒᵤₜ)**. Jeśli przepływ Q podano w l/min, a różnicę stężeń w jednostkach/l, wynik jest w jednostkach/min. Dodatni znak oznacza, że w danym okresie więcej ilości wpłynęło, niż wypłynęło; nie rozstrzyga, czy różnica została zużyta, czy została w badanym obszarze.

Jeżeli Q i różnica stężeń zmieniają się w czasie, najpierw łączymy wartości z tego samego okresu. Dla całkowitej ilości mnożymy każdy strumień przez czas jego trwania i sumujemy. Oddzielne uśrednianie Q i różnic stężeń usuwa informację o tym, kiedy duży przepływ wystąpił razem z dużą lub małą różnicą.

## Rozwiązany przykład

W dwóch kolejnych minutach fikcyjnego modelu Q wynosi 2, a potem 6 l/min. Odpowiadające różnice stężeń wynoszą 3, a potem 1 jednostkę/l. Strumienie to **2 × 3 = 6** i **6 × 1 = 6** jednostek/min. Łącznie przez 2 minuty daje to **12 jednostek**. Iloczyn oddzielnych średnich, 4 × 2 = 8 jednostek/min, szacowałby **16 jednostek**, bo zgubił parowanie okresów.

## Zadanie samodzielne

W dwóch jednominutowych okresach Q wynosi kolejno 2 i 6 l/min. W zapisie A różnice stężeń wynoszą odpowiednio 1 i 3 jednostki/l. W zapisie B wynoszą 3 i 1 jednostkę/l.

1. Oblicz strumienie i ilość netto w obu zapisach.
2. Ile wynosi wynik po użyciu samych średnich w każdym zapisie? Dlaczego jest identyczny mimo różnicy poprawnie obliczonych bilansów?
3. Czy z pomiaru różnic bez znaczników czasu można ustalić, który bilans jest właściwy? Czy poprawny bilans dowodzi zużycia substancji w tkance?

### Odpowiedź i uzasadnienie

1. **A: 2 i 18 jednostek/min, razem 20 jednostek. B: 6 i 6 jednostek/min, razem 12 jednostek.**
2. Oba osobne zestawy średnich dają 4 l/min i 2 jednostki/l, więc skrót daje **16 jednostek** w każdym zapisie. W A największe wartości tworzą parę, w B nie.
3. **Nie i nie.** Bez przypisania różnic do czasu nie znamy par Q–ΔC. Nawet przy znanych parach wniosek dotyczy transportu netto między wejściem i wyjściem. Do rozdzielenia zużycia i gromadzenia potrzebne są inne dane o bilansie.

[Źródło zastosowania pomiarów przepływu i różnic tętniczo-żylnych: Jang i wsp., Cell Metabolism](https://www.sciencedirect.com/science/article/pii/S1550413119303055). Liczby i układ są fikcyjne; nie jest to sposób diagnozowania ani zalecenie pomiaru u osoby.
