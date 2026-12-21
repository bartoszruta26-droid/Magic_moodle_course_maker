# Klucz prowadzącego: dwie informacje w polu Image Type (8 pkt)

Pierwszy człon rozróżnia dane źródłowe (ORIGINAL) i obraz uzyskany z pikseli wcześniejszego obrazu (DERIVED). Drugi mówi, czy obraz jest bezpośrednim wynikiem badania (PRIMARY), czy powstał po badaniu (SECONDARY).

- **A: ORIGINAL, PRIMARY.** W opisanym przez standard przypadku stratnego pozyskania bezpośrednio z czujnika pierwszy człon pozostaje ORIGINAL; kompresja ma osobne oznaczenie.
- **B: DERIVED, SECONDARY.** Znamy zarówno wcześniejszy obraz pikselowy, jak i późniejsze utworzenie.
- **C: DERIVED, drugi człon nieustalony.** Czas odebrania powiadomienia nie dowodzi czasu utworzenia. Sprawdź zapis powstania obrazu lub wiarygodną informację o związku z badaniem. Nie zgaduj wartości i nie oceniaj przydatności klinicznej tylko z tych metadanych.

**Punktacja:** 2 pkt za dwa niezależne znaczenia; 2 za oba poprawnie uzasadnione człony A wraz z odróżnieniem kompresji; 2 za oba człony B; 2 za C (1 za pochodzenie i brak podstaw do drugiego członu, 1 za propozycję sprawdzenia i ostrożność kliniczną).

Źródło: [DICOM PS3.3, General Image Module: Image Type i Lossy Image Compression](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.html#sect_C.7.6.1.1.2). Klucz pozostaje osobno od materiału dla uczestnika.
