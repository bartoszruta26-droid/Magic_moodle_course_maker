# 4.12. Wynik laboratoryjny: liczba, jednostka i komparator

**Cel:** rozdzielić zgodność ilości od podobieństwa zapisu. Dane są fikcyjne i dotyczą umownego analitu X. Żaden wynik nie ma znaczenia klinicznego i nie używa się progów rozpoznania.

## Karta (10 minut)

Na potrzeby zadania przyjmij, że analit, materiał i metoda są identyczne, chyba że podano inaczej. Zakładaj tylko dokładne zależności jednostek masy: 1 mg = 1000 µg.

| Para | Pierwszy zapis | Drugi zapis |
| --- | --- | --- |
| A | 0,10 mg/L | 100 µg/L |
| B | 100 µg/L | <100 µg/L |
| C | 100 µg/L | 100, brak jednostki |

Dla każdej pary odpowiedz, czy wolno zrównać zapisy na podstawie podanych informacji. Wskaż, czego nie można wywnioskować o stanie osoby.

## Klucz

- **A:** po przeliczeniu wartości liczbowe w tej samej jednostce są równe. To nie oznacza identycznej precyzji pomiaru ani klinicznej równoważności w rzeczywistych raportach.
- **B:** pierwszy zapis podaje wartość punktową; drugi tylko informację, że wartość mieści się poniżej granicy. Nie wolno usunąć znaku „<” ani zastąpić zapisu konkretną liczbą, również zerem.
- **C:** liczby wyglądają tak samo, ale przeliczenie nie jest możliwe bez jednostki drugiego wyniku. Nie dopisuj jej na podstawie pierwszego wiersza lub poprzedniego badania. W rzeczywistej dokumentacji wyjaśnij brak z laboratorium przez uprawnioną osobę przed interpretacją.

**Ocena (3 punkty):** po 1 punkcie za poprawną odpowiedź i podanie granicy wniosku w każdej parze.

**Źródło techniczne:** [HL7 FHIR R4, Quantity](https://hl7.org/fhir/R4/datatypes.html#Quantity): pola liczby, komparatora, wyświetlanej jednostki i kodu jednostki mają różne znaczenie. Przy wymianie danych kodowane jednostki porównuje się w granicach właściwego systemu i kontekstu. Karta nie zastępuje instrukcji laboratorium.
