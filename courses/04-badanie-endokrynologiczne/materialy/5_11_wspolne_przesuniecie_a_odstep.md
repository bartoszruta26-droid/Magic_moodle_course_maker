# 5.11. Wspólne nieznane przesunięcie może nie zmieniać odstępu

W fikcyjnym rejestrze obrazowania wpis A podaje 10:12, a B 11:18 tego samego dnia. Każdy zapis może mieć przesunięcie +01:00 albo +02:00 względem UTC. Rozpatrz osobno dwa ustalenia audytu.

| Ustalenie | Możliwe odstępy B minus A |
| --- | --- |
| Oba urządzenia używały tego samego przesunięcia, choć nie wiadomo którego. | Dokładnie 66 minut. |
| Każde urządzenie mogło używać innego przesunięcia i brak dowodu powiązania. | 6, 66 albo 126 minut. |

**Zadanie:** czy przy wspólnym przesunięciu można wpisać dokładne godziny UTC? Co można stwierdzić przy przesunięciach niezależnych?

**Klucz:** wspólne przesunięcie znika przy odejmowaniu, choć godziny UTC pozostają nieustalone. Dla niezależnych przesunięć różnica wynosi 6 minut przy A +01:00 i B +02:00, a 126 minut przy A +02:00 i B +01:00. W każdym wariancie B nastąpił po A. Nie używaj dokładnego odstępu 66 minut bez dowodu wspólnego przesunięcia. To ćwiczenie o dokumentowaniu, nie ocena badania.

Zobacz też: [Pewna kolejność, ale nieznana dokładna godzina](5_11_pewna_kolejnosc_bez_ustalonej_godziny.md).
