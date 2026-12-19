# Moduł 107. Klucz: typ danych a cel pola formularza

## Odpowiedzi i uzasadnienie

- **A: nieokreślony cel.** Typ mówi, że oczekiwany jest adres e-mail; w makiecie brak odpowiedniego oznaczenia, że chodzi o adres użytkownika. Dodaj `autocomplete="email"`.
- **B: cel określony poprawnie.** `given-name` identyfikuje imię osoby wypełniającej formularz. Brak podpowiedzi przeglądarki tego nie unieważnia.
- **C: poza zakresem 1.3.5.** To numer innej osoby. Ocena nie oznacza, że pole spełnia wszystkie pozostałe wymogi dostępności.
- **D: cel określony błędnie.** Wartość `email` nie opisuje telefonu; zmień na `autocomplete="tel"`. Typu ani etykiety nie trzeba zmieniać.

Przypadkowa podpowiedź w A może opierać się na domyśle przeglądarki, a rzeczywiste automatyczne uzupełnianie nie jest warunkiem w B. Przykładowa próba: bez zapisywania lub wpisywania danych sprawdź w narzędziach deweloperskich końcowe znaczniki każdego pola i porównaj zadeklarowaną wartość z przeznaczeniem etykiety. Samo pokazanie ikony lub podpowiedzi nie rozstrzyga próby.

## Kryteria (maks. 8 pkt)

- **4 pkt:** po jednym za prawidłową klasyfikację z uzasadnieniem dla A, B, C i D.
- **2 pkt:** po jednym za właściwą zmianę dla A i D. Nie przyznawaj punktu za zamianę widocznej etykiety na sam atrybut.
- **2 pkt:** 1 za rozdzielenie deklaracji celu od faktycznej podpowiedzi (oba przypadki), 1 za wykonalną próbę sprawdzenia bez danych osobowych.

Uznaj równoważne opisy poprawnego programowego oznaczenia. Klucz przeznaczony dla prowadzącego, nie do publikowania razem z zadaniem ocenianym.

**Źródło:** [W3C WAI, WCAG 2.2, kryterium 1.3.5](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html).
