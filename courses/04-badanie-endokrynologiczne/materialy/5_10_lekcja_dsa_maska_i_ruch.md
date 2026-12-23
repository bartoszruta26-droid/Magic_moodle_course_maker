# 5.10. Angiografia subtrakcyjna: co zostaje po odjęciu tła?

**Cel:** uczestnik potrafi wyjaśnić na papierowym modelu, dlaczego przesunięcie pomiędzy obrazem odniesienia i obrazem z kontrastem może stworzyć pozorną zmianę oraz jak uwzględnić to ograniczenie w odczycie raportu.

## Teoria

Cyfrowa angiografia subtrakcyjna (DSA) uwidacznia naczynia przez przetworzenie obrazu odniesienia (maski) i obrazu zawierającego kontrast. Odpowiednie zestawienie obrazów pozwala ograniczyć nakładanie tła anatomicznego. Jeśli struktury tła przesunęły się między rejestracjami, ich brzegi mogą pozostać widoczne na obrazie różnicowym. Można otrzymać sygnał, który nie odpowiada naczyniu.

W rzeczywistej aparaturze przetwarzanie jest bardziej złożone niż prosty model liczbowy poniżej. Widoczna różnica nie jest sama w sobie dowodem kontrastu w naczyniu, niedrożności ani zmiany wydzielania hormonów. Interpretacja obrazu wymaga oceny jakości i zgodności z pozostałymi danymi przez specjalistę.

## Przykład rozwiązany (model arytmetyczny)

Wyobraź sobie cztery ponumerowane pola kartki. Liczby są umownymi wartościami, bez jednostki radiologicznej.

| Obraz | Pole 1 | Pole 2 | Pole 3 | Pole 4 |
|---|---:|---:|---:|---:|
| Maska | 0 | 6 | 0 | 0 |
| Zgodne tło + nowy sygnał | 0 | 6 | 4 | 0 |
| Różnica | 0 | 0 | 4 | 0 |

Po odjęciu maski tło w polu 2 znika, a nowy sygnał w polu 3 pozostaje. W drugim modelu niczego nie dodano, lecz tło przesunięto z pola 2 do 3: obraz [0,0,6,0]. Po odjęciu maski wynik to [0,−6,6,0]. Dwie różnice powstały mimo braku nowego sygnału. To pokazuje, czemu zgodność przestrzenna ma znaczenie.

## Zadanie samodzielne

Dla wszystkich kart użyj maski [0, 5, 0, 0]. Oblicz obraz minus maska. Określ, czy różnica wynika wyłącznie z nowego sygnału przy zgodnym tle, przesunięcia tła, obu zjawisk, czy żadnego. Mechanizm podano celowo; w realnym obrazie nie wolno go ustalać tylko na podstawie tych liczb.

| Karta | Obraz | Znane warunki fikcyjnego modelu |
|---|---|---|
| A | [0,5,0,3] | zgodne tło, dodano 3 w polu 4 |
| B | [5,0,0,0] | tło przesunięte z pola 2 do 1 |
| C | [0,0,5,3] | tło przesunięte do pola 3, dodano 3 w polu 4 |
| D | [0,5,0,0] | identyczne obrazy |

Następnie przeczytaj fikcyjny raport E: „Na obrazie różnicowym widoczne linie w okolicy nadnercza; znaczny artefakt ruchowy, ocena drobnych naczyń ograniczona.” Zapisz jedno zdanie, które zachowuje ograniczenie i nie przypisuje zmiany hormonalnej.

## Odpowiedź i uzasadnienie

- A: [0,0,0,3], nowy sygnał przy zgodnym tle.
- B: [5,−5,0,0], wyłącznie przesunięcie.
- C: [0,−5,5,3], przesunięcie tła i nowy sygnał współistnieją.
- D: [0,0,0,0], w modelu brak różnicy. W rzeczywistym badaniu niewidoczność sygnału nie jest samodzielnym dowodem braku patologii.
- E: „Opis zaznacza ograniczenie oceny drobnych naczyń przez artefakt ruchowy; sam obraz nie ustala czynności hormonalnej, potrzebna interpretacja specjalistyczna.”

**Granica kompetencji:** ćwiczenie wyłącznie na kartce, bez urządzeń, kontrastu, realnych badań lub sugerowania powtórzenia konkretnej procedury. Decyzję o jakości, ewentualnych dalszych badaniach i korelacji hormonalnej podejmuje właściwy zespół kliniczny.

### Źródła

- Beier i wsp., Registered image subtraction for CT-, MR- and coronary angiography, European Radiology (1997), badanie porównawcze: https://pubmed.ncbi.nlm.nih.gov/9000404/
- Taleb i wsp., A 3D space-time motion evaluation for image registration in digital subtraction angiography (2001), badanie nad artefaktami ruchowymi: https://pubmed.ncbi.nlm.nih.gov/11179698/
