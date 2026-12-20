# Moduł 48. Takie samo powiększenie, inna możliwość rzutu na ekran

**Cel:** z obliczonej odległości obrazu i powiększenia rozpoznać, czy modelowa soczewka skupiająca tworzy obraz rzeczywisty, czy pozorny.

## Teoria

Obraz rzeczywisty powstaje tam, gdzie promienie faktycznie spotykają się po przejściu przez soczewkę, więc można go przechwycić na ekranie. W obrazie pozornym promienie nie spotykają się w wyliczonym miejscu: przecinają się dopiero ich przedłużenia. Sam rozmiar obrazu nie rozstrzyga, który to przypadek.

W modelu cienkiej soczewki skupiającej stosujemy `1/f = 1/dₒ + 1/dᵢ`, gdzie `f > 0` jest ogniskową, a `dₒ > 0` odległością rzeczywistego przedmiotu. W tej konwencji `dᵢ > 0` oznacza obraz rzeczywisty po drugiej stronie soczewki, a `dᵢ < 0` obraz pozorny po stronie przedmiotu. Znak powiększenia `m = −dᵢ/dₒ` mówi o orientacji, a `|m|` mówi, ile razy obraz jest większy lub mniejszy.

## Przykład rozwiązany

Dla `f = 10 cm` i `dₒ = 20 cm` otrzymujemy `1/dᵢ = 1/10 − 1/20 = 1/20`. Stąd **dᵢ = +20 cm**, a **m = −1**. Obraz można otrzymać na ekranie za soczewką; jest odwrócony i ma ten sam rozmiar co przedmiot.

## Zadanie do samodzielnego wykonania

Dla tej samej ogniskowej narysuj oś z soczewką pośrodku i rozważ dwa papierowe ustawienia:

- A: przedmiot **15 cm** przed soczewką.
- B: przedmiot **5 cm** przed soczewką.

1. Oblicz `dᵢ` i `m` dla A i B.
2. Zaznacz położenie obrazu na osi. W którym ustawieniu można postawić ekran w miejscu obrazu i przechwycić go?
3. Czy informacja „obraz dwukrotnie większy” wystarcza do rozróżnienia A i B?

## Odpowiedź i uzasadnienie

1. **A: dᵢ = +30 cm, m = −2.** **B: dᵢ = −10 cm, m = +2.**
2. W A obraz jest 30 cm za soczewką i pada na ekran umieszczony w tym miejscu. W B pozorny obraz jest 10 cm po stronie przedmiotu; ekran w tym miejscu go nie przechwyci.
3. **Nie.** Oba mają `|m| = 2`. A daje obraz odwrócony i rzeczywisty, B prosty i pozorny. Rozstrzygają znaki, a nie sam moduł powiększenia.

Ćwiczenie jest rachunkowe. Nie dotyczy doboru sprzętu, źródeł światła ani parametrów zabiegów.

**Źródło:** [OpenStax, University Physics, 2.4: Thin Lenses](https://openstax.org/books/university-physics-volume-3/pages/2-4-thin-lenses).
