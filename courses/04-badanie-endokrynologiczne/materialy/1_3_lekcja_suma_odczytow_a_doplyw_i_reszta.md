# 1.3. Lekcja: ta sama suma odczytów nie musi oznaczać tego samego dopływu

**Cel:** obliczyć całkowity dopływ z wielkości usuniętej i ze zmiany zapasu, nie myląc odczytu zapasu z odczytem dopływu.

## Teoria

W papierowym modelu pojedynczego zbiornika na początku każdego kroku odczytujemy zapas. Następnie usuwamy połowę tego zapasu i dopiero potem dokładamy nową porcję. Odczyt przed krokiem pozwala obliczyć, ile usunięto w tym kroku. Po wszystkich krokach bilans brzmi: **łączny dopływ = ilość usunięta + zapas końcowy − zapas początkowy**. Końcowy odczyt nie jest początkiem dodatkowego kroku.

## Przykład rozwiązany

Karty pokazują zapas na początku, po pierwszym kroku i po drugim: A: 8 → 6 → 5; B: 8 → 6 → 8. W obu usunięto 4 + 3 = 7 jednostek. Dopływ A wynosi 7 + 5 − 8 = 4, a B: 7 + 8 − 8 = 7 jednostek. Można to sprawdzić krok po kroku: pierwsza dokładka wynosi 2 w obu kartach, druga 2 w A i 5 w B.

## Zadanie do samodzielnego wykonania

W dwóch nowych kartach zastosowano tę samą kolejność i tę samą regułę połowy. C: 10 → 8 → 6; D: 12 → 6 → 6.

1. Oblicz łączną ilość usuniętą w każdej karcie.
2. Oblicz obie dokładki i łączny dopływ.
3. Wyjaśnij, dlaczego identyczna suma odczytów przed krokami oraz równy zapas końcowy nie wystarczają do stwierdzenia, że dopływy były równe.

## Odpowiedź i uzasadnienie

1. C: 5 + 4 = 9. D: 6 + 3 = 9.
2. C: dokładki 8 − 5 = 3 oraz 6 − 4 = 2, łącznie 5. D: 6 − 6 = 0 oraz 6 − 3 = 3, łącznie 3.
3. C kończy z ubytkiem netto 4, a D z ubytkiem netto 6 względem własnego początku. Przy jednakowym usuwaniu początkowe zapasy zmieniają rachunek dopływu: C = 9 + 6 − 10, D = 9 + 6 − 12.

Wartości są fikcyjnymi ilościami, nie stężeniami ani wynikami badań. Znany współczynnik usuwania jest założeniem modelu, a nie sposobem obliczania wydzielania u pacjenta. Kontynuacja lekcji [o nieznanym usuwaniu](1_3_lekcja_ten_sam_przebieg_a_nieznane_usuwanie.md).
