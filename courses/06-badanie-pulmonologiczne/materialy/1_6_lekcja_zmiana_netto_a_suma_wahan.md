# 1.6. Sygnał w symulacji: zmiana netto a suma wahań

**Cel:** obliczysz różnicę między końcem a początkiem zapisu oraz sumę wszystkich zaobserwowanych zmian bez znaku.

## Teoria

Zmiana netto to ostatni odczyt minus pierwszy. Suma bezwzględnych zmian to suma wartości bezwzględnych różnic między kolejnymi odczytami. W zmianie netto wzrost może skasować wcześniejszy spadek, w sumie bezwzględnej oba się dodają. Suma dotyczy tylko zarejestrowanych próbek. Porównując dwa takie wyniki, uwzględnij okno czasu i sposób próbkowania: na podstawie rzadkiego zapisu nie można ustalić, ile wahań zaszło między próbkami.

## Rozwiązany przykład

Fikcyjny przebieg ma kolejno 10, 14, 11 i 10 j.u. Zmiana netto: **10 − 10 = 0 j.u.** Suma bezwzględnych zmian: **4 + 3 + 1 = 8 j.u.** Powrót do wartości początkowej nie oznacza, że przebieg był płaski.

## Zadanie

Porównaj zapis A (8, 12, 8, 10 j.u.) i zapis B (8, 9, 10, 10 j.u.) z tego samego fikcyjnego okna czasu i o tych samych chwilach próbkowania. Oblicz zmianę netto i sumę bezwzględnych zmian dla obu. Co można powiedzieć o sumie wahań, jeśli z A zachowano jedynie pierwszą i ostatnią próbkę?

## Odpowiedź i uzasadnienie

Oba zapisy mają **+2 j.u. netto**. W A suma wynosi **4 + 4 + 2 = 10 j.u.**, w B **1 + 1 + 0 = 2 j.u.** Po pozostawieniu wyłącznie krańców w A zaobserwowana suma spada do **2 j.u.**, bo nie widać wcześniejszego wzrostu i spadku. To ćwiczenie rachunkowe na fikcyjnych danych, a nie wskaźnik diagnostyczny.
