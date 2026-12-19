# Moduł 70 · Dwa zegary: inny początek czy inne tempo?

**Cel:** obliczysz różnicę między wskazaniami dla tego samego zdarzenia i sprawdzisz, czy wystarczy odjąć jedną stałą. To fikcyjny dziennik dwóch rejestratorów, bez pomiarów fizjologicznych.

## Teoria

Dwa zegary mogą w tej samej chwili pokazywać inne liczby, mimo że odmierzają kolejne sekundy tak samo. Wtedy różnica odczytów dla kolejnych **tych samych zdarzeń** jest stała. Jeżeli różnica rośnie, jednorazowe wyrównanie nie wystarcza w tych danych. Na papierze licz w obu tabelach `B − A`. Jeżeli A jest przyjętym zegarem odniesienia, zmianę różnicy na jednostkę czasu oszacujesz z dwóch dopasowanych zdarzeń. [RFC 2330, §10](https://www.rfc-editor.org/rfc/rfc2330.html#section-10) odróżnia przesunięcie wskazań od różnicy tempa zegarów.

## Przykład rozwiązany

W zapisie I znacznik startu ma A = 0 ms i B = 30 ms, a wspólna kreska po 5000 ms ma A = 5000 ms i B = 5030 ms. Różnica wynosi dwa razy **30 ms**. Odjęcie 30 ms od B dopasowuje oba znaczniki. Nie dowodzi to, że każdy punkt pomiędzy nimi był zgodny.

## Samodzielna praktyka

Zakładamy, że papierowe znaczniki X, Y i Z są prawidłowo sparowane, a odczyty dokładne w modelu.

| Wspólne zdarzenie | A [ms] | B [ms] |
|---|---:|---:|
| X | 0 | 30 |
| Y | 5000 | 5040 |
| Z | 10000 | 10050 |

1. Oblicz B − A dla wszystkich zdarzeń.
2. Odejmij początkowe 30 ms od B. Jakie niedopasowanie pozostanie przy Z? O ile na sekundę zegara A zmieniała się różnica w tym oknie?
3. Pojawia się czwarty wpis tylko z zegara B. Czy możesz z niego obliczyć rzeczywisty błąd względem A w tej chwili?

## Odpowiedź i uzasadnienie

1. **30, 40 i 50 ms**.
2. Po odjęciu 30 ms przy Z pozostaje **20 ms**. Różnica wzrosła o 20 ms w 10 s zegara A, czyli średnio **2 ms/s**. Stała poprawka wyrównuje X, ale nie Y ani Z.
3. **Nie.** Nie ma sparowanego odczytu A dla tego samego zdarzenia. Można co najwyżej przewidzieć różnicę z modelu stałego tempa, oznaczając wynik jako prognozę. W rzeczywistym zapisie opóźnienie rejestracji lub błędne parowanie może dać podobny wzór; bez dodatkowej kontroli nie przypisuj go automatycznie zegarowi.

To ćwiczenie o jakości danych. Nie jest procedurą kalibracji sprzętu ani dowodem działania biofeedbacku.
