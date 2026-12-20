# 1.6. Opóźnienie transportu próbki a czas narastania sygnału

**Cel:** rozróżnisz, kiedy sygnał analizatora zaczyna się zmieniać i jak szybko zmienia się potem. Wyjaśnisz, dlaczego samo przesunięcie wykresu nie przywraca ostrości krótkim zmianom.

## Teoria

W układzie pobierającym gaz przez przewód próbka dociera do analizatora po pewnym czasie. W uproszczonym modelu **opóźnienie transportu** przesuwa początek zmiany sygnału. Analizator po dotarciu próbki nie musi od razu pokazać nowego poziomu. **Czas narastania** opisuje szybkość przejścia, na przykład od 10% do 90% skoku. Samo przesunięcie zapisu w czasie nie skraca tego przejścia. W prawdziwym urządzeniu także mieszanie próbki w przewodzie może wygładzić zmianę; z samego wykresu nie zawsze da się rozdzielić przyczyny.

## Rozwiązany przykład

W fikcyjnym modelu sygnał przepływu oznacza początek zdarzenia w chwili **0,00 s**. W zapisie gazu zmiana zaczyna się w **0,30 s**; sygnał przechodzi przez 10% skoku w **0,35 s**, a przez 90% w **0,55 s**.

- Opóźnienie początku w tym modelu: **0,30 s**.
- Czas narastania: **0,55 − 0,35 = 0,20 s**.
- Po przesunięciu zapisu gazu o 0,30 s wcześniej początek pokrywa się ze znacznikiem przepływu. Progi wypadają teraz w **0,05 s** i **0,25 s**; odstęp wciąż wynosi **0,20 s**.

## Zrób samodzielnie

W drugim zapisie zdarzenie zaczyna się w **0,00 s**. Analizator pokazuje początek zmiany w **0,20 s**, próg 10% w **0,25 s**, a próg 90% w **0,65 s**. Policz opóźnienie i czas narastania. Który zapis zaczyna zmieniać się wcześniej, a który ma szybsze narastanie? Czy przesunięcie osi rozwiązuje obie różnice?

### Odpowiedź i uzasadnienie

Drugi zapis zaczyna się wcześniej (opóźnienie **0,20 s** zamiast **0,30 s**), lecz narasta wolniej: **0,65 − 0,25 = 0,40 s** zamiast **0,20 s**. Przesunięcie drugiego zapisu o 0,20 s wyrównuje początek; progi nadal dzieli 0,40 s (0,05–0,45 s). Wcześniejszy początek nie oznacza szybszego przejścia.

Wszystkie liczby są fikcyjne. To ćwiczenie z czytania sygnałów, nie instrukcja regulacji sprzętu ani interpretacji wyniku osoby badanej. Źródło: [ARTP statement on cardiopulmonary exercise testing, sekcja Gas calibration and verification](https://bmjopenrespres.bmj.com/content/8/1/e001121).
