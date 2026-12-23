# 5.5. MRI: liczba dostaw pliku a liczba instancji

**Cel:** rozpoznasz powtórną dostawę obrazu bez mylenia jej z nową instancją.

## Teoria
DICOM identyfikuje instancję za pomocą SOP Instance UID. Dwie kopie tego samego identyfikatora nie tworzą dwóch odrębnych instancji. Sam UID nie potwierdza jednak identyczności wszystkich bajtów ani poprawności klinicznej. W rejestrze demonstracyjnym osobno zapisujemy dostawy, różne identyfikatory i ewentualne sprzeczności. Nie traktujemy podobnej nazwy pliku jako dowodu tożsamości.

## Przykład
Import fikcyjnego zestawu zapisuje trzy dostawy: A, B i ponownie A. Dla obu A potwierdzono zgodność demonstracyjnej sumy kontrolnej. To trzy dostawy, dwie odrębne zadeklarowane instancje i jedno powtórzenie zweryfikowanej kopii. Gdy druga A ma inną sumę, nadal deklaruje ten sam UID, lecz nie wolno uznać jej za zweryfikowaną identyczną kopię.

## Ćwiczenie samodzielne
Na papierowych kartach zestawiono (symbole nie są prawdziwymi UID):
| Dostawa | UID | Skrót pliku |
|---|---|---|
| 1 | P | a |
| 2 | Q | b |
| 3 | P | a |
| 4 | R | c |
| 5 | Q | d |
| 6 | S | c |

1. Policz dostawy oraz różne zadeklarowane identyfikatory.
2. Wskaż zweryfikowane powtórzenie, konflikt wymagający wyjaśnienia i przypadek identycznego umownego skrótu przy różnych identyfikatorach.
3. Napisz wynik kontroli kompletności bez stwierdzania, że obrazy są klinicznie równoważne.

## Odpowiedź
Sześć dostaw; cztery UID (P,Q,R,S). P: ta sama deklarowana instancja i ten sam skrót; Q: różne skróty, trzeba wyjaśnić (np. różna reprezentacja, metadane lub błąd), bez automatycznego zaliczenia jako nowej instancji. R i S: różne deklarowane UID, mimo tego samego umownego skrótu, wymagają sprawdzenia źródła. Nie mamy oczekiwanego wykazu, więc nie dowodzimy kompletności. Do dokumentacji: „Odczytano sześć dostaw, cztery zadeklarowane UID, jeden potwierdzony duplikat i dwie grupy wymagające wyjaśnienia”.

Ćwiczenie nie zawiera rzeczywistych obrazów ani wskazań do diagnostyki.

Źródła: [DICOM PS3.3 C.12.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.html), [PS3.5 rozdział 9](https://dicom.nema.org/medical/dicom/current/output/chtml/part05/chapter_9.html).
