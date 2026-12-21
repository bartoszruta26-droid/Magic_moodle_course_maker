# Moduł 34. Taki sam odczyt zerowy nie oznacza takiej samej kalibracji

**Cel:** z tabeli odczytów obliczysz przesunięcie tła i zmianę sygnału na jednostkę, a następnie rozstrzygniesz, czy wystarczy odjąć tło.

## Teoria

W symulatorze występuje sygnał niezależny od badanego znacznika (tło) i zmiana sygnału związana z ilością znacznika. Jeżeli w rozpatrywanym zakresie zależność jest liniowa, wartość przy zerowej ilości pokazuje tło, a nachylenie mówi, o ile wzrośnie wskazanie po dodaniu jednej jednostki. Odjęcie tła przesuwa linię w dół, ale nie zmienia nachylenia. Rzeczywista ocena kalibracji wymaga większej liczby punktów i powtórzeń; stąd nie wyciągamy wniosków o żadnym rzeczywistym badaniu.

## Przykład rozwiązany

Na papierze symulujemy czytnik znacznika. Wszystkie liczby są fikcyjne; nie używamy próbek ani aparatury.

| Ilość znacznika | Odczyt w otoczeniu A | Odczyt w otoczeniu B |
|---:|---:|---:|
| 0 | 4 | 4 |
| 2 | 10 | 8 |
| 4 | 16 | 12 |

Tło w obu otoczeniach wynosi 4. Po odjęciu tła przy ilości 4 pozostaje 12 w A i 8 w B. Nachylenia to odpowiednio 12 ÷ 4 = 3 i 8 ÷ 4 = 2. Jeśli użyjemy nachylenia A dla odczytu 12 w B, wynik wyniesie (12 − 4) ÷ 3 = 2⅔ zamiast 4. Zgodność przy zerze nie wystarcza do przeniesienia kalibracji.

## Ćwiczenie samodzielne

Dla ilości 0, 3 i 6 wzorzec zwraca odpowiednio 1, 7 i 13. Otoczenie C zwraca 5, 11 i 17, a otoczenie D zwraca 1, 4 i 7. Oblicz tło i nachylenie każdej serii. W której serii wystarczy odjąć właściwe tło i zastosować nachylenie wzorca? Co wskaże wzorzec dla odczytu 7 z otoczenia D?

## Odpowiedź i uzasadnienie

Wzorzec: tło 1, nachylenie (13 − 1) ÷ 6 = 2. C: tło 5, nachylenie (17 − 5) ÷ 6 = 2. D: tło 1, nachylenie (7 − 1) ÷ 6 = 1. Korekta tła wystarczy dla C, bo nachylenie jest takie samo jak wzorca. D wymaga innego nachylenia: użycie wzorca daje (7 − 1) ÷ 2 = 3 zamiast 6. Każdy punkt środkowy jest zgodny z prostą w tabeli; to element symulacji, nie dowód liniowości rzeczywistych pomiarów.

Źródło pojęć: [Eurachem, The Fitness for Purpose of Analytical Methods, wyd. 3, 2025, sekcja 5.2.3](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf#page=30).
