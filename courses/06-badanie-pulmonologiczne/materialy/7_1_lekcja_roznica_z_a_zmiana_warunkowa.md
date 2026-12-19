# 7.1. Różnica wyników z a zmiana warunkowa

**Cel:** rozróżnić zwykłą różnicę między dwoma wynikami z od wyniku, który uwzględnia zależność między powtórzonymi pomiarami.

## Teoria

Wynik z opisuje położenie pomiaru względem przyjętego rozkładu odniesienia. Proste odejmowanie `z₂ − z₁` opisuje różnicę na tej skali. Pytanie o to, jak drugi odczyt wypada względem tego, czego model oczekuje po pierwszym odczycie, jest inne. Przykład w standardzie ERS/ATS pokazuje dla powtórzonych pomiarów FEV₁ wynik zmiany warunkowej postaci:

`(z₂ − r × z₁) / √(1 − r²)`

Tutaj `r` opisuje zależność między odczytami w modelu. W kartach poniżej jest wartością podaną z góry na potrzeby rachunku. Nie wyznaczamy jej z jednej pary i nie używamy fikcyjnych wartości do oceny rzeczywistych badań. Sam wynik tej formuły nie ustala przyczyny zmiany.

## Rozwiązany przykład

Karta X ma `z₁ = −1,0`, `z₂ = −1,4` i modelowe `r = 0,8`. Prosta różnica wynosi **−0,4**. W wyniku warunkowym licznik to `−1,4 − 0,8 × (−1,0) = −0,6`, a mianownik to `√(1 − 0,64) = 0,6`. Wynik warunkowy wynosi **−1,0**. Obie liczby są poprawne, ale odpowiadają na inne pytania.

## Praktyka samodzielna

| Karta | Pierwszy wynik z | Drugi wynik z | Zależność w modelu r |
|---|---:|---:|---:|
| A | −1,0 | −1,6 | 0,6 |
| B | −1,0 | −1,6 | 0,8 |
| C | −1,0 | −1,6 | nie podano |

1. Oblicz prostą różnicę dla każdej karty.
2. Oblicz wynik warunkowy dla A i B, do dwóch miejsc po przecinku. Dlaczego identyczne odczyty nie dają tej samej wartości?
3. Co można zapisać dla C? Czy z którejkolwiek karty można ustalić rozpoznanie?

## Odpowiedź i uzasadnienie

1. We wszystkich kartach różnica to **−0,6**.
2. A: `(−1,6 + 0,6) / 0,8 = −1,25`. B: `(−1,6 + 0,8) / 0,6 ≈ −1,33`. Zmieniła się zależność `r`, a z nią zarówno modelowe oczekiwanie drugiego odczytu, jak i mianownik.
3. Dla C można podać różnicę **−0,6**, ale nie wynik warunkowy bez właściwej informacji o modelu. Karty są fikcyjne i nie pozwalają ustalić rozpoznania ani zastosować progów klinicznych.

**Źródło metodologiczne:** [Stanojevic i wsp., standard techniczny ERS/ATS interpretacji badań czynnościowych, ramka 2](https://publications.ersnet.org/content/erj/60/1/2101499).
