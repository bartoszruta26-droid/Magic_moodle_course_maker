# Moduł 4.12 — Wykluczone okno i wnioski, które pozostają pewne

**Fikcyjna karta dokumentacji laboratoryjnej.** Rozpatrujemy hipotetyczne okno czasu w rejestrze, nie próg kliniczny. Dolny kraniec okna wliczamy, górny wyłączamy. Wszystkie wartości podano w sekundach.

| Dopuszczalny wariant | Dokładne okno | Który z trzech znaczników w nim leży: 15,8 s, 16,0 s, 16,1 s? |
|---|---|---|
| A | [15,8; 15,9) | 15,8 s |
| B | [16,1; 16,2) | 16,1 s |
| C | [16,0; 16,1) | 16,0 s |

## Zadanie

Odzyskany fragment rejestru wyklucza wariant A, ale nie rozstrzyga między B i C. Odpowiedz: czy 15,8 s jeszcze może należeć do okna? Czy 16,0 s już na pewno do niego należy? Jakie dwie cechy okna były pewne zarówno przed wykluczeniem, jak i po nim?

## Klucz

Po odrzuceniu A znacznik 15,8 s jest wykluczony. Znacznik 16,0 s należy do okna tylko w C, a 16,1 s tylko w B: **nie można wliczyć obu jednocześnie**. Przed wykluczeniem i po nim każde dopuszczalne okno ma długość **0,1 s** i zawiera dokładnie **jeden z trzech podanych znaczników**. Pewny licznik nie oznacza, że znamy tożsamość znacznika.

**Ocena odpowiedzi:** wskaż górny wyłączony kraniec C i wyjaśnij, dlaczego zbiór znaczników możliwych w różnych wariantach nie jest listą znaczników w pojedynczym oknie.

Zobacz też: [Oba krańce mają tę samą etykietę](4_12_dwa_zaokraglone_krance_a_wspolny_wariant.md).
