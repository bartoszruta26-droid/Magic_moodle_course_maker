# Moduł 10. Woltomierz może zmienić to, co mierzy

**Cel:** w papierowym modelu obwodu wyjaśnić, dlaczego idealny i rzeczywisty miernik mogą dać różne wyniki. Nie używamy urządzeń, źródeł zasilania ani elektrod.

## Teoria

Idealny woltomierz nie pobiera prądu z obwodu. Rzeczywisty miernik ma skończony opór wejściowy. W uproszczonym modelu dołączenie go równolegle do badanego opornika daje dodatkową drogę dla prądu i może zmienić napięcie na tej części obwodu.

W ćwiczeniu dwa oporniki tworzą model dzielnika napięcia. Górny opornik ma 6 kΩ. Dolny także ma 6 kΩ. Gdy do dolnego opornika dołączymy w modelu miernik o oporze (R_m), zastępczy opór dolnej części wynosi **(6 × R_m) / (6 + R_m)** w kΩ. Napięcie dolnej części to **12 V × jej opór / sumę oporu górnego i dolnej części**.

## Rozwiązany przykład

Bez obciążenia przez miernik oba oporniki mają po 6 kΩ, więc dolny ma połowę napięcia z modelu: **6 V**. Jeśli opór miernika wynosi 6 kΩ, dolna część ma zastępczo **3 kΩ**. Odczyt wyniesie **12 × 3/(6+3) = 4 V**. Liczba się zmieniła mimo niezmienionego źródła: zmieniliśmy obwód dołączając miernik.

## Ćwiczenie samodzielne

1. Oblicz opór dolnej części i odczyt, jeśli podłączony miernik ma **12 kΩ**.
2. Druga karta ma miernik o oporze **30 kΩ**. Oblicz odczyt z dokładnością do dwóch miejsc po przecinku. Który wynik jest bliższy 6 V: z 12 czy 30 kΩ?
3. W niepełnej notatce zapisano wyłącznie „podłączono miernik”. Czy z tej adnotacji można policzyć wpływ miernika na odczyt? Wskaż brakującą informację.

## Odpowiedź i uzasadnienie

1. **4 kΩ i 4,8 V:** 6 × 12/(6+12) = 4, a 12 × 4/(6+4) = 4,8.
2. **5 kΩ i około 5,45 V:** 6 × 30/(6+30) = 5, a 12 × 5/(6+5) = 60/11 V. W tym modelu większy opór miernika mniej obciąża obwód, więc wynik jest bliższy wartości 6 V.
3. Nie. W użytym modelu potrzebujemy oporu wejściowego miernika w danym warunku. Sam fakt podłączenia nie podaje wielkości zmiany.

To obwód obliczony na kartce, nie instrukcja pomiarów na człowieku ani zalecenie doboru sprzętu.

**Źródło:** [OpenStax, *College Physics*, 21.4 „DC Voltmeters and Ammeters”](https://openstax.org/books/college-physics/pages/21-4-dc-voltmeters-and-ammeters).
