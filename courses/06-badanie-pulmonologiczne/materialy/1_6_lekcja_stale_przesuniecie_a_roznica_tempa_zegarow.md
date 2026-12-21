# 1.6. Jedno uzgodnienie zegarów nie sprawdza ich tempa

**Cel:** odróżnić stałą różnicę wskazań od zmiany tej różnicy w czasie, zanim porówna się zdarzenia z dwóch fikcyjnych rejestratorów.

## Teoria

Dwa urządzenia mogą zapisać ten sam wspólny znacznik z inną wartością czasu. Pierwsza para wskazań mówi o przesunięciu w chwili tego znacznika. Druga para może pokazać, że różnica się zmieniła. Odjęcie jednej stałej jest poprawną korektą tylko w modelu, w którym różnica pozostaje stała. Jeżeli różnica rośnie, możliwe są m.in. względna różnica tempa zegarów, błąd rozpoznania znacznika albo zmiana opóźnienia rejestracji. Nie można z dwóch punktów ustalić całego przebiegu zmian ani wskazać winnego urządzenia. [NIST, Time and Frequency from A to Z: Frequency Offset](https://www.nist.gov/pml/time-and-frequency-division/popular-links/time-frequency-z/time-and-frequency-z-f).

## Rozwiązany przykład

W papierowej symulacji wspólny znacznik startu ma wskazania: A = 10 s, B = 13 s. Znacznik końcowy: A = 70 s, B = 73 s. W obu parach różnica B−A to 3 s, a od startu do końca każdy rejestr pokazuje 60 s. Odjęcie 3 s uzgadnia te dwa punkty. Nie jest to dowód, że zegary zawsze były zgodne między znacznikami albo w kolejnym zapisie.

## Ćwiczenie samodzielne

W drugiej symulacji współdzielone znaczniki mają takie wskazania:

| Znacznik | Rejestr A (s) | Rejestr B (s) |
|---|---:|---:|
| Start | 100 | 104 |
| Koniec | 160 | 166 |

1. Oblicz B−A na początku i na końcu.
2. Ile czasu między znacznikami pokazuje każdy rejestr? Ile pozostanie błędu na końcu, jeśli od całego B odejmiemy tylko początkowe przesunięcie?
3. Dopisz jedno zdanie z uczciwym ograniczeniem do fikcyjnego raportu.

## Odpowiedź i uzasadnienie

1. **4 s na początku, 6 s na końcu**.
2. A pokazuje **60 s**, B **62 s**. Po odjęciu 4 s końcowe B staje się 162 s, czyli pozostaje **2 s różnicy** względem A.
3. „Na dwóch wspólnych znacznikach różnica wzrosła o 2 s; stała korekta nie wystarcza do uzgodnienia zapisu, a przyczyna wymaga sprawdzenia”. Jeśli nie potwierdzono, że symbole oznaczają te same zdarzenia, trzeba najpierw zweryfikować dopasowanie, a nie poprawiać osi czasu na oko.

Ćwiczenie nie dotyczy realnego sprzętu medycznego i nie służy wyznaczaniu kluczowych odstępów w dokumentacji pacjenta.
