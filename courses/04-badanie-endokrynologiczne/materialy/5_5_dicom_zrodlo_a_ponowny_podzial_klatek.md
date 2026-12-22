# 5.5. Ten sam obiekt źródłowy, inny podział klatek

**Cel:** Rozpoznaj, kiedy wspólne źródło nie pozwala potraktować części dwóch eksportów jako jednego połączenia.

## Teoria
DICOM rozdziela `SOP Instance UID of Concatenation Source` (0020,0242), wskazujące pierwotny obiekt, od `Concatenation UID` (0020,9161), które grupuje części jednego podziału. Ten sam pierwotny obiekt może przy wymianie zostać podzielony inaczej i otrzymać inne grupowanie. Numer części i jej przesunięcie klatek interpretujemy w ramach konkretnej grupy.

## Przykład rozwiązany
Fikcyjny obiekt S ma sześć klatek. Podział P zawiera dwie części po trzy klatki: 1–3 i 4–6. Podział Q tego samego S zawiera trzy części po dwie: 1–2, 3–4 i 5–6. W obu grupach „część 2” jest poprawnym numerem, ale obejmuje inny zakres. Dwie części z numerem 2 nie są zamienne.

## Ćwiczenie samodzielne
Wyciąg metadanych zawiera P1 (przesunięcie 0, liczba klatek 3, z 2 części), Q2 (przesunięcie 2, liczba klatek 2, z 3 części) i Q3 (przesunięcie 4, liczba klatek 2, z 3 części). Wszystkie wpisy wskazują S. Przesunięcie liczymy od zera, a klatki na liście od jedynki.
1. Podaj zakres klatek każdego dostępnego wpisu.
2. Czego brakuje w każdej grupie?
3. Czy można oznaczyć P jako kompletne, dopisując Q2 lub Q3?

## Odpowiedź i uzasadnienie
P1 obejmuje klatki 1–3; Q2 obejmuje 3–4; Q3 obejmuje 5–6. W P brakuje P2 (4–6), w Q brakuje Q1 (1–2 w opisanym podziale). Żadna część Q nie jest elementem P. Próba dopisania Q2 powoduje także nakładanie klatki 3, a dopisanie samego Q3 zostawia lukę przy klatce 4. Nawet jeśli po ręcznym zestawieniu zakresów uzyskasz pokrycie, nie oznacza to kompletności żadnej z grup zapisanych w DICOM.

Źródło: [DICOM PS3.3, C.7.6.16.1.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html#sect_C.7.6.16.1.3). Litery zastępują techniczne identyfikatory; nie używano obrazów ani danych klinicznych.
