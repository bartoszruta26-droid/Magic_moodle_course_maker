# Moduł 107. Pogrubiony tytuł nie zawsze jest nagłówkiem

**Cel:** przebudujesz krótką lekcję tak, żeby jej tematy i podtematy dało się znaleźć na liście nagłówków, a nie tylko zauważyć wzrokiem.

## Teoria

Pogrubienie zmienia wygląd tekstu. Nagłówek nadaje mu rolę: sygnalizuje początek części i wraz z poziomem pokazuje, gdzie ta część należy w hierarchii. Czytnik ekranu może pozwolić użytkownikowi przejść do następnego nagłówka lub przejrzeć ich listę. Sam pogrubiony akapit nie trafia na taką listę jako nagłówek. W edytorze wybieraj styl nagłówka odpowiedni dla jego roli, nie dla pożądanego rozmiaru czcionki.

## Rozwiązany przykład

W fikcyjnej karcie „Czytanie instrukcji” wyrazy „Przykład” i „Ćwiczenie” są tylko pogrubione. „Odpowiedź” należy do ćwiczenia. Po zmianie kolejność ról jest taka:

- poziom 1: Czytanie instrukcji;
  - poziom 2: Przykład;
  - poziom 2: Ćwiczenie;
    - poziom 3: Odpowiedź.

Użytkownik może przejść od razu do ćwiczenia, a po liście poziomów pozna, że odpowiedź jest jego częścią.

## Ćwiczenie samodzielne

Zmień szkic fikcyjnej strony: „Warsztat czytelnego plakatu” jest tytułem. „Przed zajęciami” i „Na zajęciach” mają być równorzędnymi częściami. „Materiały” należą do pierwszej części, a „Spróbuj sam” do drugiej. Zdanie „Zabierz kartkę” należy do tekstu polecenia, nie otwiera nowej części.

1. Zapisz pięć nagłówków w kolejności z ich poziomami.
2. Czy „Zabierz kartkę” powinno znaleźć się na liście nagłówków? Uzasadnij.
3. Jak sprawdzisz wynik po zapisaniu lekcji w edytorze?

## Odpowiedź i uzasadnienie

1. **1** Warsztat czytelnego plakatu → **2** Przed zajęciami → **3** Materiały → **2** Na zajęciach → **3** Spróbuj sam. Obie główne części mają ten sam poziom, ale każdy podtemat poziomu 3 należy do innej części.
2. **Nie.** To polecenie wewnątrz części. Może pozostać akapitem lub pozycją listy, nawet jeśli wizualnie je wyróżnisz.
3. Otwórz zapisany podgląd i sprawdź listę nagłówków w narzędziu dostępności przeglądarki lub czytniku ekranu. Porównaj ich nazwy, kolejność i poziomy z planem. Jeśli platforma już dostarcza nagłówek strony, uwzględnij go i dopasuj poziomy treści do faktycznego drzewa strony. Sam widok nie potwierdza struktury, a ten test nie zastępuje pełnego audytu dostępności.

[Wróć do programu semestru VIII](../course.md#rok-iv--semestr-viii)

**Źródło:** [W3C WAI: struktura strony i nagłówki](https://www.w3.org/WAI/tutorials/page-structure/headings/) oraz [WCAG: informacja i relacje](https://www.w3.org/WAI/WCAG21/Understanding/info-and-relationships).
