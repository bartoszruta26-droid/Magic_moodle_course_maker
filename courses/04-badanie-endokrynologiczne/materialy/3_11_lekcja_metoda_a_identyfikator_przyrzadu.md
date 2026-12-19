# 3.11. Metoda pomiaru a identyfikator przyrządu

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Ta sama jednostka a miejsce pomiaru](3_11_lekcja_ta_sama_jednostka_a_miejsce_pomiaru.md).

## Cel

Po lekcji rozdzielisz w zapisie pomiaru: wynik, metodę jego uzyskania i przyrząd. Wskażesz, której informacji brakuje, zanim porównasz dwa wpisy.

## Teoria

**Wynik** mówi, co odczytano. **Metoda** opisuje, jak uzyskano obserwację. **Identyfikator przyrządu** wskazuje, którego urządzenia użyto. Ten sam przyrząd może umożliwiać różne sposoby wykonania pomiaru, a tę samą metodę można wykonać różnymi egzemplarzami urządzenia. To nie znaczy, że każdy egzemplarz daje identyczne wyniki. W standardzie dokumentacji HL7 FHIR te informacje są oddzielone; sposób wykonania może też wynikać z właściwie dobranego kodu obserwacji. W poniższych papierowych kartach nie ma kodów, które uzupełniałyby brakujący opis.

## Przykład rozwiązany

W fikcyjnym modelu z ruchomym łącznikiem są dwa wpisy „60°”, oba z czytnika **P-01**. W pierwszej karcie zapisano **odczyt pojedynczej klatki po zatrzymaniu modelu i ustawieniu wskazanego znacznika jako zera**. Druga ma tylko wynik i nazwę czytnika. Wiemy, że liczby i przyrząd są takie same. Nie wiemy, czy zastosowano tę samą metodę, w tym ustawienie zera. W notatce wpisujemy „metoda drugiej próby nieudokumentowana”, a nie „powtórzono tę samą metodę”.

## Praktyka samodzielna

Uporządkuj poniższe fikcyjne karty:

| Karta | Zapis |
|---|---|
| A | 45°; czytnik P-01; pojedyncza odczytana klatka po zatrzymaniu; zero na znaczniku X |
| B | 45°; czytnik P-02; pojedyncza odczytana klatka po zatrzymaniu; zero na znaczniku X |
| C | 45°; czytnik P-01; maksimum w całej sekwencji ruchu; zero na znaczniku X |
| D | 45°; czytnik P-01; metoda nieopisana |

1. Które dwie karty dokumentują tę samą metodę przy różnych przyrządach? Czy wynika z tego, że przyrządy są zamienne?
2. Które dwie karty z opisem metody mają ten sam przyrząd, ale inną metodę? Wskaż różnicę.
3. Napisz jedno neutralne pytanie uzupełniające dla D. Czy pole „metoda” można wypełnić, kopiując treść A?

## Odpowiedzi z uzasadnieniem

1. **A i B.** Opisy metody są takie same, urządzenia różne. Jeden równy wynik nie ocenia zamienności przyrządów; przed porównaniem warto znać również warunki i informacje o sprawdzeniu urządzeń.
2. **A i C.** Ten sam P-01 i znacznik X, ale A dotyczy jednej klatki po zatrzymaniu, C maksimum ze wszystkich klatek.
3. **Przykład:** „Jak wybrano odczyt i gdzie ustawiono punkt zerowy?”. Nie kopiujemy opisu A, bo zgodność identyfikatora przyrządu nie dowodzi powtórzenia metody.

Źródło: [HL7 FHIR R5, Observation.method i Observation.device](https://hl7.org/fhir/observation-definitions.html#Observation.method). To ćwiczenie z opisu papierowego modelu, nie instrukcja pomiaru lub interpretacji klinicznej.
