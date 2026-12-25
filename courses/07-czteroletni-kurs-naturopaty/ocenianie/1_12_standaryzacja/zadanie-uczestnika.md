# 1.12. Zadanie oceniane: współczynnik surowy, struktura i standaryzacja bezpośrednia

Powiązanie: [Medycyna społeczna, lekcje 1.12.3–1.12.6](../../1_12_medycyna_spoleczna.md). Semestr I, czteroletni kurs naturopaty. Czas 75 minut. Materiały: papier, ołówek i kalkulator. Wszystkie wartości, populacje i zdarzenia są abstrakcyjne, wymyślone. Nie są danymi medycznymi, statystykami gmin ani informacją o rzeczywistej skuteczności opieki. W zadaniu nie kontaktujemy się z rzeczywistymi osobami, nie przeprowadzamy diagnoz i nie wyciągamy zaleceń klinicznych.

## 🎯 Cel dydaktyczny

Uczestnik odróżnia surowy udział zdarzeń w populacji od udziałów w podgrupach i wskaźnika standaryzowanego z wykorzystaniem wspólnych wag. Potrafi wyjaśnić zmianę kierunku porównania po uwzględnieniu składu populacji, zastosować alternatywne wagi i rozpoznać, kiedy brakuje niezbędnych danych. Wynik potrafi przedstawić bez stygmatyzacji i bez przypisywania przyczyn na podstawie samych rachunków.

## 📚 Teoria: co oznacza porównanie populacji?

W medycynie społecznej ważne jest rozróżnianie informacji o rzeczywistej częstości zdarzeń w określonym zbiorze od prób porównań z innymi zbiorami. Jeżeli populacje mają inny skład, ich surowe wskaźniki mogą się różnić nawet wtedy, gdy współczynniki w odpowiednich podgrupach są takie same. Eurostat stosuje standaryzację wieku w statystykach umieralności, aby umożliwić bardziej porównywalną analizę zbiorowości o różnych strukturach wieku. CDC/NCHS opisuje metodę bezpośrednią jako ważenie współczynników swoistych dla warstw według jednej wybranej struktury standardowej. Wskaźnik standaryzowany jest indeksem porównawczym, nie automatycznie rzeczywistym ryzykiem lub liczbą zdarzeń w badanej populacji.

W tym zadaniu stosujemy wyłącznie uproszczony model dwóch warstw A i B, które nie oznaczają rzeczywistych grup wieku, cech zdrowotnych lub obywatelstwa. Każda karta należy do dokładnie jednej warstwy i ma jednoznaczny wynik dodatni albo ujemny, chyba że podano brak danych. Współczynniki wyrażamy jako liczbę kart z zaznaczoną cechą na 100 kart. Nie jest to współczynnik zapadalności oparty na osoboczasie. Wszystkie modele mają ten sam umowny czas obserwacji i definicję znacznika.

Współczynnik surowy otrzymujemy, dzieląc łączną liczbę dodatnich kart przez łączną liczbę kart i mnożąc przez 100. Współczynnik swoisty dla warstwy obliczamy tylko w odniesieniu do kart należących do danej warstwy. W standaryzacji bezpośredniej mnożymy każdy współczynnik swoisty przez odpowiednią wagę w populacji standardowej i sumujemy wyniki. Wagi muszą odnosić się do zgodnych warstw, być nieujemne i sumować się do jedności. Użycie innych wag dla każdego porównywanego zbioru niweczy cel tego konkretnego porównania.

Wynik surowy oraz standaryzowany odpowiadają na odmienne pytania. Pierwszy opisuje obserwowany zbiór, drugi: jaki indeks otrzymalibyśmy, gdybyśmy zastosowali wspólną strukturę wag do opisanych współczynników swoistych. Nie usuwamy surowego wskaźnika z raportu dlatego, że wartość standaryzowana układa się inaczej. Podajemy oba, ich jednostki, wagi i granice interpretacji.

## 🧩 Przykład rozwiązany, nieoceniany

Zbiór P ma 80 kart A, z których 8 dodatnich, oraz 20 kart B, w tym 10 dodatnich. Zbiór Q ma 20 kart A, w tym 2 dodatnie, oraz 80 kart B, w tym 40 dodatnich.

P: 18/100 = 18%. Q: 42/100 = 42%. W warstwie A obie populacje mają 10% dodatnich, w warstwie B obie 50%. Gdy zastosujemy wspólne wagi po 0,5, otrzymujemy dla obu 0,5 × 10% + 0,5 × 50% = 30%. Surowe udziały różnią się o 24 punkty procentowe, ale po zastosowaniu tych samych wag indeksy są równe. Nie oznacza to, że 30 kart w każdym pierwotnym zbiorze rzeczywiście było dodatnich. Liczby zaobserwowane pozostają 18 i 42.

Ważne jest również, że sama zgodność współczynników w dwóch warstwach nie przesądza o identyczności wszystkich cech populacji. Model nie uwzględnia dodatkowych czynników, jakości rejestracji, sposobu doboru kart ani niepewności oszacowania. W rzeczywistej epidemiologii takie ograniczenia mogą mieć znaczący wpływ na interpretację.

```mermaid
flowchart TD
 A["Dwa fikcyjne zbiory"] --> B["Sprawdź warstwy i definicję zdarzenia"]
 B --> C["Oblicz udział surowy oraz swoisty"]
 C --> D["Zastosuj wspólne wagi standardowe"]
 D --> E["Oblicz indeksy standaryzowane"]
 E --> F["Podaj wyniki, wagi i ograniczenia"]
```

