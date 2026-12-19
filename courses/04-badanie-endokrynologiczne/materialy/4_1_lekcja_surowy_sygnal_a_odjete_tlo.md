# 4.1. Sygnał surowy a sygnał po odjęciu tła

**Cel:** w papierowym modelu dobierzesz równanie do rodzaju sygnału i rozpoznasz dwukrotne odjęcie tego samego tła. Nie wykonujemy żadnych oznaczeń; liczby i jednostki są umowne.

## Teoria

Sygnał może mieć wartość różną od zera nawet wtedy, gdy model nie zawiera oznaczanej substancji. W metrologii próbka ślepa kalibracyjna pomaga opisać sygnał niezwiązany z tą substancją. W tym ćwiczeniu zakładamy **stałe tło addytywne**, już uwzględnione w równaniu dla sygnału surowego. Jeśli odjęto to samo tło od danych, trzeba użyć równania dla sygnału po korekcie. W rzeczywistej metodzie sposób korekty zależy od zastosowanej kalibracji, rodzaju próby ślepej i dokumentacji metody.

## Rozwiązany przykład

W modelu A sygnał surowy to `S = 2c + 6`. Sygnał po korekcie to `S′ = S − 6`, a więc `S′ = 2c`. Dla odczytu surowego 16:

- Równanie surowe: `c = (16 − 6)/2 = 5`.
- Po jednokrotnym odjęciu tła: `S′ = 10`, więc `c = 10/2 = 5`.
- Gdyby do równania surowego podstawić skorygowany sygnał 10, wyszłoby `(10 − 6)/2 = 2`. To efekt dwukrotnego odjęcia modelowego tła, nie kolejne oznaczenie.

## Samodzielna praktyka

W modelu B równanie surowe to `S = 4c + 8`. Odczyt surowy wyniósł 20.

1. Oblicz stężenie umowne z sygnału surowego i z sygnału po odjęciu tła.
2. Jaki wynik dałoby podanie sygnału po korekcie do równania surowego?
3. W dodatkowym wierszu jest tylko liczba 12, bez informacji o korekcie. Czy można wybrać jedno stężenie?

### Odpowiedź i uzasadnienie

1. `(20 − 8)/4 = 3`; po korekcie sygnał to 12, więc `12/4 = 3`.
2. `(12 − 8)/4 = 1`. Tło odjęto dwa razy, ale liczba ta nie opisuje nowej próbki.
3. Nie. Jeżeli 12 jest sygnałem surowym, otrzymasz 1; jeżeli po korekcie, otrzymasz 3. Zapisz oba warunkowe rozwiązania i odnotuj, że brakuje informacji o rodzaju sygnału.

Źródło pojęcia: [Eurachem, *Blanks in Method Validation*, §2.1: Calibration blank](https://eurachem.org/images/stories/Guides/pdf/MV_Guide_Blanks_supplement_EN.pdf#page=10).
