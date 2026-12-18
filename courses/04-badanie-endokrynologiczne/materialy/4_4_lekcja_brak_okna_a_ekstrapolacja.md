# 4.4. Brakujący fragment okna nie jest zerem

[Rozdział 4.4: badania moczu w endokrynologii](../4_4_badania_moczu_w_endokrynologii.md) · Czas: około 12 minut.

## Cel
W modelu dobowego zapisu odróżnisz sumę zaobserwowaną od sumy oszacowanej i pokażesz, dlaczego proste przeliczenie nie odtwarza brakujących godzin.

## Teoria
Jeżeli wynik oznacza ilość zgromadzoną w określonym przedziale czasu, na jego znaczenie wpływa, **czy cały przedział jest reprezentowany**. Brak zapisu to nie zero. Przeliczenie z krótszego okresu na dłuższy daje oszacowanie, które zależy od założenia o tym, co działo się w brakującym fragmencie. W rzeczywistych oznaczeniach dobowych, takich jak wolny kortyzol w moczu, kompletność okna ma znaczenie dla interpretacji. Poniżej używamy wyłącznie fikcyjnego zbiornika żetonów, nie symulujemy wykonania badania.

## Przykład rozwiązany
W symulacji w pierwszych 12 godzinach zarejestrowano 18 żetonów. W kolejnych sześciu zarejestrowano 6, a o ostatnich sześciu nic nie wiadomo. **24 żetony to suma z 18 zarejestrowanych godzin.** Gdyby w ostatnich sześciu było zero, dobowa suma wyniosłaby 24; gdyby było 12, wyniosłaby 36. Przemnożenie wyniku przez 24/18 daje 32, ale tylko przy założeniu, że niezaobserwowane godziny miały tę samą średnią częstość jak zaobserwowane. Nie jest to pomiar brakującego fragmentu.

## Praktyka samodzielna

| Zapis | 00:00–08:00 | 08:00–16:00 | 16:00–24:00 |
| --- | ---: | ---: | ---: |
| A | 6 | 10 | 8 |
| B | 6 | brak zapisu | 8 |
| C | 6 | 0 zapisane | 8 |

1. Podaj sumę zarejestrowaną dla każdej doby. Wskaż, w których zapisach jest także pełną sumą dobową.
2. Dla B oblicz oszacowanie przy założeniu równej średniej częstości w brakującym i obserwowanym czasie. Co dokładnie zakładasz?
3. Później dowiadujesz się, że brakujące okno B mogło zawierać od 3 do 11 żetonów. Podaj zakres całkowitej sumy, jeśli ta informacja jest prawidłowa.

## Odpowiedzi z uzasadnieniem

1. **A: 24, B: 14, C: 14.** Pełne są A i C. W C zero zostało odnotowane; w B nie znamy wartości.
2. **21**: z 16 godzin znamy 14, więc oszacowana ilość za brakujące osiem godzin wynosi 7. To założenie o średniej częstości, nie dowód.
3. **17–25**: do 14 dodajemy odpowiednio 3 i 11. To zakres warunkowy, nie odtworzony wynik.

W rzeczywistej ocenie laboratoryjnej nie uzupełniamy niekompletnego wyniku tą szkolną ekstrapolacją i nie wnioskujemy o rozpoznaniu. Źródło roli kompletności: [Endocrine Society, Diagnosis of Cushing’s Syndrome, wytyczne i materiały](https://www.endocrine.org/clinical-practice-guidelines/diagnosis-of-cushing-syndrome).
