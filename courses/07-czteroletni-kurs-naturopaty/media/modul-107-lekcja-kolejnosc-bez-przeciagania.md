# Moduł 107. Lekcja: zmiana kolejności bez przeciągania

**Cel:** dla ćwiczenia porządkowania kart zaprojektujesz drogę bez przeciągania i sprawdzisz osobno, czy można jej użyć dotykiem oraz klawiaturą.

## Teoria

Przeciąganie wymaga rozpoczęcia ruchu na obrazie, utrzymania wciśnięcia i upuszczenia we właściwym miejscu. Zastępcza droga może pozwalać na pojedyncze kliknięcia lub dotknięcia: np. wybór karty i naciśnięcie „W górę”. Ocenia się też osobno działanie z klawiatury. Sam skrót klawiszowy nie jest alternatywą dla osoby używającej wyłącznie ekranu dotykowego; sam przycisk dotykowy nie dowodzi, że można do niego dojść klawiaturą.

## Przykład rozwiązany

Karty mają kolejność **Sprawdź instrukcję → Otwórz przykład → Wykonaj próbę**. W zadaniu chcemy przenieść drugą kartę przed pierwszą. W prototypie wybieramy kartę „Otwórz przykład”, a następnie używamy jej przycisku „W górę”. Po operacji kolejność brzmi **Otwórz przykład → Sprawdź instrukcję → Wykonaj próbę**. Dwa testy są niezależne: wykonać tę samą zmianę dotykając elementów bez przesuwania palca oraz dojść do przycisku i użyć go klawiaturą bez myszy.

## Ćwiczenie samodzielne

Papierowa lista to **A → B → C → D**. Uczestnik ma uzyskać **D → A → B → C** bez przeciągania. Zespół proponuje:
- **P:** przycisk „W górę” przy każdej karcie, dostępny dotykiem i klawiaturą;
- **Q:** skrót klawiszowy przesuwający zaznaczoną kartę, ale na ekranie dotykowym pozostaje tylko przeciąganie;
- **R:** dotykowy przycisk „W górę”, do którego w prototypie nie można dojść klawiaturą.

1. Pokaż stany listy po kolejnych naciśnięciach w P.
2. Wskaż, której drogi brakuje w Q i w R.
3. Zapisz oczekiwany wynik próby na początku listy, gdy D jest już pierwsza i użytkownik próbuje przesunąć ją wyżej.

## Odpowiedź i uzasadnienie

1. **A → B → D → C**, potem **A → D → B → C**, na końcu **D → A → B → C**.
2. Q nie daje alternatywy bez przeciągania użytkownikowi dotykowemu. R daje taką alternatywę dotykową, lecz nie zapewnia obsługi klawiaturą. P zapewnia obie drogi w założeniach ćwiczenia.
3. Kolejność się nie zmienia, a prototyp jasno pokazuje, że D jest już pierwsza. Można przewidzieć widoczny stan niedostępnego „W górę” dla pierwszej karty.

To sprawdzian projektu, nie audyt rzeczywistej strony ani potwierdzenie zgodności z WCAG.

- [Program kursu: moduł 107](../course.md)
- [W3C WAI: alternatywy dla przeciągania, WCAG 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)
