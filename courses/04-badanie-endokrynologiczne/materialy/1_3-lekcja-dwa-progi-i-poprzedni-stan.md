# 1.3. Dwa progi: ten sam sygnał może dać różną odpowiedź

**Cel:** wyjaśnij, dlaczego w modelu z osobnym progiem włączania i wyłączania trzeba znać poprzedni stan, aby przewidzieć kolejny.

## Teoria

W prostym modelu regulacji przyjmij dwie granice: przy wartości 7 lub większej włącz kartę odpowiedzi; przy wartości 3 lub mniejszej wyłącz ją. Między 3 a 7 zostaw poprzedni stan. Taką zależność od drogi dojścia nazywamy histerezą. Różnica między progami ogranicza przełączanie pod wpływem małych wahań w środku zakresu. To model papierowy do myślenia o regulacji, a nie twierdzenie, że oś hormonalna ma dwa takie progi czy że opisują one wartości kliniczne.

## Przykład rozwiązany

Zacznij z wyłączoną kartą. Sygnały `2 → 5 → 8 → 5 → 2` dają stany `WYŁ → WYŁ → WŁ → WŁ → WYŁ`. Pierwsza piątka nie włącza karty, bo nie osiągnięto 7. Druga jej nie wyłącza, bo karta była już włączona i nie osiągnięto dolnego progu. Pojedyncza wartość 5 nie wystarcza do ustalenia stanu.

## Ćwiczenie samodzielne

Zacznij z **włączoną** kartą. Wpisz stan po każdej liczbie: `6 → 4 → 3 → 6 → 7 → 4`. Porównaj stan przy pierwszej i przy drugiej szóstce. Czy różnica świadczy o uszkodzeniu czujnika? Uzasadnij bez odwoływania się do chorób lub norm laboratoryjnych.

## Odpowiedź i uzasadnienie

Kolejne stany: **WŁ, WŁ, WYŁ, WYŁ, WŁ, WŁ**. Pierwszą szóstkę poprzedza stan włączony, drugą poprzedza wyłączenie po odczycie 3. Różnica jest przewidywana przez regułę, więc w tym modelu nie świadczy o błędzie pomiaru. Nie jest też samym opóźnieniem: jeżeli sygnał pozostanie na 6, żaden z progów nie zostanie osiągnięty bez względu na upływ czasu.

Źródło analogii: [Texas Instruments, Comparator circuit with hysteresis](https://www.ti.com/tool/CIRCUIT060073). Wartości i reguły brzegowe przykładów są umowne.
