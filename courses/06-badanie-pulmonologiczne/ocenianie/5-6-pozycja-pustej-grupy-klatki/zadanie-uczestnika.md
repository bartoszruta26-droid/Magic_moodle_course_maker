# 5.6. Puste miejsce nadal wskazuje klatkę (8 pkt)

**Cel:** Rozpoznasz, kiedy usunięcie pustej pozycji przesuwa przypisanie metadanych do następnej klatki.

## Teoria

W wieloklatkowym DICOM pozycje w sekwencji `Per-Frame Functional Groups Sequence` odpowiadają klatkom według ich kolejności. Jeśli sekwencja została uwzględniona, liczba jej elementów odpowiada liczbie klatek. Pusty element nie skraca sekwencji i nie nadaje wartości domyślnej. Gdy wszystkie grupy przy klatkach są puste, standard dopuszcza pominięcie całej sekwencji; to inna sytuacja niż usunięcie pierwszej pustej pozycji przy późniejszej niepustej. W symulacji używamy wyłącznie fikcyjnej grupy G, którą wolno pominąć przy pojedynczej klatce.

## Przykład rozwiązany

Obraz ma trzy klatki. Zapis `[G=A, pusty, G=C]` przypisuje C do klatki 3. Zapis `[G=A, G=C]` ma tylko dwa elementy dla trzech klatek i nie pozwala obronić pierwotnego przypisania. Nie uzupełniamy brakującej pozycji przez zgadywanie.

## Zadanie

Makieta eksportera obsługuje cztery klatki. Poza grupą G nie ma w niej żadnych grup właściwych klatkom. Oceń wyłącznie regułę liczby i pozycji elementów, nie cały format instancji.

| Eksport | Sekwencja według kolejności |
| --- | --- |
| P | `[pusty, G=M, pusty, G=N]` |
| Q | `[G=M, G=N]` |
| R | Pominięta; niezależna kompletna kontrola potwierdziła, że wszystkie cztery pozycje byłyby puste |

1. Przypisz wartości M i N w P do numerów klatek; co oznaczają pozostałe pozycje? (3 pkt)
2. Wskaż błąd Q i wyjaśnij, dlaczego samo porównanie kolejności dwóch wartości nie potwierdza ich przypisania klatkom. (2 pkt)
3. Oceń R w podanym zakresie. (1 pkt)
4. Zapisz praktyczną regułę raportowania: co wiesz z P i co zrobić z Q bez odczytu źródła? (2 pkt)

Źródło: [DICOM PS3.3, tabela C.7.6.16-1 i sekcja C.7.6.16.1.1–2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Dane są syntetyczne, bez obrazów medycznych.
