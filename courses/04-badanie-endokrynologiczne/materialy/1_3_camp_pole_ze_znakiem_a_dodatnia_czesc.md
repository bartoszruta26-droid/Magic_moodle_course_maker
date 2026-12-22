# 1.3. Bilans odchyleń a pole ponad poziomem wyjściowym

**Cel:** Policz dwa różne podsumowania fikcyjnego sygnału cAMP i wyjaśnij, dlaczego mogą inaczej uporządkować przebiegi.

## Teoria
Najpierw odejmujemy poziom wyjściowy od każdej wartości sygnału. **Pole ze znakiem** odejmuje powierzchnię poniżej linii zera od powierzchni powyżej niej. **Pole dodatnie** uwzględnia wyłącznie część ponad zerem. Nie jest ono sumą wartości bezwzględnych. Jeśli łączymy próbki odcinkami prostymi, odcinek przecinający zero dzielimy w miejscu przecięcia.

## Przykład rozwiązany
W chwilach 0, 1 i 2 min odchylenia A to +2, −2, +2, a B to +1, +1, +1. A przecina zero w 0,5 i 1,5 min. Dwa dodatnie trójkąty mają łącznie pole 1; dwa ujemne też mają łącznie powierzchnię 1. Bilans A to 0, pole dodatnie to 1. B przez 2 min pozostaje na +1, więc oba podsumowania dają 2 jednostki sygnału razy minuty. Zerowy bilans A nie oznacza braku odchyleń.

## Ćwiczenie samodzielne
Na tej samej osi czasu fikcyjny przebieg X ma odchylenia +4, −2, 0, a Y: 0, +1, 0. Połącz punkty odcinkami prostymi. Dla X wskaż, w której chwili pierwszy odcinek przecina zero. Oblicz pole dodatnie i bilans obu przebiegów, a następnie porównaj kolejności.

## Odpowiedź i uzasadnienie
- **X:** odcinek od +4 do −2 przecina zero po 2/3 min. Dodatni trójkąt ma pole 4/3. Części poniżej zera mają powierzchnie 1/3 i 1, więc bilans jest równy 0.
- **Y:** dwa dodatnie trójkąty po 1/2 dają pole dodatnie 1 i bilans 1.
- **Wniosek:** X ma większe pole ponad poziomem wyjściowym, ale Y ma większy bilans. Wybór miary zależy od tego, czy odchylenia poniżej poziomu wyjściowego mają kompensować odchylenia powyżej niego.

Tło matematyczne: [OpenStax, The Definite Integral](https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral). To model liczbowy, nie rzeczywisty zapis komórkowy ani kryterium kliniczne.