Alternatywa tekstowa: sprawdź zgodność warstw i definicji, oblicz współczynniki surowe oraz swoiste, zastosuj wspólne wagi i zsumuj iloczyny. Przedstaw wszystkie wyniki z jednostkami i informacją o tym, czego porównanie nie rozstrzyga.

## ✍️ Cztery zadania oceniane

### A. Odwrócenie porównania

| Zbiór | Warstwa | Liczba kart | Dodatnie |
|---|---|---:|---:|
| R | A | 20 | 2 |
| R | B | 80 | 32 |
| S | A | 80 | 16 |
| S | B | 20 | 10 |

1. Oblicz surowe udziały R i S oraz cztery współczynniki swoiste.
2. Zastosuj wspólną strukturę: 0,5 dla A i 0,5 dla B. Oblicz oba indeksy standaryzowane.
3. Porównaj kierunki różnic surowych oraz standaryzowanych. Napisz dwa zdania wyjaśniające różnicę bez przypisywania jednej populacji lepszej opieki lub odpowiedzialności za jej wyniki.

### B. Zmiana wspólnej populacji standardowej

Dla zbioru T współczynniki swoiste wynoszą 5% i 25%, a dla U 15% i 20%. Standard X przypisuje warstwom A i B wagi 0,8 i 0,2. Standard Y używa 0,2 i 0,8.

1. Oblicz indeksy T i U przy standardzie X.
2. Oblicz oba indeksy przy standardzie Y.
3. Porównaj kierunki różnic i podaj, czego nie wolno robić, zestawiając wynik T w standardzie X z wynikiem U w standardzie Y. Wyjaśnij znaczenie jawnego podania wag.

### C. Brak danych warstwy

Zbiór V ma w warstwie A 100 ocenionych kart, w tym 10 dodatnich. Nie ma informacji o współczynniku w warstwie B, chociaż przyjęty standard przypisuje obu warstwom wagę 0,5. W zbiorze W współczynniki A i B wynoszą 20% i 40%.

1. Oblicz indeks W.
2. Czy można obliczyć pełny indeks V? Podaj znaną część sumy i wyjaśnij problem.
3. Przy założeniu, że nieznany współczynnik B może logicznie przyjąć dowolną wartość pomiędzy 0% a 100%, oblicz granice możliwego indeksu V. Wyjaśnij, dlaczego te granice nie są przedziałem ufności ani dowodem, że rzeczywisty wynik znajduje się w pobliżu ich środka.

### D. Komunikat dla odbiorcy bez stygmatyzacji

Fikcyjny raport przedstawia surowe wyniki dwóch zbiorów o odmiennym składzie, nazywa jeden z nich „gorszą społecznością” i proponuje przypisywanie osobom indywidualnego ryzyka na podstawie średniej. Nie podaje definicji zdarzenia w obu źródłach ani wag ewentualnej standaryzacji.

1. Wskaż dwie informacje, które należy uzupełnić przed uzasadnionym porównaniem.
2. Wyjaśnij różnicę między wynikiem populacyjnym a indywidualnym rozpoznaniem, bez sugerowania działania medycznego.
3. Napisz neutralny komunikat zaznaczający ograniczenia, bez obwiniania członków zbiorowości, i zaproponuj właściwe sprawdzenie danych przez odpowiednio przygotowaną osobę.

## 📋 Forma oddania

Odpowiedzi A–D podaj z rachunkami, jednostkami i uzasadnieniem. Nie przepisuj prawdziwych danych ani nazw społeczności. Rubryka praktyczna 12 punktów jest osobna od wyniku quizu GIFT. Nie stanowi egzaminu uprawnień klinicznych ani certyfikowanej kompetencji epidemiologicznej.

## 🌍 Materiały do przygotowania

- [Eurostat, Causes of death statistics – methodology](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Causes_of_death_statistics_-_methodology), oficjalna metodologia UE w zakresie porównywania struktur populacji.
- [CDC/NCHS, Age adjustment](https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm), aktualizacja 16.09.2026, oficjalne wyjaśnienie metody bezpośredniej i indeksu porównawczego.
- [WHO, Social determinants of health](https://www.who.int/news-room/fact-sheets/detail/social-determinants-of-health), kontekst nierówności i unikania przypisywania odpowiedzialności jednostce za czynniki strukturalne.
- [STEMConnect Global, Chapter 5 – Standardization](https://www.youtube.com/watch?v=liss8iM_zgc), anglojęzyczny materiał edukacyjny z około 2025 roku; źródło dodatkowe, nie oficjalna definicja; porównaj omawianą metodę z materiałem NCHS.
- [FutureLearn, Direct Age Standardization Method in Oral Cancer Epidemiology](https://www.futurelearn.com/info/courses/oral-cancer-prevention/0/steps/448642), anglojęzyczny materiał o porównaniach epidemiologicznych m.in. dla Tajwanu i Tajlandii; nie przenosimy jego danych do modelu, sprawdzono stronę i opis, nie pełny dostęp do wideo.

Adresy i dostępne opisy sprawdzono 25.12.2026. Nie zweryfikowano odpowiednich materiałów społecznościowych o zadaniu po polsku, czesku, słowacku, rosyjsku czy chińsku; nie dodajemy przypadkowych odsyłaczy. Nie pobierano i nie kopiowano filmów. Materiał wymaga niezależnej recenzji dydaktycznej i statystycznej.
