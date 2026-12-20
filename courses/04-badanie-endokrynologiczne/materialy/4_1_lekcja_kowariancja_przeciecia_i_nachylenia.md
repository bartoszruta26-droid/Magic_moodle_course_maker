# 4.1. Równa odległość od punktu odniesienia nie musi dawać równej niepewności

**Cel:** obliczyć, jak kowariancja poziomu odniesienia i nachylenia zmienia niepewność sygnału po obu stronach punktu odniesienia.

## Teoria

Niech kalibracja ma postać **y = a + b·d**, gdzie **d = x − x₀**, **a** jest przewidywanym sygnałem w punkcie x₀, a **b** nachyleniem. Ustalamy d dokładnie; w tym ćwiczeniu liczymy tylko wkład dwóch współczynników kalibracji. Jeśli ich oszacowania pochodzą z tego samego dopasowania, nie należy z góry zakładać, że są nieskorelowane.

Dla ustalonego d wariancja sygnału wynikająca z tych współczynników to **u²(y) = u²(a) + d²u²(b) + 2d·cov(a,b)**. Dwa pierwsze składniki są takie same dla +d i −d. Ostatni zmienia znak. Samo zapisanie wzoru względem x₀ nie dowodzi, że kowariancja jest zerowa. Równość wkładu po obu stronach w poprzedniej lekcji dotyczyła wyłącznie niepewności nachylenia, a nie obu współczynników łącznie.

## Rozwiązany przykład

W fikcyjnej kalibracji u(a) = 2 jednostki sygnału, u(b) = 1 jednostka sygnału na jednostkę x, a cov(a,b) = +1,5 w odpowiadających jednostkach. Przy d = +2 dostajemy 4 + 4 + 6 = **14**, a przy d = −2 mamy 4 + 4 − 6 = **2** jednostki sygnału do kwadratu. Niepewności standardowe to odpowiednio **√14 ≈ 3,74** i **√2 ≈ 1,41** jednostki sygnału. Kowariancja nie jest dodatkowym odchyleniem standardowym; jej wkład pojawia się we wzorze na wariancję.

## Zadanie samodzielne

W drugim, niezależnym przykładzie u(a) = 3, u(b) = 0,5, a cov(a,b) = −0,75 w tych samych typach jednostek. Oblicz wariancję i niepewność standardową dla d = +4, d = −4 i d = 0. Po której stronie wkład jest większy? Czy brak informacji o kowariancji uzasadnia automatyczne podstawienie zera?

### Odpowiedź i uzasadnienie

- **+4:** 9 + 4 − 6 = **7**, czyli **√7 ≈ 2,65**.
- **−4:** 9 + 4 + 6 = **19**, czyli **√19 ≈ 4,36**. Większy wkład jest po stronie ujemnej, bo ujemna kowariancja pomnożona przez ujemne d daje dodatni składnik.
- **0:** wariancja **9**, niepewność standardowa **3**. Nachylenie nie wnosi tu wkładu, ale poziom odniesienia nadal jest niepewny.
- Brak podanej kowariancji nie jest dowodem braku korelacji. Przy rzeczywistym raporcie należy sprawdzić informacje o dopasowaniu i pozostałe źródła niepewności; odczyt szkolnego przykładu nie stanowi oceny klinicznej.

[Źródło: JCGM 100:2008 (GUM), § 5.2, skorelowane wielkości wejściowe](https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/C045315e_FILES/MAIN_C045315e/05_e.html). Wszystkie dane są fikcyjne.
