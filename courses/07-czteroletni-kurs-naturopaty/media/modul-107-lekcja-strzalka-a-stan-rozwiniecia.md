# Moduł 107. Strzałka nie zastępuje stanu rozwinięcia

**Cel:** sprawdzić, czy osoba korzystająca z technologii wspomagającej może rozpoznać, czy dodatkowa treść kursu jest otwarta, czy zamknięta.

## Teoria

Przycisk „Materiały do ćwiczenia” ma **nazwę** (co robi lub czego dotyczy), **rolę** (to przycisk) i **stan** (materiały są rozwinięte albo zwinięte). Zmiana kierunku strzałki może pomóc wzrokowo, ale nie wystarczy do przekazania stanu technologii wspomagającej. W typowym wzorcu W3C stan przycisku jest opisany przez `aria-expanded`: `true` dla otwartej treści, `false` dla zamkniętej. Wiarygodność zależy od zgodności tego stanu z rzeczywistą widocznością treści przy każdej zmianie.

## Przykład rozwiązany

W fikcyjnym kursie przycisk „Przykład” jest prawidłowo nazwany i uruchamia się klawiszem Enter. Po naciśnięciu tekst się pojawia, a strzałka obraca się w dół, lecz `aria-expanded` pozostaje `false`. Problemem nie jest nazwa ani sam mechanizm otwierania. Przy otwartym tekście przycisk nadal przekazuje stan „zwinięty”. Weryfikuję poprawkę trzykrotnie: przed otwarciem, po otwarciu i po ponownym zamknięciu. Wzorcowy ciąg to **false → true → false**.

## Zadanie do samodzielnego wykonania

Wszystkie trzy fikcyjne warianty mają rozpoznawalny przycisk, a materiał w kolejnych krokach jest **ukryty → widoczny → ukryty**. Oceń wyłącznie zgodność przekazywanego stanu z widocznością:

| Wariant | Stan przed otwarciem | Po otwarciu | Po zamknięciu |
|---|---|---|---|
| A | false | true | false |
| B | false | true | true |
| C | brak | brak | brak |

Który wariant przechodzi tę próbę? Kiedy nie zgadza się B? C ma widoczną obracającą się strzałkę, ale nie udostępnia stanu innym sposobem. Czy to wystarczy?

## Odpowiedź i uzasadnienie

- **A przechodzi próbę stanu**: każda wartość odpowiada temu, co rzeczywiście pokazuje interfejs.
- **B nie przechodzi po zamknięciu**: ostatnie `true` błędnie informuje, że treść jest wciąż widoczna.
- **C nie przechodzi**: samą zmianą rysunku nie przekazuje stanu w sposób odczytywalny przez technologię wspomagającą.

Na potrzeby własnego projektu zapisz osobno wynik próby klawiaturą i odczyt stanu w drzewie dostępności albo w czytniku ekranu. Ta próba nie jest pełnym audytem dostępności.

Źródła: W3C, [WCAG 2.2, 4.1.2: nazwa, rola, wartość](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) i [wzorzec rozwijanej treści](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/).
