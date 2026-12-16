# Moduł 5.11 — Wspólny zegar tylko dla dwóch wpisów

**Karta ćwiczeń: dokumentacja obrazowania · przypadek fikcyjny**  
Cel: wskazać, które odstępy można obliczyć dokładnie, gdy tylko część wpisów pochodzi z tego samego zegara.

W dokumentacji ćwiczeniowej trzy systemowe potwierdzenia mają czasy A **09:00**, B **09:12**, C **10:30**. A i B wpisano na tym samym stanowisku, bez zmiany jego zegara pomiędzy zapisami. C zarejestrowano na innym stanowisku. W tym modelu każdy zegar albo wskazuje poprawnie, albo wyprzedza rzeczywisty czas o 60 minut. Nie wiadomo, który wariant dotyczy którego stanowiska. Wszystkie wpisy pochodzą z tego samego dnia; nie jest to zadanie o kolejności procedur medycznych.

## Polecenie

1. Oblicz rzeczywiste odstępy A→B, B→C i A→C dla czterech par ustawień.
2. Który odstęp można potwierdzić bez poznania ustawień? Dlaczego nie można zastosować tego samego skrótu do pozostałych?
3. Czy można jednocześnie uzyskać 18 minut dla B→C oraz 150 minut dla A→C? Uzasadnij bez ponownego wypisywania tabeli.

## Klucz

Przez przesunięcie rozumiemy **czas wyświetlany minus czas rzeczywisty**. Odejmujemy je od każdego odczytu. Gdy oba odczyty mają to samo przesunięcie, w różnicy się ono znosi.

| Przesunięcie A i B | Przesunięcie C | A→B | B→C | A→C |
|---:|---:|---:|---:|---:|
| 0 min | 0 min | 12 min | 78 min | 90 min |
| 0 min | +60 min | 12 min | 18 min | 30 min |
| +60 min | 0 min | 12 min | 138 min | 150 min |
| +60 min | +60 min | 12 min | 78 min | 90 min |

Tylko **A→B = 12 minut** nie zależy od konfiguracji. A→C i B→C zawierają różnicę przesunięć dwóch zegarów. Wyniki tych dwóch odstępów nie są niezależne: **A→C = 12 min + B→C**, więc przy 18 minutach dla B→C otrzymujemy 30 minut, nie 150.

**Kryterium odpowiedzi:** uzasadnij wynik A→B wspólnym zegarem i zachowaj powiązanie pozostałych odstępów. Czas w tym ćwiczeniu odnosi się do zapisanych potwierdzeń, nie wyznacza wskazań do badań ani czasu postępowania klinicznego.
