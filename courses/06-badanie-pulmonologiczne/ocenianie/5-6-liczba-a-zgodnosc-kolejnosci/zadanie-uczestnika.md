# 5.6. Liczba się zgadza, ale czy przypisano właściwą klatkę? (8 pkt)

**Cel:** sprawdź, czy kolejność metadanych odpowiada kolejności klatek, korzystając z niezależnego punktu odniesienia.

## Teoria i przykład

W wieloklatkowym DICOM pierwszy element sekwencji `Per-Frame Functional Groups Sequence` opisuje pierwszą klatkę, drugi drugą itd. Kontrola liczby pozycji nie wykrywa zamiany ich miejsc. W ćwiczeniu litery są umownymi znacznikami makiety, nie nazwami parametrów klinicznych.

**Przykład:** dwie klatki w niezmienionej kolejności mają w rejestrze odpowiednio znaczniki A i B. Lista [B, A] przechodzi test liczby oraz test obecności obu znaczników, ale przypisuje je do niewłaściwych klatek.

## Zadanie

Makieta ma cztery klatki. Niezależny rejestr powstał przed eksportem dla **tej samej kolejności klatek**. Potwierdza: klatka 1 → L, 2 → M, 3 → L, 4 → N. Zweryfikowano, że żaden z dwóch eksportów nie zmienił kolejności klatek. Zmieniać mogły się tylko pozycje w sekwencji metadanych.

- **Eksport X:** [L, L, M, N].
- **Eksport Y:** [L, M, L, N].

1. Czy oba eksporty przechodzą kontrolę liczby elementów i liczby wystąpień poszczególnych liter? Uzasadnij dla L. **(2 pkt)**
2. Porównaj każdą pozycję z rejestrem: gdzie X się nie zgadza i który eksport jest zgodny? **(3 pkt)**
3. Gdyby zniknął niezależny rejestr, co nadal można stwierdzić o X i czego nie można potwierdzić? Podaj jedno zdanie do protokołu. **(3 pkt)**

Źródło: [DICOM PS3.3 C.7.6.16.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Bez obrazów medycznych i wniosków klinicznych.
