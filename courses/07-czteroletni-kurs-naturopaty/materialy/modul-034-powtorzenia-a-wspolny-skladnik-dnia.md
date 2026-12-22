# Moduł 34. Tyle samo odczytów, inna niepewność średniej

**Cel:** policzysz niepewność średniej w prostym modelu, w którym odczyty z jednego dnia dzielą wspólny składnik.

## Teoria

Więcej odczytów nie zawsze oznacza więcej niezależnych informacji. W modelu każdy odczyt ma własny niezależny szum o niepewności standardowej *s*. Wszystkie odczyty jednego dnia dzielą jedno losowe przesunięcie dnia o niepewności standardowej *b*. Zakładamy niezależne przesunięcia różnych dni oraz niezależność szumu od przesunięć. Jeśli w każdym z *d* dni wykonano tyle samo odczytów, a łącznie jest ich *n*, w tym modelu:

**u średniej = √(s²/n + b²/d)**.

Pierwszy składnik maleje z liczbą odczytów, drugi z liczbą niezależnych dni. To rachunek dla podanych założeń, nie ogólna recepta. [JCGM 100:2008 (GUM), sekcje 4.2 i 5.2](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf).

## Przykład rozwiązany

Fikcyjny miernik: *s* = 2 i *b* = 3 jednostki. Cztery odczyty tego samego dnia dają **√(4/4 + 9/1) = √10 ≈ 3,16**. Cztery odczyty po dwa w każdym z dwóch niezależnych dni dają **√(4/4 + 9/2) = √5,5 ≈ 2,35**. Własny szum odczytu ma w obu planach taki sam wkład; różni się wkład dnia.

## Ćwiczenie samodzielne

W drugiej symulacji *s* = 3, *b* = 2. Plan A ma dziewięć odczytów jednego dnia. Plan B ma po trzy odczyty w każdym z trzech dni.

1. Oblicz niepewność standardową średniej dla obu planów.
2. Który składnik maleje po rozłożeniu odczytów na dni?
3. Pojawia się informacja, że wszystkie trzy dni mają także jedno wspólne przesunięcie z tego samego wzorca. Czy jego niepewność można podzielić przez √3?

## Odpowiedź i uzasadnienie

1. **A: √(9/9 + 4/1) = √5 ≈ 2,24. B: √(9/9 + 4/3) = √(7/3) ≈ 1,53.**
2. Maleje składnik niezależnych przesunięć dni, nie wkład indywidualnego szumu (ten sam mianownik 9).
3. **Nie.** Taki składnik jest wspólny dla wszystkich dni. Model trzeba rozszerzyć o niego osobno zamiast traktować go jak trzy niezależne przesunięcia. Bez znajomości zależności nie można przyjąć wzoru automatycznie.

Fikcyjne odczyty, bez wartości referencyjnych, procedur laboratoryjnych i zaleceń klinicznych. [Program kursu](../course.md).
