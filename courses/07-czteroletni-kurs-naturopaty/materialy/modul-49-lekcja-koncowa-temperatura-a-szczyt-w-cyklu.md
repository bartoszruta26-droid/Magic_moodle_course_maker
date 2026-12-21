# Moduł 49. Ta sama końcowa temperatura nie oznacza tego samego maksimum

**Cel:** policzysz temperaturę po każdym etapie modelowego cyklu cieplnego i wskażesz maksimum, którego nie widać w odczycie końcowym. To fikcyjny ekran, nie instrukcja termoterapii. Umowny próg w zadaniu nie jest progiem bezpieczeństwa.

## Teoria

W uproszczonym modelu ekran ma w przybliżeniu jedną temperaturę i powierzchniową pojemność cieplną Cₐ. W każdym etapie przyjęty strumień netto q jest stały. Zmiana temperatury w etapie wynosi q × czas / Cₐ. Dodatnie q ogrzewa, ujemne chłodzi. Suma zmian nie zależy od kolejności tych **z góry narzuconych** etapów. Maksimum może jednak zależeć od kolejności, bo ciepło zgromadzone w pierwszym etapie zmienia poziom, od którego startuje drugi.

## Rozwiązany przykład

Ekran ma Cₐ = 300 J/(m²·K), a temperatura początkowa wynosi 20°C. Etap ogrzewania +20 W/m² przez 30 s podnosi temperaturę o 2 K, etap chłodzenia −10 W/m² przez 60 s obniża ją o 2 K.

- Najpierw ogrzewanie: 20 → 22 → 20°C. Maksimum 22°C.
- Najpierw chłodzenie: 20 → 18 → 20°C. Maksimum 20°C.

Odczyt końcowy jest ten sam, choć najwyższa temperatura w trakcie różni się o 2 K. Przy stałym q w danym etapie przebieg jest monotoniczny, więc maksima znajdujemy, porównując początek oraz końce etapów.

## Zadanie

W drugim modelu Cₐ = 360 J/(m²·K), a temperatura początkowa wynosi 20°C. Etap A to +18 W/m² przez 40 s, etap B to −6 W/m² przez 60 s. Dla A → B i B → A policz temperaturę po każdym etapie oraz maksimum. Która kolejność przekracza umowną linię 21,5°C? Czy na podstawie odczytu końcowego można to odróżnić?

## Odpowiedź i uzasadnienie

Etap A daje +720/360 = **+2 K**, a B −360/360 = **−1 K**. Kolejność A → B daje **20 → 22 → 21°C**, a B → A daje **20 → 19 → 21°C**. Maksima wynoszą odpowiednio 22°C i 21°C. Linię 21,5°C przekracza tylko pierwsza kolejność. Odczyt końcowy 21°C w obu przypadkach tego nie ujawnia. W rzeczywistym układzie strumień może zależeć od temperatury, więc nie należy zakładać, że zamiana etapów zawsze zachowa temperaturę końcową.

Źródło bilansu: [MIT 2.005, §6.7.2, model skupionej pojemności cieplnej](https://web.mit.edu/snively/www/2_005%20Coursenotes-1.pdf#page=254).
