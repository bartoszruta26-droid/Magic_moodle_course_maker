# 7.7. Średnia dla zmierzonego czasu a luka w zapisie

**Cel:** rozróżnisz średnią z zarejestrowanych odcinków od średniej dla całego okna i zapiszesz, od jakiego założenia zależy ta druga.

## Teoria

Średnia ważona czasem to suma iloczynów **średnie stężenie × długość odcinka**, podzielona przez czas, którego te iloczyny dotyczą. Jeżeli w planowanym oknie jest luka, możemy policzyć średnią dla **zmierzonego czasu**, o ile odcinki są rozłączne i ich długości są znane. Średnia dla **całego okna** potrzebuje także wkładu odcinka niezmierzonego. Policzenie go jako zera nie jest tym samym, co jego pomiar. Ćwiczenie odróżnia pomiar od założenia i nie stosuje żadnej procedury oceny zgodności z limitami.

## Rozwiązany przykład

Planowane okno trwa **60 min**. Zapis obejmuje **45 min** o średniej 4 jednostki. Średnia dla zmierzonej części to **4**, a pokrycie to **45/60 = 75%**. Gdyby średnia w brakujących 15 minutach wynosiła zero, średnia dla całej godziny wyniosłaby **3**. Gdyby wynosiła 8, wyszłoby **5**. Oba wyniki są warunkowe; karta nie rozstrzyga, który odpowiada rzeczywistości.

## Ćwiczenie samodzielne

W fikcyjnym oknie **120 min** są trzy kolejne odcinki: **30 min o średniej 2**, **60 min o średniej 5** i **30 min bez odczytu**.

1. Oblicz pokrycie zapisu i średnią dla zmierzonego czasu.
2. Oblicz średnią dla całego okna w dwóch wersjach: gdy w luce przyjmiesz **1** oraz **9** jednostek.
3. Napisz jedno zdanie dla odbiorcy raportu, który potrzebuje średniej całego okna. Czy uczciwie można podać tylko jeden wynik jako pomiar?

## Odpowiedź i uzasadnienie

1. Pokrycie wynosi **90/120 = 75%**. Średnia z pomiaru to **(30×2 + 60×5)/90 = 4** jednostki.
2. Suma znanych iloczynów to 360. Przy założeniu 1 średnia całego okna to **(360 + 30)/120 = 3,25**; przy 9 to **(360 + 270)/120 = 5,25**.
3. Przykład: „Zarejestrowano 90 ze 120 minut; średnia zmierzonej części wynosiła 4, a średnia dla całego okna nie jest ustalona bez danych dla ostatnich 30 minut”. Wartości z punktu 2 nie są pomiarami, tylko porównaniem dwóch założeń.

To papierowy przykład bez rzeczywistych narażeń, progów, oceny bezpieczeństwa lub porad medycznych.

- [Program kursu: moduł 7.7](../course.md)
- [OSHA Technical Manual, rozdział II.1: iloczyny stężenia i czasu w obliczeniu TWA](https://www.osha.gov/otm/section-2-health-hazards/chapter-1)
