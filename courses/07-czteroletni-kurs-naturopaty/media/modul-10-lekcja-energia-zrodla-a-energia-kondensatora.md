# Moduł 10. Energia pobrana ze źródła a energia zgromadzona w kondensatorze

**Cel:** Rozliczysz energię źródła, kondensatora i opornika w prostym modelu ładowania.

Uzupełnienie [modułu 10](../course.md). Rysunek i rachunek na papierze: bez budowania obwodu, podłączania urządzeń ani pomiarów na człowieku.

## Teoria

Rozpatrzmy idealny kondensator o pojemności C, ładowany przez opornik ze źródła o stałym napięciu U. Po wystarczająco długim czasie napięcie kondensatora przyjmujemy równe U. Jeżeli początkowe napięcie kondensatora to U₀, przez źródło przepływa dodatkowy ładunek **ΔQ = C(U − U₀)**. Źródło oddaje energię **U × ΔQ**. Napięcie samego kondensatora podczas ładowania się zmienia, dlatego jego przyrost energii liczymy z różnicy dwóch stanów: **½C(U² − U₀²)**.

Różnica między energią źródła a przyrostem energii kondensatora zamienia się w ciepło w oporniku. Dla U₀ = 0 obie części są równe. Reguła „po połowie” nie dotyczy automatycznie kondensatora, który był już częściowo naładowany. Zmiana oporu zmienia czas ładowania, ale przy tych samych stanach początkowym i końcowym nie zmienia tego bilansu w idealnym modelu.

## Przykład rozwiązany

C = 2 µF, U = 6 V, U₀ = 0 V. Przeniesiono **12 µC**. Źródło oddało **6 × 12 = 72 µJ**. Kondensator zgromadził **½ × 2 × 36 = 36 µJ**, a w oporniku wydzieliło się pozostałe **36 µJ**. Iloczyn wolta i mikrokulomba daje mikrodżul.

## Zrób samodzielnie

Ta sama pojemność i to samo napięcie źródła, ale napięcie początkowe wynosi teraz **3 V**.

1. Oblicz dodatkowy ładunek i energię oddaną przez źródło.
2. Oblicz przyrost energii kondensatora oraz ciepło wydzielone w oporniku.
3. Czy w tym wariancie energia źródła dzieli się po połowie? Co zmieniłoby podwojenie oporu przy zachowaniu tego samego stanu końcowego?

## Odpowiedź i uzasadnienie

1. **ΔQ = 2 × (6 − 3) = 6 µC**, więc źródło oddaje **36 µJ**.
2. Energia kondensatora rośnie z **9 µJ** do **36 µJ**, czyli o **27 µJ**. Na ciepło przypada **36 − 27 = 9 µJ**.
3. **Nie.** Podział wynosi 27 µJ do 9 µJ. Podwojenie oporu podwaja stałą czasową RC, lecz nie zmienia całkowitego bilansu przy tych samych stanach i idealnych założeniach.

Źródła: [MIT OpenCourseWare, wykład 22 o energii](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/aaaba9c602f1fc4e42d29e04db1c7dff_6_0022007L022.pdf#page=13) i [OpenStax, model RC](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits).
