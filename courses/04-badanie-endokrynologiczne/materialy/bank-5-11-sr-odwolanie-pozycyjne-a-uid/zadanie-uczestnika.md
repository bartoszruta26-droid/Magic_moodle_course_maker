# Moduł 5.11. DICOM SR: pozycja w raporcie nie jest identyfikatorem obiektu

**Cel:** rozwiązać wewnętrzne odwołanie pozycyjne w syntetycznym drzewie DICOM SR i sprawdzić, co zmienia przestawienie elementów. Zadanie: 8 punktów.

## Teoria

W DICOM SR relacja *by-reference* może wskazywać istniejący element treści przez `Referenced Content Item Identifier (0040,DB73)`. Wskazanie opisuje ścieżkę pozycji w konkretnym drzewie: korzeń ma numer 1, kolejne liczby oznaczają pozycje w sekwencji dzieci, liczone od 1. Nie jest to UID osobnego obiektu DICOM ani numer klatki. Poniższe drzewa są fragmentami dydaktycznymi, bez pokazywania źródłowego elementu relacji i reguł konkretnego szablonu SR.

## Rozwiązany przykład

Pod korzeniem pierwsza grupa to „Opis”, druga to „Pomiary”. W grupie „Pomiary” pierwsze dziecko to „Odczyt A”, drugie „Odczyt B”. Ścieżka `1.2.2` oznacza więc „Odczyt B”. Jeżeli w nowej kopii pod korzeń przed „Pomiary” zostanie dodana grupa „Uwagi”, „Odczyt B” przeniesie się pod `1.3.2`. Stara ścieżka nie wskazuje go automatycznie.

## Zadanie

Kolejność dzieci korzenia przed zmianą:

1. „Warunki”, z jednym dzieckiem „Godzina”.
2. „Fantom”, z dziećmi „Odczyt X”, „Odczyt Y” w tej kolejności.
3. „Dokumentacja”, z jednym dzieckiem „Zdjęcie próbne”.

W kopii ćwiczeniowej w grupie „Fantom” dodano „Opis skali” **przed** „Odczytem X”; inne pozycje pozostają w tej samej kolejności.

1. Co wskazywała ścieżka `1.2.2` w pierwszym drzewie?
2. Co wskazuje `1.2.2` w kopii i jaka ścieżka w kopii wskazuje „Odczyt Y”?
3. Czy ścieżka `1.3.1` oznacza numer klatki obrazu albo UID obiektu? Wyjaśnij.
4. Jaką kontrolę wykonasz przy porównaniu odwołania w dwóch wersjach raportu, jeżeli ścieżka tekstowo się nie zmieniła?

Nazwy i dane są fikcyjne. Nie stosuj ćwiczenia jako oceny obrazu klinicznego.
