# Moduł 33 — Co rozstrzyga zaokrąglona etykieta zmiany?

**Rok II · Ćwiczenie o dokumentowaniu fikcyjnego pomiaru.**

Dwa ekrany pokazują 20 s oraz 30 s. Jeden stosuje zaokrąglenie do dziesiątek (Z), drugi obcięcie w dół (O). Nie wiadomo, który stosuje którą regułę. W [poprzedniej karcie](modul-33-potwierdzona-regula-bez-identyfikatora-ekranu.md) wyznaczono pełne zbiory różnic: **od +6 do +24 s** dla Z→O i **od −4 do +14 s** dla O→Z.

Pojawia się dodatkowy, niezależny zapis dotyczący dokładnie tej samej pary zdarzeń. Zawiera etykietę obliczoną **po odjęciu** rzeczywistych czasów. Różnica jest całkowita, a zapis zaokrągla ją do najbliższych 10 sekund; w połowie wybiera większą wartość (np. −5 s daje 0 s, a +5 s daje +10 s).

## Zadanie

Rozpatrz osobno etykiety **+20**, **+10**, **0** i **−10 s**. Dla każdej wskaż, czy można ustalić przypisanie ekranów, kierunek zmiany oraz dokładny wynik. Jeżeli żaden model nie pasuje, opisz sprzeczność zamiast wybierać bliższy model.

## Klucz

| Etykieta zmiany | Różnice dające tę etykietę | Z→O po uwzględnieniu etykiety | O→Z po uwzględnieniu etykiety |
|---:|---|---|---|
| +20 s | +15…+24 | +15…+24 | brak |
| +10 s | +5…+14 | +6…+14 | +5…+14 |
| 0 s | −5…+4 | brak | −4…+4 |
| −10 s | −15…−6 | brak | brak |

- **+20 s:** tylko Z→O; wzrost pewny, dokładny wynik nieznany.
- **+10 s:** wzrost pewny, ale oba przypisania możliwe i dokładny wynik nieznany.
- **0 s:** tylko O→Z, lecz możliwe są spadek, brak zmiany i wzrost. Etykieta „0” nie oznacza różnicy równej zero.
- **−10 s:** żaden model nie daje takiej etykiety. Trzeba sprawdzić, czy zapis dotyczy tej samej pary i czy użyto podanych reguł.

**Ocena odpowiedzi:** najpierw odtwórz zbiór różnic zgodnych z etykietą, potem przetnij go z każdym zakresem. Niezależny odczyt zawęża możliwe wartości, ale nie staje się przez to odczytem dokładnym.
