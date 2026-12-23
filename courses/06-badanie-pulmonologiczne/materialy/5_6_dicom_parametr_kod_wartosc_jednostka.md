# 5.6. Ta sama liczba nie musi opisywać tego samego parametru

**Cel:** Porównasz dwa wpisy parametrów rekonstrukcji, sprawdzając kolejno nazwę kodowaną, wartość i jednostkę.

## Teoria

W DICOM wieloenergetycznego CT opcjonalna sekwencja parametrów przetwarzania może opisywać ustawienia jako pozycje treści. Pozycja może rozdzielać kodowaną nazwę parametru, typ wartości, a dla liczby również jednostkę. Porównanie samej liczby albo wyświetlanej nazwy może prowadzić do błędnego dopasowania. Sprawdź najpierw tożsamość parametru, potem zgodność jednostek i ewentualne przeliczenie. Zgodność jednej pozycji nie oznacza identyczności całej konfiguracji ani obrazu.

## Przykład rozwiązany

W fikcyjnym modelu dwa eksporty opisują ten sam parametr w szkolnym słowniku S, kod P1. Jeden podaje 0,6 mm, drugi 600 µm. Ponieważ 1 mm = 1000 µm, widoczna pozycja jest zgodna mimo różnych liczb w tabeli. Nie wynika z tego, że pozostałe ustawienia są takie same.

## Ćwiczenie samodzielne

Tabela pokazuje po jednej pozycji z czterech fikcyjnych eksportów. W każdym wpisie rodzina i wersja algorytmu są takie same; oznaczenie P1 lub P2 porównujemy tylko w ramach wskazanego słownika.

| Wpis | Słownik i kod | Tekst prezentacyjny | Wartość |
| --- | --- | --- | --- |
| A | S/P1 | Odstęp modelowy | 0,8 mm |
| B | S/P1 | Odstęp | 800 µm |
| C | S/P2 | Odstęp modelowy | 0,8 mm |
| D | S/P1 | Odstęp modelowy | 0,8; jednostki nie ma w wyciągu |

Porównaj każdy wpis z A. Wskaż pozycję zgodną, tę o innym kodzie oraz tę, dla której brakuje informacji. Czy z tabeli wynika pełna zgodność któregokolwiek eksportu?

## Odpowiedź i uzasadnienie

**B** przedstawia ten sam parametr i po przeliczeniu 800 µm = 0,8 mm; inny tekst nie zmienia zgodności. **C** ma inny kod; zgodna liczba i napis nie dowodzą, że opisuje ten sam parametr. Dla **D** potrzebna jest jednostka z wiarygodnego źródła, bez zakładania, że wynosi mm. Żaden wiersz nie dostarcza całego zestawu ustawień. Wniosek dotyczy metadanych, nie jakości ani interpretacji obrazu.

Źródła: [DICOM PS3.3, C.8.15.3.12](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html) oraz [makro pozycji treści, 10.2](https://dicom.nema.org/medical/Dicom/current/output/chtml/part03/sect_10.2.html). Kody i wartości są fikcyjne.
