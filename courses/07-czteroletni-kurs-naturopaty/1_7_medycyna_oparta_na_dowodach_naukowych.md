# 1.7. Medycyna oparta na dowodach naukowych

> Rok I · Semestr I · Moduł 1

## 1.7.1. Istota EBM

Medycyna oparta na dowodach łączy wyniki właściwie zaprojektowanych badań, kompetencje kliniczne oraz cele i preferencje pacjenta. Nie oznacza mechanicznego stosowania tabel hierarchii publikacji. Pytanie o skuteczność, trafność diagnostyczną, rokowanie i doświadczenie chorego wymaga odmiennych metod badawczych. Uczestnik kursu powinien umieć ocenić uzasadnienie twierdzenia, nie przekraczając uprawnień zawodowych.

## 1.7.2. Formułowanie pytania PICO

Populacja, interwencja, komparator i wynik umożliwiają przekształcenie ogólnego problemu w pytanie badawcze. W badaniach nad treningiem ruchowym należy określić rodzaj ćwiczenia, populację i wynik funkcjonalny oraz okres obserwacji. Porównanie z brakiem leczenia nie odpowiada na pytanie o przewagę nad aktywnym standardem opieki.

| Element | Przykład |
|---|---|
| P | Dorośli z przewlekłym nieswoistym bólem krzyża |
| I | Dostosowany program ruchowy |
| C | Standardowa opieka |
| O | Funkcjonowanie po 12 tygodniach |

## 1.7.3. Cykl pięciu kroków EBM

```mermaid
flowchart TD
 A[Pytanie] --> B[Wyszukanie dowodów]
 B --> C[Krytyczna ocena]
 C --> D[Zastosowanie zgodne z kompetencjami]
 D --> E[Ocena wyników]
 E --> A
```

Wyszukiwanie powinno być udokumentowane, a ocena powtarzalna. Należy odnotować niekorzystne wyniki i źródła niepewności.

## 1.7.4. Hierarchia dowodów zależna od pytania

Randomizacja pozwala ograniczyć systematyczne różnice między grupami, ale nie jest właściwa dla każdego pytania. Badania kohortowe służą między innymi ocenie rokowania, badania trafności testu wymagają komparatora referencyjnego, a wywiady jakościowe pomagają zrozumieć doświadczenie chorego. Przegląd systematyczny słabych badań nie staje się automatycznie silnym dowodem.

## 1.7.5. Ryzyko błędu systematycznego

Należy rozważyć sposób przydziału uczestników, odstępstwa od założonej interwencji, braki danych, sposób pomiaru i selektywne raportowanie. Brak zaślepienia ma różne znaczenie dla obiektywnego wyniku laboratoryjnego i subiektywnej oceny bólu. Ryzyko błędu odróżnia się od nieprecyzyjności wynikającej z małej próby.

## 1.7.6. Randomizacja i ukrycie przydziału

Losowy przydział ogranicza wpływ znanych i nieznanych czynników zakłócających w sensie probabilistycznym. Ukrycie sekwencji przed rekrutującym zapobiega przewidywaniu przydziału; jest odrębnym działaniem od zaślepienia. Nawet prawidłowa randomizacja nie gwarantuje identyczności cech wyjściowych w małej próbie.

## 1.7.7. Badania obserwacyjne

W kohorcie porównuje się występowanie wyników w zależności od ekspozycji. Badanie kliniczno-kontrolne rozpoczyna się od statusu wyniku i analizuje wcześniejszą ekspozycję. Badanie przekrojowe opisuje stan w określonym czasie. Związek statystyczny może wynikać z zakłócenia, odwróconej przyczynowości albo selekcji.

```mermaid
flowchart TD
 C[Czynnik zakłócający] --> A[Ekspozycja]
 C --> B[Wynik]
 A --> B
```

Przykład: osoby aktywne fizycznie mogą różnić się od nieaktywnych dostępem do opieki, wiekiem i stanem zdrowia. Sama różnica zachorowalności nie izoluje efektu ćwiczeń.

## 1.7.8. Miary efektu bezwzględnego i względnego

W hipotetycznym badaniu ryzyko zdarzenia wynosi 20% w kontroli i 15% w grupie interwencji. Ryzyko względne wynosi 0,75, względna redukcja 25%, bezwzględna redukcja 5 punktów procentowych, a NNT wynosi 20 w ustalonym okresie obserwacji. Te wartości nie są wynikami rzeczywistego badania.

| Miara | Wynik |
|---|---:|
| Ryzyko kontrolne | 20% |
| Ryzyko interwencji | 15% |
| RR | 0,75 |
| ARR | 0,05 |
| NNT | 20 |

NNT zależy od ryzyka wyjściowego i okresu obserwacji; nie należy przenosić go automatycznie na inną populację.

## 1.7.9. Przedział ufności i znaczenie kliniczne

Przedział ufności opisuje niepewność oszacowania w przyjętym modelu. W klasycznej interpretacji procedura wyznaczania 95-procentowych przedziałów obejmowałaby prawdziwy parametr w około 95% powtórzeń przy spełnieniu założeń. Nie oznacza to, że każdy statystycznie istotny wynik jest klinicznie ważny. Należy porównywać efekt z uprzednio ustalonym progiem istotności klinicznej.

## 1.7.10. Przegląd systematyczny i metaanaliza

Przegląd systematyczny wymaga określenia kryteriów kwalifikacji, udokumentowanego wyszukiwania, oceny ryzyka błędu i transparentnej syntezy. Metaanaliza jest metodą statystycznego łączenia wyników, jeśli ich porównywalność jest dostateczna. Heterogeniczność może wynikać z różnic populacji, interwencji lub metod.

```mermaid
flowchart TD
 A[Protokół] --> B[Wyszukiwanie]
 B --> C[Selekcja]
 C --> D[Ekstrakcja danych]
 D --> E[Ocena ryzyka błędu]
 E --> F{Porównywalność}
 F -->|Tak| G[Synteza ilościowa]
 F -->|Nie| H[Synteza opisowa]
```

## 1.7.11. GRADE

GRADE ocenia pewność dowodów dla poszczególnych wyników. Uwzględnia ryzyko błędu, niespójność, niebezpośredniość, nieprecyzyjność i błąd publikacji. Siła rekomendacji jest odrębnym zagadnieniem, zależnym także od bilansu efektów, wartości, zasobów i wykonalności.

## 1.7.12. Materiały multimedialne i ćwiczenia

Na [oficjalnym kanale Cochrane](https://www.youtube.com/@CochraneCollab) odszukaj nagrania „What are systematic reviews?”, „What is the Patient, Intervention, Comparator, Outcome (PICO) framework?” oraz wykład o randomizowanych badaniach kontrolowanych. Tytuły widnieją w publicznym katalogu; odnośnik prowadzi do kanału, a nie pojedynczych filmów. Nie sprawdzono pełnej treści ani licencji.

Zadanie: przygotuj pytanie PICO i porównaj dwa hipotetyczne wyniki: redukcję ryzyka z 2% do 1% oraz z 40% do 20%. W obu przypadkach RR wynosi 0,5, ale NNT odpowiednio 100 i 5. Wyjaśnij różnicę w komunikacji z pacjentem.

**Status:** rozpoczęto opracowanie; materiał wymaga rozbudowy i recenzji.
