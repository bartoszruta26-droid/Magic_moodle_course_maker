# Moduł 69. Ta sama liczba uczestników nie oznacza tej samej wagi w metaanalizie

**Cel:** obliczysz wagi z błędów standardowych i odróżnisz precyzję oszacowania od liczby uczestników oraz jakości badania.

## Teoria

W prostym modelu metaanalizy metodą odwrotności wariancji waga badania wynosi `1/SE²`, gdzie SE to błąd standardowy oszacowania efektu. Mniejszy SE daje większą wagę. Liczebność wpływa na precyzję, ale nie jest samą wagą: przy tej samej liczebności dane mogą mieć różną zmienność. Waga nie zastępuje niezależnej oceny jakości badania. W ćwiczeniu porównujemy fikcyjne, niezależne wyniki w tej samej skali i stosujemy prosty model efektu wspólnego.

Źródło: [Cochrane Handbook, § 10.3.1, metoda odwrotności wariancji](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10#section-10-3-1).

## Rozwiązany przykład

Dwa fikcyjne badania sposobu wyjaśniania instrukcji mają po 60 uczestników. Oszacowania wynoszą 2 i 6 punktów, a błędy standardowe 1 i 2 punkty. Ich wagi wynoszą 1 i 0,25, czyli względnie 4:1. Wynik ważony to (4 × 2 + 1 × 6)/5 = 2,8 punktu. Średnia bez wag wyniosłaby 4,0.

## Zadanie samodzielne

| Fikcyjne badanie | Liczba uczestników | Oszacowanie | SE |
|---|---:|---:|---:|
| C | 80 | 6 pkt | 2 pkt |
| D | 80 | 2 pkt | 1 pkt |
| E | 100 | 4 pkt | brak |

Oblicz stosunek wag C:D i wspólny wynik dla C i D. Czy samą liczebnością można uzupełnić brakującą wagę E? Czy większa waga D dowodzi lepszej jakości projektu?

## Odpowiedź i uzasadnienie

C ma wagę 0,25, D ma 1, więc C:D = 1:4. Wynik dla C i D to (1 × 6 + 4 × 2)/5 = 2,8 pkt. Nie można obliczyć wagi E z samej liczby uczestników; potrzebny jest SE lub informacja umożliwiająca jego wyznaczenie. Większa waga D w tym modelu mówi o deklarowanej precyzji, nie o braku obciążenia ani o skuteczności terapii.
