# Moduł 10. Cewka i kondensator w rezonansie: co znika z rachunku?

**Cel:** oblicz prąd w szeregowym modelu RLC i wyjaśnij, dlaczego równe reaktancje nie oznaczają zerowego oporu obwodu.

## Teoria

W modelu sinusoidalnym opornik, cewka i kondensator są połączone w jednej gałęzi, więc płynie przez nie ten sam prąd. Cewka i kondensator wnoszą przeciwne składowe do impedancji: ich dodatnie wartości reaktancji oznaczamy (X_L) i (X_C), lecz wypadkowa wynosi (X_L − X_C). Moduł impedancji to (Z = √[R² + (X_L − X_C)²]), a prąd skuteczny to (I = U/Z).

W rezonansie (X_L = X_C): znosi się składowa reaktywna **całości**, nie opór (R) ani napięcia na poszczególnych elementach. Przy dodatnim (R) prąd jest skończony. Można to zobaczyć, rysując na kartce dwie przeciwne strzałki tej samej długości i trzecią, prostopadłą, reprezentującą opór.

## Rozwiązany przykład

W symulatorze (R = 4 Ω), (U = 8 V) (wartość skuteczna) i (X_L = X_C = 6 Ω). Wypadkowa reaktancja to 0 Ω, ale (Z = 4 Ω), więc prąd wynosi 2 A. Na każdej z dwóch reaktywnych części napięcie skuteczne wynosi 12 V. Nie dodajemy tych napięć jako dwóch dodatnich liczb: ich składowe mają przeciwną fazę.

## Zadanie

W innym modelu (R = 3 Ω), a źródło ma stałe napięcie skuteczne (U = 6 V). Porównaj stan A ((X_L = X_C = 5 Ω)) i stan B ((X_L = 8 Ω), (X_C = 4 Ω)). Oblicz impedancję i prąd w obu stanach. W stanie A wyznacz także napięcia skuteczne na cewce i kondensatorze. Wyjaśnij, czemu nie przeczą wartości napięcia źródła.

## Odpowiedź i uzasadnienie

- **A:** (Z = 3 Ω), (I = 2 A). Każde z dwóch napięć reaktywnych wynosi (2 × 5 = 10 V), lecz odpowiadające im przebiegi znoszą się w sumie chwilowej. Napięcie źródła odpowiada tu spadkowi na oporniku: 6 V.
- **B:** (Z = √(3² + 4²) = 5 Ω), (I = 6/5 = 1,2 A). Gdy składowe reaktywne nie znoszą się, moduł impedancji jest większy i przy tym samym napięciu prąd jest mniejszy.

Źródło: [MIT OpenCourseWare, rozdział 12, część 12.3: obwód szeregowy RLC](https://ocw.mit.edu/courses/8-02t-electricity-and-magnetism-spring-2005/77f396b6d9907db677e2b94da90613be_cha12ac_circuits.pdf). Ćwiczenie jest rachunkowe; nie wymaga podłączania układu ani pracy z urządzeniem medycznym.
