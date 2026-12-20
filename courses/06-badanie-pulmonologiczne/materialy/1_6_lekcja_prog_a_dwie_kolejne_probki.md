# 1.6. Próg w jednej próbce a dwa kolejne przekroczenia

**Cel:** wyznaczyć chwilę oznaczenia zdarzenia na papierowym przebiegu, gdy reguła wymaga dwóch kolejnych próbek ponad progiem.

## Teoria

Próg amplitudy odpowiada na pytanie „czy ta liczba jest dostatecznie duża?”. Warunek kolejnych próbek dodaje drugie pytanie: „czy przekroczenie powtórzyło się bez przerwy w odczytach?”. Może ograniczyć oznaczanie samotnych skoków, ale opóźnia oznaczenie i może pominąć rzeczywiste krótkie zdarzenie. Nie jest tym samym co histereza, która stosuje dwa różne progi amplitudy zależnie od stanu.

W tym zadaniu próbkujemy raz na sekundę. Oznaczenie występuje w chwili **drugiego kolejnego poprawnego odczytu powyżej 10**. Wartość dokładnie 10 nie jest przekroczeniem. Dołek lub brak zaplanowanej próbki zeruje licznik. To umowna reguła oznaczania na potrzeby ćwiczenia, nie model alarmu klinicznego.

## Rozwiązany przykład

| Czas (s) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Odczyt | 8 | 12 | 9 | 11 | 13 | 9 |
| Licznik kolejnych przekroczeń | 0 | 1 | 0 | 1 | 2 | 0 |

Reguła jednej próbki zaznaczyłaby pierwsze przekroczenie w 1. s. Reguła dwóch zaznacza dopiero w 4. s., o sekundę po początku pary. Dwa odczyty ponad progiem nie dowodzą, że wartość pozostawała ponad nim w każdej chwili pomiędzy próbkami.

## Zadanie

Kolejne czasy to 0, 1, 2, 3, 4, 5 i 6 s. Odczyty wynoszą odpowiednio: **9, 12, brak, 12, 10, 11, 12**.

1. Wypisz licznik dla każdej sekundy i wskaż chwilę pierwszego oznaczenia.
2. Czy odczyty 12 z sekund 1 i 3 tworzą parę? Wyjaśnij.
3. Jeśli w 4. s zamiast 10 byłoby 11, kiedy pojawiłoby się pierwsze oznaczenie?

## Odpowiedź i uzasadnienie

1. Licznik wynosi **0, 1, 0, 1, 0, 1, 2**. Pierwsze oznaczenie pojawia się w **6. s**.
2. Nie. Między nimi brakuje zaplanowanego odczytu. Brak danych nie dowodzi ani spadku, ani utrzymania stanu; zerowanie to reguła tego ćwiczenia.
3. W **4. s**, bo wtedy dwa kolejne ważne odczyty z 3. i 4. s byłyby powyżej 10. Użycie warunku „co najmniej 10” dałoby inny wynik, ale to nie jest nasza reguła.

Przebieg jest wymyślony i ma jednostki umowne. Nie służy do ustawiania progów w urządzeniach ani oceny osoby badanej.

Źródła idei technicznych (nie ustawień medycznych): [TI o histerezie](https://www.ti.com/document-viewer/lit/html/SNOA997) i [Microchip o filtracji stanu przez kolejne próbki](https://ww1.microchip.com/downloads/aemdocuments/documents/fpga/core-docs/Actel/SmartFusionMSS/MSS_ACE/mss_ace_config_ug_1.pdf#page=17). W przykładzie obowiązuje jawnie przyjęta wyżej reguła, a nie zachowanie konkretnego układu.
