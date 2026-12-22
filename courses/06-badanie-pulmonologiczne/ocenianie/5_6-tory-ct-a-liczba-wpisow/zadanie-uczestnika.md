# 5.6. Jeden wpis szczegółów może opisywać kilka torów CT (8 pkt)

**Cel:** sprawdź liczbę pozycji i odsyłacze w trzech fikcyjnych wyciągach Enhanced CT, nie myląc liczby wpisów z liczbą torów.

**Teoria.** Jeśli Multi-energy CT Acquisition (0018,9361) ma wartość YES, sekwencja CT X-Ray Details może zawierać co najmniej jedną pozycję; każda pozycja wymaga odsyłacza Referenced Path Index (0018,9378), który może mieć kilka wartości. Przy NO lub nieobecnym atrybucie sekwencja ma dokładnie jedną pozycję. [DICOM PS3.3, tabela C.8-125](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.8.15.3.9.html).

**Przykład rozwiązany.** Przy YES pozycja szczegółów z odsyłaczami 1 i 2 wskazuje oba tory o tych indeksach. Nie trzeba na tej podstawie dopisywać drugiej pozycji szczegółów.

**Ćwiczenie.** Tabele niżej pokazują pełny wykaz pozycji dla omawianej sekwencji w fikcyjnych wyciągach, ale nie są pełnymi obiektami DICOM. Sprawdzaj tylko zasady z tej karty.

| Wyciąg | Multi-energy CT Acquisition | Zapisane indeksy torów | Pozycje szczegółów i ich odsyłacze |
| --- | --- | --- | --- |
| A | YES | Alfa = 1, Beta = 2 | jedna pozycja P z wartościami 2 i 1 |
| B | YES | Alfa = 1, Beta = 2 | pozycja Q z wartością 3, pozycja R bez pola |
| C | pole nieobecne | nie pokazano w wyciągu | dwie pozycje S i T |

1. Podaj, ile pozycji szczegółów i ile torów wskazuje A. Czy liczba pozycji jest dopuszczalna? (3 pkt)
2. Dla B wyjaśnij osobno, co można ustalić o liczbie pozycji, a co o Q i R. (3 pkt)
3. Oceń liczbę pozycji C według opisanej zasady; czy z liczby pozycji można uzupełnić brakującą flagę YES? (2 pkt)

Nie oceniaj dawki, jakości obrazu ani całej zgodności obiektu.
