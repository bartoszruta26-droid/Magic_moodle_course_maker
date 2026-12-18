# 5.3 · Doppler impulsowy: zawinięcie widma a kierunek przepływu

[Rozdział 5.3](../5_3_dopplerowskie_badania_przeplywu_krwi.md) · 15 minut · Model na papierze, bez aparatu i bez danych pacjentów.

**Cel:** wyjaśnić, jak próbki dwóch różnych częstotliwości mogą dać ten sam zapis i dlaczego znak na wykresie nie zawsze dowodzi zmiany kierunku.

## Teoria

Doppler impulsowy próbuje sygnał w odstępach wyznaczonych przez częstotliwość powtarzania impulsów (PRF). W symetrycznym modelu granica Nyquista to połowa PRF. Gdy przesunięcie częstotliwości wychodzi poza pokazywany zakres, może zostać przedstawione po przeciwnej stronie linii zera. To **aliasing**, czyli niejednoznaczność wskutek próbkowania. Nie oznacza automatycznie, że ruch się odwrócił.

Wyobraź sobie wskazówkę, na którą patrzysz tylko raz na sekundę. Dwa ruchy, z których jeden wykonuje o jeden pełny obrót więcej w każdej sekundzie, przy takich spojrzeniach mają tę samą pozycję. Tak samo w modelu częstotliwości różniące się o całkowitą wielokrotność PRF nie dają rozróżnialnej sekwencji próbek.

## Rozwiązany przykład

Na kartce PRF = 8 umownych impulsów na jednostkę czasu. Model pokazuje przedział od −4 włącznie do +4 bez końca górnego. Gdy liczba jest poza przedziałem, dodaj lub odejmij 8, aż się w nim znajdzie.

- Sygnał **+5** wyświetla się jako **−3**, bo 5 − 8 = −3.
- Sygnał **−3** także wyświetla się jako **−3**, bo już mieści się w przedziale.

Z samego zapisu −3 nie da się ustalić, który z tych dwóch sygnałów podano. W przykładzie znak zmienił się na wykresie dla +5, ale nie zmienił się znak sygnału wejściowego.

## Zadanie samodzielne

Zmień PRF modelu na **10**. Przedział pokazywany wynosi teraz od −5 włącznie do +5 bez końca górnego.

1. Co pokaże model dla **+6**, **−4**, **−7** i **+3**? Dla wartości poza przedziałem zapisz obliczenie.
2. Dla zapisu **+3** podaj dwie zgodne wartości wejściowe o przeciwnych znakach.
3. Na fikcyjnej karcie zapisano: „Widmo zawija się na granicy skali. Przepływ na pewno się odwrócił”. Popraw to zdanie, zachowując obserwację i ograniczenie.

## Odpowiedź i uzasadnienie

1. +6 − 10 = **−4**; −4 → **−4**; −7 + 10 = **+3**; +3 → **+3**.
2. **+3** i **−7**. Różnią się dokładnie o 10, więc w tym modelu mają taki sam zapis.
3. „Widmo zawija się na granicy skali. Z tego fragmentu nie da się wiarygodnie ustalić kierunku.” Rejestr odwrócenia wizualnego nie jest dowodem zmiany kierunku ruchu. Rzeczywiste obrazy interpretuje wykwalifikowany specjalista w kontekście całego badania.

Źródła: [WHO, *Manual of Diagnostic Ultrasound*, t. 1: próbkowanie w Dopplerze](https://iris.who.int/bitstream/handle/10665/43881/9789241547451_eng.pdf?sequence=1#page=25) i [American Society of Echocardiography, wytyczne 2026: aliasing widma](https://www.asecho.org/wp-content/uploads/2026/05/PIIS0894731726000386.pdf#page=16). Liczby w lekcji są umowne i nie są nastawami aparatu.
