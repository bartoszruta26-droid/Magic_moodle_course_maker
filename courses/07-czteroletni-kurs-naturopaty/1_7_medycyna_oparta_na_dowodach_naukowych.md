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

### 1.7.8.1. Iloraz szans nie jest ilorazem ryzyka

Dla dokładnie zdefiniowanego zdarzenia w danym okresie **ryzyko** dzieli liczbę osób ze zdarzeniem przez liczbę wszystkich osób w grupie. **Szanse** dzielą tę samą liczbę przez liczbę osób bez zdarzenia. RR porównuje ryzyka, a OR szanse, w obu przypadkach w kierunku „interwencja względem porównania”. W [Cochrane Handbook, § 6.4.1.1–6.4.1.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) opisano, dlaczego te miary mogą być zbliżone przy rzadkim zdarzeniu, ale wyraźnie różne przy częstym. Sama miara ani podobieństwo obu wartości nie dowodzą skuteczności, wiarygodności pomiaru lub trafności przeniesienia wyniku na inną populację.

| Karta | Ze zdarzeniem / wszyscy: interwencja | Ze zdarzeniem / wszyscy: porównanie | RR (do 3 miejsc) | OR (do 3 miejsc) | Odczyt |
| --- | ---: | ---: | ---: | ---: | --- |
| SR1 | 2/101 | 1/100 | 1,980 | 2,000 | Rzadkie zdarzenie: w tej tabeli oszacowania są bliskie, ale nie identyczne. |
| SR2 | 80/120 | 60/120 | 1,333 | 2,000 | Ten sam OR co w SR1, ale ryzyko nie jest dwukrotnie większe: 66,7% wobec 50%. |
| SR3 | 40/120 | 60/120 | 0,667 | 0,500 | Szanse są o połowę mniejsze; ryzyko to około dwie trzecie ryzyka porównania, nie połowa. |
| SR4 | nie podano | nie podano | nie ustalono | 0,600 | Sam OR bez ryzyka w grupie porównania nie określa RR ani różnicy ryzyka. |

**Ćwiczenie:** [karta szans i ryzyka (CSV)](media/1_7_karta_szans_i_ryzyka.csv). W SR2 szanse wynoszą 80/40 i 60/60; ryzyka to 80/120 i 60/120. Oblicz oba ilorazy i osobno różnicę ryzyka w punktach procentowych. W SR3 napisz dwa różne zdania dla OR i RR. W SR4 wskaż, jakiego ryzyka brakuje, zanim w ogóle rozważysz przeliczenie raportowanego OR. Przy oszacowaniu skorygowanym z modelu nie przypisuj mu bez wyjaśnienia wartości z surowej tabeli. Dane są fikcyjne. W rzeczywistej ocenie uwzględnij także przedziały ufności, sposób analizy, czas obserwacji i definicję zdarzenia.

**Podstawa metodyczna:** Higgins JP, Li T, Deeks JJ. Chapter 6: Choosing effect measures and computing estimates of effect. W: *Cochrane Handbook for Systematic Reviews of Interventions* [Internet]. Wersja 6.5. Cochrane; 2024. § 6.4.1.1–6.4.1.3 [cyt. 2026 gru 7]. [Rozdział 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06).

## 1.7.9. Przedział ufności i znaczenie kliniczne

Przedział ufności opisuje niepewność oszacowania w przyjętym modelu. W klasycznej interpretacji procedura wyznaczania 95-procentowych przedziałów obejmowałaby prawdziwy parametr w około 95% powtórzeń przy spełnieniu założeń. Nie oznacza to, że każdy statystycznie istotny wynik jest klinicznie ważny. Należy porównywać efekt z uprzednio ustalonym progiem istotności klinicznej.

### 1.7.9.1. Przedział względem zera i względem ważnej różnicy

W odczycie badań zaznacz osobno **brak różnicy** i **uprzednio uzasadniony próg istotnego efektu**. GRADE Guidance 34 wskazuje, że w ocenie nieprecyzyjności w przeglądach znaczenie ma położenie przedziału efektu bezwzględnego względem przyjętych progów. Jest to element oceny pewności dla danego wyniku, nie samoistna reguła rekomendacji. Uzasadnienie progu i możliwość przeniesienia go na inną populację trzeba sprawdzić osobno.

Poniższa skala punktowa i granica **−5 punktów** są wyłącznie fikcyjne. W tej skali wynik ujemny sprzyja interwencji; nie jest to próg dla żadnego rzeczywistego leczenia.

| Karta | Efekt punktowy i 95% PU | Jak opisać zakres niepewności |
| --- | --- | --- |
| PP1 | −3; −4 do −2 | Przedział nie obejmuje zera, ale leży po stronie efektów mniejszych niż fikcyjna granica ważnej poprawy. |
| PP2 | −6; −9 do −2 | Przedział nie obejmuje zera, lecz przecina −5. Dane są zgodne zarówno z mniejszą, jak i z ważną według ćwiczenia poprawą. |
| PP3 | −7; −9 do −6 | Cały przedział leży po stronie ważnej poprawy według ćwiczenia. Ten fakt nie rozstrzyga ryzyka błędu ani bezpieczeństwa. |
| PP4 | −3; −8 do +2 | Przedział obejmuje zero i przecina −5. Nie nazywaj tego dowodem braku efektu ani równoważności. |

W [karcie przedziału i progu (CSV)](media/1_7_karta_przedzialu_i_progu.csv) rozdziel wynik punktowy od zakresu, który dopuszcza przyjęty model. Dla PP1 i PP2 napisz po jednym zdaniu różnicy. Gdy nie ma uzasadnionego progu, opisz wynik i zakres bez przypisywania im praktycznego znaczenia na podstawie progu dobranego po fakcie.

Źródło: Zeng L, Brignardello-Petersen R, Hultcrantz M, et al. GRADE Guidance 34: update on rating imprecision using a minimally contextualized approach. J Clin Epidemiol. 2022;150:216–224. [doi:10.1016/j.jclinepi.2022.07.014](https://doi.org/10.1016/j.jclinepi.2022.07.014). Odczyt streszczenia 6 XII 2026; EN, metodologia oceny przeglądów, nie zalecenie kliniczne.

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

## 1.7.13. Trafność testów diagnostycznych

Czułość to prawdopodobieństwo dodatniego wyniku u osoby z chorobą, swoistość — ujemnego wyniku u osoby bez choroby. Wartości predykcyjne zależą od częstości choroby w badanej populacji. W hipotetycznej grupie 1000 osób, przy częstości 10%, czułości 90% i swoistości 80%, otrzymamy 90 wyników prawdziwie dodatnich, 10 fałszywie ujemnych, 180 fałszywie dodatnich i 720 prawdziwie ujemnych. Dodatnia wartość predykcyjna wynosi 33,3%, ujemna 98,6%. Wynik dodatni nie jest zatem automatycznie rozpoznaniem.

| Wynik | Choroba obecna | Choroba nieobecna |
|---|---:|---:|
| Dodatni | 90 | 180 |
| Ujemny | 10 | 720 |

## 1.7.14. Ilorazy wiarygodności i aktualizacja prawdopodobieństwa

LR+ = czułość/(1 − swoistość), LR− = (1 − czułość)/swoistość. W powyższym przykładzie LR+ wynosi 4,5, a LR− 0,125. Szanse przed testem wynoszą 0,1/0,9, czyli 1/9. Po wyniku dodatnim wynoszą 0,5, co odpowiada prawdopodobieństwu 1/3. Interpretacja zależy od trafności oszacowania prawdopodobieństwa przed testem i porównywalności populacji. Nie należy stosować parametrów testu z jednej grupy do wszystkich pacjentów bez oceny bezpośredniości.

## 1.7.15. Błędy w badaniach diagnostycznych

Błąd spektrum występuje, gdy uczestnicy nie reprezentują zakresu ciężkości choroby spotykanego w praktyce. Błąd częściowej weryfikacji może wystąpić, gdy tylko osoby z dodatnim testem otrzymują badanie referencyjne. Błąd włączenia wyniku badanego testu do standardu referencyjnego może sztucznie zwiększyć zgodność. Ocena testu wymaga również określenia progu dodatniości, zaślepienia oceniających i sposobu postępowania z wynikami niejednoznacznymi.

## 1.7.16. Badania przesiewowe i nadrozpoznawalność

Wcześniejsze wykrycie choroby nie zawsze oznacza wydłużenie życia. Błąd czasu wyprzedzenia może zwiększyć obserwowany czas przeżycia od rozpoznania bez zmiany daty zgonu. Nadrozpoznawalność oznacza wykrycie choroby, która nie spowodowałaby objawów ani szkody w ciągu życia osoby. Ocena programu przesiewowego powinna uwzględniać korzyści populacyjne, szkody dalszej diagnostyki, nadmierne leczenie oraz dostępność skutecznej opieki.

```mermaid
flowchart TD
 A[Populacja bez objawów] --> B[Test przesiewowy]
 B --> C[Wynik dodatni]
 B --> D[Wynik ujemny]
 C --> E[Diagnostyka potwierdzająca]
 E --> F[Rozpoznanie lub wykluczenie]
 F --> G[Ocena korzyści i szkód programu]
 D --> G
```

## 1.7.17. Ocena rokowania

Badania prognostyczne wymagają określenia momentu rozpoczęcia obserwacji, wyniku, czasu obserwacji i czynników zakłócających. Model prognostyczny powinien być oceniany pod kątem dyskryminacji i kalibracji oraz walidowany w niezależnej populacji. Wysokie AUC nie gwarantuje prawidłowych prawdopodobieństw indywidualnych. Prognoza grupowa nie przesądza o przyszłości pojedynczej osoby.

## 1.7.18. Wyniki zastępcze i wyniki istotne dla pacjenta

Zmiana biomarkera może być użyteczna, lecz nie zawsze przewiduje zmianę śmiertelności, funkcjonowania lub jakości życia. W badaniach urządzeń należy odróżniać pomiar parametrów fizycznych od korzyści klinicznej. Przykładowo zmiana przewodnictwa skóry po relaksacji nie dowodzi leczenia choroby narządowej. Student identyfikuje wynik zastępczy, mechanizm hipotetyczny oraz brakujące dane kliniczne.


### 1.7.18.1. Marker może przewidywać rokowanie, ale nie efekt interwencji

**Cel:** rozdziel trzy pytania: czy marker wiąże się z rokowaniem u osób, czy interwencja zmieniła marker i czy zmiana wywołana interwencją przewiduje jej wpływ na wynik ważny dla pacjenta. Odpowiedź na pierwsze lub drugie pytanie nie rozstrzyga trzeciego.

W raporcie nazwij marker i wynik docelowy oddzielnie. Przy wyniku docelowym ustal, czy go rzeczywiście mierzono, w jakim czasie i z jaką precyzją. Jeżeli autorzy wyliczyli przewidywany wpływ na podstawie markera, zachowaj etykietę „przewidywanie” i opisz niepewność. Nie zamieniaj go na wynik obserwowany. Przy dowodach walidacji porównaj populację, rodzaj interwencji i mierzony wynik z warunkami badania. Nawet przy uzasadnionym markerze możliwe są szkody, których ten wskaźnik nie obejmuje.

| Karta | Fikcyjna informacja w raporcie | Wniosek do zapisania |
| --- | --- | --- |
| MZ1 | W kohorcie gorszy wynik markera towarzyszył gorszemu funkcjonowaniu. Nie badano wpływu interwencji. | Wykazano związek prognostyczny w tej kohorcie, nie walidację markera jako zastępnika efektu interwencji. |
| MZ2 | W badaniu A i B marker różni się między grupami. Nie mierzono funkcjonowania. | Opisz różnicę markera. Różnicy funkcjonowania nie zmierzono; nie zapisuj ani poprawy, ani jej braku. |
| MZ3 | Autorzy przewidują lepszą sprawność na podstawie danych z innej populacji i innego rodzaju interwencji. Nie sprawdzili przenoszalności. | To przewidywanie z ograniczoną przenoszalnością, nie pomiar sprawności w tym badaniu. |
| MZ4 | Raport oddzielnie podaje marker, obserwowane funkcjonowanie i działania niepożądane. Oszacowanie funkcjonowania jest nieprecyzyjne. | Podaj wszystkie trzy wyniki oddzielnie. Korzystna zmiana markera nie zawęża przedziału dla funkcjonowania i nie rozstrzyga bilansu korzyści i szkód. |

**Ćwiczenie:** [karta markera i wyniku docelowego (CSV)](media/1_7_karta_markera_i_wyniku_docelowego.csv). Przepisz dla MZ2 i MZ3 po jednym zdaniu do streszczenia, zaczynając od „Zmierzono…” albo „Oszacowano pośrednio…”. Przy MZ4 zapisz, czym różni się „pomiar nieprecyzyjny” od „wyniku nie mierzono”. Karty są fikcyjne i nie oceniają żadnej metody.

**Źródło metodyczne:** Manyara AM, Davies P, Stewart D, Weir CJ, Young AE, Blazeby J, et al. Reporting of surrogate endpoints in randomised controlled trial reports (CONSORT-Surrogate): extension checklist with explanation and elaboration. BMJ. 2024;386:e078524. [doi:10.1136/bmj-2023-078524](https://doi.org/10.1136/bmj-2023-078524). Punkty 6a.2 i 22.2 dotyczą uzasadnienia walidacji i interpretacji; to zalecenia raportowania, nie ocena konkretnej terapii. Odczyt 6 XII 2026.

## 1.7.19. Analiza zgodna z przydziałem i analiza według protokołu

Analiza intention-to-treat zachowuje uczestników w grupach, do których zostali przydzieleni, i pomaga zachować korzyści randomizacji. Nie rozwiązuje automatycznie problemu brakujących danych. Analiza per-protocol może odpowiadać na inne pytanie, lecz selekcja osób przestrzegających protokołu może wprowadzić błąd. Interpretacja wymaga zrozumienia badanego efektu, przyczyn odstępstw oraz metod postępowania z brakami.

## 1.7.20. Wielokrotne porównania

Przy 20 niezależnych testach prawdziwych hipotez zerowych na poziomie 0,05 prawdopodobieństwo co najmniej jednego wyniku fałszywie dodatniego wynosi 1 − 0,95^20, około 64%. Dlatego należy odróżniać uprzednio określony wynik główny od analiz eksploracyjnych. Korekty wielokrotności, hierarchiczne testowanie i rejestracja protokołu pomagają ograniczać błędne wnioski.

### 1.7.20.1. Wynik nominalny a wynik potwierdzający w ustalonej kolejności

**Cel:** sprawdzić, które wyniki wolno opisać jako potwierdzające przy *konkretnym, zaplanowanym wcześniej* sposobie testowania. W fikcyjnym badaniu programu edukacyjnego A jest wynikiem głównym, a B i C wynikami wtórnymi. Plan zakłada stałą sekwencję A → B → C z progiem p < 0,05 na każdym kroku. Formalne sprawdzanie następnego wyniku jest możliwe tylko po przejściu poprzedniego. Wartość p obliczona dla późniejszego wyniku może zostać opisana jako nominalna; nie przełamuje blokady sekwencji. Brak dowodu efektu nie jest dowodem jego braku.

| Karta | p(A) | p(B) | p(C) | Co wynika z planu |
| --- | ---: | ---: | ---: | --- |
| HK1 | 0,018 | 0,041 | 0,004 | Wszystkie trzy przechodzą ustaloną sekwencję przy podanym progu. |
| HK2 | 0,14 | 0,003 | 0,001 | Już A zatrzymuje formalne testowanie; B i C pozostają wynikami nominalnymi. |
| HK3 | 0,009 | 0,08 | 0,002 | B zatrzymuje sekwencję; niskie nominalne p dla C nie zmienia tej decyzji. |
| HK4 | 0,021 | 0,017 | 0,011 | Brak dowodu kolejności ustalonej z góry; nie potwierdzaj kontroli wielokrotności na podstawie tabeli. |

**Jak ocenić raport:** najpierw odszukaj datowany protokół lub plan analizy i sprawdź kolejność oraz próg. Następnie zapisz pierwszy wynik, który zatrzymuje sekwencję. Dopiero potem opisz pozostałe wartości jako nominalne, jeśli raport je podaje. W HK4 autor pokazał wartości z kompletu pomiarów, ale nie udostępnił ustalonej kolejności. Z samej tabeli nie da się ustalić, czy i jak kontrolowano błąd wielokrotnych porównań. Porównaj HK2 i HK3: w obu C ma niskie p, lecz różnią się wyniki uzasadnione formalnie. Użyj [karty pracy CSV](media/1_7_karta_kolejnosci_testow.csv); oddziel oszacowanie efektu wraz z jego przedziałem i znaczeniem od samego statusu testu. To przykład wyłącznie statystyczny, nie dowód skuteczności jakiejkolwiek metody.

**Podstawa metodyczna:** US Food and Drug Administration. *Multiple endpoints in clinical trials: guidance for industry*. Silver Spring (MD): FDA; 2022. Appendix, §5 „The Fixed-Sequence Method”. [Tekst źródłowy](https://www.fda.gov/media/162416/download#page=23). Dokument dotyczy badań leków w USA; korzystamy z opisanej metody statystycznej, a nie z jurysdykcji dokumentu.

### 1.7.20.2. Wynik złożony nie opisuje automatycznie każdego składnika

**Cel:** odróżnić wynik łączny od wyników dla poszczególnych zdarzeń. W ćwiczeniu złożony punkt końcowy oznacza odsetek osób z **co najmniej jednym** z dwóch zdarzeń: hospitalizacją (H) lub dodatkową wizytą ambulatoryjną (W). Każdą osobę z oboma zdarzeniami liczymy raz. To prosty wariant ryzyka w ustalonym okresie, nie model czasu do pierwszego zdarzenia. W [wytycznych metodologicznych FDA, sekcje III.C.3 i III.D.1](https://www.fda.gov/media/162416/download?attachment=#page=13) podkreślono, że wynik łączny może odzwierciedlać głównie częstszy lub mniej istotny składnik i nie rozstrzyga o efekcie dla każdego z nich.

| Karta | Interwencja, osób ze zdarzeniami H / W / oba | Porównanie, osób ze zdarzeniami H / W / oba | Co można powiedzieć o fikcyjnych danych? |
| --- | --- | --- | --- |
| WS1 | 5 / 12 / 2 | 5 / 22 / 2 | Wynik złożony 15/100 wobec 25/100; w tym zestawie różnicę widać w wizytach, nie w liczbie osób hospitalizowanych. |
| WS2 | 8 / 12 / 2 | 5 / 25 / 2 | Wynik złożony 18/100 wobec 28/100, mimo że w grupie interwencji było więcej osób hospitalizowanych. To sygnał do analizy, nie dowód szkody. |
| WS3 | 12 / 15 / 7 | 15 / 16 / 2 | Wynik złożony 20/100 wobec 29/100. Zsumowanie H i W błędnie policzyłoby część osób dwa razy. |
| WS4 | Podano tylko wynik złożony 18/100 | Podano tylko wynik złożony 28/100 | Bez rozbicia nie wiadomo, który składnik odpowiada za różnicę ani czy oba zmieniają się w tym samym kierunku. |

**Ćwiczenie:** uzupełnij [kartę wyniku złożonego (CSV)](media/1_7_karta_wyniku_zlozonego.csv). Najpierw oblicz liczbę osób z przynajmniej jednym zdarzeniem jako H + W − oba. Potem zapisz dwa oddzielne zdania: jedno o wyniku łącznym i jedno o tym, czego nie wolno wnioskować o hospitalizacji. Nawet przy równych liczbach danego zdarzenia nie ogłaszaj równoważności. W prawdziwym badaniu sprawdź definicję składników, ich wagę dla uczestników, niepewność oszacowań i plan analizy. Jeśli składników nie badano w zaplanowany sposób z kontrolą wielokrotności, przedstawiaj ich wyniki jako opisowe, a nie odrębne wyniki potwierdzające.

Dane są fikcyjne i nie dowodzą skuteczności ani bezpieczeństwa żadnej metody. Źródło: US Food and Drug Administration. Multiple Endpoints in Clinical Trials: Guidance for Industry. Silver Spring (MD): FDA; 2022. [Dokument](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials).

## 1.7.21. Moc badania i wielkość próby

Moc statystyczna oznacza prawdopodobieństwo odrzucenia hipotezy zerowej przy określonej alternatywie. Zależy od wielkości efektu, zmienności, liczebności i poziomu istotności. Małe badanie może nie wykryć ważnej różnicy. Brak istotności statystycznej nie jest dowodem równoważności. Badania równoważności i nie mniejszej skuteczności wymagają uprzednio uzasadnionych marginesów i odpowiedniego projektu.

### 1.7.21.1. Margines niegorszości a brak istotnej różnicy

**Cel:** odróżnić przedział względem **zera** od przedziału względem **zaplanowanego marginesu niegorszości**. W fikcyjnym badaniu wyższa liczba punktów oznacza lepszy wynik. Definiujemy różnicę jako „nowy program minus porównanie”; ustalony wcześniej margines wynosi **−5 punktów**. Przyjmujemy, że dolna granica właściwego przedziału musi leżeć **powyżej** −5, by spełnić warunek niegorszości. Gdy raport stosuje inną miarę, kierunek efektu lub regułę graniczną, odczytaj jego protokół. Margines z ćwiczenia nie jest progiem klinicznym dla rzeczywistej interwencji.

W [rozszerzeniu CONSORT dla badań niegorszości i równoważności](https://jamanetwork.com/journals/jama/fullarticle/1487502) autorzy zalecają przedstawić oszacowanie efektu wraz z jego precyzją względem wybranego marginesu. Brak różnicy według klasycznego testu wyższości nie wystarcza do wykazania niegorszości. Nie dobieraj marginesu po odczytaniu wyników.

| Karta | Dolna granica PU | Górna granica PU | Odczyt w ćwiczeniu |
| --- | --- | --- | --- |
| MN1 | −3 | 1 | Granica −5 wykluczona, zero zawarte. Przy tych założeniach wynik wspiera niegorszość, nie przewagę. |
| MN2 | −7 | 1 | Zakres obejmuje zero i wartości gorsze od marginesu. Brak wykazanej różnicy nie rozstrzyga niegorszości. |
| MN3 | −8 | −6 | W tym przykładzie cały zakres wskazuje na wynik gorszy nawet od uzgodnionego marginesu. |
| MN4 | −4 | −1 | Zakres nie obejmuje zera i wskazuje niższy wynik, ale pozostaje powyżej marginesu. Niegorszość nie znaczy identyczny wynik. |

**Ćwiczenie:** [Karta marginesu niegorszości](media/1_7_karta_marginesu_niegorszosci.csv). Porównaj MN1 z MN2. Oba przedziały obejmują zero, ale tylko pierwszy wyklucza stratę do umownego marginesu. W MN4 zapisz osobno kierunek wyniku i spełnienie warunku marginesu. Nie przedstawiaj tych czterech uproszczonych przypadków jako oceny całego badania: potrzebne byłyby również uzasadnienie marginesu, dobór komparatora, wiarygodność pomiaru i ocena ryzyka błędu. Piaggio G i wsp. JAMA. 2012;308(24):2594–2604. doi:10.1001/jama.2012.87802; odczyt 7 XII 2026.

## 1.7.22. Heterogeniczność metaanalizy

Różnice między badaniami mogą dotyczyć populacji, dawki, wykonawcy, czasu obserwacji i sposobu pomiaru. I² opisuje względny udział heterogeniczności w obserwowanej zmienności oszacowań, lecz nie mierzy bezpośrednio klinicznej wielkości różnic. Model efektów losowych nie usuwa problemu nieporównywalnych badań. Przedział predykcji, jeśli jego obliczenie jest uzasadnione, może pomóc zrozumieć rozrzut efektów w przyszłych podobnych badaniach.

### 1.7.22.1. Przedział wokół średniej to nie przewidywanie wyniku nowego badania

W metaanalizie efektów losowych **przedział ufności (PU)** opisuje niepewność oszacowania średniego efektu w modelu. **Przedział predykcji (PP)** mówi o rozrzucie efektów między badaniami; pod odpowiednimi założeniami można go odnieść do możliwego rzeczywistego efektu w nowym, **podobnym badaniu**. Nie jest to zakres wyników osób, pomiar zgodności metod ani automatyczna prognoza dla innej populacji. [Cochrane Handbook, §10.10.4.2–3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) omawia te dwie wielkości oddzielnie i zwraca uwagę na zależność PP od modelu rozkładu efektów oraz ograniczenia przy małej liczbie badań.

Każda karta używa fikcyjnej różnicy średnich w tej samej odwróconej skali objawów: wartość ujemna oznacza niższy wynik w grupie badanej, zero brak różnicy. Podane zakresy są materiałem do odczytu, **nie wynikami rzeczywistej metaanalizy**.

| Karta | Średnia różnica | 95% PU | 95% PP | Warunki | Odczyt |
| --- | ---: | --- | --- | --- | --- |
| PKP1 | −6 | −8; −4 | −14; +2 | Porównywalne; wiele badań | Średnia ma korzystny kierunek, ale przedział predykcji obejmuje zero. |
| PKP2 | −6 | −8; −4 | −10; −2 | Porównywalne; wiele badań | W obu zakresach ujemny kierunek; to nadal nie gwarancja dla pojedynczej osoby ani dowód ważności klinicznej. |
| PKP3 | −6 | −9; −3 | −10; −2 | Tylko trzy badania | Nie uznawaj wąskiego przedziału za mocne potwierdzenie jednorodności; mała liczba badań ogranicza oszacowanie rozrzutu. |
| PKP4 | −6 | −8; −4 | −10; −2 | Nowe miejsce z inną populacją i inną miarą | Nie przenoś zakresu na nowe miejsce bez oceny porównywalności. |

**Ćwiczenie:** [karta przedziału predykcji (CSV)](media/1_7_karta_przedzialu_predykcji.csv). Porównaj PKP1 z PKP2: średnia i PU są takie same, natomiast tylko pierwszy PP przecina zero. Oba zdania mogą być prawdziwe jednocześnie: średni efekt ma określony kierunek, a w podobnym badaniu kierunek pozostaje niepewny. W PKP3 i PKP4 podaj, czego sam raport liczbowy nie mówi o jakości oszacowania lub możliwości przeniesienia wyniku. Nie wyciągaj wniosków o skuteczności konkretnej terapii i nie przekształcaj PP w indywidualne rokowanie.

## 1.7.23. Selektywne raportowanie i rejestracja badań

Porównanie publikacji z protokołem pozwala wykrywać zmianę wyniku głównego, pomijanie szkód i wybiórcze przedstawianie punktów czasowych. Rejestracja badania nie gwarantuje jego jakości, ale zwiększa przejrzystość. Warto sprawdzić datę rejestracji, plan analizy oraz dostępność wyników nieopublikowanych.

| Sygnał | Pytanie kontrolne |
|---|---|
| Zmieniony wynik główny | Czy zmiana została uzasadniona przed analizą? |
| Brak danych o szkodach | Czy szkody były systematycznie zbierane? |
| Liczne podgrupy | Czy testowano interakcję i określono hipotezę wcześniej? |


### 1.7.23.1. Ta sama nazwa wyniku nie gwarantuje tej samej definicji

Po ćwiczeniu uczestnik potrafi zestawić wynik główny z protokołu, rejestru i publikacji. Porównuje **zmienną**, **sposób analizy** (np. zmianę względem początku albo wartość końcową), **sposób podsumowania w grupie** (np. średnią albo odsetek) i **termin pomiaru**. SPIRIT 2025 wymienia te elementy w pkt 16 i przewiduje przejrzystą dokumentację zmian protokołu [1]. Sama data aktualizacji rekordu nie mówi, które pole zmieniono ani kiedy podjęto decyzję.

| Karta | Fikcyjna dokumentacja | Wniosek do zapisania |
| --- | --- | --- |
| PK1 | Protokół i artykuł używają nazwy „sprawność”. Protokół przewiduje zmianę po 12 tygodniach, artykuł przedstawia sam wynik końcowy. | Zmieniono sposób ujęcia pomiaru mimo tej samej nazwy. Sprawdź, czy podano uzasadnienie i kiedy powstało. |
| PK2 | Protokół v2 podaje datę i uzasadnienie przesunięcia terminu pomiaru; artykuł opisuje tę zmianę. | Odnotuj obie wersje i uzasadnienie. Ujawniona zmiana sama w sobie nie dowodzi wybiórczego raportowania. |
| PK3 | Bieżący rekord rejestrowy i artykuł są zgodne, ale nie ma wcześniejszej wersji rekordu ani daty decyzji. | Potwierdzono zgodność dostępnych tekstów, nie wykazano, że wynik był tak zdefiniowany od początku. |
| PK4 | Protokół przewiduje odsetek osób osiągających warunek, artykuł podaje średnią grupy. | Odróżnij dwie miary; nie odtwarzaj odsetka na podstawie średniej. |

W [karcie wersji punktu końcowego (CSV)](media/1_7_karta_wersji_punktu_koncowego.csv) zaznacz, czy widzisz zgodność, udokumentowaną zmianę czy brak dowodu pozwalającego ustalić kolejność zdarzeń. Dopisz źródło, datę wersji i pytanie do dalszego sprawdzenia. Rozbieżność jest wskazówką do oceny ryzyka błędu, nie dowodem intencji badaczy. To ćwiczenie lektury, nie ocena konkretnego leczenia.

1. SPIRIT 2025 statement: updated guideline for protocols of randomised trials. BMJ. 2025;389:e081477. [doi:10.1136/bmj-2024-081477](https://www.bmj.com/content/389/bmj-2024-081477). Pkt 16 i 31; odczyt 6 XII 2026.

## 1.7.24. Ocena dowodów o działaniach niepożądanych

Rzadkie szkody mogą nie zostać wykryte w krótkich badaniach randomizowanych. Rejestry, badania obserwacyjne i nadzór po wprowadzeniu produktu do obrotu dostarczają uzupełniających informacji. Zgłoszenie spontaniczne stanowi sygnał, a nie automatyczny dowód przyczynowości. Brak zgłoszeń nie dowodzi bezpieczeństwa, zwłaszcza gdy system zgłaszania jest niepełny.

```mermaid
flowchart TD
 A[Sygnał bezpieczeństwa] --> B[Ocena ciężkości i pilności]
 B --> C[Dokumentacja ekspozycji]
 C --> D[Ocena alternatywnych przyczyn]
 D --> E[Właściwe zgłoszenie]
 E --> F[Analiza zbiorcza i aktualizacja wiedzy]
```


### 1.7.24.1. Ile osób miało zdarzenie, a ile było zdarzeń?

W podsumowaniu badania **liczba osób z co najmniej jednym zdarzeniem** i **łączna liczba zdarzeń** odpowiadają na różne pytania. Jedna osoba może zgłosić zdarzenie kilka razy. Dla odsetka osób zachowaj licznik, opis mianownika i okno obserwacji w każdej grupie. Dla miary tempa występowania zdarzeń potrzebny jest również czas, przez który uczestnicy byli narażeni na ich wystąpienie. Samej liczby zgłoszeń nie zapisuj jako odsetka osób ani jako tempa. Oddziel też obserwację zdarzenia od oceny, czy było ono spowodowane badaną interwencją.

| Karta | Fikcyjna tabela | Co liczymy lub czego brakuje |
| --- | --- | --- |
| ZO1 | W tej samej grupie obserwowano 40 osób. U trzech odnotowano łącznie siedem zdarzeń w cztery tygodnie. | Odsetek osób z przynajmniej jednym zdarzeniem to 3/40 = 7,5%. Siedem to liczba zdarzeń, nie liczba osób. |
| ZO2 | Obie grupy mają po trzy osoby z przynajmniej jednym zdarzeniem. W tym samym oknie i z użyciem tego samego narzędzia oceniono odpowiednio 40 i 60 osób. | Zapisz 3/40 = 7,5% i 3/60 = 5%. Te opisy nie rozstrzygają, czy różnica jest przypadkowa lub przyczynowa. |
| ZO3 | Dwie grupy mają po siedem zgłoszeń; dostępne są tylko zbiorcze liczby zgłoszeń i różne czasy obserwacji. | Nie można porównać odsetków osób; do porównania tempa potrzeba porównywalnego pomiaru czasu narażenia i definicji zdarzenia. |
| ZO4 | W jednej grupie wpisano „0”, w drugiej pole pozostawiono puste i nie opisano sposobu zbierania danych. | W pierwszej sprawdź, co liczono i u ilu osób. W drugiej nie zastępuj nieznanego wyniku zerem. |

W [karcie zdarzeń i osób (CSV)](media/1_7_karta_zdarzen_i_osob.csv) uzupełnij jedno zdanie, które da się obronić wyłącznie na podstawie tabeli. Dla ZO3 nazwij konkretny brak. W badaniach terapii komplementarnych sam brak zdarzeń w małej próbie nie potwierdza bezpieczeństwa.

**Źródło metodyczne:** Junqueira DR i wsp. CONSORT Harms 2022 statement, explanation, and elaboration. BMJ. 2023;381:e073725. [Wyjaśnienia o zdarzeniach nawrotowych i czasie obserwacji](https://www.bmj.com/content/381/bmj-2022-073725). Odczyt 6 XII 2026. Standard dotyczy raportowania badań randomizowanych. Fikcyjne liczby służą wyłącznie nauce czytania, nie ocenie klinicznej.

### 1.7.24.2. Czy w obu grupach tak samo wykrywano zdarzenia?

**Cel:** sprawdzić, czy liczby pochodzą z porównywalnego pomiaru. Systematyczne zbieranie może polegać na stosowaniu tego samego kwestionariusza we wcześniej określonych terminach. Zgłoszenia spontaniczne mogą uzupełnić taki pomiar, zwłaszcza dla nieoczekiwanych zdarzeń, ale nie są z nim zamienne. Porównując grupy, zapisz definicję zdarzenia, metodę jego wykrywania, terminy i liczbę osób rzeczywiście ocenionych. Randomizacja nie sprawia, że różne procedury pomiarowe stają się identyczne.

| Karta | Dane A | Dane B | Wniosek, na który pozwala zapis |
| --- | --- | --- | --- |
| WZ1 | 8/50; cotygodniowy kwestionariusz | 3/50; tylko spontaniczne zgłoszenia | Identyczne mianowniki nie wyrównują sposobu wykrywania; nie przypisuj różnicy działaniu interwencji. |
| WZ2 | 0/50; zaplanowane oceny zakończone | Pusta komórka; brak opisu oceny | Pierwsze zero dotyczy użytej metody; druga wartość jest nieznana. |
| WZ3 | 4/48; ta sama definicja i kwestionariusz po czterech tygodniach | 5/48; ta sama definicja i kwestionariusz po czterech tygodniach | Można opisać odsetki 8,3% i 10,4%; małe liczby nie dowodzą równoważności bezpieczeństwa. |
| WZ4 | Osobna tabela zdarzeń zbieranych listą pytań | Dodatkowy rejestr zgłoszeń spontanicznych w obu grupach | Zachowaj oba źródła osobno i uzgodnij, które wpisy dotyczą tych samych osób lub zdarzeń. Nie sumuj tabel bez sprawdzenia. |

**Debriefing:** dla WZ1 wskaż, co trzeba ustalić przed porównaniem grup. Dla WZ2 zapisz osobno „nie wykryto w opisanej procedurze” i „nie wiadomo”. Dla WZ3 oceń informację o pomiarze, zanim ocenisz wielkość różnicy. WZ4 przypomina, że uzupełniające źródło zgłoszeń nie oznacza kolejnego niezależnego pomiaru ryzyka.

[Karta wykrywania zdarzeń (CSV)](media/1_7_karta_wykrywania_zdarzen.csv) zawiera fikcyjne dane do ćwiczenia, nie ocenę bezpieczeństwa żadnej metody. Nie utożsamiaj obserwowanego zdarzenia z ustaloną przyczyną.

**Źródła metodyczne:** Hopewell S i wsp. CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials. BMJ. 2025;389:e081124. [Punkt 15: definicje i ocena szkód](https://pmc.ncbi.nlm.nih.gov/articles/PMC11995452/). Junqueira DR i wsp. CONSORT Harms 2022 statement, explanation, and elaboration. BMJ. 2023;381:e073725. [Metody wykrywania zdarzeń](https://www.bmj.com/content/381/bmj-2022-073725). Odczyt 7 XII 2026. Standardy dotyczą raportowania badań randomizowanych, nie rekomendacji klinicznych.

### 1.7.24.3. Nasilenie objawu i powaga zdarzenia to dwa pola

**Cel:** przeczytać tabelę bezpieczeństwa bez utożsamiania dwóch różnych klasyfikacji. W badaniach produktów leczniczych [ICH E2A, § II.B](https://database.ich.org/sites/default/files/E2A_Guideline.pdf#page=5) odróżnia stopień nasilenia objawu (*severity*) od powagi zdarzenia (*seriousness*). Pierwsza cecha dotyczy intensywności, druga określonych następstw lub medycznego znaczenia zdarzenia. W tym schemacie „SAE” oznacza poważne zdarzenie niepożądane, nie automatycznie działanie niepożądane spowodowane badaną interwencją. W innych typach badań sprawdź definicje protokołu, zamiast przenosić obowiązki raportowania z badań leków.

| Karta | Fikcyjna dokumentacja | Co można zapisać? |
| --- | --- | --- |
| NP1 | Protokół ocenił nasilenie bólu głowy jako duże; w zapisie nie wykazano przesłanki powagi. | Zapisz duże nasilenie. Nie przypisuj kategorii SAE wyłącznie na podstawie intensywności. |
| NP2 | Nasilenie objawu oceniono jako umiarkowane, ale z jego powodu uczestnika przyjęto do szpitala. | Zachowaj oba pola. Hospitalizacja spowodowana zdarzeniem jest kryterium powagi w tym schemacie; przyczynowość nadal wymaga oddzielnej oceny. |
| NP3 | W tabeli opisano przejściową obserwację w szpitalu bez danych o przyjęciu, stopniu nasilenia i innych następstwach. | Nie koduj hospitalizacji ani jej braku z domysłu. Odszukaj sposób klasyfikacji w protokole i opis zdarzenia. |
| NP4 | W publikacji zapisano jedynie «brak poważnych zdarzeń»; brak tabeli zdarzeń ogółem. | Nie wnioskuj, że nie było zdarzeń albo że wszystkie odnotowane objawy były łagodne. |

**Debriefing:** porównaj NP1 i NP2; duże nasilenie nie jest warunkiem powagi. Przy NP3 zaznacz brak danych zamiast domyślnej klasyfikacji. Przy NP4 odszukaj tabelę wszystkich zdarzeń i sposób ich zbierania, zanim napiszesz wniosek o bezpieczeństwie. [Karta nasilenia i powagi (CSV)](media/1_7_karta_nasilenia_i_powagi.csv) zawiera wyłącznie przykłady dydaktyczne. Materiał nie służy do klasyfikacji indywidualnych przypadków ani składania zgłoszeń.

**Źródła metodyczne:** International Council for Harmonisation. Clinical Safety Data Management: Definitions and Standards for Expedited Reporting. ICH E2A. 1994; § II.B. [Dokument źródłowy](https://database.ich.org/sites/default/files/E2A_Guideline.pdf#page=5). Junqueira DR i wsp. CONSORT Harms 2022 statement, explanation, and elaboration. BMJ. 2023;381:e073725. [Raportowanie nasilenia i powagi](https://www.bmj.com/content/381/bmj-2022-073725). Odczyt 7 XII 2026.

### 1.7.24.4. Mianownik analizy szkód to nie zawsze liczba wylosowanych

**Cel:** ustalić, kogo obejmuje odsetek w tabeli szkód. [CONSORT Harms 2022, punkty 13a i 16](https://www.bmj.com/content/381/bmj-2022-073725) zaleca wykazać odrębnie osoby przydzielone losowo, osoby, które otrzymały zamierzoną interwencję, i osoby uwzględnione w analizach korzyści oraz szkód. Dla każdej analizy sprawdź mianownik, regułę przypisania do grupy i wyłączenia. To standard przejrzystego raportowania, nie wskazanie jednego obowiązkowego mianownika dla wszystkich badań.

| Karta | Fikcyjna dokumentacja | Co można zapisać? |
| --- | --- | --- |
| MA1 | Wylosowano 60 osób do grupy, 55 otrzymało interwencję, a analizę szkód wykonano u 50. Zdarzenie odnotowano u 5 analizowanych osób. | Odczytaj 5/50 = 10% w populacji użytej w analizie. Nie zamieniaj mianownika na 60 ani 55. |
| MA2 | W obu grupach wylosowano po 60 osób. Raport podaje 4/50 i 4/40 w analizie szkód. | Opisowo to 8% i 10%. Przed wnioskiem o różnicy sprawdź, dlaczego i kogo nie uwzględniono. |
| MA3 | Osoba zmieniła interwencję. Raport szkód grupuje według faktycznie otrzymanej interwencji, a raport korzyści według przydziału. | Oznacz dwie reguły przypisania. Nie łącz liczników i mianowników z tych tabel w jeden odsetek. |
| MA4 | W tabeli jest 0 zdarzeń; podano tylko liczbę osób wylosowanych, nie liczbę analizowanych pod kątem szkód. | Nie wpisuj 0% dla wszystkich wylosowanych. Zapisz brak mianownika analizy. |

**Debriefing:** porównaj MA1 i MA4: w pierwszym podano liczebność analizowanych, w drugim odsetka nie da się ustalić. Przy MA2 zapisz zarówno odsetki, jak i pytanie o wyłączenia; same liczby nie pokazują, czy można porównać bezpieczeństwo. [Karta populacji analizy szkód (CSV)](media/1_7_karta_populacji_analizy_szkod.csv) zawiera wyłącznie przykłady dydaktyczne, bez danych pacjentów i bez rekomendacji dotyczących interwencji.

### 1.7.24.5. Zero zdarzeń to nie brak danych

**Cel:** odróżnić jawnie podaną liczbę zdarzeń od braku pomiaru lub braku wyniku w raporcie. [CONSORT Harms 2022, punkty 17a2 i 17c](https://www.bmj.com/content/bmj/381/bmj-2022-073725.full.pdf#page=10) zaleca podać zero, gdy nie zaobserwowano szkód, oraz wyjaśnić pominięcie wyników i wskazać dostęp do danych. To reguła raportowania: jawne zero dotyczy określonego zdarzenia, grupy, sposobu zbierania danych i okresu, nie dowodzi ogólnego bezpieczeństwa interwencji.

| Karta | Fikcyjna dokumentacja | Co można zapisać? |
| --- | --- | --- |
| ZD1 | Obserwacja przez cztery tygodnie obejmowała 50 osób. W danej grupie odnotowano zero zdarzeń określonego typu. | Zapisz 0/50 dla tego typu i tego okresu. To wynik obserwacji, a nie gwarancja zerowego ryzyka. |
| ZD2 | Wynik określono jako „nie oceniano” w obu grupach. | Zapisz brak pomiaru, nie 0/50. Liczebność grupy nie mówi, że zdarzeń poszukiwano. |
| ZD3 | W protokole zapowiedziano pomiar, ale publikacja nie zawiera wiersza, liczby ani odniesienia do danych. | Zapisz „wyniku nie podano” i odróżnij to od informacji o niewykonaniu pomiaru; zajrzyj do materiałów dodatkowych. |
| ZD4 | Tabela pokazuje tylko pozycje, które wystąpiły u co najmniej 5% osób. Poszukiwanej pozycji nie ma. | Próg prezentacji i brak wiersza nie dowodzą zera. Sprawdź uwagę pod tabelą oraz dane bez progu, jeśli są dostępne. |

**Debriefing:** w [karcie zera i brakujących danych (CSV)](media/1_7_karta_zera_i_braku_szkod.csv) wpisz obserwację, jej podstawę i ograniczenie. Przy ZD1 odczytaj mianownik z tabeli, a przy ZD4 podaj regułę, według której zdecydowano, co pokazać. Nie koduj pustego pola jako zera. Przykłady nie zawierają danych pacjentów i nie oceniają żadnej metody leczenia.

### 1.7.24.6. Przerwanie interwencji to nie utrata obserwacji

**Cel:** odróżnić przerwanie interwencji, utratę obserwacji i brak pojedynczego pomiaru. Są to osobne pytania o tę samą dokumentację. [CONSORT Harms 2022, pkt 13b](https://www.bmj.com/content/381/bmj-2022-073725) prowadzi do sprawdzenia strat i wykluczeń po randomizacji oraz ich przyczyn w każdej grupie. Pkt 16 pomaga następnie ustalić, kto znalazł się w analizie określonego wyniku. Informacja, że zdarzenie zgłoszono jako powód przerwania interwencji, nie dowodzi jeszcze, że interwencja je spowodowała.

| Karta | Dane fikcyjne | Jak to zapisać? |
| --- | --- | --- |
| PO1 | W grupie A z 80 osób sześć przerwało interwencję z powodu zdarzeń. U pięciu z nich nadal prowadzono obserwację. U szóstej jej nie uzyskano. | Zapisz 6/80 przerwań interwencji z podanego powodu i jedną utratę wśród tych sześciu. Nie zakładaj, że była to jedyna utrata w całej grupie. |
| PO2 | Dwie osoby z grupy B przestały odpowiadać na kontakt. Raport nie podaje, czy wcześniej przerwały interwencję, ani dlaczego kontakt się urwał. | Zapisz dwie osoby bez dalszej obserwacji i powód nieznany. Nie wpisuj przypadku do przerwań z powodu szkody ani do kategorii «brak zdarzeń». |
| PO3 | Osoba pozostała w kontakcie z zespołem, ale dla zaplanowanej wizyty nie ma wyniku pomiaru jednego z działań niepożądanych. | Brakuje wyniku określonego pomiaru. Nie opisuj tego jako utraty całej obserwacji ani jako ujemnego wyniku. |
| PO4 | Raport opisuje pięć osób, które przerwały interwencję, oraz trzy, które utracono z obserwacji, w tej samej grupie. Nie podaje nakładania się kategorii. | Nie sumuj do ośmiu jako stwierdzonej liczby osób. Zależnie od nakładania unikalnych osób może być od pięciu do ośmiu. |

**Ćwiczenie:** w [karcie przerwania i obserwacji (CSV)](media/1_7_karta_przerwania_i_obserwacji.csv) podaj dla każdej grupy dostępne liczby, etap i przypisaną w raporcie przyczynę albo „nie podano”. Potem zaznacz, czy dane o szkodach nadal zbierano po zakończeniu interwencji i czy dotyczą tego samego okresu. Sam opis przepływu uczestników nie rozstrzyga o skuteczności, bezpieczeństwie ani przyczynowości. Cztery przypadki służą wyłącznie lekturze raportów.

### 1.7.24.7. Taki sam iloraz ryzyka nie oznacza tej samej różnicy

**Cel:** czytać razem efekt bezwzględny i względny, zgodnie z [CONSORT Harms 2022, pkt 17b](https://www.bmj.com/content/381/bmj-2022-073725). W przykładach IR1–IR3 licznik oznacza osoby z co najmniej jednym zdarzeniem w tym samym okresie, nie wszystkie epizody. Różnicę zapisujemy w kierunku A minus B, a iloraz jako A przez B. Do interpretacji realnego wyniku potrzebne są definicja, mianowniki, sposób wykrywania i niepewność oszacowania. Zmiana skali z punktów procentowych na iloraz nie zmienia danych, lecz może zmienić sposób ich odbioru.

| Karta | Dane fikcyjne | Jak odczytać? |
| --- | --- | --- |
| IR1 | W tym samym oknie i przy tej samej definicji odnotowano co najmniej jedno zdarzenie u 4/100 osób w grupie A i 2/100 w grupie B. | A − B: 2 punkty procentowe. A/B: 2. To oszacowania z próby, a nie pewny efekt. |
| IR2 | W drugiej, fikcyjnej próbie podano 40/100 osób w A i 20/100 w B. | A − B: 20 punktów procentowych. A/B: nadal 2. To nie jest ta sama różnica bezwzględna co w IR1. |
| IR3 | W tym samym oknie odnotowano zdarzenie u 3/100 osób w A i 0/100 w B. | Różnica obserwowana: 3 punkty procentowe. Bezpośredni iloraz nie jest określony przy zerowym mianowniku; nie zamieniaj zera zdarzeń w pewność braku szkód. |
| IR4 | W jednej grupie aktywnie pytano o objaw, w drugiej liczono tylko spontaniczne zgłoszenia. | Obliczenia nie naprawią różnicy w wykrywaniu. Wskaż odmienne metody przed interpretacją połączonych lub porównawczych liczb. |

**Ćwiczenie:** uzupełnij [kartę różnicy i ilorazu (CSV)](media/1_7_karta_roznicy_i_ilorazu_szkod.csv). Dla IR1 i IR2 przelicz obie miary, dla IR3 zapisz granicę ilorazu, a dla IR4 nazwij brak porównywalności wykrywania. Przy realnym raporcie odszukaj przedziały ufności. Nie wyciągaj wniosków o bezpieczeństwie konkretnego produktu z fikcyjnych danych ani z samego kierunku różnicy.

### 1.7.24.8. Zero zaobserwowanych zdarzeń nie oznacza zerowej niepewności

**Cel:** pokazać, dlaczego taka sama obserwowana częstość zero daje inną precyzję przy różnej liczbie osób. W fikcyjnym modelu, w którym każde z *n* niezależnych obserwacji typu tak/nie ma to samo prawdopodobieństwo *p*, prawdopodobieństwo zera zdarzeń wynosi `(1 − p)^n`. Po zrównaniu tej wartości z 0,05 otrzymujemy dokładną jednostronną górną granicę ufności 95%: `1 − 0,05^(1/n)`. Stosujemy ten przykład do kompletnych obserwacji osób w ustalonym okresie, nie jako zamiennik właściwej analizy badania.

| Karta | Dane fikcyjne | Jak odczytać? |
| --- | --- | --- |
| NZ1 | W tym samym oknie kompletnie obserwowano 20 osób i nie odnotowano zdarzeń. | Obserwowane 0/20; przy założeniach modelu dokładna jednostronna granica 95% wynosi około 13,91%. |
| NZ2 | W analogicznej fikcyjnej próbie kompletnie obserwowano 200 osób, także bez zdarzeń. | Obserwowane 0/200; granica około 1,49%. To większa precyzja założonego modelu, a nie dowód, że szkoda nie występuje. |
| NZ3 | Raport wskazuje 200 wylosowanych, ale nie wiadomo, ile osób obserwowano w zakresie tego zdarzenia. | Nie podstawiaj 200 do wzoru. Najpierw ustal, kto miał możliwą ocenę w tym samym oknie. |
| NZ4 | Każda osoba odbyła kilka wizyt, a raport podaje 200 wizyt bez zdarzenia zamiast liczby niezależnie obserwowanych osób. | Nie traktuj wizyt jak 200 niezależnych osób; podany model nie opisuje tej struktury. |

**Ćwiczenie:** w [karcie niepewności przy zerze (CSV)](media/1_7_karta_niepewnosci_przy_zerze.csv) podaj licznik, mianownik, okno i powód, dla którego wzór można albo nie można zastosować. Granica nie jest oszacowaniem ryzyka konkretnej osoby ani stwierdzeniem, że prawdziwe ryzyko z prawdopodobieństwem 95% znajduje się poniżej tej wartości. Źródło: Hanley JA, Lippman-Hand A. If nothing goes wrong, is everything all right? Interpreting zero numerators. JAMA. 1983;249(13):1743–1745. [Artykuł źródłowy](https://jamanetwork.com/journals/jama/article-abstract/385438).

### 1.7.24.9. Zdarzenie po interwencji a ocena jego związku

**Cel:** odróżnić rejestrację zdarzenia od oceny, czy mogło ono mieć związek z interwencją. Kolejność „po rozpoczęciu” mówi o czasie, nie rozstrzyga o przyczynie. W opisie badania sprawdź, kto oceniał związek, według jakich kryteriów i czy podczas oceny znał przydział grupowy. Pole „nie oceniono” oznacza brak oceny; nie zastępuj go ani wynikiem „niezwiązane”, ani „związane”.

| Karta | Fikcyjny zapis w raporcie | Wniosek, który wolno zapisać |
| --- | --- | --- |
| OZ1 | Zapisano objaw dzień po pierwszej sesji; w rejestrze nie ma oceny związku. | Odnotowano zdarzenie po sesji. Związek pozostaje nieoceniony. |
| OZ2 | Odnotowano 12 epizodów. Osiem poddano ocenie: dwa uznano za możliwie związane, sześć za niezwiązane; pozostałych czterech nie oceniono. | Zapisz 12 epizodów ogółem, 2/8 ocenionych jako możliwie związane i 4/12 nieocenionych. Nie podawaj 2/12 jako odsetka wśród ocenionych. To liczby epizodów, nie osób. |
| OZ3 | Tabela pokazuje tylko trzy epizody uznane za związane. Nie ma całkowitej liczby zgłoszeń ani opisu kryteriów. | Trzy to liczba zdarzeń w wybranej kategorii, nie liczba wszystkich zdarzeń. Ustal zasady selekcji i szukaj pełnej tabeli. |
| OZ4 | W jednej grupie oceniający znał przydział, w drugiej nie; raport zestawia odsetki zdarzeń oznaczonych jako związane. | Pole oceny nie powstawało w porównywalnych warunkach. Nie interpretuj samej różnicy etykiet jako różnicy powodowanych szkód. |

**Ćwiczenie:** uzupełnij [kartę zdarzenia i oceny związku (CSV)](media/1_7_karta_zdarzenia_i_oceny_zwiazku.csv). Osobno zapisz, co odnotowano i jak oceniono związek. W OZ2 sprawdź, czy podane liczby sumują się do całkowitej liczby epizodów. W OZ3 nie przeliczaj liczby zdarzeń na ryzyko bez odpowiedniego mianownika. Ocena przypisania związku dokonana w badaniu nie jest rozpoznaniem u konkretnego pacjenta.

**Źródło metodyczne:** Junqueira DR, Zorzela L, Golder S, Loke YK, Gagnier JJ, Julious SA, et al. CONSORT Harms 2022 statement, explanation, and elaboration: updated guideline for the reporting of harms in randomised trials. BMJ. 2023;381:e073725. doi:10.1136/bmj-2022-073725. [Wyjaśnienia o ustalaniu i raportowaniu szkód](https://www.bmj.com/content/381/bmj-2022-073725). Odczyt 7 XII 2026.

### 1.7.24.10. Ta sama nazwa nie gwarantuje tej samej definicji

**Cel:** sprawdzić, co dokładnie uznano za zdarzenie w dwóch raportach. [CONSORT Harms 2022, punkt 6a](https://www.bmj.com/content/381/bmj-2022-073725) zaleca jasno opisać zaplanowane wyniki szkód i sposób oraz czas ich oceny. Przy pomiarze systematycznym zwróć uwagę na definicję przypadku, narzędzie, próg i sposób podsumowania. To inne pytanie niż to, czy raport pominął w tabeli rzadki wynik (§ 1.7.24.5).

| Karta | Fikcyjna dokumentacja | Co można porównać? |
| --- | --- | --- |
| DZ1 | Dwa raporty używają słowa „ból”, ale jeden liczy dowolny wpis, drugi przekroczenie umownego progu w skali. | Nazwa jest wspólna; warunek zaliczenia zdarzenia jest inny. Nie łącz podanych odsetków bez uzgodnienia definicji. |
| DZ2 | Użyto tej samej skali i progu. Jeden raport liczy osoby, które przekroczyły próg choć raz, drugi osoby z przekroczeniem na ostatniej wizycie. | Różni się sposób podsumowania i moment oceny. Nie nazywaj tych wyników tym samym. |
| DZ3 | Oba raporty podają identyczny opis zdarzenia, narzędzie, próg, moment i populację analizy. | Wykazano zgodność tych pól; przed porównaniem nadal sprawdź, jak zbierano dane i jak potraktowano braki. |
| DZ4 | W skrócie przy wyniku podano odsetek i nazwę zdarzenia, ale nie opisano narzędzia ani progu. | Zachowaj podany odsetek z oznaczeniem braków. Poszukaj definicji w pełnym raporcie lub protokole; nie dopisuj jej z innego badania. |

**Ćwiczenie:** uzupełnij [kartę definicji zdarzenia (CSV)](media/1_7_karta_definicji_zdarzenia.csv). Osobno zaznacz definicję, moment, sposób podsumowania i stan porównywalności. Progi i sytuacje są fikcyjne; nie służą ocenie klinicznej ani wyborowi terapii.

### 1.7.24.11. Co zaplanowano, a co dodano po starcie?

**Cel:** sprawdzić, czy wynik dotyczący szkód zaplanowano, zmieniono po starcie, czy zidentyfikowano poza planem. [CONSORT Harms 2022, punkty 6b i 6c](https://www.bmj.com/content/381/bmj-2022-073725) rozróżnia zmiany w metodach po rozpoczęciu badania oraz sposób wykrywania i wyboru wyników nieprzewidzianych. Późniejsze dodanie wyniku nie unieważnia zaobserwowanego zdarzenia. Wymaga jednak innego opisu niż wynik zdefiniowany wcześniej.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| ZP1 | Protokół przed rozpoczęciem badania określił wynik i termin oceny; raport zachował oba. | Oznacz zgodność z planem i podaj wersję protokołu. Nie oceniaj wiarygodności całego badania na podstawie tej zgodności. |
| ZP2 | Po rozpoczęciu zmieniono termin pomiaru zaplanowanego wyniku. Podano datę i przyczynę zmiany. | Zapisz wersję pierwotną i zmienioną oraz podany powód. Nie prezentuj nowych zasad jako niezmienionego planu. |
| ZP3 | Raport opisuje nowe zdarzenie wybrane po przeglądzie spontanicznych zgłoszeń i wyjaśnia kryteria wyboru. | Zapisz sposób wykrycia i kryteria. Wynik może sygnalizować problem, ale nie jest tym samym co analiza określona w protokole. |
| ZP4 | Raport określa wynik jako planowany, lecz w dostępnej kopii nie ma protokołu ani daty wersji. | Podaj, co twierdzą autorzy i czego nie potwierdzono. Nie klasyfikuj go samodzielnie jako dopisanego po fakcie. |

**Ćwiczenie:** uzupełnij [kartę zmian w planie szkód (CSV)](media/1_7_karta_zmian_w_planie_szkod.csv). Oznacz osobno moment zmiany, powód i sposób wyboru wyniku; brak pola pozostaw jawny. Przykłady służą ocenie raportu, nie wyborowi terapii ani diagnozie.

### 1.7.24.12. Czas obserwacji a częstość zdarzeń

**Cel:** rozpoznać, czy raport liczy osoby z przynajmniej jednym zdarzeniem w określonym okresie, czy wszystkie zdarzenia na jednostkę obserwacji. [CONSORT Harms 2022, objaśnienia do 17a, 17a2 i 17c](https://www.bmj.com/content/381/bmj-2022-073725) zaleca rozróżnić te miary, zaznaczyć uwzględnienie nawrotów oraz podać różnice w czasie obserwacji lub narażenia i ich ujęcie w analizie.

Odsetek osób z przynajmniej jednym zdarzeniem ma mianownik w **osobach** i wymaga wskazania horyzontu. Wskaźnik wszystkich zdarzeń może mieć mianownik w **osobotygodniach czasu pod ryzykiem**, jeśli tak określa go badanie. Przykładowo 100 osobotygodni może pochodzić od 25 osób obserwowanych przez cztery tygodnie lub od osób o różnych długościach obserwacji. Takiej częstości nie podstawia się za ryzyko w określonym terminie. Przeliczenie na osoboczas nie usuwa automatycznie różnic w wykrywaniu zdarzeń, momentach pomiaru ani w przyczynach wcześniejszego zakończenia obserwacji.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| OS1 | W każdej grupie 12 zdarzeń, także nawrotowych. Udokumentowano odpowiednio 200 i 400 osobotygodni pod ryzykiem. | 6 i 3 zdarzenia na 100 osobotygodni. Nie znamy odsetka osób, które miały zdarzenie. |
| OS2 | 10 ze 100 osób zgłosiło objaw do tygodnia 4 w A; 10 ze 100 do tygodnia 12 w B. | Oba odsetki wynoszą 10%, lecz horyzonty są różne. Nie znamy porównania w tym samym tygodniu. |
| OS3 | W 200 osobotygodniach 12 zdarzeń zgłosiło 8 spośród 50 osób; dostępny jest wspólny horyzont odczytu odsetka. | 6 zdarzeń na 100 osobotygodni i 16% osób. To różne miary tego samego zestawienia. |
| OS4 | Obie grupy rozpoczęły badanie z 50 osobami. Jedna wcześniej przerywała obserwację; raport nie podaje czasu pod ryzykiem. | Nie zastępuj rzeczywistego czasu pod ryzykiem planowanym czasem badania pomnożonym przez liczbę osób. |

**Ćwiczenie:** uzupełnij [kartę czasu obserwacji szkód (CSV)](media/1_7_karta_czasu_obserwacji_szkod.csv), wpisując do streszczenia licznik, mianownik, jednostkę, horyzont i jedną granicę wniosku. Gdy nie wiesz, czy raport liczy ponowne zdarzenia u tej samej osoby, wpisz „nie podano”. To ćwiczenie z lektury artykułów, nie podstawa wyboru leczenia.

### 1.7.24.13. Zaplanowany wynik, którego nie ma w artykule

**Cel:** rozróżnić potwierdzone zero, pominięty wynik i brak pomiaru. [CONSORT Harms 2022, punkty 17a2 i 17c](https://www.bmj.com/content/bmj/381/bmj-2022-073725.full.pdf#page=4) rozdziela wyjaśnienie pominiętych wyników i wskazanie miejsca dostępu do danych od jawnego raportowania zera, gdy zdarzeń nie zaobserwowano. Wzmianka „szczegóły w rejestrze” nie pozwala ustalić wyniku, dopóki czytelnik nie znajdzie zapisu dla właściwego badania, grupy, miary i okna pomiaru.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| WPO1 | Protokół przewidywał analizę objawu do tygodnia 8. W artykule brakuje tabeli; podano powód i wskazano załącznik. Załącznik ma właściwy numer badania, grupy, liczby i horyzont. | Wynik pominięto w artykule, ale można go odzyskać z załącznika. Zapisz oba źródła i miejsce w tabeli. |
| WPO2 | Protokół przewidywał pomiar do tygodnia 8; podlinkowany rejestr podaje jedynie wynik do tygodnia 4. | Nie zastępuj późniejszego pomiaru wcześniejszym. Wpisz „wynik za osiem tygodni nieodnaleziony”; nie przesądzaj, czy go zebrano. |
| WPO3 | Raport podaje, że po zmianie protokołu odstąpiono od zbierania dzienniczków. | Udokumentowany brak pomiaru, nie zero zdarzeń. Zapisz powód i wersję protokołu. |
| WPO4 | Tabela dla właściwego okna obserwacji podaje 0 zdarzeń w obu grupach i liczby ocenionych osób. | Jawne zero w opisanym zbiorze. Nie rozszerzaj go na inny okres ani na nieocenione osoby. |

**Ćwiczenie:** uzupełnij [kartę wyników pominiętych (CSV)](media/1_7_karta_wynikow_pominietych.csv). Zapisz osobno planowaną definicję, okno, status wyniku i źródło potwierdzenia. Jeżeli odnajdziesz tylko opis planu, nie przypisuj liczby zdarzeń. Przykłady uczą weryfikacji raportów, nie oceny terapii konkretnej osoby.


### 1.7.24.14. Mocny dowód korzyści nie rozstrzyga o szkodach

**Cel:** napisać wyważone podsumowanie, gdy korzyści i szkody z tego samego badania opisano z różną pewnością. [CONSORT Harms 2022, punkty 20 i 22](https://www.bmj.com/content/381/bmj-2022-073725) wymaga omówienia ograniczeń danych o szkodach i interpretacji uwzględniającej korzyści, szkody oraz inne odpowiednie dowody. To standard raportowania; jego spełnienie nie oznacza, że relacja korzyści do szkód jest korzystna.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| NDS1 | Korzyść zbadano zgodnie z planem i oszacowano precyzyjnie; o szkodach raport mówi tylko na podstawie zgłoszeń spontanicznych. | Zapisz wynik korzyści osobno. Metoda wykrywania nie uzasadnia wniosku o braku szkód. |
| NDS2 | Korzyść oceniono po dwóch tygodniach, a zgłoszenia o szkodach zbierano wyłącznie do końca tego okresu. W innym źródle opisano zdarzenie o późniejszym początku. | Nie rozstrzygaj ryzyka późnych zdarzeń z krótkiej obserwacji. Oceń drugie źródło oddzielnie, w tym populację i możliwość błędu. |
| NDS3 | W obu grupach regularnie zadawano te same pytania o szkody, ale niewielka próba dała szeroki przedział obejmujący istotną różnicę w obie strony. | Metoda zbierania danych jest opisana; nie usuwa to nieprecyzyjności. Nie sprowadzaj wyniku do „braku różnicy”. |
| NDS4 | Streszczenie wymienia tylko spodziewaną korzyść. Załącznik pokazuje częstsze przerwania z powodu objawów w jednej grupie i niepełną dalszą obserwację. | Uwzględnij oba wyniki oraz zastrzeżenie o brakach. Nie traktuj przerwań jako miary wszystkich szkód ani nie pomijaj ich w podsumowaniu. |

**Ćwiczenie:** uzupełnij [kartę nierównych dowodów (CSV)](media/1_7_karta_nierownych_dowodow.csv). Napisz dwa zdania: osobno o wyniku korzyści i osobno o wiarygodności wyniku szkód. Trzecie zdanie niech wskazuje, jakiej obserwacji albo jakiego niezależnego źródła brakuje. Nie zamieniaj wyników z różnych skal lub okresów w jedną liczbę bez jawnego uzasadnienia. To ćwiczenie z lektury badań, nie rekomendacja terapii.


### 1.7.24.15. Próg pokazania wyniku nie jest progiem bezpieczeństwa

**Cel:** sprawdzić, czy tabela pokazuje całe zestawienie, czy tylko wybrane zdarzenia. [CONSORT Harms 2022, objaśnienie punktu 6c](https://www.bmj.com/content/bmj/381/bmj-2022-073725.full.pdf#page=7) zwraca uwagę na arbitralne progi wyboru szkód do raportu. Oddziel warunek rozpoznania zdarzenia od warunku pokazania jego wyniku. Próg raportowania nie jest progiem klinicznym i nie dowodzi, że zdarzenia poniżej niego nie wystąpiły lub były nieistotne dla uczestników.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| PUS1 | W tabeli głównej są tylko zdarzenia występujące u co najmniej 5% uczestników w dowolnym ramieniu. W załączniku są 4/100 w A i 0/100 w B. | Brak wiersza w tabeli głównej nie oznacza zera. W podsumowaniu zachowaj liczby z załącznika i ograniczenie dotyczące rzadkich zdarzeń. |
| PUS2 | W A zdarzenie zgłosiło 6 ze 100 osób; w B 1 ze 100. Próg 5% zdefiniowano dla wszystkich uczestników razem. | Łącznie 7/200 = 3,5%, choć w A odsetek to 6%. Podaj, który mianownik zastosowano do selekcji, nie tylko sam procent progowy. |
| PUS3 | Tabela pokazuje tylko wyniki istotne statystycznie. Nie wiadomo, czy zebrano dane dla interesującego zdarzenia. | Wniosek brzmi „brak danych w tej tabeli”. Odszukaj wyniki dla obu grup i ich niepewność; nie podstawiaj zera ani nie wnioskuj o bezpieczeństwie. |
| PUS4 | W głównej tabeli pominięto rzadkie zdarzenie, ale rejestr wymienia je jako poważne; licznik podano bez mianownika. | Zachowaj informację o powadze i odnotuj brak mianownika. Nie szacuj częstości ani nie pomijaj zdarzenia tylko dlatego, że jest rzadkie. |

**Ćwiczenie:** uzupełnij [kartę progu ujawnienia szkód (CSV)](media/1_7_karta_progu_ujawnienia_szkod.csv). Wpisz, jak wybrano wyniki do tabeli, którego mianownika użyto i gdzie są dane poza tabelą. W PUS2 samodzielnie odtwórz odsetek wspólny oraz odsetki w ramionach. To ćwiczenie z lektury artykułów, nie ocena terapii ani zalecenie dla konkretnej osoby.


<a id="czas-trwania-i-nawrot-zdarzenia"></a>

### 1.7.24.16. Czas trwania i nawrót nie wynikają z liczebności wizyt

**Cel:** rozdziel datę rozpoznania, czas trwania, ponowne wystąpienie i ostatnią dostępną obserwację. [CONSORT Harms 2022, punkty 6a/6c i 14a](https://www.bmj.com/content/381/bmj-2022-073725) omawia m.in. sposób oceny w czasie, przewlekłość, metryki zdarzeń nawracających oraz okres obserwacji szkód. Są to standardy raportowania badań randomizowanych, nie definicja jednego umownego okresu oddzielającego epizody. Jeżeli raport podaje regułę oddzielania nawrotu od trwającego epizodu, zapisz ją; inaczej odnotuj, czego nie da się ustalić.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| CZS1 | Na dwóch wizytach zgłoszono 3/40 i 3/40 przypadków objawu. Brak identyfikatorów łączących wizyty. | Nie wiadomo, czy były to te same osoby i epizody. Z samych liczebności nie odczytasz utrzymywania się ani nawrotu. |
| CZS2 | W dzienniku fikcyjnej osoby objaw zaczął się w 2. dniu, utrzymywał do 5. i był nieobecny między 6. a 8. dniem; w 9. pojawił się ponownie. | Rozdziel pierwszy zapisany epizod i kolejny. Przerwa bez objawu została udokumentowana, a nie założona. |
| CZS3 | Objaw był zgłoszony w 7. dniu i podczas ostatniego kontaktu w 14. dniu. Dni pośrednich nie badano. | Dwa dodatnie odczyty nie potwierdzają ciągłości. Wynik przy ostatnim kontakcie nie ustala dnia ustąpienia. |
| CZS4 | Protokół liczy nowe wystąpienia do 30. dnia, osobno mierzy długość ich trwania. Jedna grupa kończy obserwację objawów w 14. dniu. | Nie porównuj odsetka lub czasu trwania bez wskazania rzeczywistych końców obserwacji. Brak późniejszych danych nie jest brakiem późniejszych zdarzeń. |

**Ćwiczenie:** uzupełnij [kartę przebiegu czasowego (CSV)](media/1_7_karta_przebiegu_czasowego_szkod.csv). Oznacz dni, dla których jest informacja dodatnia, ujemna lub brak pomiaru. Rozdziel obserwowane ustąpienie od końca dokumentacji. W próbie CZS1 nie przypisuj okresu trwania na podstawie dwóch zbiorczych odsetków. To ćwiczenie z lektury artykułów, nie zalecenie dotyczące terapii.

<a id="objaw-wyjsciowy-i-nowe-zdarzenie"></a>

### 1.7.24.17. Objaw po rozpoczęciu badania nie zawsze jest nowy

**Cel:** rozdziel obecność objawu w danym dniu, nowe wystąpienie i pogorszenie objawu obecnego wcześniej. [CONSORT Harms 2022, objaśnienie do pkt 6a](https://www.bmj.com/content/381/bmj-2022-073725) zaleca czytelne opisanie definicji, narzędzia pomiaru, miary wyniku i czasu oceny. Wśród możliwych miar jest zmiana od stanu wyjściowego, odrębna od bezwzględnego wyniku w dniu oceny. To, co w konkretnym badaniu zaliczono jako nowe lub nasilone, wymaga odczytania jego własnej definicji. Ustalenie kolejności nie rozstrzyga przyczyny.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| OWS1 | Dziennik przed badaniem i po starcie: objaw obecny na tym samym stopniu; raport liczy nowe wystąpienia i pogorszenia. | Nie oznaczaj utrzymującego się objawu jako nowego ani nasilonego. Zachowaj go w opisie występowania objawów. |
| OWS2 | Przed startem na tej samej skali zapisano 2 punkty, na kontroli 4. Protokół przy tej skali określa wzrost o 2 punkty jako pogorszenie. | Zgodnie z fikcyjną definicją jest to pogorszenie objawu istniejącego, nie jego pierwsze wystąpienie. Taka reguła nie dowodzi związku z interwencją. |
| OWS3 | Na kontroli odnotowano objaw, ale wyjściowego pomiaru dla tej osoby nie ma. | Zapisz obecność objawu i brak informacji wyjściowej; nie klasyfikuj go jako nowego z samego późniejszego zapisu. |
| OWS4 | Tabela A liczy nowe przypadki wśród osób bez objawu wyjściowo, tabela B liczy pogorszenia wśród osób z objawem wyjściowo. | Zachowaj oddzielne definicje i mianowniki. Z procentów nie odtwarzaj jednego wspólnego ryzyka. |

**Ćwiczenie:** uzupełnij [kartę objawu wyjściowego (CSV)](media/1_7_karta_objawu_wyjsciowego.csv). Dla każdej sytuacji wpisz stan wyjściowy, stan późniejszy, definicję oraz grupę, do której odnosi się mianownik. Nie traktuj progu z fikcyjnego protokołu jako progu klinicznego. Nie uzupełniaj nieznanego stanu wyjściowego wartością zero.

<a id="poziom-grupowania-zdarzen"></a>

### 1.7.24.18. Ogólna kategoria i konkretne zdarzenie nie są tym samym wynikiem

**Cel:** rozpoznać, czy tabela raportuje pojedynczy typ zdarzenia czy zbiorczą kategorię. [CONSORT Harms 2022, objaśnienie grupowania zdarzeń](https://www.bmj.com/content/bmj/381/bmj-2022-073725.full.pdf#page=8) zaleca opisać sposób i poziom grupowania, użyty słownik kodowania oraz to, czy grupowanie ustalono przed analizą, czy dopiero później. Nazwa kategorii nie mówi, które składowe do niej przydzielono ani czy ta sama osoba występuje w więcej niż jednym wierszu. Nie porównuj szerokiej kategorii z pojedynczym objawem tak, jakby były jednym wynikiem.

| Karta | Fikcyjna dokumentacja | Wzorcowy odczyt |
| --- | --- | --- |
| GZD1 | W tej samej grupie i w tym samym okresie wpisano 8 osób z nudnościami, 5 z biegunką, a przy kategorii obejmującej wyłącznie oba te zdarzenia podano 10 unikalnych osób. | Trzy osoby figurują w obu wierszach: 8 + 5 − 10 = 3. Zsumowanie do 13 zawyżyłoby liczbę osób w tej kategorii. |
| GZD2 | Artykuł A podaje zbiorcze „dolegliwości trawienne”, artykuł B tylko nudności i biegunkę w osobnych wierszach. | Bez mapowania składników i danych o nakładaniu nie porównuj tych liczb bezpośrednio. Zgodne brzmienie części nazw nie wystarcza. |
| GZD3 | Protokół przewidywał wyniki dla osobnych typów zdarzeń; w artykule pojawiła się także grupa zdefiniowana po obejrzeniu danych. | Oddziel analizę zaplanowaną od dodatkowego grupowania. Oznaczenie analizy jako późniejszej pomaga ocenić wynik, ale samo go nie unieważnia. |
| GZD4 | Raport wskazuje nazwę słownika, lecz pomija jego wersję i nie wyjaśnia, na którym poziomie wybrano kody do zestawienia. | Zapisz brakujące informacje. Sama nazwa słownika nie potwierdza, że dwa raporty połączyły te same zdarzenia. |

**Ćwiczenie:** uzupełnij [kartę grupowania zdarzeń (CSV)](media/1_7_karta_grupowania_zdarzen.csv). Zanotuj skład kategorii, jednostkę liczbową, populację, okres i poziom grupowania. Zaokrąglonych procentów nie używaj do odtwarzania dokładnego nakładania. Wniosków z fikcyjnych danych nie przenoś na konkretne produkty ani na ocenę bezpieczeństwa pacjenta.

<a id="kto-ocenial-szkody"></a>

### 1.7.24.19. Kto nie znał przydziału przy ocenie szkód?

**Cel:** rozróżnić osobę zgłaszającą objaw, osobę zbierającą dane i osobę, która klasyfikowała zgłoszenie. Samo określenie „badanie zaślepione” nie odpowiada na pytanie, czy każda z tych osób znała przydział. [CONSORT Harms 2022, pkt 11a](https://www.bmj.com/content/bmj/381/bmj-2022-073725.full.pdf#page=7) i [CONSORT 2025, pkt 15](https://www.consort-spirit.org/item15-harms) zalecają opisać role, sposób oceny szkód oraz zaślepienie oceniających. Jeśli zaślepienie nie było możliwe, sprawdź, czy w grupach ujednolicono pytania, terminy i kryteria. Taka standaryzacja nie jest równoznaczna z zaślepieniem.

| Karta | Fikcyjna dokumentacja | Wzorcowy odczyt |
| --- | --- | --- |
| ZOS1 | Uczestnicy znali przydział. Zgłaszali objawy w ankiecie; dokumentację kodował niezależny zespół bez informacji o grupie. | Zaślepienie zespołu może ograniczać różnice w kodowaniu, ale nie cofa możliwych różnic w samym zgłaszaniu objawów. |
| ZOS2 | W opisie podano, że zaślepiono osoby oceniające korzyści. Szkody rejestrowała inna osoba; o jej zaślepieniu nie napisano. | Zaślepienie oceny szkód nie jest potwierdzone. Nie przypisuj mu ani stanu „tak”, ani „nie” bez dalszego źródła. |
| ZOS3 | Oceniający nie znał przydziału podczas pierwszych wizyt, ale poznał go przed końcową klasyfikacją części zgłoszeń. | Zapisz etap i zakres ujawnienia. Brak zaślepienia w części ocen nie przesądza o kierunku ani wielkości ewentualnego błędu. |
| ZOS4 | W obu grupach stosowano ten sam formularz i te same terminy. Oceniający znał przydział i interpretował swobodny opis objawu. | Jednolita procedura pomaga porównywać obserwacje, ale nie usuwa ryzyka odmiennej interpretacji opisów. |

**Ćwiczenie:** uzupełnij [kartę zaślepienia oceny szkód (CSV)](media/1_7_karta_zaslepienia_oceny_szkod.csv). Dla każdej roli oznacz „znała”, „nie znała” lub „nie podano”. Dopisz, na którym etapie mogła powstać różnica między grupami. Ćwiczenie dotyczy oceny raportu, nie decyzji klinicznych.

<a id="przyczyna-zakonczenia-badania"></a>

### 1.7.24.20. Dlaczego badanie zakończyło się wcześniej?

**Cel:** nie mylić powodu zakończenia całego badania z powodem przerwania interwencji przez jedną osobę (§1.7.24.6). [CONSORT 2025, pkt 23b](https://www.consort-spirit.org/item23b-whythetrialended) zaleca podać, dlaczego badanie się zakończyło lub zostało przerwane. Z [pkt 16b](https://www.consort-spirit.org/item16b-interimanalyses) sprawdź, czy wykonano analizę pośrednią, co ją uruchomiło, czy była zaplanowana i jak opisano regułę przerwania. Powód decyzji nie zastępuje wyników ani opisu czasu obserwacji.

| Karta | Fikcyjna sytuacja | Wzorcowy odczyt |
| --- | --- | --- |
| PZB1 | Rekrutację zamknięto wcześniej po zaplanowanej analizie sygnału szkód. Raport osobno opisuje dalszą obserwację już włączonych osób. | Zapisz sygnał jako powód decyzji. Nie utożsamiaj końca rekrutacji z końcem zbierania danych ani z dowodem związku przyczynowego dla każdego zdarzenia. |
| PZB2 | Badanie zakończono przed terminem z powodu utraty finansowania. W krótkim raporcie nie podano danych o szkodach. | Powód jest organizacyjny. Brak danych nie potwierdza ani bezpieczeństwa, ani wykrycia niebezpieczeństwa. |
| PZB3 | Rekrutację przerwano po analizie korzyści; dla szkód dostępny jest krótszy czas obserwacji niż planowano. | Odrębnie oceń kompletność i czas obserwacji szkód. Wynik dotyczący korzyści nie uzupełnia brakującej obserwacji. |
| PZB4 | Abstrakt podaje „zakończono wcześniej”. Nie wskazuje, czy decyzję podjęto po analizie danych. | Nie przypisuj przyczyny. Sprawdź pełny raport, protokół i plan analiz; zapisz „nie podano”, jeśli nadal jej nie ustalono. |

**Ćwiczenie:** uzupełnij [kartę zakończenia badania (CSV)](media/1_7_karta_zakonczenia_badania.csv). Dla każdego przypadku rozdziel powód decyzji, to, co zakończono, i zakres dostępnych danych o szkodach. Nie wnioskuj z tych fikcyjnych przypadków o konkretnych produktach ani o postępowaniu z pacjentem.


<a id="prog-pomiaru-a-szkody"></a>

### 1.7.24.21. Średnia pomiaru to nie liczba osób powyżej progu

**Cel:** rozróżnić wynik ciągły (np. średnią zmianę na umownej skali) od wyniku zdefiniowanego przez próg dla pojedynczej osoby. Nie należy też mylić tego progu z progiem publikowania wiersza w tabeli (§1.7.24.15). [CONSORT Harms 2022, wyjaśnienia do pkt 6a i 6c](https://www.bmj.com/content/381/bmj-2022-073725) zaleca opisać metodę pomiaru, miarę, sposób podsumowania i terminy; progi zastosowane w analizie również należy zdefiniować.

| Karta | Fikcyjna sytuacja | Wzorcowy odczyt |
| --- | --- | --- |
| PPS1 | W obu grupach średnia zmiana wynosi +1 pkt. W A zmiany to 0, 0, 0, 4; w B to 1, 1, 1, 1. Umowny próg w ćwiczeniu to zmiana ≥3 pkt. | W A warunek spełnia 1/4 osób, w B 0/4. Równa średnia nie oznacza równego odsetka. To skala fikcyjna, nie granica kliniczna. |
| PPS2 | Raport podaje jedynie średnią zmianę +1 pkt i liczebność grupy. | Nie można odtworzyć odsetka przekroczeń z samej średniej. Sprawdź, czy podano rozkład albo liczbę osób spełniających wcześniej zdefiniowany warunek. |
| PPS3 | Tabela porównuje wynik ≥3 pkt na końcu badania z przyrostem ≥3 pkt względem początku. | To różne definicje. Osoba z wynikiem 2 pkt na początku i 3 pkt na końcu spełnia pierwszy warunek, lecz nie drugi. |
| PPS4 | Raport podaje 2/20 osób spełniających próg w A i 2/20 w B, lecz dla grup uwzględniono różne terminy. | Zapisz osobno odsetek i termin. Równa liczba nie wystarcza do porównania, jeśli nie wiadomo, czy okna i sposób pomiaru były zgodne. |

**Ćwiczenie:** uzupełnij [kartę wyniku ciągłego i progu pomiaru (CSV)](media/1_7_karta_progu_pomiaru_szkod.csv). Zaznacz, kto wchodzi do mianownika, czego dotyczy próg i kiedy mierzono wynik. Nie wyciągaj wniosków o bezpieczeństwie ani leczeniu z fikcyjnych danych.

## 1.7.25. Krytyczna ocena wytycznych

Wytyczne powinny opisywać metody wyszukiwania dowodów, sposób formułowania rekomendacji, konflikty interesów, zakres populacji i aktualizację. AGREE II służy ocenie jakości procesu tworzenia wytycznych, nie jest automatycznym potwierdzeniem każdej rekomendacji. Różnice między wytycznymi mogą wynikać z daty, zasobów, wartości i odmiennego bilansu korzyści oraz szkód.

## 1.7.26. Dowody w badaniach metod komplementarnych

Zaślepienie uczestnika bywa trudne w badaniach ruchu, masażu i psychoterapii. Możliwe jest jednak zaślepienie oceniającego, standaryzacja procedury i wybór adekwatnego komparatora. Kontrola uwagi i kontaktu pomaga oddzielić efekt swoisty od kontekstu. Pozorowany zabieg może sam mieć działanie fizjologiczne, dlatego interpretacja wymaga ostrożności.

## 1.7.27. Badania pojedynczego pacjenta

Badanie N-of-1 może wykorzystywać powtarzane okresy interwencji i porównania, gdy stan jest dostatecznie stabilny, efekt odwracalny, a okresy można bezpiecznie zaplanować. Nie nadaje się do samodzielnego odstawiania koniecznych leków ani do sytuacji nagłych. Wynik może pomóc w indywidualnej decyzji, lecz nie daje automatycznej podstawy do rekomendacji populacyjnej.

## 1.7.28. Wyszukiwanie i dokumentowanie literatury

Pytanie PICO należy przełożyć na synonimy, terminy indeksowane i operatory logiczne. Przykładowa kwerenda szkoleniowa: (chronic low back pain OR lumbar pain) AND (exercise OR yoga) AND (randomized OR systematic review). Należy zapisać bazę, datę, filtry i kryteria selekcji. Wyszukiwanie jedynie pozytywnych wyników narusza zasadę bezstronności.

### Zasoby dydaktyczne

- [Cochrane Handbook](https://training.cochrane.org/handbook) — metody przeglądów systematycznych.
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/) — wyszukiwanie piśmiennictwa biomedycznego.
- [EQUATOR Network](https://www.equator-network.org/) — standardy raportowania badań.
- [YouTube: wyszukiwanie wykładów Cochrane o ryzyku błędu](https://www.youtube.com/results?search_query=Cochrane+risk+of+bias+randomized+trials).
- [Vimeo: wyszukiwanie wykładów o medycynie opartej na dowodach](https://vimeo.com/search?q=evidence%20based%20medicine).
- [YouTube: wyszukiwanie wykładów o trafności diagnostycznej](https://www.youtube.com/results?search_query=diagnostic+test+accuracy+sensitivity+specificity+lecture).

Odnośniki społecznościowe są adresami wyszukiwania, a nie zweryfikowanymi pojedynczymi nagraniami. Przed wykorzystaniem należy sprawdzić autora, treść, datę, napisy i licencję.


### 1.7.28.1. Dwie publikacje mogą opisywać jedno badanie

Przy wyszukiwaniu otrzymujesz rekordy bibliograficzne. Dwa rekordy mogą odsyłać do tej samej publikacji; odrębne publikacje mogą z kolei opisywać tę samą próbę. To dwa różne etapy porządkowania. Powtórzony rekord usuwasz z listy bibliograficznej po potwierdzeniu tożsamości publikacji. Odrębnych raportów jednego badania nie wyrzucasz: grupujesz je, bo mogą opisywać inne wyniki lub momenty obserwacji. Uczestników tego samego badania nie liczysz ponownie tylko dlatego, że przybył artykuł.

| Karta | Fikcyjna sytuacja | Zapis w arkuszu |
| --- | --- | --- |
| RB1 | Dwie bazy pokazują ten sam DOI, artykuł i numer stron. | Jeden raport, dwa ślady pochodzenia rekordu. |
| RB2 | Dwa artykuły mają różne DOI, ale podają ten sam numer rejestracji, ośrodki i daty naboru. Jeden opisuje krótszą, drugi dłuższą obserwację. | Dwa raporty grupowane pod jednym badaniem; zachowaj różne punkty obserwacji. |
| RB3 | Dwaj autorzy się powtarzają, lecz ośrodki i daty naboru są odmienne. Nie podano numeru rejestracyjnego. | Autorstwo nie wystarcza do połączenia. Oznacz związek jako niepotwierdzony i wskaż, co trzeba sprawdzić. |
| RB4 | Ta sama próba ma pełny artykuł o głównym wyniku i osobny raport o działaniach niepożądanych. | Zachowaj oba źródła według wyniku; wspólnego naboru nie traktuj jako drugiego niezależnego badania. |

Wypełnij [kartę łączenia raportów (CSV)](media/1_7_karta_laczenia_raportow.csv), wskazując numer badania oraz identyfikator publikacji w oddzielnych polach. Jeśli dwa raporty różnią się liczebnością, zanotuj, do którego wyniku, okresu lub podzbioru odnosi się każda liczba. Nie rozstrzygaj sporu wyborem większej próby albo dogodniejszego wyniku. Te przykłady uczą porządkowania dowodów, a nie skuteczności którejkolwiek metody.

Lefebvre C, Glanville J, Briscoe S, et al. Searching for and selecting studies. W: Cochrane Handbook for Systematic Reviews of Interventions. [Rozdział 4, §4.6.1–4.6.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04). Odczyt 6 XII 2026; źródło metodyczne EN, omówienie autorskie PL.

## 1.7.29. Przyczynowość i czynniki zakłócające

Zależność statystyczna nie przesądza o przyczynowości. W badaniu aktywności fizycznej stan zdrowia wyjściowego może wpływać zarówno na możliwość ćwiczenia, jak i późniejsze ryzyko hospitalizacji. Porównanie osób aktywnych i nieaktywnych bez uwzględnienia tego czynnika może zawyżać oszacowanie korzyści. Diagram przyczynowy pomaga określić założenia analizy, lecz sam nie potwierdza ich prawdziwości.

```mermaid
flowchart LR
 A[Stan zdrowia wyjściowego] --> B[Aktywność fizyczna]
 A --> C[Hospitalizacja]
 B --> C
```

## 1.7.30. Mediatory i kolidery

Mediator leży na rozważanej ścieżce przyczynowej. Kontrola mediatora może usunąć część całkowitego efektu interwencji. Kolider jest wspólnym skutkiem dwóch zmiennych; warunkowanie na nim może wytworzyć pozorną zależność. Dobór zmiennych do modelu powinien wynikać z pytania przyczynowego, a nie jedynie z wartości p.

## 1.7.31. Regresja do średniej

Osoby często zgłaszają się po pomoc w okresie największego nasilenia objawów. Kolejny pomiar może wykazać poprawę nawet bez skutecznej interwencji. Przykładowo pacjent z wahaniami bólu zgłasza wynik 9/10, a tydzień później 6/10. Bez komparatora nie można przypisać całej zmiany zabiegowi. Powtarzane pomiary wyjściowe i odpowiednia grupa kontrolna ograniczają ten problem.

## 1.7.32. Naturalny przebieg choroby

Samoistna poprawa, nawroty i sezonowość mogą wpływać na wynik obserwacji. W samoograniczających się infekcjach poprawa po zastosowaniu preparatu nie jest wystarczającym dowodem jego działania. Należy odróżniać czas do ustąpienia objawów od ryzyka powikłań oraz rejestrować leczenie równoległe.


### 1.7.32.1. Poprawa po programie a różnica względem porównania

**Cel:** rozdzielić zmianę zaobserwowaną w jednej grupie od efektu porównawczego w tym samym czasie. Nawet przy pełnych danych i mierzeniu tą samą skalą odpowiedzi nie są zamienne. Bland i Altman pokazali w symulacji, że osobne testowanie zmiany od początku w grupach z randomizacją może prowadzić do wniosku o różnicy między nimi, mimo że takiej różnicy nie wykazano. Do oceny użyj bezpośredniego kontrastu między grupami, zgodnego z planem analizy, z przedziałem ufności [1].

| Karta | Fikcyjny odczyt raportu | Wniosek do zapisania |
| --- | --- | --- |
| BP1 | Tylko jedna grupa: średni wynik po czterech tygodniach spadł o 4 punkty. | To zmiana w obserwowanej grupie. Brak danych, które oddzielają efekt programu od zmian niezależnych od niego. |
| BP2 | Grupa A: −4, grupa B: −3 punkty w cztery tygodnie. Różnica zmian A minus B: −1; 95% PU od −3 do +1. | Obie grupy się poprawiły, jeśli mniejszy wynik oznacza mniej objawów. Samo −4 nie jest przewagą A. Przedział dla porównania obejmuje zero i nie dowodzi równoważności. |
| BP3 | Porównanie zaplanowano na 4. tydzień. Skrót porównuje spadek w A po 2 tygodniach ze spadkiem w B po 4 tygodniach. | Nie zastępuj zaplanowanego porównania danymi z dwóch różnych terminów. Odszukaj wyniki dla wspólnego terminu i sposób ich analizy. |
| BP4 | Wynik końcowy obu grup porównano po uwzględnieniu wartości wyjściowej, zgodnie z protokołem. Skorygowana różnica A minus B wynosi −2 punkty; 95% PU od −3 do −1. | To oszacowanie porównawcze w skali wyniku, nie dwie osobne zmiany. O znaczeniu dla uczestnika nie rozstrzyga samo wykluczenie zera. |

W karcie BP2 prostą różnicę zmian podano w raporcie. To ćwiczenie nie zaleca zastępowania nią zaplanowanej analizy skorygowanej (jak w BP4) ani obliczania przedziału ufności z samych średnich. Przed sformułowaniem wniosku wskaż w publikacji grupy, skalę, wspólny termin, oszacowanie porównawcze oraz informację o niepewności. Jeżeli jest tylko wynik przed i po, użyj sformułowania „zaobserwowano zmianę” zamiast „wykazano przewagę programu”.

[Karta CSV: zmiana przed–po i kontrast porównawczy](media/1_7_karta_zmiany_i_kontrastu.csv).

**Źródło metodologiczne**

1. Bland JM, Altman DG. Comparisons against baseline within randomised groups are often used and can be highly misleading. Trials. 2011;12:264. [doi:10.1186/1745-6215-12-264](https://link.springer.com/article/10.1186/1745-6215-12-264). Badanie symulacyjne dotyczące sposobu analizy, nie skuteczności konkretnej metody.

## 1.7.33. Minimalna istotna różnica kliniczna

Minimalna istotna różnica zależy od narzędzia, populacji i kontekstu. Średnia różnica między grupami nie jest tym samym co odsetek osób osiągających istotną poprawę. W hipotetycznym badaniu różnica 1 punktu na skali 0–100 może być statystycznie istotna, lecz mieć niewielkie znaczenie praktyczne. Interpretacja powinna obejmować przedział ufności oraz szkody.

### 1.7.33.1. Ta sama średnia nie oznacza tej samej liczby osób z poprawą

W poniższych fikcyjnych danych większa dodatnia liczba oznacza poprawę w umownej skali. Na potrzeby rachunku przyjęto co najmniej trzy punkty poprawy na osobę. **To nie jest próg kliniczny.** W badaniu rzeczywistym sprawdź, dla jakiego narzędzia, populacji i czasu uzasadniono granicę, na czym oparto jej znaczenie dla pacjenta i czy zapisano ją z góry. Progu opisującego zmianę u jednej osoby nie przykładaj mechanicznie do różnicy średnich między grupami.

| Karta | Dane do odczytu | Wniosek ograniczony do danych |
| --- | --- | --- |
| SR1 | Grupa A: zmiany 2, 2, 2, 2. Grupa B: 0, 0, 4, 4. | Średnia poprawa to po 2 punkty. Przy założonym progu wynik osiągnęło 0/4 osób w A i 2/4 w B. |
| SR2 | Jedyny wynik w streszczeniu to średnia poprawa 2 punkty. | Odsetka osób osiągających próg nie da się odtworzyć z samej średniej. |
| SR3 | W grupie B za granicę przyjęto 3 punkty dopiero po obejrzeniu danych. | Nazwij analizę eksploracyjną. Nie traktuj jej jak sprawdzenia ustalonej uprzednio hipotezy. |
| SR4 | W jednej grupie są cztery osoby, ale wynik końcowy zapisano tylko dla trzech: 0, 3 i 3. | Dwie z trzech ocenionych osób osiągnęły próg. Nie przypisuj czwartej osobie ani poprawy, ani jej braku bez uzasadnionych założeń. |

W [karcie średniej i odpowiedzi (CSV)](media/1_7_karta_sredniej_i_odpowiedzi.csv) oddziel wynik grupowy od wyniku indywidualnego. Dla SR1 podaj jednocześnie średnie i odsetki, a dla SR4 nazwij mianownik. Dane nie wystarczają do oceny skuteczności ani bezpieczeństwa konkretnej metody.

**Źródło metodyczne:** U.S. Food and Drug Administration. [Patient-Focused Drug Development: Incorporating Clinical Outcome Assessments Into Endpoints for Regulatory Decision-Making](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/patient-focused-drug-development-incorporating-clinical-outcome-assessments-endpoints-regulatory). Kwiecień 2023, amerykański projekt Guidance 4, nieprzeznaczony do wdrożenia. Przywołano rozróżnienie między zmianą u osoby a wynikiem grupowym. Odczyt 6 XII 2026.

## 1.7.34. Miary czasu do zdarzenia

Krzywe Kaplana–Meiera szacują prawdopodobieństwo pozostawania bez zdarzenia przy uwzględnieniu obserwacji cenzorowanych. Iloraz hazardów nie jest bezpośrednio ilorazem ryzyka w określonym terminie. Interpretacja modelu proporcjonalnych hazardów wymaga oceny jego założeń. W komunikacji z pacjentem warto podawać również ryzyko bezwzględne w określonym czasie.

### 1.7.34.1. Koniec obserwacji nie jest zdarzeniem

**Cel:** w odczycie krzywej czasu do pierwszego zdarzenia oddzielić to, co zdarzyło się uczestnikowi, od momentu, w którym przestano mieć potwierdzone dane. Przy cenzorowaniu prawostronnym wiadomo, że do czasu ostatniej wiarygodnej obserwacji zdarzenia nie stwierdzono; nie wiadomo na tej podstawie, czy i kiedy wystąpiło później. Oznaczenie cenzorowania na krzywej pomaga czytać jej zakres. Nie powoduje samo spadku oszacowania w tym punkcie, ale wpływa na liczebność pozostającą do oceny przy późniejszych zdarzeniach.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
| --- | --- | --- |
| CZ1 | W dniu 14 potwierdzono pierwsze wystąpienie zdefiniowanego zdarzenia. | To zdarzenie z określonym czasem, nie cenzorowanie. |
| CZ2 | W dniu 14 ostatni kontakt potwierdził brak zdarzenia. Później nie było wiarygodnych danych. | To ostatni potwierdzony czas bez zdarzenia. Nie zamieniaj go na zdarzenie w dniu 14 ani na brak zdarzenia do końca całego badania. |
| CZ3 | Po 30. dniu w tabeli „w obserwacji i bez zdarzenia” pozostały dwie osoby. | Przy odczycie końcówki krzywej podaj liczebność i dostępny przedział ufności. Nie traktuj płaskiej końcówki jako silnego dowodu braku różnicy lub trwałej ochrony. |
| CZ4 | Podana krzywa pozostawania bez zdarzenia nie osiągnęła 50% w obserwowanym okresie. | Mediany nie osiągnięto w tym okresie. Nie zastępuj jej ostatnim dniem obserwacji ani nieskończonością. |

**Ćwiczenie:** [karta czasu do pierwszego zdarzenia (CSV)](media/1_7_karta_czasu_do_zdarzenia.csv). W CZ1 i CZ2 zapisz ten sam dzień oraz odmienny typ informacji. W CZ3 wyjaśnij, jakie znaczenie ma utrata kontaktu, jeżeli może się wiązać z prawdopodobieństwem zdarzenia. W takiej sytuacji założenie o cenzorowaniu potrzebne do prostej interpretacji krzywej może być nieuzasadnione. Czasy są fikcyjne i nie są zaleceniami klinicznymi.

**Źródło metodyczne:** Kaplan EL, Meier P. Nonparametric estimation from incomplete observations. J Am Stat Assoc. 1958;53(282):457–81. [doi:10.1080/01621459.1958.10501452](https://doi.org/10.1080/01621459.1958.10501452). Definicja danych cenzorowanych i konstrukcja estymatora; współczesny kontekst syntetyzowania takich danych: [Cochrane Handbook, rozdz. 6, dane typu czas do zdarzenia](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 7 XII 2026.

## 1.7.35. Brakujące dane

Brak wyniku może zależeć od działań niepożądanych, pogorszenia stanu lub barier organizacyjnych. Analiza wyłącznie kompletnych przypadków może prowadzić do błędu. Wielokrotna imputacja wymaga odpowiednich założeń; nie odtwarza z pewnością rzeczywistych wartości. Analizy wrażliwości pozwalają ocenić wpływ alternatywnych założeń.

| Problem | Pytanie kontrolne |
|---|---|
| Rezygnacja | Czy przyczyny różnią się między grupami? |
| Brak pomiaru | Czy brak zależy od stanu zdrowia? |
| Imputacja | Jakie założenia przyjęto? |
| Wrażliwość | Czy wniosek zmienia się przy innych założeniach? |


### 1.7.35.1. Kto ma pomiar, a kogo obejmuje analiza?

Po ćwiczeniu uczestnik potrafi odczytać z raportu trzy odrębne liczby: osoby losowo przydzielone do grupy, osoby z dostępnym wynikiem pomiaru dla danego punktu końcowego i terminu oraz osoby uwzględnione w konkretnej analizie. Umie też wskazać, gdzie szukać przyczyn różnic i jak odnotować brak wyjaśnienia.

| Co odczytać | Przykład fikcyjny | Czego z tego nie wywnioskujemy |
|---|---|---|
| Losowy przydział w grupie | 100 osób według diagramu przepływu | Nie wiemy, czy wszystkie otrzymały interwencję lub miały pomiar |
| Dostępność wyniku w danym terminie | 85 osób miało pomiar wyniku głównego po 12 tygodniach | Nie wiemy, czy analizę ograniczono do tych osób |
| Liczebność analizy | Analiza po imputacji objęła 100 osób, w tym 15 bez wyniku w tym terminie | Nie oznacza to 100 wykonanych pomiarów ani poznania brakujących wartości |
| Przyczyny różnic | W grupach brakowało po 15 wyników; w jednej częściej po pogorszeniu stanu, w drugiej po zmianie terminu kontroli | Równe liczby braków nie wykluczają błędu; same przyczyny nie dowodzą jego kierunku |

Najpierw odczytaj diagram przepływu badania, następnie tabelę **konkretnego punktu końcowego oraz terminu**, a na koniec metodę postępowania z brakującymi danymi. CONSORT 2025 rozróżnia te informacje w punktach 22a, 22b, 26 i 21c [1]. Przerwanie interwencji nie świadczy automatycznie o braku pomiaru: jeśli udokumentowano późniejszą ocenę, wynik nadal może być dostępny. I odwrotnie, ukończenie interwencji nie potwierdza wykonania późniejszego pomiaru.

**Ćwiczenie.** Otwórz [kartę czterech scenariuszy BD1–BD4](media/1_7_karta_przeplywu_i_brakujacych_danych.csv). W każdym wierszu powiedz, czy liczba dotyczy przydziału, pomiaru czy analizy. Jeśli raport nie rozdziela tych liczb, wskaż, czego nie można ustalić. Sprawdź odpowiedź po samodzielnym zapisie.

- **BD1:** 100 analizowanych po imputacji, ale tylko 85 pomiarów w tygodniu 12. Nie nazywaj wartości imputowanych pomiarami.
- **BD2:** 12 osób przerwało interwencję, a u 9 z nich jawnie odnotowano późniejszy wynik. Tym 9 nie przypisuj braku pomiaru.
- **BD3:** Tabela podaje 20/80 zdarzeń wśród analizowanych przy 100 przydzielonych. Nie dziel 20 przez 100 bez metody opisującej pozostałe obserwacje: nie wiesz, ile osób miało pomiar poza grupą analizowaną.
- **BD4:** Dwa wyniki w tej samej grupie i tym samym tygodniu mają odpowiednio 85 i 72 obserwacje. Nie przenoś mianownika wyniku głównego do wyniku dodatkowego.

**Wzór krótkiej adnotacji:** „Przydzielono 100 osób; dla wyniku głównego w tygodniu 12 dostępnych było 85 pomiarów; analizą po imputacji objęto 100 osób. Przyczyny i wpływ braków opisano odrębnie”. Jeżeli nie podano przyczyn lub nie przedstawiono wyników zapowiedzianej analizy wrażliwości, wpisz „nie podano” albo „nie przedstawiono”, a nie „brak wpływu”.

1. Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials. BMJ. 2025;389:e081124. doi:10.1136/bmj-2024-081124. [Pełny tekst](https://pmc.ncbi.nlm.nih.gov/articles/PMC11995452/).

<a id="graniczne-zalozenie-a-brakujace-dane"></a>

### 1.7.35.2. Ile brakujących wyników zmieniłoby kierunek różnicy?

**Cel:** wyznacz granicę założenia, a nie odgaduj brakujące dane. W fikcyjnym badaniu losowo przydzielono po 100 osób do A i B. Po 12 tygodniach w A potwierdzono poprawę u 49 z 90 osób z dostępnym pomiarem, a w B u 53 ze 100. Dla każdej hipotetycznej liczby popraw wśród 10 osób bez pomiaru w A zachowaj mianownik 100 i odsetek B równy 53%. Oblicz różnicę A minus B. [Cochrane Handbook, §8.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08) wyjaśnia, że w ocenie ryzyka błędu liczy się m.in. to, czy wiarygodne założenia o brakach mogłyby istotnie zmienić wynik.

| Karta | Założenie | Hipotetyczny odsetek A | Różnica A minus B |
|---|---|---|---|
| GZB1 | Hipotetycznie żadna z 10 osób bez pomiaru w A nie uzyskała poprawy. | 49% | −4 pkt proc. |
| GZB2 | Hipotetycznie poprawę uzyskały 4 osoby bez pomiaru w A. | 53% | 0 pkt proc. |
| GZB3 | Hipotetycznie poprawę uzyskało 5 osób bez pomiaru w A. | 54% | +1 pkt proc. |
| GZB4 | Hipotetycznie poprawę uzyskało wszystkich 10 osób bez pomiaru w A. | 59% | +6 pkt proc. |

**Praca własna:** [karta GZB (CSV)](media/1_7_karta_granicznego_zalozenia_brakow.csv). Wskaż, kiedy różnica znika, a kiedy zmienia znak. Uzasadnij, dlaczego 49/90 jest odsetkiem wśród zbadanych, nie odsetkiem wszystkich przydzielonych do A. Żadna z granic nie jest przedziałem ufności, progiem klinicznym ani oszacowaniem prawdziwych braków. Wiarygodność założeń trzeba ocenić na podstawie powodów i czasu utraty pomiarów, a nie na podstawie samego rachunku.

**Źródło metodyczne:** Higgins JPT, Savović J, Page MJ, Elbers RG, Sterne JAC. Assessing risk of bias in a randomized trial. Cochrane Handbook, wersja 6.5, rozdz. 8, §8.5. Odczyt 8 XII 2026.

## 1.7.36. Badania klastrowe

W badaniach klastrowych randomizuje się grupy, np. placówki lub klasy. Wyniki uczestników tego samego klastra mogą być skorelowane. Ignorowanie tej zależności może zaniżać błędy standardowe. Przy równych klastrach przybliżony efekt planu wynosi 1 + (m − 1) × ICC. Dla 20 osób i ICC 0,05 wynosi 1,95. Projekt wymaga odpowiedniego uwzględnienia liczby klastrów i ich zróżnicowania.



### 1.7.36.1. Policz osobno klastry i uczestników

Najpierw ustal, **co przydzielono losowo**: np. placówkę lub klasę. Następnie odczytaj osobno liczby klastrów i osób na etapach przydziału i analizy. Rozszerzenie CONSORT dla badań klastrowych [1] opisuje raportowanie przepływu na odpowiednich poziomach i potrzebę jasnego wskazania, jak uwzględniono plan klastrowy. Nie zakładaj, że liczba uczestników jest zarazem liczbą niezależnych jednostek losowania.

| Karta | Fikcyjna dokumentacja | Co można stwierdzić |
| --- | --- | --- |
| KL1 | Przydzielono losowo 12 placówek. W sumie odnotowano 240 osób. | Placówki są jednostkami losowania. Liczby osób nie pomijaj, ale nie wpisuj „240 losowań”. |
| KL2 | W jednym ramieniu przydzielono 6 placówek i analizowano 5. Raport nie podaje, co stało się z placówką. | Odnotuj brak całego klastra bez zgadywania przyczyny. Sprawdź osobno liczby osób i zasady analizy. |
| KL3 | Dwa badania obejmują po 240 osób, jedno w 4, drugie w 24 placówkach. | Sama liczba osób nie ustala porównywalnej precyzji. Potrzebne są m.in. plan, rozkład wielkości grup i opis analizy. |
| KL4 | Artykuł podaje odsetki uczestników, ale nie opisuje, jak uwzględniono klastry. | Odsetki mogą być informacją opisową. Nie potwierdzają, że niepewność oszacowano odpowiednio do planu. |

W [karcie przepływu klastrów (CSV)](media/1_7_karta_przeplywu_klastrow.csv) zaznacz jednostkę przydziału i poziom, którego dotyczy podana liczba. Dla KL2 zapisz jedno pytanie do autorów. Dla KL3 wyjaśnij, dlaczego dwie identyczne liczby uczestników nie wystarczą do porównania precyzji. Nie oceniaj skuteczności konkretnej metody na podstawie tych fikcyjnych danych.

1. Campbell MK, Piaggio G, Elbourne DR, Altman DG; CONSORT Group. Consort 2010 statement: extension to cluster randomised trials. BMJ. 2012;345:e5661. [doi:10.1136/bmj.e5661](https://www.bmj.com/content/345/bmj.e5661.long). Wydanie EN, stosowane tu wyłącznie do odczytu raportowania badań klastrowych.

## 1.7.37. Badania krzyżowe

W badaniu krzyżowym uczestnik otrzymuje interwencje w różnych okresach. Konstrukcja jest użyteczna przy względnie stabilnym stanie i odwracalnym efekcie. Efekt przeniesienia, zmiana stanu w czasie oraz kolejność interwencji mogą zaburzać interpretację. Nie należy projektować okresów odstawienia niezbędnego leczenia bez odpowiedniej oceny klinicznej i etycznej.

### 1.7.37.1. Sekwencja, okres i ślad uczestnika

W badaniu krzyżowym AB/BA losowanie dotyczy **kolejności** otrzymania dwóch interwencji. Okres to miejsce pomiaru w czasie, a nie nazwa interwencji. W raporcie poszukaj osobno liczby osób przydzielonych, obserwowanych i analizowanych w każdej sekwencji i każdym okresie. [Rozszerzenie CONSORT dla badań krzyżowych](https://doi.org/10.1136/bmj.l4378) opisuje tę przejrzystość jako wymóg raportowania. Dwie obserwacje tej samej osoby nie są dwiema niezależnymi osobami.

| Karta | Fikcyjna notatka | Co można sprawdzić |
| --- | --- | --- |
| KO1 | W pierwszym okresie AB otrzymuje A, a BA otrzymuje B. | Okres pierwszy nie jest równoznaczny z A. Odczytaj okres i interwencję z sekwencji. |
| KO2 | W raporcie 18 uczestników ma po dwie obserwacje. | Liczba obserwacji to 36, a liczba osób 18. Sprawdź sposób uwzględnienia par. |
| KO3 | Przed drugim okresem brakuje zapisu części osób z BA. | Zapisz skąd ubyły dane i czy podano powód. Nie zakładaj kompletnej pary ani braku efektu. |
| KO4 | Wyniki w drugim okresie zmieniają się w obu sekwencjach. | To nie wystarcza do rozpoznania wpływu wcześniejszej interwencji. Oddziel możliwą zmianę związaną z okresem od możliwego przeniesienia efektu. |

W [karcie okresów i sekwencji (CSV)](media/1_7_karta_okresow_i_sekwencji.csv) wskaż, czy liczba dotyczy osób, par albo obserwacji. Dla KO3 napisz, czego należy szukać w diagramie przepływu. Ćwiczenie nie zaleca wyboru odstępu między interwencjami ani odstawiania leczenia; dotyczy wyłącznie czytania opisu badania.

Źródło: Dwan K, Li T, Altman DG, Elbourne D. CONSORT 2010 statement: extension to randomised crossover trials. BMJ. 2019;366:l4378. [doi:10.1136/bmj.l4378](https://doi.org/10.1136/bmj.l4378). Odczyt 6 XII 2026; EN, zalecenia raportowania, nie wskazania do leczenia.

## 1.7.38. Metaanaliza sieciowa

Metaanaliza sieciowa łączy porównania bezpośrednie i pośrednie. Jej wiarygodność zależy m.in. od przechodniości: populacje i modyfikatory efektu muszą być dostatecznie porównywalne. Ranking interwencji nie zastępuje oceny pewności dowodów, wielkości efektu i szkód.

```mermaid
flowchart LR
 A[Standardowa opieka] --- B[Interwencja ruchowa]
 A --- C[Interwencja edukacyjna]
 B -. Porównanie pośrednie .- C
```

### 1.7.38.1. Wspólna kontrola to początek, nie dowód porównywalności

**Cel:** rozpoznać, kiedy szacunek pośredni B–C jest możliwy do wyliczenia, ale jego interpretacja wymaga sprawdzenia przechodniości. Próby A–B i A–C tworzą ścieżkę między B a C. Przed odczytaniem wyniku zapytaj, czy uczestnicy obu zestawów prób mogliby co do istotnych cech trafić do wspólnego badania A–B–C. Porównaj definicje interwencji, wynik i moment pomiaru, a następnie rozkład cech, które mogą **zmieniać względny efekt**. Czynnik rokujący o wyniku nie musi być takim modyfikatorem.

| Karta | Fikcyjna sytuacja | Co można wnioskować |
| --- | --- | --- |
| MP1 | W A–B uczestnicy mają krótkie doświadczenie z zadaniem, w A–C znacznie dłuższe. Protokół przeglądu wskazuje doświadczenie jako możliwy modyfikator. | Szacunek da się policzyć, ale trzeba ocenić różnicę rozkładów i odnotować ograniczenie. Sama różnica nie przesądza o kierunku błędu. |
| MP2 | W A–B wynik mierzono po zakończeniu zajęć, w A–C trzy miesiące później. Obydwie tabele nazywają wynik „poprawą”. | Najpierw ustal, czy w ogóle jest to ten sam cel analizy. Nie podstawiaj wyniku krótkoterminowego za odległy. |
| MP3 | Brak prób B–C, a w próbach A–C nie opisano podejrzewanego modyfikatora. | Nie można porównać wyniku bezpośredniego z pośrednim w pętli A–B–C. Brak danych nie potwierdza przechodniości. |
| MP4 | Są też próby B–C. Oszacowania bezpośrednie i pośrednie różnią się, a oba są nieprecyzyjne. | Sprawdź wielkość i niepewność rozbieżności, zgodność definicji, cechy prób i ryzyko błędu. Nie wybieraj wyniku tylko dlatego, że lepiej pasuje do oczekiwań. |

**Ćwiczenie:** uzupełnij [kartę porównań pośrednich (CSV)](media/1_7_karta_porownan_posrednich.csv). Dla MP1 wskaż dane potrzebne do porównania rozkładów. Dla MP3 rozdziel „nie można sprawdzić w tej pętli” od „wykazano zgodność”. W obu przypadkach jednozdaniowy wniosek ma zawierać ograniczenie. To ćwiczenie oceny raportu, nie zalecenie wyboru interwencji.

**Źródło metodyczne:** Hutton B, Salanti G, Caldwell DM, et al. The PRISMA extension statement for reporting of systematic reviews incorporating network meta-analyses of health care interventions: checklist and explanations. Ann Intern Med. 2015;162(11):777–84. [doi:10.7326/M14-2385](https://www.prisma-statement.org/nma). Zob. również [Cochrane Handbook, rozdział 11.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-11) w sprawie oceny przechodniości. Odczyt 6 XII 2026.

## 1.7.39. Ocena ekonomiczna

Analiza kosztowej efektywności porównuje dodatkowe koszty i dodatkowe wyniki. Hipotetyczny program kosztujący dodatkowo 2000 zł i przynoszący 0,1 QALY daje iloraz 20 000 zł/QALY. Nie przesądza to o finansowaniu: potrzebne są właściwa perspektywa, horyzont czasowy, analiza niepewności i ocena alternatyw.

### 1.7.39.1. Ten sam iloraz, przeciwne wnioski o kosztach i efekcie

**Cel:** zanim odczytasz iloraz, nazwij komparator i obie różnice. W tabeli odejmujemy wynik działania B od wyniku A osobno dla kosztu i efektu, przy tej samej perspektywie i okresie. [CHEERS 2022](https://www.bmj.com/content/376/bmj-2021-067975.full) traktuje perspektywę i horyzont jako odrębne informacje, a w pkt 23 zaleca przedstawienie głównych kosztów i wyników, nie tylko jednej miary zbiorczej. To standard raportowania, nie ocena jakości modelu ani decyzja płatnika.

| Karta | Różnica kosztu A–B | Różnica efektu A–B | Co mówi porównanie punktowe |
| --- | ---: | ---: | --- |
| KE1 | −1000 zł | +0,05 QALY | W tym scenariuszu A jest tańsze i daje więcej QALY. |
| KE2 | +1000 zł | −0,05 QALY | W tym scenariuszu A jest droższe i daje mniej QALY. Iloraz jest taki sam jak w KE1, lecz opis jest przeciwny. |
| KE3 | +1000 zł | +0,05 QALY | A zwiększa koszt i efekt. 20 000 zł/QALY opisuje wymianę, a nie przesądza o decyzji. |
| KE4 | −1000 zł | 0,00 QALY | Przy podanej różnicy punktowej iloraz jest nieokreślony. Punktowy wynik równy zero nie dowodzi równoważności. |

**Ćwiczenie:** w [karcie kosztu i efektu (CSV)](media/1_7_karta_kosztu_i_efektu.csv) oblicz iloraz dla KE1–KE3 i wyjaśnij, dlaczego obu wartości ujemnych nie wolno ogłosić oszczędnością. Odwróć kierunek porównania w KE1: zmienią się oba znaki, a iloraz nie wyjaśni już sam, którą opcję opisujesz. Wyjaśnij, jakie dane o niepewności są potrzebne przy KE4. To liczby fikcyjne, bez wskazywania obowiązujących progów, rozpoznania ani wyboru terapii.

**Źródło metodyczne:** Husereau D, Drummond M, Augustovski F, et al. Consolidated Health Economic Evaluation Reporting Standards 2022 (CHEERS 2022) statement: updated reporting guidance for health economic evaluations. BMJ. 2022;376:e067975. [doi:10.1136/bmj-2021-067975](https://www.bmj.com/content/376/bmj-2021-067975.full). Pkt 8, 9, 23–24; odczyt 6 XII 2026.

## 1.7.40. Warsztat krytycznej lektury

Student wybiera badanie dotyczące masażu, ćwiczeń lub fitoterapii. Określa PICO, projekt, ryzyko błędu, wielkość efektu, przedział ufności i możliwość zastosowania wyników. Osobno analizuje szkody oraz konflikty interesów. Wniosek powinien wskazywać zarówno dane wspierające zastosowanie, jak i ograniczenia.

### Materiały do samodzielnej kwerendy

- [Cochrane Training](https://training.cochrane.org/)
- [YouTube — wykłady o diagramach przyczynowych](https://www.youtube.com/results?search_query=causal+inference+directed+acyclic+graphs+lecture)
- [YouTube — wykłady o metaanalizie sieciowej](https://www.youtube.com/results?search_query=Cochrane+network+meta+analysis+webinar)
- [Rutube — wykłady o medycynie opartej na dowodach](https://rutube.ru/search/?query=доказательная%20медицина)

Adresy społecznościowe są propozycjami wyszukiwania, nie zweryfikowanymi nagraniami. Przed wykorzystaniem należy sprawdzić autora, zgodność tematyczną i licencję.


### 1.7.40.1. Kto wsparł badanie, kto miał wpływ i co ujawnili autorzy?

**Cel:** rozdzielić trzy pytania podczas czytania raportu z badania randomizowanego: **jakie wsparcie otrzymano**, **jaka była rola wspierającego** oraz **jakie interesy ujawnili autorzy**. W CONSORT 2025 dwie pierwsze informacje należą do punktu 5a, a trzecia do 5b. Podanie nazwy fundatora nie mówi jeszcze, kto analizował dane ani kto decydował o publikacji. Wsparcie rzeczowe lub usługowe warto zanotować nawet wtedy, gdy raport nie wskazuje przekazania środków pieniężnych. Deklaracja autorów nie zastępuje opisu ról fundatora.

**Ćwiczenie:** w czterech fikcyjnych raportach przypisz każdemu polu jedną etykietę: „opisano”, „wyraźnie zaprzeczono” lub „nie podano”. Jeśli opis ról jest częściowy, wskaż dokładnie, którego etapu dotyczy brak.

| Karta | Fragment fikcyjnego raportu | Wniosek ograniczony do tego, co zapisano |
| --- | --- | --- |
| FI1 | Fundacja sfinansowała rekrutację; podano, że nie uczestniczyła w analizie. Brak deklaracji autorów. | Dofinansowanie i brak udziału w analizie opisano. Roli w publikacji i interesów autorów nie podano. |
| FI2 | Dostawca oddał sprzęt do dyspozycji bez opłat. Autorzy zadeklarowali brak konfliktów. | Odnotuj wsparcie rzeczowe i treść deklaracji autorów. Nie przypisuj dostawcy ani udziału, ani braku udziału w analizie. |
| FI3 | Nie odnotowano finansowania ani wsparcia zewnętrznego. Jedna autorka jest członkinią zarządu stowarzyszenia promującego ocenianą metodę. | Brak wsparcia zewnętrznego to deklaracja o badaniu. Ujawniona rola autorki to oddzielna informacja, także bez dowodu wynagrodzenia. |
| FI4 | Sponsor pokrył koszty, zatwierdzał plan analizy i mógł zażądać kolejnej analizy przed złożeniem artykułu. | Zapisz te role i porównaj plan z raportem. Nie wnioskuj z samej możliwości zlecenia analizy, że faktycznie ją zlecono lub zmieniono wynik. |

[Karta CSV](./media/1_7_karta_finansowania_i_interesow.csv) pozwala porównać odpowiedzi. Przy niejasności sprawdź protokół, plan analiz, sekcję finansowania i deklaracje autorów; jeśli informacje się różnią, nazwij rozbieżność zamiast ją uśredniać. Brak informacji nie dowodzi ani niezależności, ani manipulacji. Ocenę wiarygodności oprzyj również na metodzie, kompletności raportu i zgodności z dokumentacją badania. Ćwiczenie nie dotyczy rekomendowania żadnej terapii.

**Źródło:** Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials. BMJ. 2025;389:e081124. doi:10.1136/bmj-2024-081124. [Punkty 5a i 5b](https://www.bmj.com/content/389/bmj-2024-081124.full), odczyt 6 XII 2026.

## 1.7.41. Transportowalność wyników badań

Trafność wewnętrzna dotyczy wiarygodności oszacowania efektu w badanej populacji. Trafność zewnętrzna dotyczy możliwości zastosowania wyniku poza nią. Wykluczenie seniorów, kobiet ciężarnych i osób z wielochorobowością może ograniczyć zastosowanie nawet poprawnie przeprowadzonego badania. Należy porównać rozkład modyfikatorów efektu, warunki wykonania procedury i ryzyko wyjściowe. Nie należy utożsamiać braku dowodów w podgrupie z dowodem braku działania.

### 1.7.41.1. Kto mógł wziąć udział, a w jakich warunkach badano program?

Po lekturze raportu wypełnij trzy pola: **kogo wolno było włączyć**, **kogo rzeczywiście włączono** i **w jakich warunkach przeprowadzono badanie**. Kryterium w protokole nie mówi, ile osób o danej cesze faktycznie zbadano. Sama nazwa miejsca też nie mówi, jakiego wsparcia udzielano. Dopiero potem porównaj te informacje z miejscem, w którym chciałbyś wykorzystać wynik. Brak danych zapisz wprost, zamiast zakładać zgodność lub brak efektu.

| Przykład fikcyjny | Co mówi raport? | Co pozostaje do sprawdzenia? |
| --- | --- | --- |
| TR1. Dopuszczeni nie znaczy reprezentowani | Dorośli w każdym wieku spełniali kryterium wieku, ale w próbie nie było osób powyżej 75 lat. | Wynik nie opisuje bezpośrednio osób powyżej 75 lat. Brak ich w próbie nie dowodzi braku działania. |
| TR2. Ta sama grupa, inne warunki | Uczestnicy mieli podobne cechy jak grupa docelowa. Na miejscu w badaniu dostępne było codzienne wsparcie; w planowanej usłudze kontakt jest raz w tygodniu. | Czy wynik dotyczy także programu z mniejszym wsparciem? Zgodność cech uczestników tego nie rozstrzyga. |
| TR3. To samo miejsce, inny nabór | Badanie odbyło się w ośrodku, którego dotyczy decyzja. Uczestnicy zgłaszali się po ogłoszeniu internetowym. W usłudze mają uczestniczyć także osoby, które nie korzystają z internetu. | Jak przebiegał nabór i jaki udział miały osoby z ograniczonym dostępem cyfrowym? Ten sam adres nie zapewnia porównywalności grup. |
| TR4. Nie opisano wsparcia | Raport podaje kryteria, wiek i miejsce, ale nie opisuje przeszkolenia realizatorów ani dodatkowego wsparcia. | Warunków nie można porównać na podstawie tego raportu. Sprawdź protokół lub opis interwencji; nie wpisuj „bez wsparcia”. |

**Ćwiczenie:** uzupełnij [kartę przenoszalności (CSV)](media/1_7_karta_przenoszalnosci.csv). Dla TR2 nazwij jedną różnicę w realizacji i wypisz pytanie, na które badanie nie odpowiada. Dla TR4 oddziel brak opisu od potwierdzonego braku. Na koniec w jednym zdaniu zaznacz, do jakiej grupy i warunków bezpośrednio odnosi się wynik. Scenariusze są szkoleniowe, nie służą wyborowi terapii.

**Źródło metodyczne:** Hopewell S, Chan AW, Collins GS, Hróbjartsson A, Moher D, Schulz KF, et al. [CONSORT 2025 explanation and elaboration: updated guideline for reporting randomised trials](https://www.bmj.com/content/389/bmj-2024-081124). BMJ. 2025;389:e081124. doi:10.1136/bmj-2024-081124. Punkty 11, 12a i 30; anglojęzyczny standard raportowania, odczyt 6 XII 2026.

## 1.7.42. Interpretacja analiz podgrup

Istotny wynik w jednej podgrupie i nieistotny w drugiej nie dowodzi różnicy efektów. Potrzebny jest test interakcji oraz ocena wiarygodności hipotezy. Analizy zaplanowane przed poznaniem wyników, oparte na uzasadnieniu biologicznym i potwierdzone niezależnie mają większą wartość niż przypadkowo odkryte zależności. W małych podgrupach przedziały ufności mogą być bardzo szerokie.

### 1.7.42.1. Dwie wartości p nie są testem różnicy efektów

W przykładach używamy fikcyjnej skali obciążenia: mniej punktów oznacza mniejsze obciążenie. Każdy efekt to różnica średnich między programem i porównaniem w tej samej podgrupie, a nie zmiana od początku programu. Najpierw zapisz wielkość efektu i jego przedział w każdej podgrupie. Następnie ustal, czy badacze porównali **efekty między podgrupami**, na jakiej skali oraz czy zaplanowali to przed obejrzeniem danych czy dodali dopiero później. To inne pytanie niż to, czy efekt w jednej podgrupie różni się od zera.

| Przykład fikcyjny | Co zawiera raport? | Co wolno zapisać? |
| --- | --- | --- |
| PG1. Podobny efekt, różna precyzja | A: −4 punkty (95% PU −7 do −1); B: −4 (−10 do +2). | Punktowe oszacowania są takie same. Tylko jeden przedział nie obejmuje zera, ale nie jest to dowód różnicy między podgrupami. |
| PG2. Różne oszacowania, brak bezpośredniego porównania | A: −6 punktów, B: −1; podano dwa osobne wyniki, bez kontrastu. | Różnica oszacowań wynosi −5 punktów na tej skali. Brakuje miary niepewności bezpośredniego porównania. |
| PG3. Wynik znaleziony po przeszukaniu wielu podgrup | Raport podaje kontrast nieobejmujący zera; analizę wybrano po poznaniu wyników. | Opisujemy obserwację jako eksploracyjną. Potrzebna jest niezależna weryfikacja, zanim stanie się podstawą decyzji. |
| PG4. Duża niepewność kontrastu | Przedział różnicy między efektami obejmuje zero i wartości potencjalnie ważne w obu kierunkach. | Dane nie rozstrzygają różnicy; to nie dowód, że efekty są równoważne. |

**Ćwiczenie:** uzupełnij [kartę odczytu podgrup (CSV)](media/1_7_karta_odczytu_podgrup.csv). Dla PG1 napisz, co jest wspólne dla obu wyników, a co odróżnia ich precyzję. Dla PG3 wskaż w raporcie element, którego potrzebujesz, aby ustalić, czy analiza była zaplanowana. Na koniec wypełnij [trzy pytania GIFT](question-bank/1_7.gift). Żaden scenariusz nie dotyczy konkretnej metody ani nie uzasadnia samodzielnej zmiany leczenia.

**Źródło metodyczne:** Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA, Simmonds M. [Analysing data and undertaking meta-analyses. In: Cochrane Handbook for Systematic Reviews of Interventions, Chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10). §10.11.3–10.11.5; ang. opracowanie metodyki, odczyt 6 XII 2026. Przykłady i liczby są autorskie.

## 1.7.43. Badania jakościowe i doświadczenie pacjenta

Wywiady pogłębione mogą wyjaśnić bariery uczestnictwa, znaczenie objawów i przyczyny rezygnacji z programu. Analiza tematyczna wymaga jawnego opisu kodowania, doboru uczestników i refleksyjności badacza. Cytat ilustruje doświadczenie, ale nie jest miarą częstości ani dowodem przyczynowym. Wyniki jakościowe pomagają projektować interwencje i dobierać istotne klinicznie punkty końcowe.


### 1.7.43.1. Cytat ilustruje temat, ale nie opisuje wszystkich doświadczeń

W raporcie z wywiadów rozróżnij **wypowiedź uczestnika**, **temat zbudowany przez badaczy** i **wniosek o zakresie tematu**. COREQ, lista raportowania wywiadów i grup fokusowych, pozwala sprawdzić, czy cytaty wspierają wnioski, czy wyniki są z nimi spójne i czy opisano zróżnicowane przypadki lub mniej dominujące wątki. Przeciwna wypowiedź nie daje automatycznie nowego tematu, ale może wskazać warunek pominięty w dotychczasowej interpretacji. Zestawienie kilku cytatów nie mówi, jak często doświadczenie występuje w całej populacji ani co je spowodowało.

| Karta | Materiał fikcyjny | Co można zapisać |
| --- | --- | --- |
| JQ1 | Jedna osoba opisuje godziny odbioru jako wygodne. | Cytat ilustruje jej doświadczenie; nie potwierdza, że godziny są wygodne dla całej grupy. |
| JQ2 | Część rozmówców chwali stałą porę spotkania; osoba pracująca zmianowo nie może wtedy przychodzić. | Opisz odrębne doświadczenie i możliwy kontekst. Nie usuwaj go tylko dlatego, że różni się od pozostałych. |
| JQ3 | Autor pisze, że za barierę uznał dojazd, lecz cytaty dotyczą wyłącznie godzin. | Dokumentuj niespójność między cytatami i wnioskiem. Sprawdź, czy gdzie indziej w raporcie pokazano podstawę interpretacji. |
| JQ4 | Raport daje trzy cytaty wspierające jeden temat, ale nie opisuje odmiennych przypadków. | Napisz „nie opisano”, nie „nie wystąpiły”. Nie przeliczaj cytatów na odsetek uczestników. |

**Ćwiczenie:** uzupełnij [kartę różnych doświadczeń (CSV)](media/1_7_karta_roznych_doswiadczen.csv). Dla JQ2 zaproponuj dwuzdaniowy wniosek uwzględniający oba doświadczenia. Dla JQ4 wskaż, czego nie można ustalić na podstawie samego raportu. Przykłady są autorskie; nie są prawdziwymi historiami ani zaleceniami terapeutycznymi.

**Źródło metodyczne:** Tong A, Sainsbury P, Craig J. [Consolidated criteria for reporting qualitative research (COREQ): a 32-item checklist for interviews and focus groups](https://pubmed.ncbi.nlm.nih.gov/17872937/). Int J Qual Health Care. 2007;19(6):349–357. doi:10.1093/intqhc/mzm042. Tabela 2, pozycje 29–32; opracowanie metodyki raportowania, nie skala oceny skuteczności. Odczyt 6 XII 2026.

## 1.7.44. Ocena wiarygodności informacji społecznościowych

Popularność filmu nie stanowi dowodu klinicznego. Należy ustalić autora, jego kompetencje, datę, źródło twierdzenia, finansowanie oraz zgodność cytatu z publikacją. Materiał reklamowy może pomijać niepowodzenia, szkody i alternatywy. Weryfikacja obejmuje dotarcie do badania pierwotnego, a nie tylko porównanie kilku filmów powtarzających tę samą informację.

```mermaid
flowchart TD
 A[Twierdzenie w nagraniu] --> B[Identyfikacja źródła]
 B --> C{Dostępna publikacja?}
 C -->|Tak| D[Ocena projektu i wyników]
 C -->|Nie| E[Twierdzenie niezweryfikowane]
 D --> F[Ocena zgodności przekazu z dowodem]
 F --> G[Wniosek z opisem niepewności]
 E --> G
```

### 1.7.44.1. Którą wersję badania cytuje post?

**Cel:** odróżnić informację o wyniku wstępnym od sprawdzonego cytowania publikacji końcowej. Preprint to udostępniony publicznie tekst, który nie jest przez sam fakt umieszczenia w repozytorium publikacją po recenzji czasopisma. [ICMJE](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/overlapping-publications.html) zaleca identyfikować cytowany preprint jako taki oraz łączyć go z późniejszym artykułem, jeśli ten rzeczywiście powstał. Obecność DOI ułatwia znalezienie tekstu, ale nie świadczy o jego recenzji ani jakości metod. Z kolei recenzja czasopisma nie zastępuje krytycznej oceny metod i wyniku.

| Karta | Ślad źródłowy w fikcyjnym przykładzie | Co wpisać w notatce |
| --- | --- | --- |
| PRV1 | Post nazywa wynik „potwierdzonym”, ale prowadzi do preprintu v1 i nie wskazuje publikacji końcowej. | Zapisz rodzaj źródła, wersję i datę sprawdzenia. Uczciwy wniosek: zweryfikowano źródło twierdzenia, nie potwierdzono publikacji po recenzji. |
| PRV2 | Serwer odsyła do artykułu o tym samym badaniu. W artykule główny wynik ma szerszy przedział ufności niż w preprincie, a post tę niepewność pomija. | Porównaj definicję wyniku, populację analizy i przedziały w obu tekstach. W razie zgodności zakresu opisz wynik z aktualnego artykułu wraz z niepewnością; nie przenoś starego wniosku bez sprawdzenia. |
| PRV3 | Nagłówek linkuje do komunikatu prasowego, który korzysta z preprintu. Dwa portale kopiują ten sam przekaz. | To nie są trzy niezależne potwierdzenia. Odnotuj łańcuch źródeł i wróć do wersji badania przytoczonej w komunikacie. |
| PRV4 | Znaleziono późniejszy artykuł tej samej grupy, ale jego identyfikator badania i uczestnicy są inni. | Nie przypisuj późniejszego DOI do preprintu przez podobieństwo tytułu lub autorów. Powiązanie pozostaje niepotwierdzone. |

**Ćwiczenie:** [cztery karty wersji publikacji (CSV)](media/1_7_karta_preprintu_i_artykulu.csv). Dla każdej karty zapisz: co obiecuje przekaz, co można odczytać z linku oraz pierwszą niewykonaną kontrolę. W PRV2 wskaż zmianę między wersjami, zamiast liczyć obie jako dwa badania (§ 1.7.28.1). Jeśli po sprawdzeniu nie można ustalić statusu tekstu, wpisz „status niepotwierdzony” zamiast „brak recenzji”. Jeżeli po publikacji pojawiła się korekta lub wycofanie, zastosuj odrębną procedurę z § 1.7.45.1. Karty nie opisują rzeczywistych badań ani zaleceń leczenia.

**Źródło metodyczne:** International Committee of Medical Journal Editors. Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals. Overlapping Publications, część „Preprints” [Internet]. [ICMJE](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/overlapping-publications.html); odczyt 7 XII 2026. To zalecenia komunikacji wydawniczej, nie metoda oceny wielkości efektu.

## 1.7.45. Etyka i integralność badań

Fabrykowanie danych, fałszowanie wyników i plagiat naruszają integralność naukową. Równie ważne jest ujawnienie odstępstw od protokołu, konfliktów interesów i ograniczeń. Badania z udziałem ludzi wymagają odpowiednich zabezpieczeń, świadomej zgody i oceny etycznej zgodnie z właściwymi przepisami. Nie wolno przedstawiać nieformalnego eksperymentowania na pacjentach jako rutynowej opieki.

### 1.7.45.1. Sprawdź aktualny status artykułu przed użyciem wyniku

**Cel:** rozróżnić sprostowanie, ostrzeżenie redakcyjne o wątpliwościach (*expression of concern*) i wycofanie artykułu (*retraction*). Otwierający się PDF nie rozstrzyga, czy zawiera najnowszą wersję i czy wynik nadal można przywołać jako dowód. Sprawdź stronę wydawcy, komunikat połączony z publikacją i tożsamość obu dokumentów. W zapisie zachowaj datę sprawdzenia, zakres zmiany i jej skutek dla konkretnego wniosku.

| Karta | Fikcyjna sytuacja | Decyzja osoby czytającej |
| --- | --- | --- |
| RP1 | Wydawca wskazuje literówkę w nazwie ośrodka i udostępnia poprawiony artykuł; dane się nie zmieniły. | Użyj aktualnej wersji, zanotuj sprostowanie i jego zakres. Sama korekta nie unieważnia danych. |
| RP2 | Redakcja zgłasza wątpliwość dotyczącą części danych; weryfikacja nadal trwa. | Zaznacz nierozstrzygnięty status. W ćwiczeniu oznacz sporny wynik jako warunkowy i nie opieraj na nim kluczowego wniosku. To nie jest stwierdzenie oszustwa ani formalne wycofanie. |
| RP3 | Wydawca wycofał artykuł, ponieważ poważny błąd obliczeń podważa główny wynik. Pierwotny PDF nadal się otwiera. | Zachowaj ślad bibliograficzny i powód wycofania, ale nie licz podważonego wyniku jako dowodu skuteczności. Nie przypisuj autorom zamiaru, którego komunikat nie ustala. |
| RP4 | Komunikat dotyczy pracy o podobnym tytule tych samych autorów, ale ma odsyłacz do innego artykułu i inny DOI publikacji docelowej. | Nie przenoś oznaczenia. Porównaj DOI lub inne jednoznaczne identyfikatory prac, których dotyczy komunikat. |

[Arkusz statusu publikacji (CSV)](media/1_7_karta_statusu_publikacji.csv). Każdy scenariusz dotyczy pracy z literaturą, nie decyzji o czyimś leczeniu. Przy niejasności oddziel „brak odnalezionego komunikatu” od „na określonej stronie tego dnia sprawdzono wskazaną wersję”. Jeśli używasz artykułu jako przykładu historii błędu, oznacz to wyraźnie i nie myl z użyciem w syntezie wyników.

**Źródła metodyczne:** Committee on Publication Ethics. [Retraction guidelines](https://doi.org/10.24318/cope.2019.1.4), wersja 2025, sekcje o celu i treści komunikatów; International Committee of Medical Journal Editors. [Corrections and Version Control](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/corrections-and-version-control.html). Odczyt obu źródeł: 6 XII 2026.

## 1.7.46. Aktualizacja wiedzy i żywe przeglądy

Żywy przegląd systematyczny wykorzystuje regularnie aktualizowaną kwerendę i z góry określone zasady włączania nowych wyników. Aktualizacja nie polega na dodawaniu każdej publikacji bez oceny jakości. Zmiana rekomendacji wymaga analizy wpływu nowych danych na bilans korzyści i szkód. Dokumentacja powinna wskazywać datę ostatniej kwerendy i wersję wniosku.


### 1.7.46.1. Data publikacji nie mówi, które badania włączono

Zacznij od trzech pól: data ostatniej kwerendy, data wersji dokumentu i stan danego badania. Badanie odnalezione nie jest automatycznie badaniem uwzględnionym w analizie. W [rozdziale IV podręcznika Cochrane](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv) aktualizacja obejmuje kwerendę i sprawdzenie m.in. tych badań, których ukończenia lub klasyfikacji wcześniej nie potwierdzono. Poniżej ćwiczymy odczyt dokumentacji, nie interpretację skuteczności konkretnej metody.

| Karta | Fikcyjna sytuacja | Co można rzetelnie zapisać |
| --- | --- | --- |
| WP1 | Przegląd opublikowano w październiku. Kwerenda obejmowała okres do czerwca. | Październik to data publikacji. Nie zakładaj, że wrześniowe badania znalazły się w przeglądzie. |
| WP2 | Nowe badanie pojawia się w rejestrze, ale nie ma go wśród badań włączonych. | Zapisz, gdzie je odnaleziono i że nie potwierdzono włączenia. Nie używaj go jako dowodu na zmianę wyniku opublikowanej analizy. |
| WP3 | Zespół oznaczył badanie jako oczekujące na klasyfikację. | Nie zaliczaj go ani do włączonych, ani do wykluczonych bez podanej decyzji. |
| WP4 | Aktualizacja dodała małe badanie, ale przegląd nie zmienia wniosku. | Zmieniła się baza opisu, niekoniecznie wniosek. Sprawdź uzasadnienie i ograniczenia, zamiast zawsze oczekiwać odwrócenia rekomendacji. |

**Ćwiczenie:** na [karcie wersji przeglądu (CSV)](media/1_7_karta_wersji_przegladu.csv) wpisz dla każdego przypadku stan badania lub jego brak. Dla WP3 zaproponuj, w którym miejscu dokumentacji szukać decyzji po aktualizacji. Nie przedstawiaj dat fikcyjnych przypadków jako aktualnego stanu wiedzy.

**Źródło metodyczne:** Cochrane. Updating a review. In: Cochrane Handbook for Systematic Reviews of Interventions, version 6.5; Chapter IV. [Tekst wydawcy](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iv). Odczyt 6 XII 2026.

## 1.7.47. Zintegrowane przypadki dydaktyczne

| Fikcyjna sytuacja | Zadanie | Oczekiwany wniosek |
|---|---|---|
| Ból zmniejsza się po jednej sesji | Oceń regresję do średniej | Następstwo czasowe nie wystarcza |
| Preparat poprawia biomarker | Oceń wynik zastępczy | Potrzebne dane o korzyści klinicznej |
| Małe badanie nie wykazuje różnicy | Oceń precyzję | Brak istotności nie dowodzi równoważności |
| Film obiecuje wyleczenie cukrzycy | Sprawdź dowody i ryzyko | Nie zastępować koniecznego leczenia |
| Program ruchowy ma wysoką rezygnację | Oceń brakujące dane | Analiza samych absolwentów może być obciążona |

## 1.7.48. Warsztat interpretacji ryzyka

W hipotetycznym badaniu ryzyko zdarzenia wynosi 12% w grupie kontrolnej i 9% w grupie interwencji w ciągu roku. Redukcja względna wynosi 25%, bezwzględna 3 punkty procentowe, a NNT po zaokrągleniu w górę 34. Jeśli ryzyko działania niepożądanego wynosi odpowiednio 2% i 4%, bezwzględny wzrost ryzyka wynosi 2 punkty procentowe, NNH 50. Nie należy odejmować NNT od NNH: zdarzenia mogą mieć różną ciężkość i znaczenie dla pacjenta. Bez liczebności grup nie można wyznaczyć precyzji tych oszacowań.

### 1.7.48.1. Gdy przedział różnicy ryzyka obejmuje brak efektu

**Cel:** rozpoznać, kiedy przedział dla NNT ma dwie części, i umieć opisać wynik w punktach procentowych bez sugerowania korzyści, której nie rozstrzygnięto.

W przykładach zdarzenie jest niekorzystne i obserwacja trwa rok. Definiujemy **różnicę ryzyka** jako ryzyko w grupie porównania minus ryzyko w grupie interwencji. Wartość dodatnia wskazuje mniej zdarzeń przy interwencji, ujemna więcej, a zero brak różnicy. Gdy cały przedział jest po jednej stronie zera, zamień granice z punktów procentowych na ułamki, oblicz odwrotności ich bezwzględnych wartości i zapisz wynik od mniejszej do większej wartości. NNTB oznacza liczbę potrzebną dla jednej dodatkowej korzyści, NNTH dla jednej dodatkowej szkody względem porównania, w tym samym czasie obserwacji.

| Karta | Różnica ryzyka, oszacowanie (95% PU) | Odczyt po przeliczeniu granic |
| --- | --- | --- |
| PN1 | +5 p.p. (+2 do +10) | NNTB 20, przedział od 10 do 50. |
| PN2 | −5 p.p. (−10 do −2) | NNTH 20, przedział od 10 do 50. |
| PN3 | +3 p.p. (−2 do +10) | Punktowo około 33,3 dla NNTB; przedział obejmuje NNTB od 10 ku nieskończoności, brak różnicy oraz NNTH od 50 ku nieskończoności. |
| PN4 | +3 p.p. (0 do +10) | NNTB od 10 ku nieskończoności, łącznie z granicą braku różnicy; podany przedział nie sięga w stronę wzrostu ryzyka. |

**Ćwiczenie:** [karta przedziału NNT (CSV)](media/1_7_karta_przedzialu_nnt.csv). W PN3 nie pisz „NNT od 10 do 50”: 10 dotyczy korzyści, 50 szkody, a różnice dowolnie bliskie zeru dają bardzo duże wartości NNT. Najczytelniejszy skrót brzmi: „Szacunek to 3 zdarzenia mniej na 100 osób; przedział od 2 więcej do 10 mniej w ciągu roku”. W PN4 dotknięcie zera nie jest tym samym co jego przekroczenie. Przy wyniku zaokrąglonym do zera sprawdź niezaokrąglone granice, zanim przypiszesz przypadek do PN3 lub PN4.

Dane są fikcyjne. Sam przedział nie ocenia jakości dowodów, ryzyka innych szkód ani tego, czy różnica jest ważna dla pacjentów. Nie stanowi podstawy indywidualnej decyzji. Metoda: Altman DG. Confidence intervals for the number needed to treat. BMJ. 1998;317(7168):1309–12. [doi:10.1136/bmj.317.7168.1309](https://doi.org/10.1136/bmj.317.7168.1309). Zob. również [Cochrane Handbook, §15.4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15).

## 1.7.49. Projekt seminarium EBM

Uczestnik formułuje pytanie PICO, dokumentuje strategię wyszukiwania, wybiera badania według uprzednich kryteriów, ocenia ryzyko błędu i przedstawia wyniki bezwzględne. Odrębnie omawia bezpieczeństwo, dostępność oraz preferencje pacjenta. Wniosek zawiera datę kwerendy, poziom niepewności i warunki aktualizacji. Ocena nie zależy od tego, czy wynik potwierdza preferowaną metodę.

### 1.7.49.1. Nie udało się uzyskać raportu to nie to samo co wykluczenie

**Cel ćwiczenia:** rozliczyć etap od próby uzyskania raportu do decyzji o włączeniu, bez wpisywania domniemanych powodów wykluczenia. Punkt 16a PRISMA 2020 rozróżnia raporty, do których nie uzyskano dostępu, od raportów uzyskanych, ocenionych i wyłączonych ze wskazaniem powodu. Sam tytuł, zgodny z tematem, nie jest dowodem spełnienia kryteriów; nieczytelny odnośnik ani dostęp wyłącznie do streszczenia nie dowodzi ich niespełnienia.

| Informacja z dziennika | Gdzie ująć w ćwiczeniu | Co zachować jako dowód decyzji |
|---|---|---|
| Rekord odrzucono w selekcji tytułu i streszczenia według uprzedniego kryterium | Rekord wyłączony na etapie przesiewu, nie raport oceniony szczegółowo | Etap, identyfikator i zastosowane kryterium |
| Podjęto próbę uzyskania raportu; potrzebnego dokumentu nie otrzymano | Raport nieuzyskany, nie wykluczony po ocenie | Identyfikator, udokumentowane próby i data ostatniego sprawdzenia |
| Raport jest dostępny i jednoznacznie nie spełnia uprzednio ustalonego kryterium | Raport oceniony, następnie wyłączony | Konkretne kryterium i miejsce w raporcie pozwalające odtworzyć decyzję |
| Dwa raporty przedstawiają to samo kwalifikujące się badanie | Dwa włączone raporty, jedno badanie | Wspólny identyfikator oraz przesłanki powiązania; por. § 1.7.28.1 |

```mermaid
flowchart TD
    A["Podjęto próbę uzyskania raportu"] --> B{"Uzyskano raport?"}
    B -->|Nie| C["Zapisz nieuzyskanie i wykonane próby"]
    B -->|Tak| D["Oceń według kryteriów"]
    D -->|Udokumentowano niespełnienie| E["Zapisz powód wyłączenia"]
    D -->|Kwalifikuje się| F["Powiąż raport z badaniem"]
```

**Warsztat:** [cztery karty przepływu raportów (CSV)](media/1_7_karta_dostepnosci_raportu.csv). Klucz szkoleniowy: przy jednym podejściu dla każdej karty cztery raporty poszukiwano, jednego nie uzyskano, trzy oceniono, jeden wyłączono, a dwa włączone raporty opisują jedno badanie. Liczniki dotyczą jedynie tego fikcyjnego fragmentu; brak w nim wcześniejszego przesiewu. Powiedz, co się zmieni w następnym cyklu, jeśli odzyskasz RK2: dopiero ocena zadecyduje o wyniku kwalifikacji. Jeśli raport uzyskano, ale nie zawiera informacji niezbędnej do decyzji, odnotuj brak tych danych i przewidziany w protokole dalszy krok. Nie zmieniaj jego statusu na „nieuzyskany” ani nie przypisuj pewnego wykluczenia samemu brakowi informacji. Zaznacz, że nieodnalezione raporty mogą ograniczać pewność wniosków, nawet jeśli liczniki są poprawne.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD i wsp. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. doi:10.1136/bmj.n160. [Punkt 16a u wydawcy](https://www.bmj.com/content/372/bmj.n160). Sprawdzono 7 XII 2026. PRISMA jest standardem raportowania; sama poprawna tabela nie potwierdza kompletności wyszukiwania ani jakości wniosków.


<a id="wlaczenie-do-przegladu-a-synteza"></a>

### 1.7.49.2. Badanie włączone do przeglądu nie musi wejść do każdej syntezy

**Cel:** rozdzielić kwalifikację do przeglądu od udziału w konkretnej syntezie. [Lista PRISMA 2020, pkt 5 i 13a](https://www.prisma-statement.org/s/PRISMA_2020_checklist-ab3g.pdf#page=1) rozróżnia kryteria całego przeglądu i proces przypisywania badań do poszczególnych syntez. [Objaśnienia, pkt 20a](https://www.bmj.com/content/372/bmj.n160) pomagają sprawdzić, jakie badania rzeczywiście wnoszą dane do wyniku. Sama obecność badania w tabeli nie dowodzi udziału w każdym połączonym oszacowaniu.

| Karta | Fikcyjna sytuacja | Wzorcowy odczyt |
| --- | --- | --- |
| WPS1 | Przegląd obejmuje dwie populacje. Badanie dorosłych spełnia ogólne kryteria, lecz nie należy do syntezy dotyczącej wyłącznie młodzieży. | Zostaje w przeglądzie. W arkuszu syntezy zanotuj niedopasowanie populacji, nie wykluczenie z całego przeglądu. |
| WPS2 | Dla badania dostępny jest wynik po 4 tygodniach, ale nie udało się uzyskać danych po 12 tygodniach, których dotyczy osobna synteza. | Odróżnij termin z danymi od terminu bez danych. Nie wpisuj zera ani nie podstawiaj wcześniejszej wartości. |
| WPS3 | Zespół prezentuje wyniki dwóch badań osobno, ponieważ zastosowane miary nie dają uzasadnionego wspólnego oszacowania. | Brak wspólnej liczby nie oznacza braku wyników. Odszukaj uzasadnienie i sprawdź, czy indywidualne rezultaty są dostępne. |
| WPS4 | Przegląd włączył osiem badań; syntezy dwóch wyników objęły odpowiednio pięć i sześć badań. | Nie sumuj 5 i 6 jako liczby unikatowych badań. Sprawdź identyfikatory, bo to samo badanie może wnosić dane do obu wyników. |

**Ćwiczenie:** w [karcie przeglądu i syntezy (CSV)](media/1_7_karta_przegladu_i_syntezy.csv) wpisz osobno decyzję dla całego przeglądu, nazwę konkretnej syntezy i podstawę uwzględnienia lub braku danych. PRISMA dotyczy przejrzystości raportowania; nie rozstrzyga sama o rzetelności metaanalizy ani o skuteczności konkretnej metody.

<a id="wrazliwosc-a-zroznicowanie-syntezy"></a>

### 1.7.49.3. Analiza podgrup i analiza wrażliwości odpowiadają na różne pytania

**Cel ćwiczenia:** ustal, czy autorzy badali możliwe przyczyny zróżnicowania między wynikami badań, czy sprawdzali, jak wnioski zmieniają się przy innym założeniu analizy. Jeśli opracowanie zawiera obie analizy, opisz je osobno.

| Pytanie | Gdzie szukać w raporcie zgodnym z PRISMA 2020? | Co zapisać? |
|---|---|---|
| Czy efekt różni się zależnie od właściwości badań, np. czasu obserwacji? | Metody 13e i wyniki 20c: poszukiwanie możliwych przyczyn zróżnicowania. | Zmienna grupująca, kryteria podgrup, oszacowania z niepewnością i bezpośrednia ocena różnicy między podgrupami, jeśli ją podano. |
| Czy wynik syntezy pozostaje podobny po zmianie metody lub zestawu danych? | Metody 13f i wyniki 20d: analiza wrażliwości. | Wynik podstawowy, zmienione założenie, wynik po zmianie i zakres wniosku. Zbliżone wyniki nie dowodzą odporności na wszystkie pozostałe założenia. |

W [karcie ćwiczeń CSV](media/1_7_karta_wrazliwosci_syntezy.csv) wpisz **pytanie analizy**, **co porównano** i **czego raport nie pozwala stwierdzić**. Przypadki są fikcyjne.

| Karta | Zapis w raporcie | Wniosek do omówienia |
|---|---|---|
| AWS1 | Autorzy osobno zestawiają wyniki badań trwających 4–6 i 10–12 tygodni. Pokazują przedziały obu oszacowań, lecz nie podają bezpośredniej oceny różnicy. | To analiza możliwego źródła zróżnicowania. Nie wolno uznać podgrup za różne tylko dlatego, że wynik w jednej spełnia próg istotności, a w drugiej nie. |
| AWS2 | Dla tego samego wyniku i terminu autorzy powtarzają syntezę, pomijając prace o wysokim ryzyku błędu systematycznego. | To analiza wrażliwości, jeśli służy sprawdzeniu odporności wyniku podstawowego. Zapisz, które dane pominięto i jak zmieniła się niepewność, nie tylko kierunek oszacowania. |
| AWS3 | Metody zapowiadają alternatywny model syntezy. W tekście i dostępnych załącznikach brak wyniku tego wariantu. | Zapisz „analiza zapowiedziana, wyniku nie przedstawiono w sprawdzonych materiałach”, nie „wynik odporny” ani „analizy nie wykonano”. |
| AWS4 | Dla jednego wyniku sprawdzono różnicę według czasu obserwacji, a niezależnie przeliczono syntezę po zmianie modelu. | Wypełnij dwa wiersze karty raportu. Pierwszy dotyczy zróżnicowania, drugi odporności na jedno konkretne założenie. |

**Źródło:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. doi:10.1136/bmj.n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), punkty 13e, 13f, 20c i 20d. PRISMA jest standardem raportowania; kompletne sprawozdanie nie dowodzi poprawności metod ani skuteczności interwencji.

<a id="zmiany-protokolu-i-dostepnosc-materialow"></a>

### 1.7.49.4. Opis zmian protokołu i dostępność materiałów to osobne kontrole

**Cel ćwiczenia:** po lekturze raportu zaznacz osobno, czy można ustalić, co zmieniono względem zapowiedzi, i czy można dotrzeć do materiałów faktycznie użytych w analizie. W PRISMA 2020 punkt **24c** dotyczy opisu i uzasadnienia zmian informacji podanych przy rejestracji lub w protokole. Punkt **27** dotyczy tego, które materiały są publicznie dostępne i gdzie ich szukać. Numer rejestracyjny, dostęp do protokołu oraz brak rejestracji lub protokołu zapisuj zgodnie z punktami 24a–b; brak wzmianki nie dowodzi ich nieistnienia.

W karcie odnotuj wcześniejszy zapis, zmianę i podane uzasadnienie. Jeżeli raport podaje, kiedy zapadła decyzja, zanotuj, czy nastąpiło to przed poznaniem wyników, czy po nim. Osobno sprawdź wzór formularza zbierania danych, dane wydobyte z badań, zbiór faktycznie użyty w analizie, kod i inne materiały. Odróżniaj „publiczne”, „na wniosek”, „nieudostępnione” oraz „brak informacji”. Otwarte dane nie wyjaśniają decyzji o zmianie planu; dobry opis zmian nie udostępnia kodu. Sama obecność plików to warunek podjęcia próby odtworzenia, a nie jej wynik.

| Karta | Plan i jego wykonanie | Materiały | Wniosek do zapisania |
| --- | --- | --- | --- |
| ZPD-01 | Przed odczytem wyników rozszerzono zakres wyszukiwania po wykryciu błędu indeksowania; raport podaje obie wersje i powód. | Publiczne: kwerendy i formularz. Zbioru analitycznego ani kodu nie udostępniono. | Zmiana opisana; publiczne są tylko wskazane materiały. |
| ZPD-02 | Raport wskazuje inny pierwotny punkt końcowy niż wersja protokołu; przyczyny i momentu zmiany nie podano. | Publiczne: dane użyte w syntezie i kod odpowiadający wersji publikacji. | Można próbować odtworzyć wynik; nie można ustalić warunków zmiany planu. |
| ZPD-03 | Autorzy deklarują brak zmian; czytelnik ma wersjonowany protokół. | Formularz i kod są publiczne, dane analityczne dostępne po akceptacji wniosku. | Dostęp kontrolowany nie oznacza publicznej dostępności danych. |
| ZPD-04 | Raport nie wskazuje protokołu ani rejestracji i nie określa, czy je przygotowano. | Link opisano jako „materiały”, ale prowadzi tylko do streszczenia. | Nie można potwierdzić ani porównania planu z wykonaniem, ani dostępu do plików. |

**Praca własna:** [pobierz kartę ZPD (CSV)](media/1_7_karta_zmian_protokolu_i_dostepnosci.csv). Dla ZPD-02 wskaż, dlaczego publiczny kod nie rozstrzyga, czy zmiana punktu końcowego była zależna od poznanych wyników. Dla ZPD-03 odpowiedz, czy czytelnik bez zgody może odtworzyć analizę z tych samych danych. Następnie dla każdego przypadku zapisz jeden sprawdzalny następny krok. Przypadki są fikcyjne. Ocena kompletności raportowania nie jest oceną skuteczności, wiarygodności całego przeglądu ani zaleceniem klinicznym.

**Źródło metodyczne:** Page MJ, McKenzie JE, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ. 2021;372:n71. doi:10.1136/bmj.n71. [Lista kontrolna PRISMA 2020, s. 2, pozycje 24a–c i 27](https://www.prisma-statement.org/s/PRISMA_2020_checklist-ab3g.pdf#page=2) (sprawdzono 8 grudnia 2026 r.).

<a id="brak-wynikow-a-pewnosc-dowodow"></a>

### 1.7.49.5. Ryzyko błędu z powodu brakujących wyników a pewność dowodów

**Cel ćwiczenia:** napisz osobno, co wiadomo o brakujących wynikach w konkretnej syntezie i co wiadomo o pewności dowodów dla ocenianego wyniku. W PRISMA 2020 punkt **21** dotyczy przedstawienia wyników oceny ryzyka błędu spowodowanego brakującymi wynikami dla każdej ocenianej syntezy. Punkt **22** dotyczy podania ocen pewności dowodów dla poszczególnych ocenianych wyników. Punkty **14 i 15** odpowiadają tym pytaniom w opisie metod. PRISMA określa, co raportować; nie nadaje poziomu pewności i nie nakazuje uzyskać identycznej oceny we wszystkich syntezach.

Najpierw nazwij wynik, porównanie i okno obserwacji. W kolumnie „21” zaznacz, czy autorzy ocenili możliwość selektywnego niepublikowania badań lub nieujawniania ich wyników. W kolumnie „22” zanotuj, czy podali ocenę pewności i jej uzasadnienie. Brak wyniku konkretnej osoby w badaniu nie oznacza sam przez się wybiórczego raportowania całego wyniku badania w syntezie. Niskie ryzyko wynikające z brakujących wyników nie wyklucza obniżenia pewności z innych powodów, np. z powodu szerokiego przedziału. Nie przypisuj autorom oceny, której nie opublikowali.

| Karta | Fikcyjna dokumentacja | Odczyt |
| --- | --- | --- |
| RBP-01 | W dwóch rejestrach zapowiedziano ocenę przerwań po 12 tygodniach; zgodnych wyników nie odnaleziono. Autorzy ocenili wysokie ryzyko błędu z tego powodu; nie podali poziomu pewności dowodów. | Ocena 21 jest dostępna; oceny 22 nie można odtworzyć z samej oceny 21. |
| RBP-02 | Autorzy ocenili niskie ryzyko błędu z powodu brakujących wyników. W podsumowaniu wskazali niską pewność dla sprawności po sześciu miesiącach i uzasadnili ją nieprecyzyjnością. | Obie oceny zapisujemy osobno. Nie są sprzeczne. |
| RBP-03 | Dla bólu po czterech tygodniach podano umiarkowaną pewność. W tabeli błędu z powodu brakujących wyników jest tylko synteza bólu po 12 tygodniach. | Oceny 21 dla 12 tygodni nie przenosimy na cztery tygodnie; ocena 22 dotyczy czterech tygodni. |
| RBP-04 | Raport opisuje odpływ uczestników w dwóch badaniach, ale nie opisuje oceny wybiórczego braku wyników na poziomie syntezy. | Odpływ jest informacją o badaniach, nie potwierdzeniem wykonania oceny 21. |

**Praca własna:** [pobierz kartę RBP (CSV)](media/1_7_karta_ryzyka_braku_wynikow_i_pewnosci.csv). Dla RBP-01 zaproponuj jedno publiczne źródło dokumentacji, w którym można poszukać brakujących wyników. Dla RBP-02 wyjaśnij w dwóch zdaniach, dlaczego kompletność raportów nie zawęża automatycznie przedziału efektu. Przykłady nie dotyczą żadnej metody leczenia; nie służą podejmowaniu decyzji klinicznych.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [doi:10.1136/bmj.n160](https://www.bmj.com/content/372/bmj.n160), pozycje 14–15 i 21–22 (sprawdzono 8 grudnia 2026 r.).

<a id="data-i-strategia-wyszukiwania"></a>

### 1.7.49.6. Data ostatniego wyszukiwania nie zastępuje strategii

**Cel ćwiczenia:** przeczytaj metody przeglądu i wskaż, co faktycznie przeszukano, kiedy to zrobiono i jakie zapytanie zastosowano. Pozycja **6** PRISMA 2020 dotyczy źródeł i daty ostatniego przeszukania lub konsultacji każdego z nich. Pozycja **7** dotyczy pełnych strategii dla baz, rejestrów i stron, wraz z zastosowanymi filtrami i ograniczeniami. Data publikacji artykułu, granica lat dopuszczonych w zapytaniu i data uruchomienia zapytania to trzy odrębne informacje.

W pracy z dwiema bazami nie przenoś automatycznie zapisanej składni z jednej platformy do drugiej. Jeżeli autorzy podają załącznik, sprawdź, czy zawiera faktyczne zapytanie dla wskazanego źródła i czy podano ograniczenia. Brak zapisu filtra nie dowodzi, że go nie było. Odtworzenie zapytania w późniejszym dniu może zwrócić inny zbiór rekordów; opisane metody pomagają wyjaśnić zmianę, ale nie gwarantują identycznego wyniku ani kompletności przeglądu.

| Karta | Fikcyjna dokumentacja | Wniosek do wpisania |
| --- | --- | --- |
| ZDS1 | Artykuł opublikowano w 2026 r. Bazę A przeszukano 15 maja 2024 r., rejestr B 11 lutego 2025 r. | Zapisz datę osobno dla każdego źródła. Nie przypisuj obu źródłom daty publikacji lub nowszej daty rejestru. |
| ZDS2 | Dla bazy A podano datę i pełną strategię. Dla bazy C podano datę oraz zdanie „analogicznie”, bez składni i filtrów. | Dla C można ustalić datę, ale nie odtworzyć pełnej strategii na podstawie tej informacji. |
| ZDS3 | Rejestr sprawdzono 20 marca 2026 r. z filtrem rekordów z lat 2010–2023. | Rok 2023 to granica filtra, a rok 2026 to data wykonania. Zanotuj obie informacje. |
| ZDS4 | Dla strony jest dokładna lista terminów i filtrów, ale nie podano daty ostatniej konsultacji. | Zapisz, że opisano kwerendę, lecz nie można ustalić aktualności dla tego źródła. |

**Praca własna:** [pobierz kartę ZDS (CSV)](media/1_7_karta_dat_i_strategii_wyszukiwania.csv) i wpisz po jednym następnym kroku dla ZDS2 i ZDS4, np. sprawdzenie wersjonowanego załącznika metod lub dziennika wyszukiwania. Brak danych oznacz wprost. Karty są fikcyjne i uczą odczytu dokumentacji, nie oceny skuteczności terapii.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), pozycje 6 i 7 (sprawdzono 8 grudnia 2026 r.).

<a id="niezaleznosc-kwalifikacji-badan"></a>

### 1.7.49.7. Kto i jak niezależnie kwalifikował badania?

**Cel:** rozdziel ocenę tytułów i streszczeń od oceny pozyskanych pełnych raportów. W każdym etapie podaj, ile osób oceniało **każdy** materiał, czy podejmowały decyzje niezależnie i jak rozwiązywano rozbieżności. Punkt 8 PRISMA 2020 dotyczy opisu procesu kwalifikacji, w tym roli automatyzacji, jeśli jej użyto. Sama obecność dwóch nazwisk nie dowodzi dwóch niezależnych ocen każdego materiału.

Zaznacz różnicę między drugim głosem oddanym przed poznaniem pierwszej decyzji a kontrolą dokonaną po jej odczytaniu. W opisie automatyzacji rozdziel ustawienie kolejności od odsiania materiałów bez oceny człowieka: w obu przypadkach użyto narzędzia, lecz jego rola i zakres są inne. Jeżeli autorzy podają tylko „ocenialiśmy w zespole”, zapisz materiał jako niewystarczająco opisany, nie jako dowód samodzielnej pracy jednej osoby.

| Karta | Opis fikcyjny | Co można stwierdzić |
| --- | --- | --- |
| NKB1 | Każdy tytuł i streszczenie oceniali na osobnych formularzach A i B; po zablokowaniu obu wpisów rozbieżności rozstrzygała osoba C. | Dwie niezależne oceny na etapie przesiewu i wskazany sposób rozstrzygnięcia. Brak danych o pełnych tekstach. |
| NKB2 | A i B podzielili pozyskane pełne raporty na dwie rozłączne połowy. Po tygodniu wspólnie omówili listy. | Dwie osoby w zespole, ale po jednej pierwotnej ocenie każdego raportu. Omówienie list nie jest drugą niezależną oceną. |
| NKB3 | B widziała decyzje A, zanim przejrzała każdy pełny raport. | Dwie osoby sprawdziły każdy raport, lecz druga ocena nie była niezależna w przyjętym sensie. |
| NKB4 | Program jedynie ustawił rekordy według trafności. Autorzy ocenili wszystkie i nie podali liczby osób przypadających na rekord. | Rola narzędzia: porządkowanie, nie automatyczne odrzucanie. Obsada na rekord pozostaje nieznana. |

**Praca własna:** [uzupełnij kartę NKB (CSV)](media/1_7_karta_niezaleznosci_kwalifikacji.csv). Dla NKB1 wskaż brakujące dane o ocenie raportów, a dla NKB4 zaproponuj zdanie, które pozwoli odróżnić kolejność od automatycznej decyzji. Nie wyciągaj wniosków o skuteczności interwencji na podstawie samego opisu procedury.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), pozycja 8 (sprawdzono 8 grudnia 2026 r.).

<a id="pozyskanie-danych-z-raportow"></a>

### 1.7.49.8. Kwalifikacja raportu to nie wydobywanie z niego danych

**Cel ćwiczenia:** po włączeniu badania odrębnie ustal, jak przeniesiono dane z raportów do tabeli przeglądu. [PRISMA 2020, pozycja 9](https://www.bmj.com/content/372/bmj.n160) dotyczy m.in. liczby osób zbierających dane z każdego raportu, ich niezależności oraz sposobu uzyskiwania lub potwierdzania informacji u autorów badań. Jeżeli korzystano z automatyzacji, opisz jej rzeczywistą rolę. Weryfikacja formularza wypełnionego przez pierwszą osobę nie jest niezależnym powtórzeniem zbierania danych. Zapis o dwóch osobach kwalifikujących raporty z pozycji 8 nie rozstrzyga, kto później przepisał liczby.

**Ślad danych:** przy spornej wartości zachowaj źródło pierwotnego wpisu, odpowiedź badaczy (jeśli ją otrzymano), informację o tym, czego dotyczy, i uzasadnienie wyboru wartości końcowej. Wysłanie pytania nie oznacza potwierdzenia. Dopisanie do tabeli niezweryfikowanej liczby z automatycznego odczytu nie jest równoznaczne z kontrolą jej znaczenia, jednostki czy mianownika.

| Karta | Fikcyjna dokumentacja | Odczyt do ćwiczenia |
| --- | --- | --- |
| ZDR1 | Dwie osoby niezależnie kwalifikowały teksty. Następnie A spisała liczby, a B sprawdził jej formularz po jego otwarciu. | Rozdziel niezależną kwalifikację przez dwie osoby od zebrania danych przez jedną osobę z późniejszą kontrolą. |
| ZDR2 | Dwie osoby osobno zapisały mianowniki. Rozbieżność rozstrzygnięto, porównując podpis tabeli i opis populacji. | Zapisz zakres obu niezależnych odczytów i podstawę rozstrzygnięcia zamiast uśredniać liczby. |
| ZDR3 | Wysłano prośbę o rozrzut pomiaru, ale badacze jeszcze nie odpowiedzieli. | Oznacz prośbę bez potwierdzenia: brak odpowiedzi nie dostarcza liczby i nie oznacza zera. |
| ZDR4 | Program odczytał tabelę z pliku PDF. Zespół potwierdził liczbę i jednostkę w oryginale. | Automatyzacja wspierała przeniesienie danych, a osobno odnotowano sprawdzenie. Nie wnioskuj z tego o niezależnym odczycie drugiej osoby. |

**Praca własna:** [uzupełnij kartę ZDR (CSV)](media/1_7_karta_zbierania_danych_z_raportow.csv). W ZDR2 zaproponuj zapis, z którego kolejna osoba odtworzy wybór mianownika, a w ZDR3 wpisz status „nie uzyskano potwierdzenia”. To ćwiczenie z raportowania, nie ocena skuteczności interwencji.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), pozycja 9 (sprawdzono 8 grudnia 2026 r.).

<a id="domena-a-wybor-wyniku-prisma"></a>

### 1.7.49.9. Domena wyniku a wybór liczby do zebrania

**Cel ćwiczenia:** oddziel pytanie „czego szukano?” od „którą spośród pasujących liczb zebrano?”. Domena to obszar wyniku, np. jakość snu. Jedno badanie może podać kilka pasujących wyników w tej domenie: z różnych skal, terminów lub populacji analizy. [PRISMA 2020, pozycja 10a](https://www.bmj.com/content/372/bmj.n160) zaleca zdefiniować poszukiwane wyniki i podać, czy szukano wszystkich zgodnych z domeną. Jeżeli nie, opisz regułę wyboru. To kryterium przejrzystego raportowania, nie nakaz łączenia wszystkich pomiarów w jedną metaanalizę.

**Ślad decyzji:** zachowaj definicję domeny i okno czasowe, oznaczenie dostępnych miar i analiz oraz regułę zastosowaną do każdej wybranej liczby. Gdy reguła się zmieniła, wskaż zmianę i jej uzasadnienie. Oddziel wynik poza zakresem od wyniku w zakresie, którego nie odnaleziono. Sam zapis „przegląd opiera się na 20 badaniach” nie mówi, które liczby wybrano z każdego z nich.

| Karta | Fikcyjna dokumentacja | Odczyt do ćwiczenia |
| --- | --- | --- |
| DWR1 | Jedno badanie podało wynik dotyczący jakości snu w dwóch różnych skalach po 4 tygodniach. | Dwie miary mogą odpowiadać tej samej domenie; opisz obie albo podaj regułę wyboru. Nie licz ich jako dwóch badań. |
| DWR2 | Przegląd dotyczył wyniku po 8–12 tygodniach. Badanie podało ten sam wskaźnik po 4 i 12 tygodniach. | W opisanym oknie mieści się wynik po 12 tygodniach. Odróżnij termin niezgodny z kryterium od wyniku, którego nie odnaleziono. |
| DWR3 | Artykuł podał wynik dla wszystkich osób przydzielonych losowo oraz dla osób, które ukończyły badanie. | To różne populacje analizy. Jeśli wybierano jedną, opisz regułę i jej zastosowanie. |
| DWR4 | Obie miary pasowały do definicji, lecz zespół po odczytaniu liczb zmienił kolejność ich wyboru. | Ujawnij poprzednią i zmienioną regułę, powód i moment zmiany. Zgodność zakresu nie usprawiedliwia ukrycia wyboru. |

**Praca własna:** [uzupełnij kartę DWR (CSV)](media/1_7_karta_wyboru_wyniku.csv). W DWR2 zaznacz, która obserwacja jest poza założonym oknem, a w DWR4 zapisz, jaka informacja pozwoli czytelnikowi odtworzyć zmianę. Przypadki uczą oceny dokumentacji, nie skuteczności konkretnej metody.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), pozycja 10a (sprawdzono 8 grudnia 2026 r.).

<a id="zmienne-poza-wynikiem-prisma"></a>

### 1.7.49.10. Zmienne poza wynikiem: co odczytano, a co założono?

**Cel:** rozdziel wynik badania od charakterystyk uczestników, sposobu prowadzenia interwencji, miejsca badania i źródeł finansowania. [PRISMA 2020, pozycja 10b](https://www.bmj.com/content/372/bmj.n160) zaleca zdefiniowanie pozostałych zmiennych, których szukano, oraz jawne opisanie założeń dotyczących braków lub niejasnych informacji. Nie utożsamiaj braku opisu z nieobecnością danej cechy, a wnioskowania zespołu z faktem stwierdzonym przez autorów.

**Ślad danych:** zapisuj nazwę pola i jego definicję, miejsce w raporcie i dosłowny sens dostępnej informacji oraz oddzielny status: „podano”, „nie podano” albo „przyjęto założenie”. Jeżeli założenie wpłynęło na grupowanie badań, zachowaj też uzasadnienie i wskaż, gdzie wynik będzie zależeć od tej decyzji. Oznaczenie statusu służy przejrzystości, nie zastępuje oceny jakości badania.

| Karta | Fikcyjna dokumentacja | Odczyt do ćwiczenia |
| --- | --- | --- |
| BZP1 | Raport opisuje finansowanie zakupu materiałów, ale nie wspomina o sponsorze całego badania. | Odnotuj zakres wsparcia i brak informacji o pozostałej części; nie wpisuj „brak finansowania”. |
| BZP2 | Autorzy piszą „zajęcia grupowe”, lecz nie podają czasu trwania spotkania. | Zachowaj znaną formę i oznacz nieznany czas. Nie przepisuj 60 minut z innego badania jako faktu. |
| BZP3 | Raport opisuje uczestników jako osoby dorosłe bez podania dolnej granicy wieku. Zespół w analizie przyjął co najmniej 18 lat. | Przytocz tekst źródła, wyraźnie oznacz założenie o granicy i uzasadnij, dlaczego zespół je przyjął. |
| BZP4 | Jedna publikacja podaje dane o kraju, druga opisuje kilka ośrodków bez nazw krajów. | Zdefiniuj pola osobno. Informacja o liczbie ośrodków nie pozwala uzupełnić brakującego kraju. |

**Praca własna:** [uzupełnij kartę BZP (CSV)](media/1_7_karta_zmiennych_i_zalozen_prisma.csv). W BZP1 wpisz zakres ujawnionego wsparcia, a w BZP3 zapisz osobno opis źródłowy i założenie. Karta ćwiczy ocenę metody raportowania, nie skuteczność interwencji.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), pozycja 10b (sprawdzono 8 grudnia 2026 r.).

<a id="metoda-i-wyniki-oceny-ryzyka-bledu"></a>

### 1.7.49.11. Metoda oceny ryzyka błędu nie zastępuje jej wyników

**Cel:** sprawdź, czy przegląd pozwala zarówno odtworzyć sposób oceniania, jak i ustalić, jakie zastrzeżenia dotyczą poszczególnych badań. [PRISMA 2020, poz. 11 i 18](https://www.bmj.com/content/372/bmj.n160) rozdziela opis metody od przedstawienia ocen. To wytyczne raportowania, a nie narzędzie do wydania oceny.

- **Metoda (11):** nazwa i wersja narzędzia, oceniane domeny, ewentualne modyfikacje i reguła oceny ogólnej, jeżeli ją stosowano. Dopisz, kto oceniał i jak rozwiązywano różnice. Przy automatyzacji ustal, który etap obejmowała i jak oceniono jej działanie.
- **Wyniki (18):** poszukaj ocen, które można przypisać do każdego włączonego badania, oraz domen i uzasadnień pozwalających zrozumieć ocenę. Jeżeli narzędzie stosowano do poszczególnych wyników badania, zachowaj także identyfikator takiego wyniku i jego czas pomiaru.
- **Granica wniosku:** nie zamieniaj jednej ogólnej noty „jakość 7/10” na ocenę konkretnej domeny. Brak zapisu o metodzie nie dowodzi, że oceny w ogóle nie wykonano.

| Karta | Fikcyjna dokumentacja | Co można zweryfikować? |
| --- | --- | --- |
| MRY1 | W metodach podano wersję narzędzia, domeny, regułę oceny ogólnej i role zespołu. W wynikach jest tylko „5 z 8 badań z zastrzeżeniami”. | Jest opis metody, ale nie wiadomo, które badania i domeny dotyczą tych pięciu ocen. |
| MRY2 | Tabela pokazuje oceny i uzasadnienia przy każdym badaniu. Autorzy nie podali wersji narzędzia ani nie wyjaśnili pominięcia jednej domeny. | Wyniki można przypisać do badań; metoda nie pozwala ustalić wersji i sposobu adaptacji narzędzia. |
| MRY3 | W jednym badaniu wynik sprawności po sześciu tygodniach oceniono inaczej niż ten sam wynik po sześciu miesiącach. Oba wpisy mają osobne uzasadnienie. | Zachowaj obie oceny z czasem pomiaru. Nie przenoś oceny z wcześniejszego wyniku na późniejszy. |
| MRY4 | Program wyszukiwał fragmenty raportów. Dwie osoby oceniały domeny na podstawie raportów. Nie opisano jednak sprawdzenia, czy program pomijał istotne fragmenty. | Program wspierał wyszukiwanie, a nie wydawał ocen. Brak opisu walidacji nie dowodzi, że program popełnił błąd. |

**Praca własna:** [uzupełnij kartę MRY (CSV)](media/1_7_karta_metody_oceny_ryzyka_bledu.csv). W MRY1 wskaż brakującą informację w wynikach, a w MRY4 zapisz osobno rolę programu, rolę ludzi i nieudokumentowaną kontrolę. Nie oceniaj na tej podstawie skuteczności ani bezpieczeństwa konkretnej interwencji.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Pełny tekst](https://www.bmj.com/content/372/bmj.n160), pozycje 11 i 18 (sprawdzono 8 grudnia 2026 r.).

<a id="miara-syntezy-a-sposob-prezentacji"></a>

### 1.7.49.12. Miara użyta do syntezy a miara pokazana czytelnikowi

**Cel:** dla każdego ocenianego wyniku wskazać miarę, w której połączono dane, oraz miarę, w której przedstawiono oszacowanie. [PRISMA 2020, poz. 12](https://www.bmj.com/content/372/bmj.n160) wymaga opisu miar dla poszczególnych wyników. Autorzy mogą wyrazić oszacowanie w innej formie w tabeli dla czytelnika: trzeba wtedy rozpoznać, co zostało policzone oraz na jakiej podstawie przeliczono wartość.

| Karta | Fikcyjna sytuacja | Odczyt i granica wniosku |
| --- | --- | --- |
| MSP1 | Badania mierzą sprawność tą samą skalą. Synteza i tabela podają różnicę średnich (MD) 4 punkty. | To różnica w punktach danej skali, nie 4% uczestników. Sam wynik nie wskazuje progu ważnej poprawy. |
| MSP2 | Różne skale mierzą porównywalną sprawność. W syntezie użyto standaryzowanej różnicy średnich (SMD); w tabeli podano wynik przeliczony na punkty jednej skali. | Rozróżnij SMD od punktów. Odszukaj skalę odniesienia i zastosowane odchylenie standardowe; samą liczbę punktów nie można przypisać wszystkim skalom. |
| MSP3 | Iloraz ryzyka zdarzenia wynosi 0,80. W przykładzie ryzyko w grupie porównawczej to 100 na 1000, zatem 80 na 1000 po przeliczeniu. | W tym scenariuszu różnica to 20 mniej na 1000. Założenie: ryzyko porównawcze 100 na 1000. |
| MSP4 | Zachowano ten sam iloraz 0,80, ale w drugim przykładzie ryzyko porównawcze to 25 na 1000, zatem 20 na 1000 po przeliczeniu. | W tym scenariuszu różnica to 5 mniej na 1000. Ta sama miara względna nie wymusza identycznej różnicy bezwzględnej. |

**Praca własna:** [uzupełnij kartę MSP (CSV)](media/1_7_karta_miary_syntezy.csv). W MSP2 sprawdź, czy obie skale mają ten sam kierunek, zanim uznasz znak oszacowania za porównywalny. Dla MSP3 i MSP4 policz wynik na 1000: pomnóż ryzyko odniesienia przez 0,80, po czym odejmij ryzyko odniesienia. Dane są ćwiczeniem rachunkowym, nie oceną korzyści ani szkód rzeczywistej interwencji.

**Źródła metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Poz. 12](https://www.bmj.com/content/372/bmj.n160). [Cochrane Handbook, rozdz. 6, §§ 6.5.1.1–6.5.1.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) (sprawdzono 8 grudnia 2026 r.).

<a id="przeliczenie-se-na-sd-prisma"></a>

### 1.7.49.13. Zanim przeliczysz błąd standardowy na odchylenie standardowe

**Cel:** rozpoznaj, co opisuje liczba podana jako SE, i zapisz wszystkie dane potrzebne do jej przeliczenia. [PRISMA 2020, poz. 13b](https://www.bmj.com/content/372/bmj.n160) dotyczy raportowania przygotowania danych do syntezy, w tym przeliczeń i postępowania z brakującymi statystykami opisowymi. Nie nakazuje jednej metody postępowania przy każdym braku.

W prostym przypadku z [podręcznika Cochrane, §6.5.2.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) SE jest błędem standardowym **średniej z jednej grupy**, a n oznacza liczbę osób, które wniosły wynik do obliczenia tej samej średniej. Wtedy SD = SE × √n. SD opisuje zróżnicowanie pomiarów, a SE precyzję oszacowania średniej. Nie stosuj tego prostego przeliczenia do SE różnicy między średnimi ani do skorygowanych oszacowań bez ustalenia ich metody.

| Karta | Fikcyjna dokumentacja | Odczyt do ćwiczenia |
| --- | --- | --- |
| BSO1 | Średnia jednej grupy; n = 25 z wynikiem; SE = 0,60 punktu. | SD = 3,00 punkty. Oznacz SD jako wyliczone z SE, nie wprost podane w raporcie. |
| BSO2 | Pierwotnie zapisano 25 osób, ale średnią po interwencji i jej SE = 0,60 policzono z prostych pomiarów 16 osób. | Dla tej średniej SD = 2,40 punktu. Nie podstawiaj liczby zapisanych uczestników. |
| BSO3 | SE = 0,60 dotyczy różnicy średnich między dwiema grupami, a nie średniej jednej grupy. | Prosty wzór dla jednej grupy tu nie wystarcza. Zachowaj typ oszacowania i nie przenoś SE do kolumny SD. |
| BSO4 | Tabela mówi „średnia ± 0,60”, ale nie podaje, co oznacza druga liczba. | Nie nazywaj jej SE ani SD bez wyjaśnienia. Brak identyfikacji liczby nie jest zerowym SD. |

**Praca własna:** [uzupełnij kartę BSO (CSV)](media/1_7_karta_przeliczenia_se_i_sd.csv). W wierszach BSO1 i BSO2 zachowaj źródłowe SE, liczebność dla danej średniej i nową wartość SD. W pozostałych przypadkach zapisz, które pole pozostaje niepotwierdzone. Ćwiczenie dotyczy odtwarzalności przeliczeń; nie rozstrzyga, czy wyniki nadają się do wspólnej syntezy ani czy interwencja działa.

**Źródła metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Poz. 13b](https://www.bmj.com/content/372/bmj.n160). [Cochrane Handbook, §6.5.2.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) (sprawdzono 8 grudnia 2026 r.).

<a id="tabela-i-wykres-bez-wyniku-lacznego"></a>

### 1.7.49.14. Tabela i wykres wyników nie są dowodem wykonania metaanalizy

**Cel:** rozpoznaj, co autorzy zaplanowali pokazać i czy wykres przedstawia wyniki pojedynczych badań, oszacowanie łączne, czy oba. [PRISMA 2020, poz. 13c](https://www.bmj.com/content/bmj/372/bmj.n160.full.pdf#page=14) dotyczy opisu metod tabelarycznego lub graficznego przedstawiania wyników. Obejmuje także przeglądy bez metaanalizy. Podaj, które wyniki pokazano, jak dobrano kolumny lub osie, jak pogrupowano badania i co oznaczają symbole. Punkt 13d dotyczy metod syntezy; sam układ graficzny ich nie zastępuje.

![Dwa wyniki RR z przedziałami, bez podsumowania. Te same liczby podano w tabeli.](media/1_7_wykres_przedzialow_bez_syntezy.svg)

| Wiersz | RR | Przedział ufności 95% |
| --- | ---: | --- |
| Badanie A | 0,75 | 0,55–1,05 |
| Badanie B | 1,20 | 0,80–1,65 |

**Jak czytać przykład:** rysunek i tabela przedstawiają te same dwie fikcyjne obserwacje. Oś RR jest logarytmiczna; linia odniesienia oznacza RR = 1. Oba przedziały obejmują 1. Nie pokazano oszacowania łącznego, nie wyznaczono wag i nie liczono wyniku z wykresu. Brak oszacowania łącznego w rysunku nie rozstrzyga jeszcze, czy autorzy policzyli je gdzie indziej; sprawdź opis metod i wyniki.

| Karta | Fikcyjna sytuacja | Odczyt do ćwiczenia |
| --- | --- | --- |
| TWS1 | Wykres ma dwa punkty z przedziałami, po jednym dla badania. Nie ma podsumowania i autorzy piszą, że nie łączyli oszacowań. | To prezentacja wyników poszczególnych badań, nie dowód metaanalizy. |
| TWS2 | Dla badania C raport podaje RR = 0,85, ale brak przedziału i danych do jego odtworzenia. | Zachowaj wynik w tabeli i jawnie oznacz brak precyzji. Nie rysuj odcinka o zerowej szerokości. |
| TWS3 | Jeden panel przedstawia RR, drugi różnicę średnich w punktach. | Rozdziel panele i podpisz jednostki oraz wartości zerowego efektu: 1 dla RR, 0 dla różnicy średnich. |
| TWS4 | Tabela porządkuje badania według tygodnia obserwacji, a wykres według roku publikacji. | Opisz obie reguły i zachowaj identyfikatory badań oraz punktów czasowych. Zmiana kolejności nie zmienia oszacowań. |

**Praca własna:** [karta TWS (CSV)](media/1_7_karta_tabeli_i_wykresu_syntezy.csv). Wskaż wartość odniesienia, rodzaj i punkt czasowy wyniku oraz ewentualny wynik łączny. Oddziel brak przedziału od dowodu dużej precyzji. Przykład nie dotyczy skuteczności ani bezpieczeństwa żadnej metody.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Poz. 13c–13d](https://www.bmj.com/content/bmj/372/bmj.n160.full.pdf#page=14). Sprawdzono 8 grudnia 2026 r. Wykres autorski, dane fikcyjne.

<a id="model-syntezy-i-wagi-badan"></a>

### 1.7.49.15. Model syntezy i wagi badań: czego potrzeba do odtworzenia wyniku

[PRISMA 2020, poz. 13d](https://www.bmj.com/content/bmj/372/bmj.n160.full.pdf#page=14) dotyczy opisu i uzasadnienia metod syntezy. Jeśli wykonano metaanalizę, w opisie powinny być m.in. model, sposób oceny zróżnicowania wyników oraz użyte oprogramowanie. Nazwa programu nie zastępuje informacji o modelu i sposobie obliczeń. Brak podstaw do łączenia wyników nie jest powodem, by dobierać model wyłącznie w celu uzyskania wspólnej liczby.

[Cochrane Handbook, §10.3.1–2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) pokazuje, że w prostym podejściu odwrotności wariancji waga w modelu efektu wspólnego wynosi 1/SE². Odpowiedni wariant modelu efektów losowych uwzględnia dodatkowo wariancję między badaniami τ². Poniższe liczby obrazują rachunek na wspólnej skali, nie wybór modelu dla rzeczywistego przeglądu.

| Karta | Fikcyjna sytuacja | Odczyt do ćwiczenia |
| --- | --- | --- |
| WMS1 | Obydwa badania mają po 50 uczestników. SE oszacowania wynosi 0,10 w A i 0,20 w B. | W prostym modelu efektu wspólnego wagi 1/SE² wynoszą 100 i 25. Ta sama liczebność nie gwarantuje tej samej precyzji. |
| WMS2 | Oszacowania A i B na wspólnej skali to 1 i 3 punkty. Przyjęto wagi 100 i 25. | Oszacowanie łączne to 1,4 punktu. Średnia nieważona 2,0 nie odtwarza podanej metody. |
| WMS3 | W demonstracji efektów losowych przyjęto fikcyjną wariancję między badaniami τ² = 0,01. SE pozostają 0,10 i 0,20. | Przy wagach 1/(SE² + τ²) otrzymujemy 50 i 20, czyli inne proporcje. Nie oszacowano τ² z tych dwóch badań. |
| WMS4 | Raport opisuje jedynie „połączono wyniki w programie”, nie podaje modelu ani sposobu obliczenia niepewności. | Nie odgaduj metody z wyglądu tabeli. Brak opisu ogranicza możliwość odtworzenia, ale nie dowodzi sam przez się błędu obliczeń. |

**Praca własna:** [karta WMS (CSV)](media/1_7_karta_wag_i_modelu.csv). Oddziel wybór modelu od rachunku wag i od interpretacji wyniku. W WMS3 τ² jest podana jedynie jako założenie demonstracji, a nie jako wiarygodna ocena zróżnicowania. Przykład nie dotyczy skuteczności ani bezpieczeństwa żadnej metody.

**Źródło metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Poz. 13d](https://www.bmj.com/content/bmj/372/bmj.n160.full.pdf#page=14). [Cochrane Handbook, rozdz. 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10). Sprawdzono 8 grudnia 2026 r.

<a id="poziom-danych-w-metaregresji"></a>

### 1.7.49.16. Średnia dla badania nie zastępuje danych o uczestnikach

**Cel ćwiczenia:** ustal, czy przegląd porównuje efekty **między badaniami**, czy szacuje zmianę efektu względem cechy uczestnika **wewnątrz badań**. Przykładowo metaregresja może zestawić oszacowany efekt każdego badania z jego średnim wiekiem. Jest to pytanie o badania, nie bezpośrednio o różnice efektu między osobami w tym samym badaniu. Przeniesienie takiej zależności na osoby jest błędem ekologicznym. Losowy przydział uczestników do grup interwencji nie oznacza losowego przydziału do badań o różnych średnich wieku.

| Karta | Fikcyjna sytuacja | Co można zapisać | Granica wniosku |
| --- | --- | --- | --- |
| PMR1 | Oszacowania pochodzą z 14 badań. Związek ze średnim wiekiem w badaniu widać w metaregresji. Nie podano efektu osobno według wieku uczestników. | Związek na poziomie badań. | Nie wynika z niego, że starsza osoba uzyska inny efekt niż młodsza osoba w tym samym badaniu. |
| PMR2 | W badaniach średni wiek jest podobny, ale każde obejmuje osoby młodsze i starsze. W metaregresji opartej na średniej wieku nie widać zależności. | Niewielkie zróżnicowanie średnich wieku między badaniami. | Brak widocznej zależności między średnimi nie wyklucza modyfikacji efektu wewnątrz badań. |
| PMR3 | Wszystkie badania z wyższym średnim wiekiem mają również dłuższy okres obserwacji. Kontrast dotyczy efektów oszacowanych po różnych okresach. | Charakterystyki badań współwystępują. | Z samego porównania nie da się oddzielić wpływu wieku od okresu obserwacji. |
| PMR4 | Protokół zapowiada oszacowanie interakcji interwencji z wiekiem wewnątrz każdego badania. Raport pokazuje tylko nachylenie względem średniego wieku badań. | Zaplanowana i przedstawiona analiza mają różny poziom danych. | Oznacz analizę wewnątrz badań jako niezaraportowaną i nie podstawiaj za nią nachylenia z metaregresji. |

**Praca własna:** w [karcie PMR (CSV)](media/1_7_karta_poziomu_metaregresji.csv) wypisz jednostkę porównania oraz źródło zmiennej. W PMR4 zapisz osobno, co było zaplanowane, co faktycznie pokazano i czy autorzy uzasadnili rozbieżność. Jeśli dostępne są oszacowania interakcji wewnątrz badań, sprawdź, czy odnoszą się do tej samej definicji wieku, skali efektu i terminu pomiaru, zanim potraktujesz je jako porównywalne. To ćwiczenie oceny dowodów, a nie podstawa do doboru interwencji dla osoby w określonym wieku.

**Źródła metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. 2021;372:n160. [Poz. 13e i 20c](https://pmc.ncbi.nlm.nih.gov/articles/PMC8005925/). Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA. [Cochrane Handbook, §10.11.5.5–6 i §10.11.6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10). Sprawdzono 8 grudnia 2026 r.

<a id="wrazliwosc-a-stabilnosc-wniosku"></a>

### 1.7.49.17. Analiza wrażliwości: czy wniosek pozostaje taki sam?

**Cel:** sprawdź, czy po zmianie założenia dotyczącego tego samego pytania nadal można sformułować ten sam wniosek. [Cochrane Handbook, §10.14](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) opisuje analizę wrażliwości jako zestawianie różnych sposobów oszacowania tego samego wyniku. [PRISMA 2020, poz. 13f i 20d](https://pmc.ncbi.nlm.nih.gov/articles/PMC8005925/) oddziela opis metod od przedstawienia wyników takich analiz. Porównuj nie tylko znak i wielkość oszacowania, ale także niepewność oraz to, czy oceniano nadal tę samą populację, miarę, porównanie i termin.

| Karta | Fikcyjna sytuacja | Granica wniosku |
|---|---|---|
| SWN1 | Analiza podstawowa: 4,0 pkt (95% PU 3,2–4,8). Po zmianie założenia o brakujących danych: 3,8 pkt (3,1–4,5). | W obu wariantach cały przedział pozostaje powyżej umownej granicy 3 pkt. Wniosek jest stabilny przy tej jednej zmianie, nie przy wszystkich możliwych założeniach. |
| SWN2 | Analiza podstawowa: 4,0 pkt (3,2–4,8). Wariant: 4,0 pkt (2,1–5,9). | Oszacowanie punktowe się nie zmieniło, ale drugi przedział obejmuje wartości poniżej granicy 3 pkt. Wniosek o wielkości efektu jest mniej pewny. |
| SWN3 | Wariant podstawowy dotyczy wyniku po 4 tygodniach, a porównywany raport dotyczy wyłącznie wyniku po 12 tygodniach. | Jeżeli pytanie podstawowe dotyczyło 4 tygodni, wynik po 12 tygodniach opisuje inny punkt czasowy. Nie nazywaj różnicy skutkiem zmiany jednego założenia analizy. |
| SWN4 | Dla tego samego wyniku porównano równocześnie inny model i inny sposób uwzględnienia brakujących danych. Wniosek zmienił się. | Zmiana dotyczy łącznie dwóch decyzji. Bez wariantów pośrednich nie przypisuj wpływu wyłącznie jednej z nich. |

**Praca własna:** w [karcie SWN (CSV)](media/1_7_karta_stabilnosci_wniosku.csv) wypisz pytanie podstawowe, zmienioną decyzję, oszacowanie, przedział oraz zdanie, które chcesz utrzymać albo złagodzić. Próg 3 pkt jest umownym progiem ćwiczenia, nie parametrem klinicznym. Zbieżność wariantów nie usuwa wspólnego ryzyka błędu, a niezgodność jest informacją o niepewności, nie zachętą do opisania wyłącznie wygodniejszego wyniku.

**Źródła metodyczne:** Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA. Cochrane Handbook, rozdz. 10, §10.14. Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration. BMJ. 2021;372:n160. Sprawdzono 8 XII 2026.

<a id="pewnosc-konkretnego-wyniku"></a>

### 1.7.49.18. Pewność dotyczy konkretnego wyniku, nie całego przeglądu

**Cel:** przeczytaj wiersz tabeli podsumowania dowodów tak, by rozdzielić cztery rzeczy: co oceniano, jak duży był szacowany efekt, jaki jest zakres niepewności i jak autorzy uzasadnili ocenę pewności. [PRISMA 2020, poz. 15 i 22](https://www.bmj.com/content/372/bmj.n160) odróżnia opis metody oceny od podania ocen dla poszczególnych wyników. [Cochrane Handbook, §14.2–14.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) pokazuje, jak dokumentować osąd GRADE i jego uzasadnienie. Samo spełnienie wymogu raportowania PRISMA nie przesądza o ocenie GRADE.

| Karta | Fikcyjna dokumentacja | Wniosek |
|---|---|---|
| PDW1 | Sprawność po 12 tygodniach: średnio o 4 pkt lepiej; autorzy: wysoka pewność. Poważne zdarzenia po 12 tygodniach: RR 1,00 (95% PU 0,40–2,50); autorzy: niska pewność z powodu nieprecyzyjności. | Przytocz osobno ocenę sprawności i ocenę szkód. Wynik RR 1,00 nie dowodzi braku wzrostu ryzyka. |
| PDW2 | Dwie syntezy pokazują RR 0,80 i identyczny przedział. Dla jednej autorzy wskazują istotną pośredniość populacji, dla drugiej nie. | Identyczne oszacowania i przedziały nie wymuszają identycznej oceny GRADE. Zachowaj uzasadnienie autorów dla każdej syntezy. |
| PDW3 | W tabeli podano wysoką pewność dla niewielkiej różnicy: 2 mniej zdarzenia na 1000 osób. Dla innego wyniku podano 80 mniej na 1000, ale niską pewność. | Nie nazywaj mniejszej różnicy większą tylko dlatego, że ma wyższą ocenę pewności. Nie traktuj większego oszacowania jako równie wiarygodnego. |
| PDW4 | Dla przerwań po 12 tygodniach autorzy podali oszacowanie, ale nie pokazali oceny pewności; ocenę podali tylko dla przerwań po 4 tygodniach. | Zapisz: dla 12 tygodni nie podano oceny. Nie przepisuj oceny z 4 tygodni i nie wstawiaj samodzielnie kategorii „bardzo niska”. |

**Praca własna:** w [karcie PDW (CSV)](media/1_7_karta_pewnosci_dla_wyniku.csv) dla każdej sytuacji podkreśl oszacowanie, a oddzielnie zaznacz ocenę i jej uzasadnienie. Jeśli oceny nie ma, odróżnij to od opublikowanej oceny „bardzo niska”. Spróbuj podsumować korzyść i szkodę w dwóch zdaniach; nie uśredniaj ocen pewności. Żadna z liczb nie opisuje rzeczywistej terapii. Wysoka pewność nie jest zaleceniem stosowania interwencji.

**Źródła metodyczne:** Page MJ, Moher D, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, et al. PRISMA 2020 explanation and elaboration. BMJ. 2021;372:n160. Schünemann HJ, Higgins JPT, Vist GE, Glasziou P, Akl EA, Skoetz N, et al. Completing ‘Summary of findings’ tables and grading the certainty of the evidence. Cochrane Handbook. Rozdz. 14, §14.2–14.3. Sprawdzono 8 XII 2026.

<a id="porownanie-pico-w-przegladzie"></a>

### 1.7.49.19. Czy grupa porównawcza odpowiada pytaniu przeglądu?

**Cel:** sprawdź literę **C** w pytaniu PICO, czyli warunki porównania, nawet jeśli wszystkie raporty używają tej samej nazwy. W [Cochrane Handbook, §14.2.2 i tabeli 14.2.b](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) grupa porównawcza jest jedną z osi oceny bezpośredniości dowodów. [GRADE Book: *Indirectness*](https://book.gradepro.org/guideline/indirectness) zaleca pytać, czy różnica między zadanym a rzeczywiście zbadanym porównaniem prawdopodobnie istotnie wpływa na efekt. Nie obniżaj pewności automatycznie za każdą różnicę w opisie. Osobno sprawdź, czy same oszacowania z poszczególnych badań są zgodne.

| Karta | Fikcyjna sytuacja | Granica wniosku |
|---|---|---|
| PKP1 | Pytanie dotyczy dodania programu do zwykłej opieki. W badaniu aktywne wsparcie otrzymuje wyłącznie grupa z programem, a kontrola jest na liście oczekujących. | Porównanie z listą oczekujących nie odpowiada wprost na pytanie o dodatkowy efekt ponad istniejące wsparcie. |
| PKP2 | Dwa badania nazywają grupę kontrolną «zwykłą opieką». W jednym obejmuje ona cotygodniowy kontakt; w drugim wyłącznie materiały do samodzielnej pracy. | Nie zakładaj tożsamości porównania na podstawie nazwy. Zapisz zakres obu wariantów i rozważ, czy różnice mogły wpłynąć na oszacowanie. |
| PKP3 | Wszystkie badania porównały program z listą oczekujących; dają spójne wyniki. Pytanie przeglądu dotyczy porównania z aktywnym wsparciem. | Spójność nie usuwa niedopasowania porównania. To pytanie o pośredniość wobec PICO, nie o niespójność między badaniami. |
| PKP4 | Nazwa porównania i warunki odpowiadają pytaniu, ale w dwóch porównywalnych badaniach oszacowania wyraźnie się różnią. | Sam rozrzut nie dowodzi pośredniości. Najpierw zastanów się nad niespójnością i możliwymi przyczynami różnic. |

**Praca własna:** [karta PKP (CSV)](media/1_7_karta_porownania_pico.csv). W trzech kolumnach własnej notatki zapisz porównanie oczekiwane, porównanie rzeczywiste oraz powód, dla którego różnica może zmienić wniosek. Gdy raport podaje tylko etykietę „zwykła opieka”, poszukaj opisu w metodach lub protokole; nie dopisuj przebiegu opieki na podstawie domysłu. W PKP3 i PKP4 nazwij odmienne pytania, zanim ocenisz pewność. Przykłady nie dotyczą żadnej rzeczywistej interwencji.

**Źródła metodyczne:** Schünemann HJ, Higgins JPT, Vist GE, Glasziou P, Akl EA, Skoetz N, et al. Completing ‘Summary of findings’ tables and grading the certainty of the evidence. Cochrane Handbook. Rozdz. 14, §14.2.2. GRADE Book. Indirectness [Internet]. Sprawdzono 8 XII 2026.

<a id="efekt-przydzialu-a-protokol"></a>

### 1.7.49.20. Efekt przydziału to inne pytanie niż efekt przestrzegania protokołu

**Cel:** przeczytaj najpierw pytanie, potem sposób zestawienia grup. [Cochrane Handbook, §§8.2.2 i 8.4.4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08) oddziela efekt przydziału do programu od efektu stosowania się do określonej interwencji. To drugie pytanie nie jest błędne, ale nie wystarczy do niego odrzucić wszystkich, którzy nie ukończyli programu. Okoliczności wpływające na ukończenie mogą wpływać również na wynik. Zmiana przynależności w analizie i brak pomiaru to osobne problemy.

| Karta | Fikcyjna sytuacja | Co sprawdzić | Granica wniosku |
|---|---|---|---|
| EPP1 | Program oferowano po losowym przydziale. Część zaproszonych z niego nie skorzystała, ale dla wszystkich uzyskano pomiar. | Efekt przydziału | Zachowuje się pierwotne grupy. Brak udziału w zajęciach nie oznacza braku pomiaru. |
| EPP2 | Zestawiono wyłącznie osoby, które ukończyły program, z grupą kontrolną. Na ukończenie wpływała początkowa motywacja. | Selekcja po przydziale | Nie nazywaj różnicy efektem przestrzegania protokołu bez metody uwzględniającej selekcję. |
| EPP3 | Po zmianie programu autorzy przenieśli osoby do kolumny tego, co ostatecznie otrzymały. | Analiza według otrzymanej interwencji | Nie jest to analiza według przydziału. Samo losowanie nie gwarantuje porównywalności nowych kolumn. |
| EPP4 | Raport zachował pierwotny przydział, ale wyłączył osoby bez pomiaru. | Wynik osób z pomiarem | Sprawdź, dla ilu osób brakuje obserwacji i jak potraktowano braki. Sama etykieta ITT nie wystarcza. |

**Praca własna:** [karta EPP (CSV)](media/1_7_karta_efektu_przydzialu_i_protokolu.csv). Dla każdej karty zapisz pytanie, regułę przypisania do grupy, obecność pomiaru i możliwy błąd. W EPP2 nazwij, która cecha może wpływać na selekcję. Nie wyprowadzaj skuteczności konkretnej metody z fikcyjnego zestawu.

**Źródło metodyczne:** Higgins JPT, Savović J, Page MJ, Elbers RG, Sterne JAC. Assessing risk of bias in a randomized trial. Cochrane Handbook, wersja 6.5, rozdz. 8, §8.2.2 i 8.4.4. Odczyt 8 XII 2026.

<a id="kierunek-efektu-bez-metaanalizy"></a>

### 1.7.49.21. Kierunek efektu to nie liczba wyników istotnych statystycznie

**Cel:** rozpoznaj, co można powiedzieć o zestawie badań, gdy metaanalizy oszacowań nie da się rzetelnie wykonać. [Cochrane Handbook, §§12.2.1.3 i 12.2.2.1](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12) rozróżnia podsumowanie według kierunku oszacowania od liczenia badań z wynikiem istotnym statystycznie. To drugie jest niewłaściwe: dwa identyczne oszacowania mogą dać różne wartości p, np. z powodu różnej precyzji. Wynik nieistotny nie stanowi dowodu zerowego efektu.

W zestawieniu kierunków z góry ustal, który wynik i moment pomiaru odpowiadają pytaniu, co oznacza korzyść na każdej skali i co stanowi niezależną jednostkę. Nie zgaduj kierunku, gdy raport nie podaje danych potrzebnych do jego określenia. Pokaż, ile badań rzeczywiście wniosło informację, i osobno ujawnij braki. Sama przewaga kierunków nie informuje o średnim efekcie, jego znaczeniu klinicznym ani pewności dowodów. Tam, gdzie są dostępne, pokaż także oszacowania i ich przedziały.

| Karta | Fikcyjna sytuacja | Klucz interpretacji |
|---|---|---|
| KEM1 | Dwa badania podały różnicę +3 punkty na skali, gdzie wyżej to lepiej. Przedziały: [0,5; 5,5] i [-1; 7]. | Oba oszacowania wskazują ten sam kierunek, lecz mają różną precyzję. Drugiego nie opisuj jako wykazującego brak efektu. |
| KEM2 | Trzy niezależne badania tego samego wyniku: +2, +1 i -4 punkty. Wszystkie skale mają ten sam kierunek: wyżej to lepiej. | Dwa z trzech oszacowań wskazują korzyść. 2/3 to udział badań, nie odsetek uczestników ani łączna wielkość efektu. |
| KEM3 | Badanie A: wynik sprawności +4, wyżej to lepiej. Badanie B tej samej domeny: wynik ograniczenia -3, wyżej to gorzej. | Po sprawdzeniu zgodności domeny i punktu czasowego oba wskazują poprawę, choć znaki algebraiczne są różne. |
| KEM4 | Jeden zespół opisał to samo randomizowane badanie w raporcie i artykule. W obu kierunek jest korzystny; drugie niezależne badanie daje wynik niekorzystny. | Zestawienie ma jedno badanie korzystne i jedno niekorzystne, nie dwa do jednego. Publikacja nie jest jednostką niezależną. |
| KEM5 | Dla trzech badań podano dwa kierunki korzystne, a dla trzeciego jedynie p = 0,38 bez znaku i danych grup. | Kierunek trzeciego jest nieustalony. Nie uzupełniaj go domysłem i jawnie odnotuj brak zamiast doliczać badanie do kategorii „bez efektu”. |
| KEM6 | Dwa małe badania wykazały kierunek korzystny, jedno większe niekorzystny. Nie można odtworzyć wariancji wszystkich oszacowań. | Taki opis nie waży badań według precyzji. Pokaż rozmiary prób, ryzyko błędu i dostępne oszacowania obok zestawienia kierunków; nie wyprowadzaj zaleceń. |

**Praca własna:** [karta KEM (CSV)](media/1_7_karta_kierunku_efektu.csv). W KEM2 zapisz licznik, mianownik i jednostkę. W KEM3 zapisz, dlaczego jeden znak trzeba odwrócić przed porównaniem. W KEM5 dopisz, jakich danych potrzeba, by ustalić kierunek. Liczby są hipotetyczne i nie opisują skuteczności konkretnej metody.

**Źródło metodyczne:** McKenzie JE, Brennan SE. Synthesizing and presenting findings using other methods. In: Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [Rozdział 12](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12). Odczyt 9 XII 2026.

<a id="swim-wybor-do-syntezy"></a>

### 1.7.49.22. Które badania otrzymały pierwszeństwo w opisie bez metaanalizy?

[SWiM, pozycja 4](https://www.bmj.com/content/368/bmj.l6890.long) dotyczy przejrzystego uzasadnienia, gdy nie wszystkie wyniki włączone do przeglądu otrzymują ten sam nacisk w opisie lub w głównej syntezie. Reguła może dotyczyć projektu badania, ryzyka błędu albo bezpośredniości wobec pytania. Nie myl pierwszeństwa w opisie z wykluczeniem całego badania. Jeśli zmiana dotyczyła grupowania w stosunku do protokołu, pozycja 1b wymaga wskazania oraz uzasadnienia tej zmiany.

| Karta | Fikcyjna sytuacja | Klucz interpretacji |
|---|---|---|
| WWS1 | Do przeglądu włączono pięć badań. W głównej syntezie jednego wyniku opisano trzy randomizowane badania, ponieważ tylko one miały właściwy punkt czasowy. | Zachowaj osobno pięć badań w przeglądzie i trzy w tej syntezie; opisz regułę, a nie sam licznik. |
| WWS2 | Autorzy eksponują jedyne badanie z wynikiem korzystnym, nie opisując metody wyboru. | Sama zgodność z oczekiwanym kierunkiem nie uzasadnia priorytetu. Zażądaj reguły i informacji, jak pozostałe badania wpłynęły na wniosek. |
| WWS3 | Do głównego opisu autorzy wybrali badania o mniejszym ryzyku błędu; resztę przedstawili osobno z uzasadnieniem. | Oceń przydatność reguły do pytania, czytelność uzasadnienia i to, czy da się ustalić przypisanie każdego badania. Nie uznawaj samej etykiety za jakość. |
| WWS4 | Ustalono nowe kryterium po przeczytaniu wyników, bo planowany pomiar nie występował w żadnym badaniu. | Zaznacz, że reguła powstała po fakcie, i uzasadnij zmianę; nie przedstawiaj jej jako zapisanej w pierwotnym protokole. |

**Praca własna:** [karta WWS (CSV)](media/1_7_karta_wyboru_wynikow_swim.csv). Dla WWS1 rozdziel kryterium włączenia do przeglądu od kryterium udziału w głównej syntezie.

<a id="swim-wniosek-i-ograniczenia"></a>

### 1.7.49.23. Do jakich danych odsyła wniosek z syntezy?

[SWiM, pozycje 8–9](https://www.bmj.com/content/368/bmj.l6890.long) pomagają prześledzić drogę od wniosku do danych konkretnego porównania i wyniku. Opisz metodę i miarę, wskaż badania wnoszące dane oraz rozdziel treść wniosku od pewności dowodów. Ograniczenia syntezy powinny mówić, jak użyte metody lub dostępne dane zawężają odpowiedź na pytanie. SWiM służy do raportowania; rzetelny opis ograniczeń nie zastępuje odpowiedniej metody syntezy ani nie potwierdza skuteczności interwencji.

| Karta | Fikcyjna sytuacja | Klucz interpretacji |
|---|---|---|
| WOW1 | Podany wynik dotyczy uczestników programu i porównania z listą oczekujących po 8 tygodniach, lecz streszczenie mówi ogólnie o poprawie po roku. | Zawęź zdanie do faktycznego porównania, wyniku i czasu. Nie rozciągaj wniosku na okres bez danych. |
| WOW2 | Przegląd ma 600 uczestników, ale opis konkretnego wyniku opiera się na 90 osobach z dwóch badań. | Dla tego wyniku podaj właściwe dwa badania i 90 osób. Liczebność całego przeglądu nie jest liczebnością każdej syntezy. |
| WOW3 | Można było ustalić kierunek, ale nie wspólną wielkość efektu; autorzy piszą «poprawa była duża». | Zapisz, że metoda nie oszacowała wielkości efektu, i popraw wniosek. Sama zgodność kierunków nie wystarcza do zdania o skali korzyści. |
| WOW4 | W dwóch badaniach kierunek jest podobny, ale oba mają poważne ograniczenia i dotyczą innej populacji niż pytanie przeglądu. | Oddziel opis kierunku od pewności i bezpośredniości dowodu. Pokazanie ograniczeń wyjaśnia, dlaczego samo podobieństwo nie kończy oceny. |

**Praca własna:** [karta WOW (CSV)](media/1_7_karta_ograniczen_swim.csv). Popraw jedno fikcyjne zdanie tak, aby można je było przypisać do konkretnego porównania i wyniku.

<a id="swim-kolejnosc-prezentacji"></a>

### 1.7.49.24. Kolejność w tabeli to nie waga badania

[SWiM, pozycja 7](https://www.bmj.com/content/368/bmj.l6890.long) dotyczy sposobu przedstawienia danych. Nazwij zastosowane tabele lub wykresy, opisz cechy użyte do ustalenia kolejności badań i umożliw powiązanie wpisów z badaniami. Gdy układ tabeli i wykresu jest różny, wspólny identyfikator pozwala porównać konkretne wyniki bez dopasowania wierszy „na oko”. Pozycja na liście nie jest miarą wkładu liczbowego, wagi ani pewności.

| Karta | Fikcyjna sytuacja | Klucz dydaktyczny |
|---|---|---|
| KPS1 | W tabeli badania ułożono według projektu, ale podpis nie wyjaśnia porządku. | Podaj regułę układu i identyfikatory źródeł; miejsce w tabeli nie oznacza większej wagi. |
| KPS2 | Tabela jest posortowana alfabetycznie, a wykres według obserwowanego efektu. W obu podano wspólny identyfikator. | Zestaw dane po identyfikatorze, nie według pozycji. Opisz różne reguły układu. |
| KPS3 | Dwie publikacje opisują to samo badanie, ale są pokazane jako dwa niezależne wyniki tego samego pomiaru. | Sprawdź, czy oba wiersze pochodzą z jednego badania i jednego pomiaru; oznacz relację, zamiast liczyć dwa niezależne wyniki. |
| KPS4 | Wykres ma wiersze uporządkowane według ryzyka błędu, ale nie podaje, do jakich badań należą. | Dodaj odsyłacze do konkretnych źródeł; sama legenda ryzyka nie przywraca identyfikowalności. |

[Karta ćwiczeń (CSV)](media/1_7_karta_kolejnosci_prezentacji_swim.csv). Źródło odczytano 9 XII 2026. Przykłady uczą oceny sposobu raportowania; nie potwierdzają skuteczności ani bezpieczeństwa żadnej metody.

<a id="swim-wzorzec-eksploracyjny"></a>

### 1.7.49.25. Wzorzec między badaniami to hipoteza, nie dowód przyczyny

[SWiM, pozycja 5](https://www.bmj.com/content/368/bmj.l6890.long) wymaga opisu, jak badano zróżnicowanie zgłaszanych efektów. Gdy analiza statystyczna nie była możliwa, można opisać porównanie cech badań i widocznych wzorców, podając, które cechy wybrano wcześniej, a które po obejrzeniu danych. To sposób na postawienie hipotezy. Nie pozwala odróżnić kilku współwystępujących wyjaśnień ani wyciągać wniosków o zależności u poszczególnych uczestników.

| Karta | Fikcyjna sytuacja | Klucz dydaktyczny |
|---|---|---|
| WES1 | W opisie zestawiono wyniki według długości obserwacji, zgodnie z uprzednim planem. Nie obliczano interakcji. | Oznacz sposób porównania jako opisowy. Planowanie z góry zwiększa przejrzystość, ale nie zastępuje testu. |
| WES2 | Grupowanie według miejsca badania pojawiło się dopiero po zobaczeniu odmiennego wyniku. | Oznacz je jako analizę po obejrzeniu danych i potraktuj jako hipotezę. |
| WES3 | Badania z krótką kontrolą objęły inną populację i użyły innej skali niż badania z długą kontrolą. | Nie przypisuj rozbieżności jedynie długości kontroli; wskaż współwystępujące różnice. |
| WES4 | W przeglądzie w ogóle nie badano przyczyn różnic i nie ma danych potrzebnych do rozdzielenia cech. | Podaj, że zróżnicowania nie wyjaśniono. Brak analizy nie potwierdza podobieństwa wyników. |

[Karta ćwiczeń (CSV)](media/1_7_karta_wzorca_eksploracyjnego_swim.csv). Źródło odczytano 9 XII 2026. Przykłady uczą oceny sposobu raportowania; nie potwierdzają skuteczności ani bezpieczeństwa żadnej metody.

<a id="swim-grupy-z-protokolu"></a>

### 1.7.49.26. Które porównania faktycznie znalazły się w jednej grupie?

[SWiM, pozycje 1a–1b](https://discovery.ucl.ac.uk/id/eprint/10092670/1/bmj.l6890.full.pdf#page=2) zaleca opisać grupy użyte do syntezy i podać powód ich utworzenia. Mogą zależeć od populacji, interwencji, wyniku lub projektu badań. Gdy układ zmienił się po sporządzeniu protokołu, trzeba opisać zmianę i jej uzasadnienie. W ćwiczeniu sporządź dwa zapisy: **plan** i **wykonanie**, z identyfikatorem badania, porównaniem i punktem czasowym. Oddziel zmianę sposobu pogrupowania od zmiany samej etykiety, kolejności prezentacji albo nadania pierwszeństwa w opisie. Zmiana może być uzasadniona, ale przejrzysty opis nie usuwa ryzyka, że wpłynęły na nią poznane wyniki.

| Karta | Fikcyjna sytuacja | Klucz dydaktyczny |
|---|---|---|
| GSP1 | Protokół rozdzielał porównanie z brakiem interwencji i porównanie z aktywnym programem. Autor opisał oba jako jedną grupę bez uzasadnienia. | Odtwórz dwa pytania porównawcze. Nie przypisuj wspólnemu opisowi odpowiedzi na oba pytania. |
| GSP2 | Po zebraniu badań nie było danych po 12 miesiącach. Autorzy przedstawili osobno okres 3 i 6 miesięcy. | Odnotuj plan i przejście do innych okresów wraz z przyczyną. Nie nazywaj krótszych wyników wynikiem po roku. |
| GSP3 | Autor zmienił nazwę grupy na krótszą, ale zachował tę samą definicję i przypisanie wszystkich porównań. | Zweryfikuj, że zmieniła się etykieta, a nie zakres. Sama nowa nazwa nie dowodzi zmiany analizy. |
| GSP4 | Po odczytaniu wyników rozdzielono grupę według nowego wieku granicznego. Raport nie odnotował, kiedy ani dlaczego. | Zapisz różnicę względem protokołu, potrzebę uzasadnienia i ostrożność interpretacji po obejrzeniu danych. |
| GSP5 | Jedna publikacja obejmuje dwie populacje. Wynik rozdzielono w raporcie dla każdej, a w syntezie zapisano je jako dwa niezależne badania. | Odróżnij dwa wyniki od dwóch badań. Zapisz identyfikator badania przy obu i wskaż potrzebę oceny zależności. |
| GSP6 | Raport opisuje grupy według wyniku mierzonego u uczestników. Protokół jest niedostępny, więc czytelnik nie może porównać planu z wykonaniem. | Zapisz brak dostępu i nie zakładaj, że grupowanie pozostało takie samo ani że zostało zmienione. |

**Ćwiczenie:** [karta GSP (CSV)](media/1_7_karta_grup_i_zmian_swim.csv). W GSP2 powiedz, które pierwotne pytanie pozostaje bez odpowiedzi. Porównaj GSP3 i GSP4: etykieta jest inną zmianą niż granica między grupami. Źródło odczytano 9 XII 2026. Te przykłady nie dają podstaw do wnioskowania o skuteczności ani bezpieczeństwie interwencji.

<a id="swim-metoda-dla-wyniku"></a>

### 1.7.49.27. Metoda syntezy ma odpowiadać na pytanie o konkretny wynik

[Pozycja 3 SWiM](https://pmc.ncbi.nlm.nih.gov/articles/PMC7190266/) dotyczy opisu i uzasadnienia sposobu syntezy dla każdego wyniku, gdy metaanalizy oszacowań efektu nie można wykonać. Zapis „bez metaanalizy” określa, czego nie zrobiono, a „opisowo” samo w sobie nie identyfikuje czynności. Na podstawie raportu wskaż wynik, użyte dane, operację, powód jej wyboru i pytanie, na które pozwala odpowiedzieć. Jedna metoda przy wyniku A nie przesądza, że zastosowano ją również przy wyniku B.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| MSW1 | Raport podaje jedynie, że nie wykonano metaanalizy. | Metoda zastępcza i jej uzasadnienie nie są opisane. |
| MSW2 | Raport pokazuje medianę różnic średnich dla wyniku A. Dla B wylicza tylko kierunki zgodnie z opisanym kryterium. | Zapisz dwie metody i dwa zakresy wnioskowania. Nie przypisuj wynikom tej samej miary. |
| MSW3 | W części metod wymieniono wykres, a nie podano sposobu tworzenia podsumowania. | Wykres opisuje prezentację. Nie wnioskuj z niego o wykonaniu syntezy statystycznej. |
| MSW4 | Dla wyniku A część badań podała tylko kierunek, dlatego autorzy opisali sposób jego klasyfikacji. | Uzasadnienie wynika z dostępności danych. Nie odtwarzaj z kierunków łącznej wielkości efektu. |
| MSW5 | Autorzy przedstawili medianę oszacowań i nazwali ją średnią ważoną uczestnikami. | Mediana oszacowań badań nie jest średnią ważoną uczestnikami. Zgłoś rozbieżność nazwy z operacją. |
| MSW6 | Porównania dało się opisać osobno, lecz raport nie podaje, jak potraktowano dwa wyniki pochodzące z jednego badania. | Nie zgaduj reguły wyboru ani nie traktuj powtórzonych obserwacji jako niezależnych. |

**Ćwiczenie:** [karta (CSV)](media/1_7_karta_metody_swim.csv). Zapisz osobno informację podaną w raporcie i pytanie, na które raport nie odpowiada. Źródło odczytano 9 XII 2026. Scenariusze dotyczą odczytu metody i nie są zaleceniami klinicznymi.

<a id="swim-procedura-oceny-pewnosci"></a>

### 1.7.49.28. Ocena pewności: metoda, wynik i uzasadnienie to trzy informacje

[Pozycja 6 SWiM](https://pmc.ncbi.nlm.nih.gov/articles/PMC7190266/) dotyczy metod oceny pewności ustaleń syntezy. Pozycja 8 rozróżnia raportowanie ustaleń i pewności dla konkretnych porównań i wyników. Odczytując przegląd, rozdziel nazwę narzędzia lub procedury, wynik oceny oraz podane uzasadnienie. Brak opisu metody nie oznacza sam przez się, że jej nie użyto; oznacza, że opis nie pozwala ustalić, jak powstała ocena. Brak metaanalizy nie jest powodem, by automatycznie przypisać określony poziom pewności.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| OPW1 | Przy wyniku A podano «niska pewność», bez informacji, jak ją oceniono. | Odnotuj podany poziom. Metoda oceny pozostaje nieopisana. |
| OPW2 | W metodach opisano ocenę pewności, lecz przy wyniku B jej nie podano. | Nie przenoś oceny z innego wyniku. Procedura i rezultat oceny to różne informacje. |
| OPW3 | Wynik A oceniono z uzasadnieniem dotyczącym nieprecyzyjności, ale w streszczeniu widnieje tylko poziom. | Szukaj uzasadnienia przy wyniku, nie domyślaj się go z samej etykiety. |
| OPW4 | Raport podaje ocenę ryzyka błędu trzech badań, nie opisuje jednak oceny pewności ustaleń syntezy. | Ocena poszczególnych badań może zasilać procedurę, ale jej nie zastępuje. |
| OPW5 | Dwa wyniki pochodzą z tej samej grupy badań. Dla jednego zgłaszano duże braki danych, dla drugiego nie. | Wspólna lista badań nie przesądza o wspólnej ocenie ani o jej uzasadnieniu. |
| OPW6 | Raport nie wykonał metaanalizy. Recenzent chce wyłącznie na tej podstawie wpisać «bardzo niska pewność». | Najpierw odczytaj metodę i ocenę dla danego ustalenia. Nie przypisuj poziomu mechanicznie. |

**Ćwiczenie:** [karta (CSV)](media/1_7_karta_procedury_pewnosci_swim.csv). Zapisz osobno informację podaną w raporcie i pytanie, na które raport nie odpowiada. Źródło odczytano 9 XII 2026. Scenariusze dotyczą odczytu metody i nie są zaleceniami klinicznymi.

<a id="swim-laczenie-wartosci-p"></a>

### 1.7.49.29. Połączenie wartości p nie daje łącznej wielkości efektu

[Cochrane Handbook, rozdz. 12](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12) opisuje łączenie wartości p jako jedną z metod stosowanych, gdy brakuje oszacowań efektu i ich precyzji. Przy odczycie przykładu sprawdź, czy wartości odpowiadają tej samej hipotezie kierunkowej, jak ustalono kierunek i czy sposób obchodzenia się z zależnością danych jest zgodny z wybraną metodą. Wartość p z testu łącznego nie jest przeciętną różnicą, procentową korzyścią ani dowodem, że każdy uczestnik lub każde badanie wykazuje efekt. Sama etykieta „istotne” nie pozwala odtworzyć obliczeń z wartości p. W odróżnieniu od §1.7.49.21 ćwiczenie dotyczy odczytu testu łącznego, nie liczenia kierunków.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| LWP1 | Są cztery dokładne wartości p, ale część dotyczy hipotezy o korzyści, a część hipotezy o szkodzie. | Nie łącz liczb tak, jakby dotyczyły wspólnej hipotezy kierunkowej. Sprawdź treść hipotez oraz sposób ustalenia kierunku. |
| LWP2 | Dwa raporty przedstawiają wyniki tej samej grupy uczestników w tym samym czasie. | Nie używaj obu wartości p jako niezależnych danych w metodzie wymagającej niezależności. |
| LWP3 | W dwóch artykułach podano jedynie «p < 0,05». Recenzent podstawia do obliczeń dokładne 0,05. | Nierówność nie dostarcza dokładnej wartości. Nie opisuj uproszczenia jako wiernego odtworzenia obliczenia. |
| LWP4 | Test łączny dla wspólnej hipotezy dał p = 0,01. Raport nie zawiera oszacowań wielkości efektu. | Opis dotyczy dowodu względem wspólnej hipotezy zerowej, nie siły ani klinicznej wielkości efektu. |
| LWP5 | Test łączny nie odrzucił hipotezy zerowej. Autor wnioskuje, że wszystkie badania potwierdziły brak różnicy. | Nieodrzucenie hipotezy nie potwierdza braku efektu w każdym badaniu ani równoważności. |
| LWP6 | Wynik testu łącznego jest wyraźny, ale raport nie pokazuje, które badania wniosły dane ani jak różniły się ich szacunki. | Poproś o wykaz danych wejściowych i wyniki poszczególnych badań. Sam test łączny nie wskazuje, że efekt wystąpił w każdym badaniu. |

**Praca własna:** [karta LWP (CSV)](media/1_7_karta_laczenia_wartosci_p.csv). W LWP4 napisz jedno zdanie o tym, czego dotyczy liczba, i drugie o brakującym oszacowaniu. W LWP2 wskaż, dlaczego identyfikator badania ma znaczenie. Źródło odczytano 9 XII 2026. Materiał nie dotyczy rzeczywistej skuteczności ani bezpieczeństwa żadnej metody.

**Źródło metodyczne:** Campbell M, McKenzie JE, Sowden A, Katikireddi SV, Brennan SE, Ellis S, et al. Synthesis without meta-analysis (SWiM) in systematic reviews: reporting guideline. BMJ. 2020;368:l6890. [doi:10.1136/bmj.l6890](https://www.bmj.com/content/368/bmj.l6890.long). Odczyt 9 XII 2026. Przykłady nie są dowodami skuteczności żadnej metody.

<a id="swim-mediana-oszacowan"></a>

### 1.7.49.30. Mediana oszacowań opisuje badania, nie efekt łączny

**Cel ćwiczenia:** odróżnić opis rozkładu oszacowań od wnioskowania o wielkości i precyzji efektu. Jeśli porównywalne oszacowania są dostępne, lecz brakuje wiarygodnych miar precyzji i nie da się ich wiarygodnie odtworzyć, można opisać medianę oraz zakres obserwowanych oszacowań. Najpierw sprawdź, czy liczby odnoszą się do tego samego pytania, miary, kierunku i punktu czasowego. Pokaż wyniki poszczególnych badań obok podsumowania i powiedz wprost, jakich danych brakuje.

W poniższych ćwiczeniach mediana jest nieważona. Wartości od Q1 do Q3 opisują rozkład obserwowanych oszacowań, a IQR w sensie szerokości jest różnicą Q3 − Q1. Ani granice kwartylowe, ani minimum i maksimum nie pokazują precyzji statystycznej mediany ani nie przewidują wyniku nowego badania. W odróżnieniu od §1.7.49.29 tutaj dostępne są oszacowania wielkości efektu, nie tylko wartości p.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| MOS1 | Pięć niezależnych badań raportuje różnice średnich w tej samej skali po 8 tygodniach: −4, −1, 2, 5, 9. Dla trzech brakuje miary precyzji i nie da się jej odtworzyć. | Mediana obserwowanych oszacowań to 2 punkty, rozstęp min–maks to −4 do 9 punktów. To opis pięciu liczb, nie efekt łączny. |
| MOS2 | Dla 11 porównywalnych oszacowań podano medianę 2 i przedział od Q1 = −1 do Q3 = 5. Recenzent zmienia etykietę na 95% CI. | Q1–Q3 opisuje środkową część rozkładu obserwowanych oszacowań. To nie przedział ufności ani przedział predykcji. |
| MOS3 | Trzy badania z n = 30, 60 i 800 osobami dały odpowiednio 6, 4 i 0 punktów różnicy. Podano nieważoną medianę 4. | Każde badanie dostarczyło jedną liczbę. Mediana 4 nie jest wynikiem ważonym liczebnością ani precyzją i nie oznacza poprawy o 4 punkty u typowego uczestnika. |
| MOS4 | Trzy raporty podają liczby 4, 8 i 12, ale jeden w skali 0–10, drugi w skali 0–100, a trzeci odwraca kierunek interpretacji. | Nie obliczaj mediany surowych liczb. Sprawdź wspólną domenę wyniku i możliwość uprawnionego ujednolicenia skali oraz kierunku. Inaczej przedstaw wyniki oddzielnie. |
| MOS5 | Dwa artykuły opisują tę samą próbę i ten sam wynik, punkt czasowy oraz analizę. Oba trafiły do tabeli mediany. | Połącz informacje z raportów, ale tej samej estymaty nie licz dwa razy. Ujawnij regułę wyboru i powiązanie wierszy z badaniami. |
| MOS6 | Pięć badań ma oszacowania, a dwa dalsze pasują do pytania, lecz nie podają danych pozwalających uzyskać oszacowanie. | Podaj liczbę badań z danymi i dwa braki wraz z przyczyną. Nie wstawiaj zer za brakujące wartości i nie przypisuj mediany wszystkim siedmiu badaniom. |

**Praca własna:** [karta MOS (CSV)](media/1_7_karta_mediany_oszacowan.csv). Uporządkuj liczby z MOS1 i wskaż medianę oraz minimum i maksimum. W MOS2 popraw podpis tabeli tak, aby rozróżniał kwartyle od przedziału ufności. W MOS6 podaj mianownik każdej informacji: pięć badań w podsumowaniu i siedem w grupie kwalifikującej się do tego porównania. Wszystkie dane są fikcyjne, bez rekomendacji dotyczących rzeczywistych metod.

**Źródło metodyczne:** McKenzie JE, Brennan SE. Synthesizing and presenting findings using other methods. In: Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [Rozdział 12, §12.2.1.1 i tabela 12.2.a](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12). Odczyt 9 XII 2026.

<a id="odtwarzanie-se-z-przedzialu"></a>

### 1.7.49.31. Czy można odzyskać błąd standardowy z przedziału ufności?

**Cel:** sprawdzić, czy brak osobnej kolumny SE jest brakiem danych, czy da się tę wartość odzyskać z raportu. W §1.7.49.30 rozpatrywano sytuację, w której nie udało się odzyskać wiarygodnej miary precyzji. Tutaj przed obliczeniem ustal miarę efektu, poziom ufności i metodę konstrukcji przedziału. Dla przedziału symetrycznego na badanej skali, opartego na przybliżeniu normalnym, jego szerokość odpowiada dwóm wartościom krytycznym razy SE. Dla 95% użyj 3,92; dla 90% w tym samym przybliżeniu 3,29. Dla miar ilorazowych analizowanych na skali logarytmicznej rachunek prowadź na tej skali. Nie traktuj każdej pary granic jako tego samego rodzaju przedziału.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| OPU1 | RD = 0,0200; 95% CI od −0,0192 do 0,0592. W opisie podano symetryczny przedział z przybliżenia normalnego. | Szerokość 0,0784 podziel przez 3,92. SE = 0,0200 na skali różnicy ryzyka, czyli 2 punkty procentowe. To nie SD pojedynczych obserwacji. |
| OPU2 | RD = 0,0200; 90% CI od −0,0129 do 0,0529. Konstrukcja jak w OPU1. | Szerokość 0,0658 podziel przez 3,29, nie przez 3,92. Otrzymasz SE około 0,0200. |
| OPU3 | Podano RR i jego dodatnie granice 95% CI zbudowanego na skali logarytmicznej. | Najpierw oblicz logarytm naturalny obu granic, potem ich różnicę podziel przez 3,92. Wynik to SE dla ln(RR), nie dla surowego RR. |
| OPU4 | Raport opisuje wyłącznie statystyczną istotność jako p < 0,05, bez podania metody i dokładnej wartości. | Nie podstawiaj 0,05 jako dokładnej liczby do odzyskiwania SE. Poszukaj przedziału albo potwierdzonego wyniku analizy. |
| OPU5 | W małej próbie przedział dla różnicy średnich wyznaczono rozkładem t, a opis nie zawiera liczby stopni swobody. | Nie podstawiaj dzielnika normalnego. Sprawdź metodę, parametry i ewentualne dane do obliczenia; niewiadomą oznacz jako brak. |
| OPU6 | Szerokość wykresu opisano jako zakres kwartylowy oszacowań z kilku badań, nie przedział ufności jednego oszacowania. | Nie przeliczaj go na SE używając dzielnika 3,92. Wróć do oszacowania z konkretnego badania i jego danych o precyzji. |

**Praca własna:** [karta OPU (CSV)](media/1_7_karta_odtwarzania_se_z_ci.csv). Sprawdź rachunki OPU1 i OPU2. W OPU4–OPU6 napisz osobno, jakich danych brakuje lub dlaczego podany zakres nie niesie potrzebnej informacji. To ćwiczenie z metodologii odczytu raportu, nie ocena skuteczności, szkód ani rekomendacja żadnej metody.

**Źródło metodyczne:** Higgins JP, Li T, Deeks JJ, editors. Choosing effect measures and computing estimates of effect. In: Higgins JP, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [Rozdział 6, §§6.3.1–6.3.2 i 6.5.2.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="sd-zmiany-pomiary-sparowane"></a>

### 1.7.49.32. Odchylenie standardowe zmiany wymaga informacji o parach

**Cel:** rozróżnić średnią zmianę, odchylenie standardowe pojedynczego pomiaru i odchylenie standardowe indywidualnych zmian. Dla tej samej grupy osób zmierzonych dwukrotnie średnia różnic odpowiada różnicy średnich tych samych osób. Natomiast SD zmiany nie jest różnicą dwóch SD. Dla statystyk obliczonych na tych samych parach można użyć zależności: `SD_zmiany = sqrt(SD_przed² + SD_po² − 2 × r × SD_przed × SD_po)`, gdzie `r` jest korelacją pomiarów przed i po wewnątrz grupy. Jeśli trzeba przyjąć `r` z innego źródła, wynik oznacz jako wartość imputowaną. Zapisz uzasadnienie i sprawdź, czy wniosek zmienia się dla różnych uzasadnionych wartości korelacji.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| SDZ1 | W tej samej grupie z kompletem obu pomiarów SD przed i po wynosi po 10, a korelacja dla par r = 0,50. | SD zmiany wynosi 10. Użyto par tej samej grupy, a nie korelacji między grupami. |
| SDZ2 | Te same SD po 10; przyjęto scenariusze r = 0,00 i r = 0,75, bo rzeczywistej korelacji nie zaraportowano. | Otrzymasz około 14,14 i 7,07. To dwa wyniki zależne od założeń, nie wartości zaobserwowane. |
| SDZ3 | Raport opisuje pomiar początkowy u 80 osób i końcowy u 65. Nie wiadomo, czy początkowe SD dotyczy właśnie tych 65. | Nie łącz obu SD w rachunku dla par. Ustal sposób wyznaczania statystyk i poszukaj podsumowania dla wspólnej próby. |
| SDZ4 | Inne badanie wykorzystało tę samą skalę, ale miało znacznie dłuższy odstęp między pomiarami i inną populację. | Nie przenoś korelacji automatycznie. Jeśli użycie wartości jest uzasadnione, opisz źródło, założenia i analizę wrażliwości. |
| SDZ5 | W dwóch badaniach średnia zmiana wynosi 4 punkty. Jedno nie podaje SD zmiany ani informacji o powiązaniu pomiarów. | Ta sama średnia nie oznacza takiego samego rozrzutu indywidualnych zmian. Odnotuj brak zamiast odejmować SD lub wpisywać zero. |
| SDZ6 | Zmiana założonej korelacji zmienia wniosek syntezy przy niezmienionych średnich. | Powiedz, że wniosek zależy od założenia o korelacji; przedstaw warianty, zamiast eksponować jeden wybrany wynik. |

**Praca własna:** [karta SDZ (CSV)](media/1_7_karta_sd_zmiany.csv). Przelicz SDZ1 i SDZ2. Następnie zapisz, dlaczego wyniku SDZ3 nie wolno obliczyć z tych dwóch kolumn. Dane są fikcyjne; ćwiczenie nie dotyczy bezpieczeństwa ani skuteczności żadnej metody.

**Źródło metodyczne:** Higgins JP, Li T, Deeks JJ, editors. Choosing effect measures and computing estimates of effect. In: Higgins JP, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§§6.5.2.1 i 6.5.2.8](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="laczenie-podgrup-srednia-i-sd"></a>

### 1.7.49.33. Średnia i odchylenie po połączeniu rozłącznych podgrup

**Cel:** odtworzyć podsumowanie surowych wyników jednej grupy na podstawie dwóch rozłącznych części, zamiast uśredniać gotowe średnie i odchylenia. Dla tej samej miary w tym samym czasie dodaj liczebności i policz średnią ważoną liczebnością. Następnie dla każdej podgrupy dodaj dwa składniki sumy kwadratów: `(n − 1) × SD²` za rozrzut wewnątrz podgrupy i `n × (średnia podgrupy − średnia łączna)²` za różnicę średnich. Podziel sumę przez `N − 1` i wybierz dodatni pierwiastek (albo zero przy braku rozrzutu). Zakładamy odchylenia standardowe próby. To SD surowych wyników po połączeniu, nie błąd standardowy ani odchylenie używane wyłącznie do opisu zmienności wewnątrz podgrup.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| LPS1 | W jednym ramieniu są dwie rozłączne podgrupy. Jedna ma n = 10 i średnią 4, druga n = 30 i średnią 8; obie mają SD = 2. | N = 40, średnia = 7; SD po połączeniu wynosi około 2,64. Uwzględnij liczebności i oddalenie średnich obu grup od średniej łącznej. |
| LPS2 | Zestawiono surowe średnie 4 i 8, pominięto liczebności, wpisano średnią 6. | Średnia o równych wagach nie zastępuje średniej osób w obu podgrupach. Najpierw ustal liczebność dla tego wyniku. |
| LPS3 | Raport podaje jedną tabelę po 4 tygodniach, drugą po 8 tygodniach. Obie dotyczą tych samych osób. | Nie sumuj liczebności ani nie łącz rozrzutów jak dla dwóch niezależnych podgrup. To powtórne obserwacje, nie dodatkowi uczestnicy. |
| LPS4 | Do połączenia zaproponowano wyniki w skali 0–10 i w innej skali 0–100 bez zweryfikowanego odwzorowania. | Nie uśredniaj surowych wartości. Ustal ten sam konstrukt, miarę, jednostkę, kierunek i punkt czasowy. |
| LPS5 | W badaniu trójramiennym dwa rozłączne ramiona pasują do jednej kategorii interwencji z protokołu, a trzecie jest wspólnym komparatorem. | Jeśli łączenie odpowiada pytaniu, udokumentuj połączone ramię i nie licz tego samego komparatora dwukrotnie w tej samej syntezie. |
| LPS6 | Dla jednej podgrupy podano średnią i liczebność, lecz nie SD; w tabeli jest odrębna kolumna SE dotycząca różnicy między całymi ramionami. | Nie używaj SE różnicy jako SD podgrupy. Jeżeli nie da się odzyskać potrzebnej informacji, zaznacz brak SD po połączeniu zamiast wpisywać zero. |

**Praca własna:** [karta LPS (CSV)](media/1_7_karta_laczenia_podgrup.csv). W LPS1 sprawdź, że suma kwadratów wewnątrz podgrup to 152, składnik różnic między średnimi to 120, a mianownik to 39. Dla LPS3 i LPS5 wskaż, w którym miejscu mogłoby dojść do podwójnego policzenia tych samych osób. Dane są fikcyjne. Wniosek nie dotyczy skuteczności ani bezpieczeństwa żadnej metody.

**Źródło metodyczne:** Higgins JP, Li T, Deeks JJ, editors. Choosing effect measures and computing estimates of effect. In: Higgins JP, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.5.2.10, tabela 6.5.a](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="brakujace-sd-a-miara-efektu"></a>

### 1.7.49.34. Brak odchylenia standardowego: co zmienia przyjęte założenie?

**Cel:** odróżnić odzyskanie brakującej liczby z danych o tym samym wyniku od imputacji opartej na zewnętrznym założeniu. Najpierw poszukaj informacji w raporcie i materiałach uzupełniających albo wyjaśnienia od autorów. Jeżeli SD pozostaje niedostępne, [Cochrane, §6.5.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) opisuje ostrożne postępowanie, gdy braki dotyczą niewielkiej części badań i danych. Przy większości badań bez SD rozważ inne podsumowanie, zamiast wypełniać te pola automatycznie. W prostym porównaniu niezależnych średnich większe SD zwiększa błąd standardowy różnicy i zmniejsza jej wagę przy ważeniu odwrotnością wariancji. Przy standaryzowanej różnicy średnich SD wpływa też na mianownik miary efektu. Wynik zmieniający się wraz z założeniem należy tak opisać.

| ID | Fikcyjna sytuacja | Klucz |
|---|---|---|
| BSD1 | W dwóch niezależnych ramionach jest po 25 osób. Różnica średnich to 2 punkty. Rozważono przykładowe SD po 2 lub po 4 punkty w obu ramionach. | Różnica średnich pozostaje równa 2. Błąd standardowy wynosi około 0,57 albo 1,13; większe SD zmniejsza wagę w analizie z odwrotnością wariancji. |
| BSD2 | W tych samych fikcyjnych danych różnicę 2 punkty dzieli się przez wspólne SD 2 albo 4, bez korekty małej próby. | Prosty wynik standaryzowany wynosi 1 albo 0,5. Tutaj wyższe SD zmienia również oszacowanie efektu, a nie tylko jego precyzję. |
| BSD3 | Brak SD tylko dla jednego z kilkunastu małych badań; jest potencjalnie podobne źródło danych z tą samą skalą i czasem pomiaru. | Sprawdź możliwość odzyskania SD z raportu lub od autorów. Jeśli porównywalne źródło jest uzasadnione, oznacz podstawienie i pokaż analizę wrażliwości. |
| BSD4 | W większości badań nie raportowano SD. Zespół chce wstawić do wszystkich jedną liczbę, by uzyskać wynik łączny. | Cochrane odradza imputację w takiej sytuacji. Rozważ opis wyników i braków zamiast wymuszać syntezę ilościową. |
| BSD5 | Przy zmianie założonego SD oszacowanie łączne lub jego interpretacja wyraźnie się zmienia. | Pokaż zakres wariantów i opisz zależność wniosku od założenia. Nie wybieraj po fakcie jednego wariantu tylko dlatego, że wspiera oczekiwanie. |
| BSD6 | W tabeli nie odróżniono SD odczytanego z raportu od SD przejętego z innego badania. | Dodaj oznaczenie źródła, wyniku, skali, czasu i założenia. Nie przedstawiaj imputowanych danych jako zmierzonych. |

**Praca własna:** [karta BSD (CSV)](media/1_7_karta_brakujacego_sd.csv). W BSD1 użyj pierwiastka z sumy `SD₁²/n₁ + SD₂²/n₂`; w BSD2 oblicz prosty iloraz bez korekty małej próby, nie utożsamiając go z każdą implementacją SMD. Zapisz osobno zmianę miary efektu i zmianę precyzji. To fikcyjna demonstracja metodologiczna, nie ocena korzyści ani szkód żadnej metody.

**Źródło metodyczne:** Higgins JP, Li T, Deeks JJ, editors. Choosing effect measures and computing estimates of effect. In: Higgins JP, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.5.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="md-smd-wynik-koncowy-a-zmiana"></a>

### 1.7.49.35. Wynik końcowy i zmiana od początku: kiedy nie wolno mieszać mianowników?

**Cel:** dobrać miarę efektu do tego, co odczytano z raportu. W badaniach randomizowanych [Cochrane, §10.5.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10) dopuszcza co do zasady łączenie różnicy średnich (MD) wartości końcowych z MD zmian w tej samej jednostce, o ile badania odpowiadają na porównywalne pytanie. Przed łączeniem sprawdź wynik, czas, kierunek i miarę niepewności. Nie przenoś tej reguły automatycznie na standaryzowaną różnicę średnich (SMD): zróżnicowanie między osobami w punkcie czasu to nie zróżnicowanie indywidualnych zmian. Jeżeli badanie podaje średnią zmianę, potrzebna jest miara zmienności właściwa tej zmianie, nie podmieniona bez uzasadnienia wartość z końca badania.

| Karta | Fikcyjna sytuacja | Klucz |
|---|---|---|
| WKZ1 | Fikcyjne badanie A raportuje średnie po 8 tygodniach: 14 i 12 punktów. B raportuje średnie zmiany po 8 tygodniach: 4 i 2 punkty. Ta sama skala, kierunek i pytanie. | Obie MD wynoszą +2 punkty. Przy porównywalnych badaniach oba rodzaje danych mogą wejść do metaanalizy MD, z własnymi SD i liczebnościami. |
| WKZ2 | W obu badaniach MD wynosi 2, ale łączne SD wyniku końcowego to 4, a SD zmiany to 2. | Proste ilorazy wynoszą 0,50 i 1,00. To różne mianowniki; nie łącz standardowo takich SMD tylko dlatego, że oba wyniki są bez jednostki. |
| WKZ3 | Raport opisuje zmianę jako początek minus koniec, choć protokół przeglądu używa końca minus początek. | Ujednolić znak średniej zmiany przed syntezą. Sama zmiana znaku nie zmienia SD; sprawdź też kolejność porównywanych grup. |
| WKZ4 | W tabeli opisano średnią zmianę, lecz podano tylko SD wartości końcowej. Analityk chce połączyć te pola w jednej parze danych. | Nie podstawiaj SD wartości końcowej do średniej zmiany. Odszukaj właściwą miarę niepewności lub zapisz, czego brakuje. |
| WKZ5 | W jednym badaniu oba wyniki są dostępne dla tych samych uczestników. Zespół chce wprowadzić oba jako osobne badania. | Nie licz tej samej próby dwukrotnie. Zastosuj ustaloną wcześniej regułę wyboru; drugą wersję wykorzystaj ewentualnie w analizie wrażliwości. |
| WKZ6 | Raport podaje różnicę średnich skorygowaną o wynik wyjściowy wraz z jej błędem standardowym, lecz nie podaje średnich i SD dla ramion. | Zachowaj to jako skorygowane oszacowanie. Przy zgodnym pytaniu można rozważyć ogólną metodę odwrotnej wariancji, bez tworzenia fikcyjnych danych dla ramion. |

**Praca własna:** [karta WKZ (CSV)](media/1_7_karta_wyniku_koncowego_i_zmiany.csv). W WKZ2 porównaj proste ilorazy dla obu typów SD bez poprawki małej próby; nie traktuj ich jako pełnych analiz SMD. W WKZ3 pokaż, jak zmienia się zapis wartości `−3` przy odwróceniu kierunku, a w WKZ5 wybierz regułę przed obejrzeniem oszacowań. To demonstracja na fikcyjnych danych, nie ocena żadnej terapii.

**Źródło metodyczne:** Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA. Analysing data and undertaking meta-analyses. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§10.5.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10). Odczyt 9 XII 2026.

<a id="klastry-efektywna-proba-i-se"></a>

### 1.7.49.36. Dane klastrowe w metaanalizie: liczebność efektywna albo korekta błędu

**Cel:** rozpoznać, kiedy skorygowano precyzję wyniku z badania z randomizacją grup. Najpierw szukaj oszacowania i błędu standardowego z poprawnej analizy uwzględniającej klastry. Przy jego braku [Cochrane, §23.1.4–23.1.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) przedstawia metody przybliżone: użycie liczebności efektywnej albo zwiększenie błędu standardowego z analizy, która pominęła klastrowanie. Przy równych klastrach w ćwiczeniu używamy `DE = 1 + (M − 1) × ICC`, gdzie M to wielkość klastra, a ICC oznacza korelację wewnątrzklastrową. W drugim podejściu mnożymy błąd standardowy przez pierwiastek z DE. To dwa sposoby uwzględniania tego samego problemu, nie dwa kroki do zastosowania razem.

| Karta | Fikcyjna sytuacja | Klucz |
|---|---|---|
| EPK1 | Fikcyjna grupa liczy 210 osób. Klastry mają po 21 osób, a założone ICC to 0,05. | Efekt planu DE = 2; przybliżona liczebność efektywna = 105. W badaniu nadal uczestniczyło 210 osób. |
| EPK2 | Po 210 osób w dwóch grupach, z odpowiednio 42 i 84 zdarzeniami. Dla obu grup DE = 2. | Dla wyniku dwudzielnego dziel obie liczby: 21/105 i 42/105. Odsetki pozostają 20% i 40%, a ich iloraz 0,5; zmienia się informacja o precyzji. |
| EPK3 | Błąd standardowy 0,10 z analizy nieuwzględniającej klastrów; DE wynosi 2. | W wariancie korekty błędu standardowego otrzymasz około 0,141. Nie modyfikuj jednocześnie liczebności w tej samej analizie. |
| EPK4 | Raport podaje oszacowanie efektu wraz z błędem standardowym z modelu uwzględniającego klastry. | Zweryfikuj opis metody. Nie stosuj ponownie efektu planu, jeśli analiza już właściwie go uwzględnia. |
| EPK5 | Brakuje ICC. W dwóch scenariuszach wrażliwości porównano ICC 0,02 i 0,10 przy M = 21. | Efekt planu wynosi odpowiednio 1,4 i 3, a liczebność efektywna dla 210 osób około 150 i 70. Zapisz podstawę scenariuszy, nie przedstawiaj ich jako pomiaru. |
| EPK6 | Klastry są silnie zróżnicowane pod względem wielkości; raport pokazuje tylko średnią. | Przybliżenie z prostą średnią nie rozstrzyga wiarygodności syntezy. Poszukaj właściwie skorygowanego oszacowania lub wsparcia statystycznego. |

**Praca własna:** [karta EPK (CSV)](media/1_7_karta_efektywnej_proby_klastrowej.csv). W EPK2 porównaj odsetki przed i po korekcie, a w EPK5 wskaż, która liczba opisuje uczestników rzeczywistych, a która przybliżoną ilość informacji. Założenia i liczby są fikcyjne. Materiał nie ocenia skuteczności ani bezpieczeństwa żadnej metody.

**Źródło metodyczne:** Cochrane Handbook for Systematic Reviews of Interventions. Chapter 23: Including variants on randomized trials. Version 6.5. Cochrane; 2024. [§23.1.4–23.1.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23). Odczyt 9 XII 2026.

<a id="analiza-sparowana-ab-ba-w-syntezie"></a>

### 1.7.49.37. Badanie krzyżowe w metaanalizie: wynik i precyzja na podstawie par

**Cel:** sprawdzić, czy precyzję oszacowano dla właściwej jednostki analizy. W prostym dwusekwencyjnym badaniu krzyżowym, jeżeli wpływ okresu i przeniesienie efektu nie stanowią problemu, można analizować różnice wyników E − C u tych samych osób. [Cochrane, §23.2.4–23.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) opisuje planowaną z góry analizę pierwszego okresu, analizę par oraz możliwości odtworzenia danych. Użycie samego pierwszego okresu wymaga uzasadnienia i może utracić dużo informacji. Wybór okresu po obejrzeniu wyników testu przeniesienia nie daje takiej samej ochrony przed błędem jak plan zapisany wcześniej.

| Karta | Fikcyjna sytuacja | Klucz |
|---|---|---|
| ASB1 | 16 osób dostarczyło po dwa pomiary. Średnia różnica E minus C wynosi 3, a SD różnic 8. | Błąd standardowy sparowanej różnicy to 8/√16 = 2. Użyj 16 par, nie 32 niezależnych osób. |
| ASB2 | Autor podaje średnią i SD oddzielnie dla E i C, bez SD różnic, korelacji ani danych indywidualnych. | Z samych dwóch SD nie odtworzysz dokładnej precyzji różnicy sparowanej. Poszukaj wyniku analizy sparowanej. |
| ASB3 | Raport podaje średnią różnicę i przedział ufności z analizy sparowanej, ale brak tabeli surowych wyników. | Brak surowej tabeli nie przesądza o braku użytecznych danych. Sprawdź sposób wyznaczenia przedziału i liczbę par. |
| ASB4 | Pierwszy okres wybrano dopiero po uzyskaniu istotnego testu przeniesienia. | To wybór zależny od danych, obarczony ryzykiem błędu. Nie przedstawiaj go jako decyzji ustalonej w protokole. |
| ASB5 | Protokół przeglądu z góry ogranicza analizę do pierwszego okresu, uzasadniając nieodwracalność efektu. | Pierwszy okres przypomina porównanie równoległe. Zapisz uzasadnienie, utratę informacji oraz sprawdź, czy takie dane raportowano wybiórczo. |
| ASB6 | W obu sekwencjach wyniki okresu drugiego są wyższe, niezależnie od interwencji. | To wzorzec zgodny z wpływem okresu, lecz nie rozstrzyga mechanizmu. Nie stosuj uproszczonego rachunku bez sprawdzenia założeń. |

**Praca własna:** [karta ASB (CSV)](media/1_7_karta_analizy_sparowanej_ab_ba.csv). Dla ASB1 zapisz miarę efektu (3) i jej błąd standardowy (2) w oddzielnych polach. W ASB2 oznacz brak niezbędnej informacji, zamiast liczyć dwa pomiary jednej osoby jak dwie niezależne osoby. Przy analizie przybliżonej opisz założenia i sprawdź jej wrażliwość. Materiał dotyczy fikcyjnych danych i nie jest zaleceniem zmiany ani odstawienia leczenia.

**Źródło metodyczne:** Cochrane Handbook for Systematic Reviews of Interventions. Chapter 23: Including variants on randomized trials. Version 6.5.1. Cochrane. [§23.2.4–23.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23). Odczyt 9 XII 2026.

<a id="smd-mianownik-badanie-krzyzowe"></a>

### 1.7.49.38. Standaryzacja w badaniu krzyżowym: SD pomiarów a SD różnic

**Cel:** sprawdzić, jaki mianownik użyto i na co wpływa założona korelacja. W [Cochrane, §23.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) preferowana standaryzowana różnica średnich (SMD) używa rozproszenia pomiarów, a nie odchyleń standardowych różnic tych samych osób. Gdy średnią różnicę w oryginalnej skali (MD) i rozproszenie pomiarów odczytano bezpośrednio, korelacja w parze wpływa na oszacowanie precyzji, nie na odczytaną MD. W alternatywnym sposobie odtwarzania SMD z MD i jej błędu standardowego założona korelacja może wpływać także na wielkość efektu. Dlatego zapisuj sposób obliczenia obok wartości, sprawdzaj wiarygodne scenariusze i odróżniaj dane zmierzone od imputowanych.

| Karta | Fikcyjna sytuacja | Klucz |
|---|---|---|
| SBK1 | Średnia różnica E − C wynosi 4 punkty. Połączone SD pomiarów wynosi 8 punktów; SD różnic sparowanych wynosi 5 punktów. | Surowa standaryzacja względem pomiarów to 4/8 = 0,50. Dzielenie przez SD różnic daje 0,80 i odpowiada innej standaryzacji. |
| SBK2 | Dwie analizy MD mają tę samą różnicę 4 punkty i te same dane brzegowe. Zmienia się tylko założona korelacja w parze. | W tych warunkach MD nadal wynosi 4; zmienić się może błąd standardowy i waga wyniku. |
| SBK3 | Analityk przyjął korelację z zewnętrznego badania, choć różniły się momenty pomiaru. | Dokumentuj źródło, podobieństwa i ograniczenia. Rozważ zakres wiarygodnych założeń i sprawdź wpływ na wynik syntezy. |
| SBK4 | W alternatywnej metodzie autorzy odtwarzają SMD z MD i błędu standardowego, używając założonej korelacji. | Sprawdź, czy korelacja zmienia samą wartość SMD, a nie tylko jej precyzję. Nie przedstawiaj wyniku jako bezpośrednio odczytanego z raportu. |
| SBK5 | W tabeli opisano wyłącznie miarę standaryzowaną obliczoną przez SD różnic. Brakuje SD pomiarów i parametrów potrzebnych do odtworzenia porównywalnego SMD. | Oznacz brak potrzebnych danych. Nie łącz obu typów standaryzacji pod wspólną nazwą tylko dlatego, że są bez jednostek. |
| SBK6 | Analiza wrażliwości po zmianie korelacji modyfikuje szerokość przedziału i wniosek o precyzji. | Raportuj wniosek jako zależny od założenia i zaznacz, że korelacji nie zmierzono bezpośrednio. |

**Praca własna:** [karta SBK (CSV)](media/1_7_karta_smd_w_badaniu_krzyzowym.csv). W SBK1 wykonaj oba ilorazy i podpisz ich mianowniki. To uproszczona demonstracja bez korekty małopróbkowej; nie zastępuje obliczeń metaanalizy. W SBK4 wskaż, w którym kroku korelacja jest założeniem. Przykłady nie oceniają skuteczności ani bezpieczeństwa żadnej metody.

**Źródło metodyczne:** Cochrane Handbook for Systematic Reviews of Interventions. Chapter 23: Including variants on randomized trials. Version 6.5.1. Cochrane. [§23.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23). Odczyt 9 XII 2026.

<a id="odtwarzanie-korelacji-ab-ba"></a>

### 1.7.49.39. Odtwarzanie korelacji z kompletnych par w badaniu AB/BA

**Cel:** rozpoznać, kiedy trzy odchylenia standardowe pozwalają obliczyć korelację, a kiedy potrzebne są inne dane lub jawne założenie.

Dla wyników E i C tych samych uczestników rozpisz wariancję różnicy: `SD(E − C)² = SD(E)² + SD(C)² − 2 × r × SD(E) × SD(C)`. Jeśli oba SD pomiarów są dodatnie, można odtworzyć `r = [SD(E)² + SD(C)² − SD(E − C)²] / [2 × SD(E) × SD(C)]`. Sprawdź, czy trzy SD dotyczą tych samych kompletnych par, tej samej miary i zgodnych jednostek. Sama zgodność liczebności nie dowodzi, że osoby są te same. W przybliżeniu dla badania AB/BA opartym na zbiorczych wynikach Cochrane zakłada też, że średnia i SD danej interwencji są takie same niezależnie od okresu jej podania. Wyliczenie korelacji nie usuwa efektu okresu ani efektu przeniesienia.

| Zapis | Jak go traktować |
| --- | --- |
| Korelacja odtworzona z danych własnego badania | Oszacowanie dla określonej miary i grupy kompletnych par. |
| Korelacja przeniesiona z innego badania | Założenie w badaniu docelowym, nawet jeżeli pochodzi z rzeczywistych danych. |
| Korelacja przyjęta bez danych sparowanych | Założenie wymagające uzasadnienia i analizy wrażliwości. |
| Wynik spoza przedziału od −1 do 1 | Sygnał do sprawdzenia danych i precyzji raportu, nie gotowa wartość do imputacji. |

**Ćwiczenia (dane fikcyjne):**

| ID | Sytuacja | Klucz |
| --- | --- | --- |
| OKP1 | SD wyników E i C wynoszą 5 i 4, a SD różnic E − C wynosi 3. Wszystkie dane odnoszą się do tych samych kompletnych par. | Korelacja wynosi (25 + 16 − 9)/40 = 0,80. To oszacowanie dla tych par, nie pomiar w innym badaniu. |
| OKP2 | SD E obejmuje 22 osoby, SD C 20 osób, a SD różnic 18 kompletnych par. | Nie podstawiaj do wzoru wartości z różnych zbiorów. Poproś o trzy SD dla tych samych par. |
| OKP3 | Wszystkie trzy SD opisano jako sparowane: 2, 2 i 5. | Wynik −2,125 nie jest dopuszczalną korelacją. Sprawdź jednostkę, zakres danych i zapis liczb; nie obcinaj wyniku do −1. |
| OKP4 | SD pomiarów pochodzą z połączonych okresów, lecz opis wskazuje na systematyczną zmianę po przejściu do drugiego okresu. | Nie zakładaj przenoszalności przybliżenia. Sprawdź dane według okresu i sekwencji lub skonsultuj model. |
| OKP5 | Dwa porównywalne badania pozwalają oszacować korelacje 0,20 i 0,80, a trzecie nie podaje SD różnic. | Podaj oba źródła i uzasadnij wiarygodny zakres do sprawdzenia. Rozbieżność przemawia przeciw bezrefleksyjnemu przyjęciu jednej liczby. |
| OKP6 | Po zmianie korelacji przyjętej do imputacji z 0,20 na 0,80 wniosek syntezy zależy od wybranej wartości. | Pokaż oba wyniki i opisz zależność wniosku od założenia. Nie wybieraj po fakcie korzystniejszego wariantu. |

[Karta OKP (CSV)](media/1_7_karta_odtwarzania_korelacji_ab_ba.csv). To ćwiczenie z metodologii, nie wskazanie skuteczności ani zalecenie dotyczące interwencji.

1. Higgins JPT, Eldridge S, Li T. Including variants on randomized trials. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5.1. Cochrane. [§23.2.7.3 i tabela 23.2.b](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23). Odczyt 9 XII 2026.

<a id="jednostka-analizy-miejsca"></a>

### 1.7.49.40. Kilka miejsc pomiaru u jednej osoby: grupowanie czy parowanie?

**Cel:** rozdzielić jednostkę losowania, jednostkę pomiaru i jednostkę analizy oraz sprawdzić, czy wynik odpowiada pytaniu przeglądu.

| Schemat przydziału | Co trzeba zachować w analizie |
| --- | --- |
| Jedno przypisanie dla osoby; to samo przypisanie we wszystkich badanych miejscach | Obserwacje z różnych miejsc tej samej osoby tworzą grupę. Pominięcie dodatniej zależności może zawęzić przedział i zawyżyć wagę badania. |
| Różne przypisania w miejscach tej samej osoby | Wyniki są sparowane przez uczestnika. W prostym porównaniu przy dodatniej zależności zignorowanie par może poszerzyć przedział i zaniżyć wagę badania. |

Nie rozstrzygaj projektu na podstawie samego słowa „miejsce” lub liczby w tabeli. Do arkusza ekstrakcji wpisz sposób przydziału, liczbę osób i miejsc, definicję wyniku oraz sposób obliczenia niepewności. Uwzględnienie zależności nie zamienia wyniku na poziomie miejsca w wynik na poziomie osoby.

| ID | Sytuacja fikcyjna | Klucz |
| --- | --- | --- |
| JAM1 | Losowano 48 osób. Oboje oczu każdej osoby otrzymało to samo przypisanie; raport liczy 96 obserwacji. | Zapisz 48 osób i 96 obserwacji oddzielnie. Oczu jednej osoby nie traktuj jako niezależnych jednostek. |
| JAM2 | U każdej z 30 osób losowano, która strona jamy ustnej otrzyma wariant A, a która B. | Porównanie odbywa się w obrębie osoby. Sprawdź sposób uwzględnienia par; nie wpisuj 30 + 30 niezależnych osób. |
| JAM3 | Tabela podaje wyłącznie wyniki dla 60 miejsc po stronie A i 60 po stronie B. Nie opisuje losowania. | Liczba miejsc nie pozwala ustalić schematu. Sprawdź protokół lub poproś o opis przydziału i powiązań. |
| JAM4 | Przy jednakowym przypisaniu obu oczu model uwzględnia grupowanie w obrębie osoby i podaje oszacowanie oraz SE. | Jeśli miara odpowiada pytaniu przeglądu, rozważ użycie zweryfikowanego oszacowania i SE. Nie koryguj grupowania ponownie. |
| JAM5 | W 36-osobowym badaniu porównywano dwie strony ciała, ale u sześciu osób brakuje pomiaru jednej strony. | Zostało 30 kompletnych par. Sprawdź sposób analizy braków; 66 dostępnych pomiarów nie daje 66 niezależnych osób. |
| JAM6 | Raport opisuje efekt przypisania wariantu na wynik pojedynczego miejsca; przegląd dotyczy osób z co najmniej jednym zdarzeniem. | To różne wyniki. Bez odpowiednich danych na poziomie osoby nie zamieniaj jednego na drugi przez podmianę mianownika. |

**Praca własna:** [karta JAM (CSV)](media/1_7_karta_jednostki_analizy_miejsca.csv). Dla JAM1 i JAM2 odnotuj osobno jednostkę przydziału i pomiaru. W JAM3 opisz brak informacji zamiast przypisywać schemat domyślnie. Ćwiczenie nie dotyczy wyboru interwencji.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5.1. Cochrane. [§6.2.1, §6.2.7–8 i §6.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="wiele-terminow-obserwacji"></a>

### 1.7.49.41. Kilka terminów obserwacji to nie kilka niezależnych badań

W standardowej metaanalizie nie umieszczaj kilku wyników z różnych terminów tego samego badania w jednym porównaniu tak, jakby pochodziły od niezależnych uczestników. Cochrane opisuje m.in. planowanie osobnych analiz według przedziałów czasu, wybór jednego istotnego punktu oraz analizę całej obserwacji na odpowiednich danych. Wybór najdłuższej dostępnej obserwacji może wprowadzić nieporównywalność, jeśli w różnych badaniach „najdłuższa” oznacza inny okres.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| WTO1 | 120 uczestników oceniono po 6 tygodniach i znów po 6 miesiącach. Oba wyniki wpisano w jednym wykresie w dwóch niezależnych wierszach. | To nie są dwa niezależne badania ani 240 osób. Zastosuj oddzielne zaplanowane okna albo metodę, która uwzględnia zależność. |
| WTO2 | W protokole zaplanowano osobne analizy w oknach 4–8 i 20–28 tygodni; jedno badanie ma wynik w obu oknach. | Może wnieść dane do obu osobnych analiz. Nie opisuj jednak obu oszacowań jako niezależnych dowodów na wzrost efektu w czasie. |
| WTO3 | Najpóźniejszy wynik w jednym badaniu jest po 8 tygodniach, w drugim po 2 latach. | Słowo «najpóźniejszy» nie zapewnia porównywalności czasu. Zapisz rzeczywiste okresy i oceń ich zgodność z pytaniem. |
| WTO4 | Plan wskazał 12 tygodni, ale do wykresu wybrano 4 tygodnie, bo wynik wyglądał korzystniej. | Nie przedstawiaj wyboru jako zaplanowanego. Oznacz odchylenie i ryzyko wybiórczego raportowania. |
| WTO5 | Raport nie zawiera tabeli dla 12 tygodni, ale podaje oszacowanie czasu do pierwszego zdarzenia z całej obserwacji. | To odmienny wynik. Sprawdź zgodność z pytaniem przeglądu, nie wpisuj go w miejsce ryzyka w 12. tygodniu. |
| WTO6 | Dwa artykuły tego samego badania podają odpowiednio wyniki z 3 i 12 miesięcy. | Zachowaj jeden identyfikator badania i dwa terminy. Nie licz każdego raportu jako odrębnego badania. |

**Praca własna:** [karta WTO (CSV)](media/1_7_karta_terminow_obserwacji.csv). Zapisz jednostkę, moment obserwacji oraz to, czego nie da się ustalić ze zbiorczej tabeli. Materiał nie jest oceną żadnej interwencji ani zaleceniem.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.2.4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="proby-w-obrebie-osoby"></a>

### 1.7.49.42. Wielokrotne próby: jednostka przydziału a jednostka obserwacji

Jeżeli losowano osoby, wiele prób tej samej osoby nie tworzy wielu niezależnie wylosowanych jednostek. Rozróżnij odsetek udanych prób od odsetka osób z co najmniej jedną udaną próbą. Dla analizy prób trzeba sprawdzić, czy uwzględniono ich grupowanie w osobach i czy liczba prób lub sposób ich kończenia zależy od wyników. Prosta zamiana mianownika nie przelicza jednej miary na drugą.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| WPR1 | W grupie wylosowano 20 osób. Każda mogła wykonać do trzech prób; odnotowano 48 prób. | Zapisz 20 jako liczbę osób, 48 jako liczbę prób. Nie buduj przedziału jak dla 48 niezależnych uczestników. |
| WPR2 | W 48 próbach odnotowano 12 sukcesów. Wykonało je 7 z 20 osób. | Na poziomie prób to 12/48 = 25%, na poziomie osób 7/20 = 35%. To różne pytania, a nie dwie wersje tego samego wyniku. |
| WPR3 | Po pierwszym sukcesie kolejna próba nie jest wykonywana; część osób przerywa także z innych przyczyn. | Sprawdź, co decyduje o liczbie prób. Proporcja wśród prób nie odpowiada wprost wynikowi wśród wszystkich przydzielonych osób. |
| WPR4 | Raport podaje jedynie łączną liczbę sukcesów i prób, bez przypisania prób do osób. | Nie odtwarzaj liczby osób z sukcesem z samych sum. Poszukaj wyniku na poziomie osoby albo adekwatnej analizy grupowania. |
| WPR5 | Raport podaje oszacowanie dla prób wraz z błędem standardowym z modelu uwzględniającego osobę. | Zweryfikuj definicję wyniku i model. Nie traktuj prób jako niezależnych ani nie koryguj automatycznie kolejny raz. |
| WPR6 | Niektóre osoby wylosowano, ale nie rozpoczęły żadnej próby. Autor nie opisuje ich w tabeli sukcesów. | Odróżnij brak obserwacji od zaobserwowanego braku sukcesu. Sprawdź, jak autorzy zdefiniowali populację analizy i postąpili z brakami. |

**Praca własna:** [karta WPR (CSV)](media/1_7_karta_wielokrotnych_prob.csv). Zapisz jednostkę, moment obserwacji oraz to, czego nie da się ustalić ze zbiorczej tabeli. Materiał nie jest oceną żadnej interwencji ani zaleceniem.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.2.1 i 6.2.6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="wynik-warunkowy-po-przydziale"></a>

### 1.7.49.43. Wynik mierzony po zdarzeniu pośrednim: kto trafia do mianownika?

Niektóre wyniki mają sens dopiero po zdarzeniu pośrednim, np. czas samodzielnego ukończenia drugiego etapu istnieje tylko u osób, które na ten etap weszły. Jeśli wejście następuje po losowaniu, przydział może zmienić zarówno liczebność, jak i skład podzbiorów. Samo losowanie całej próby nie czyni więc porównania uczestników drugiego etapu porównaniem randomizowanym. Rozróżnij opis podzbioru od osobnego, dokładnie zdefiniowanego wyniku dla wszystkich wylosowanych.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| WZW1 | W obu ramionach po 100 osób; do drugiego etapu przeszło 60 i 30. | Zapisz oddzielnie przydzielonych i zakwalifikowanych. Różne podzbiory powstały po losowaniu. |
| WZW2 | Drugi etap ukończyło 30 z 60 i 18 z 30 osób, które do niego weszły. | Warunkowe odsetki to 50% i 60%; ukończenie całej ścieżki to 30/100 i 18/100 przy znanych losach wszystkich. Jeden wynik nie poprawia drugiego; opisują inne pytania. |
| WZW3 | Po obu stronach do etapu drugiego weszło po 40 osób. | Jednakowa liczebność nie dowodzi jednakowego składu ani zachowania porównywalności po selekcji. |
| WZW4 | W protokole zapowiedziano analizę czasu tylko wśród osób, które weszły do etapu drugiego. | Zapowiedź ogranicza dowolność raportowania, ale nie usuwa selekcji po losowaniu. Opisz adresatów wyniku. |
| WZW5 | W drugim ramieniu żadna osoba nie weszła do drugiego etapu ze 100. | Warunkowy odsetek ukończenia to brak wartości, nie 0%. Przy pełnej obserwacji odsetek ukończenia całej ścieżki wynosi 0/100. |
| WZW6 | W raporcie pozostawiono niewyjaśnione losy 8 wylosowanych osób. | Nie utożsamiaj nieznanego przebiegu z brakiem ukończenia. Poproś o przepływ uczestników i sposób postępowania z brakami. |

**Praca własna:** [karta WZW (CSV)](media/1_7_karta_wyniku_warunkowego.csv). Wypisz osobno liczbę wylosowanych, populację wyniku oraz powód, dla którego obserwacja jest nieobecna. To przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.9](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="wynik-niezdefiniowany-a-brak-danych"></a>

### 1.7.49.44. Wynik niezdefiniowany nie jest wynikiem równym zero

Rozdziel wynik możliwy do określenia, lecz nieodnotowany, od wyniku, którego po określonym zdarzeniu nie da się zdefiniować. Przykładowo niezmierzony wynik sprawności u żyjącej osoby to inna sytuacja niż brak możliwości określenia sprawności w tym samym terminie po śmierci. Wpisanie zera nie jest neutralnym uzupełnieniem. Wynik złożony lub uporządkowanie stanów może odpowiedzieć na inne pytanie, ale wymaga jawnej definicji, uzasadnienia i pokazania składowych.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| NWM1 | W tygodniu 12. żyjąca uczestniczka nie odpowiedziała na ankietę. | Sprawność jest co do zasady określona; pomiaru brakuje. Opisz brak osobno, nie nadając zera. |
| NWM2 | Uczestnik zmarł w tygodniu 8.; pomiar sprawności przewidziano na tydzień 12. | Nie ma wyniku tej skali w tygodniu 12. pod zwykłą definicją. Zero oznaczałoby narzuconą wartość, nie obserwację. |
| NWM3 | Średnia sprawność osób żyjących to 72 i 68; do terminu zmarło 19 i 5 osób. | Zapisz średnie i zgony osobno. Na podstawie samych średnich ocalałych nie wnioskuj o efekcie przydziału dla całej próby. |
| NWM4 | Raport definiuje wynik „zgon do tygodnia 12. lub niesamodzielność w tygodniu 12.”, z pełną obserwacją. | Ustal pierwszy warunek i oceń drugi u osób żyjących. Zdarzenie złożone licz raz na osobę; przedstaw także każdą składową i jej mianownik. |
| NWM5 | Raport podaje jedynie wynik złożony bez definicji niesamodzielności ani oddzielnych liczb. | Nie rekonstruuj składowych z jednej proporcji. Poszukaj definicji, reguł analizy i tabeli składowych. |
| NWM6 | Zespół po odczytaniu wyników zdecydował, że zgon zajmie najgorszą kategorię. | Taka reguła zmienia pytanie; nie nazywaj jej zwykłą imputacją ani analizą zaplanowaną z góry. Zapisz moment zmiany i traktuj wynik jako dodatkowy. |

**Praca własna:** [karta NWM (CSV)](media/1_7_karta_wyniku_niezdefiniowanego.csv). Wypisz osobno liczbę wylosowanych, populację wyniku oraz powód, dla którego obserwacja jest nieobecna. To przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.9](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="prog-wyniku-porzadkowego"></a>

### 1.7.49.45. Dwa progi tej samej skali odpowiadają na różne pytania

Wynik ma trzy uporządkowane poziomy: dobry, pośredni, słaby. Przy pełnej obserwacji w ramieniu A jest 30, 60 i 10 osób, a w B 40, 30 i 30. Próg „tylko dobry” daje różnicę A minus B równą −10 punktów procentowych; próg „co najmniej pośredni” daje +20. Zmiana znaku nie jest błędem rachunkowym: zmienia się definicja zdarzenia. Wybierz uzasadniony próg przed odczytem wyników i zachowaj pełny rozkład.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| PPO1 | Za sukces uznano tylko dobry wynik. | 30/100 wobec 40/100: −10 punktów procentowych dla A minus B. |
| PPO2 | Za sukces uznano wynik dobry lub pośredni. | 90/100 wobec 70/100: +20 punktów procentowych dla A minus B. |
| PPO3 | Czytelnik twierdzi, że jeden z dwóch wyników musi być błędny, bo mają różne znaki. | Sprawdź definicję sukcesu; oba rachunki są zgodne z tymi samymi danymi. |
| PPO4 | Autor zobaczył wyniki i w artykule podał tylko korzystniejszy próg. | Zapisz, że wybór nastąpił po odczycie danych; poszukaj protokołu i pełnej tabeli. |
| PPO5 | Dwa badania raportują odpowiednio tylko próg dobry i tylko próg co najmniej pośredni. | Nie porównuj tych odsetków jako tego samego wyniku. Poszukaj liczebności kategorii i uzgodnij wspólną definicję. |
| PPO6 | Raport podaje 90/100 i 70/100 dla wyniku co najmniej pośredniego, ale nie rozbija tej grupy. | Nie można odtworzyć odsetków dobrego wyniku. Brak podziału nie oznacza zera. |

**Praca własna:** [karta PPO (CSV)](media/1_7_karta_progi_porzadkowe.csv). Dla każdego wyniku zapisz definicję, kierunek efektu i informację, której brakuje. Przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.6.1–2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="model-i-kodowanie-kategorii"></a>

### 1.7.49.46. Porządek kategorii nie wyznacza odległości między nimi

Rozkład kategorii można opisać bez nadawania im liczbowych odstępów. W modelu proporcjonalnych szans jeden iloraz szans opisuje oba progi, jeżeli wspólny efekt na skali logarytmu szans jest rozsądnym założeniem. Pojedynczy iloraz dla jednego progu nie jest takim wynikiem. Średnia z kodów to jeszcze inne podejście: zmiana odstępów między kodami może zmienić wniosek, nawet jeśli nie zmienia kolejności kategorii.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| KPO1 | Dla A i B z poprzedniego ćwiczenia liczymy OR dla dobrego wyniku. | (30/70)/(40/60) ≈ 0,64; to OR dla jednego progu, nie wspólny OR. |
| KPO2 | Dla tych samych osób liczymy OR dla dobrego lub pośredniego wyniku. | (90/10)/(70/30) ≈ 3,86. To wskazówka, by sprawdzić założenie modelu; dwie liczby nie są formalnym testem. |
| KPO3 | Przydzielono kody słaby=0, pośredni=1, dobry=2. | Średnie A=1,20 i B=1,10. Podaj kodowanie i nadal pokaż trzy kategorie. |
| KPO4 | Przypisano słaby=0, pośredni=1, dobry=10, zachowując kolejność. | Średnie A=3,60 i B=4,30. Znak różnicy odwraca się mimo niezmienionego porządku. |
| KPO5 | Raport nazywa wynik OR=1,5, ale nie podaje, co jest sukcesem ani czy użyto modelu porządkowego. | Nie traktuj 1,5 jako wspólnego OR ani jako 50% więcej osób. Odczytaj model, kierunek porównania, progi i niepewność. |
| KPO6 | Inne badanie używa zdefiniowanej skali wielopozycyjnej i analizuje średni wynik liczbowy. | Zapisz konstrukcję skali i jednostkę. Nie przenoś automatycznie arbitralnego kodowania trzech kategorii do uzasadnionej skali punktowej. |

**Praca własna:** [karta KPO (CSV)](media/1_7_karta_model_porzadkowy.csv). Dla każdego wyniku zapisz definicję, kierunek efektu i informację, której brakuje. Przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.6.1–2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="iloraz-i-roznica-czestosci"></a>

### 1.7.49.47. Iloraz i różnica częstości wymagają zgodnych jednostek

Częstość to liczba zdarzeń odniesiona do czasu obserwacji pod ryzykiem. Przed porównaniem sprowadź obie częstości do tej samej jednostki. Po wspólnej zmianie skali jednostka skraca się w ilorazie, lecz pozostaje przy różnicy. Jeśli liczy się zdarzenia powtarzalne, żadna z tych liczb nie zastępuje odsetka osób.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| IRC1 | A: 5 zdarzeń na 100 osobomiesięcy. B: 30 zdarzeń na 100 osobolat. | B to 2,5 zdarzenia na 100 osobomiesięcy, przy 12 miesiącach na rok. Iloraz A/B to 2, różnica to +2,5 zdarzenia na 100 osobomiesięcy. |
| IRC2 | To samo porównanie zapisano w osobolatach: 60 i 30 na 100 osobolat. | Iloraz nadal wynosi 2, różnica wynosi +30 zdarzeń na 100 osobolat. Liczba zmienia się wraz z jednostką. |
| IRC3 | A miało 6 zdarzeń na 100 osobomiesięcy, B 3 na 100 osobomiesięcy. Odwrócono kolejność ramion. | Dla B/A iloraz to 0,5, a dla B minus A różnica wynosi −3 na 100 osobomiesięcy. Zapisz kierunek. |
| IRC4 | A: 0 zdarzeń, 40 osobomiesięcy; B: 0 zdarzeń, 50 osobomiesięcy. | Surowa różnica wynosi 0 w tej próbie, iloraz 0/0 jest niezdefiniowany. Nie wpisuj ilorazu 1 ani dowodu równoważności. |
| IRC5 | Podano pięć zdarzeń i zero czasu pod ryzykiem dla tej samej pozycji. | Nie wyliczaj częstości. To niespójny mianownik, a nie duży dodatni iloraz. |
| IRC6 | W skrócie widnieje symbol RR i wartość 2, bez nazwy miary. | Sprawdź, czy chodzi o iloraz częstości, ryzyka czy inną miarę. Nie rozstrzygaj w oparciu o sam skrót. |

**Praca własna:** [karta IRC (CSV)](media/1_7_karta_iloraz_roznica_czestosci.csv). Dla przykładu zapisz porównywaną miarę, jednostkę i ograniczenie. Przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="oszacowanie-czestosci-i-niepewnosc"></a>

### 1.7.49.48. Raportowane oszacowanie częstości: zachowaj model i niepewność

Jeśli publikacja podaje iloraz lub różnicę częstości bez surowych danych, nadal można odnotować to oszacowanie z podaną niepewnością. Do ważenia w syntezie trzeba znać lub wiarygodnie odzyskać miarę niepewności zgodną z metodą. Zachowaj definicję zdarzenia, kierunek porównania, zakres korekty i sposób uwzględnienia zdarzeń powtarzalnych. Ręczne odtworzenie surowego ilorazu nie daje automatycznie tego samego wyniku co model autorów.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| OCN1 | Publikacja podaje skorygowany iloraz 0,75 i 95% PU 0,60–0,94, ale bez zliczeń. | Zapisz oszacowanie, przedział i udokumentowaną korektę. Nie odtwarzaj unikatowej tablicy z tych liczb. |
| OCN2 | Dane surowe dają iloraz 0,80, a model skorygowany 0,72. | Zachowaj oba wyniki z nazwami i wybierz według planu syntezy, nie według wielkości efektu. |
| OCN3 | Podano iloraz 0,75, ale brak przedziału, SE i innych danych do odzyskania niepewności. | Zachowaj liczbę w opisie. Nie traktuj jej jako wystarczającej do ważenia metodą odwrotności wariancji. |
| OCN4 | Z tego samego badania pobrano surowy i skorygowany iloraz dla tych samych uczestników i zdarzeń. | Nie licz ich jako dwóch niezależnych badań. Drugie oszacowanie może wspierać analizę wrażliwości. |
| OCN5 | W modelu A uwzględniono powtórne zdarzenia, a model B dotyczy czasu do pierwszego zdarzenia. | To różne wyniki; zgodna jednostka czasu nie czyni ich równoważnymi. |
| OCN6 | Podano wartość 0,4 oraz 95% PU, ale nie wiadomo, czy to różnica częstości czy iloraz. | Ustal typ miary i jednostkę przed łączeniem badań. Nie podstawiaj liczby do wzoru wyłącznie dlatego, że jest przedział. |

**Praca własna:** [karta OCN (CSV)](media/1_7_karta_oszacowania_czestosci.csv). Dla przykładu zapisz porównywaną miarę, jednostkę i ograniczenie. Przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="czas-obserwacji-a-cenzorowanie"></a>

### 1.7.49.49. Cenzorowanie zachowuje informację do ostatniej obserwacji

W analizie czasu do zdarzenia odnotuj początek odliczania, czas zaobserwowanego zdarzenia lub ostatni moment bez zdarzenia oraz typ zakończenia obserwacji. Prawostronne cenzorowanie nie przypisuje zdarzenia w momencie odcięcia, ale też nie dowodzi jego braku później. Odczyt krzywej wymaga sprawdzenia liczby osób nadal obserwowanych; wiele utrat związanych ze stanem badanych może ograniczać wniosek.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| COC1 | Osobę obserwowano przez sześć miesięcy bez zdarzenia i zakończono obserwację. | Zapisz sześć miesięcy z informacją o cenzorowaniu. Nie stwierdzaj braku zdarzenia w miesiącu dwunastym. |
| COC2 | W miesiącu czwartym potwierdzono zdarzenie, niezależnie od późniejszego końca badania. | Dla wyniku czasu do pierwszego zdarzenia użyj miesiąca czwartego, a nie daty zamknięcia projektu. |
| COC3 | Startuje 5 osób. Najpierw występuje jedno zdarzenie, potem jedna obserwacja jest cenzorowana, następnie występuje kolejne zdarzenie. | Tuż przed drugim zdarzeniem pod ryzykiem są 3 osoby. Szacunek pozostawania bez zdarzenia po drugim wynosi (4/5) × (2/3) = 8/15; odcięcie samo nie obniża krzywej. |
| COC4 | Po utracie obserwacji zespół przypisał wszystkim brak zdarzenia do końca roku. | To nie wynika z danych. Opisz różnicę między rzeczywiście obserwowanym okresem a późniejszym nieznanym stanem. |
| COC5 | Średni czas policzono wyłącznie wśród osób, u których wystąpiło zdarzenie. | Wynik opisuje tę podgrupę. Nie zastępuje analizy czasu do zdarzenia uwzględniającej cenzorowanie. |
| COC6 | W jednym ramieniu z obserwacji częściej wychodziły osoby z nasilonymi trudnościami. | Zaznacz możliwy związek utraty obserwacji z wynikiem. Krzywa nie usuwa automatycznie tego źródła błędu. |

**Praca własna:** [karta COC (CSV)](media/1_7_karta_czas_cenzorowanie.csv). Podaj typ wyniku i granice tego, co wiadomo. Przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.8](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="iloraz-hazardow-a-ryzyko-w-terminie"></a>

### 1.7.49.50. Iloraz hazardów nie mówi, ile osób miało zdarzenie do danej daty

Iloraz hazardów (HR) porównuje chwilowe tempa zdarzeń wśród osób pozostających pod ryzykiem. Nie jest ilorazem skumulowanych ryzyk do danego terminu ani różnicą punktów procentowych. W zapisie zachowaj kierunek porównania, przedział ufności i okres analizy. Jeśli tempo względne zmienia się w czasie, sprawdź, co ma oznaczać jedna podana liczba i czy uzasadniono model.

| Karta | Fikcyjna sytuacja | Klucz |
| --- | --- | --- |
| IHR1 | Raport podaje HR A/B = 0,70 i 95% PU 0,55–0,89, ale brak tabeli ryzyka po roku. | Zapisz HR z przedziałem. Nie obliczaj z niego rocznego odsetka ani różnicy ryzyk. |
| IHR2 | W kompletnych danych po roku zdarzenie miało 12/100 osób w A i 20/100 w B. | Ryzyko w terminie: 12% i 20%, iloraz 0,60, różnica −8 punktów procentowych. To nie jest obliczenie HR. |
| IHR3 | W jednym raporcie po roku część osób utracono z obserwacji przed końcem. | Nie traktuj nieznanego stanu jako braku zdarzenia w prostym ilorazie. Poszukaj właściwie oszacowanego ryzyka dla wspólnego terminu. |
| IHR4 | Raport pokazuje krzywe, które przecinają się, i podaje jeden HR bez omówienia założeń. | Zaznacz wątpliwość co do stałości relacji w czasie; sam wykres nie zastępuje oceny modelu. |
| IHR5 | Porównanie odwrócono z A/B na B/A. W pierwotnym zapisie HR wynosił 0,50. | Nowy iloraz wynosi 2, jeśli dotyczy dokładnie tego samego modelu i okresu. Powiedz, które ramię jest odniesieniem. |
| IHR6 | Podano HR około 1, ale przedział obejmuje zarówno umiarkowanie niższe, jak i wyższe wartości. | Nie opisuj wyniku jako dowodu równoważności. Zapisz niepewność i granice wniosku. |

**Praca własna:** [karta IHR (CSV)](media/1_7_karta_hazard_i_ryzyko.csv). Podaj typ wyniku i granice tego, co wiadomo. Przykłady metodyczne, nie zalecenia kliniczne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions. Version 6.5. Cochrane; 2024. [§6.8](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06). Odczyt 9 XII 2026.

<a id="hr-do-syntezy-skala-log"></a>

### 1.7.49.51. Do syntezy HR zapisuj efekt i niepewność na skali logarytmicznej

Jeżeli raport podaje współczynnik z modelu Coxa i jego błąd standardowy, użyj ich na skali logarytmicznej. Jeśli podaje HR i dwustronny 95-procentowy przedział Walda, można odtworzyć w przybliżeniu SE = [ln(górna granica) − ln(dolna granica)] / 3,92. Przybliżenie nie służy do automatycznego przeliczania przedziałów innego typu, a zaokrąglenie granic może pogorszyć dokładność. Zapisuj definicję zdarzenia, grupę odniesienia, model i zestaw zmiennych; identyczna liczba HR nie dowodzi porównywalności modeli.

| Karta | Sytuacja fikcyjna | Odpowiedź i uzasadnienie |
|---|---|---|
| HLS1 | HR A/B = 0,64; 95% PU Walda 0,48–0,85. | ln(HR) ≈ −0,446; SE ≈ 0,146. Zapisz sposób odtworzenia. |
| HLS2 | Raport podaje współczynnik Coxa −0,40 oraz SE 0,12. | Zapisz parę −0,40 i 0,12; nie logarytmuj ponownie współczynnika. |
| HLS3 | HR 0,64 opisano przedziałem 0,48–0,85 o poziomie 90%. | Nie stosuj dzielnika 3,92. Ustal metodę przedziału i właściwy mnożnik. |
| HLS4 | HR 0,64; granice po zaokrągleniu pokazano jako 0,00–0,85. | Dolna granica nie nadaje się do logarytmowania. Zdobądź wartości dokładniejsze lub SE. |
| HLS5 | Dwa HR 0,70 uzyskano z modeli różniących się zestawem czynników towarzyszących. | Zapisz modele oddzielnie i zastosuj regułę wyboru z protokołu, nie wybieraj po wąskości PU. |
| HLS6 | Odtworzono ln(HR A/B) = −0,446 i SE = 0,146; protokół wymaga B/A. | Zmień znak efektu na +0,446. SE pozostaje 0,146. |

[Karta ćwiczeń (CSV)](media/1_7_karta_hr_i_log_se.csv). Materiał dydaktyczny; przykłady nie są wynikami rzeczywistych badań ani wskazaniem klinicznym.

**Źródło:** Higgins JPT, Li T, Deeks JJ, red. Choosing effect measures and computing estimates of effect. W: Cochrane Handbook for Systematic Reviews of Interventions. Cochrane; 2024. [Rozdział 6, §§6.3.2 i 6.8.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06).

<a id="logrank-a-nie-mediana"></a>

### 1.7.49.52. Statystyka log-rank może pomóc odtworzyć HR, same mediany nie wystarczą

Dla danych log-rank z jasno określoną grupą badaną (O−E) jest różnicą między liczbą obserwowanych i oczekiwanych zdarzeń w tej grupie, a (V) jej wariancją używaną w teście. Przy zgodnej definicji wynik można przybliżyć jako ln(HR) ≈ (O−E)/V i SE ≈ 1/√V, przy V > 0. Nie zastępuj V liczbą zdarzeń. Nie dziel median czasu między grupami, aby uzyskać HR. Jeśli raport nie wystarcza, oznacz brak i skontaktuj się z autorem badania lub zaplanuj odtwarzanie krzywych z pomocą statystyka; takiego oszacowania nie oznaczaj jako bezpośrednio raportowanego.

| Karta | Sytuacja fikcyjna | Odpowiedź i uzasadnienie |
|---|---|---|
| LME1 | Dla A względem B: O−E = −8; V = 25. | ln(HR) ≈ −0,32; SE = 0,20; HR ≈ 0,73. Oznacz odtworzenie z log-rank. |
| LME2 | Dla A względem B: O−E = 8; V = 25. | ln(HR) ≈ +0,32, SE = 0,20. Ustal znaczenie zdarzenia przed oceną kierunku. |
| LME3 | Raport podaje mediany 8 i 12 miesięcy, bez statystyki ani krzywych. | Nie wpisuj 8/12 jako HR. Zapisz, że HR i jego SE nie dają się stąd odtworzyć. |
| LME4 | Podano bezkierunkową wartość p testu log-rank, bez liczby zdarzeń i znaku efektu. | Nie przypisuj znaku ani nie odtwarzaj pary efekt–SE z samego p. |
| LME5 | Podano O−E = 0 oraz V = 0. | Nie dziel przez zero i nie zapisuj HR = 1. Brak użytecznego oszacowania. |
| LME6 | Dla tego samego wyniku dostępne są skorygowany Cox i nieskorygowany log-rank. | Nie licz jako dwóch badań. Zapisz różnicę metod i zastosuj zaplanowaną regułę wyboru. |

[Karta ćwiczeń (CSV)](media/1_7_karta_logrank_i_mediana.csv). Materiał dydaktyczny; przykłady nie są wynikami rzeczywistych badań ani wskazaniem klinicznym.

**Źródło:** Higgins JPT, Li T, Deeks JJ, red. Choosing effect measures and computing estimates of effect. W: Cochrane Handbook for Systematic Reviews of Interventions. Cochrane; 2024. [Rozdział 6, §§6.3.2 i 6.8.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06).

<a id="rekonstrukcja-krzywej-a-dane-zrodlowe"></a>

### 1.7.49.53. Rekonstrukcja z krzywej nie jest zbiorem danych źródłowych

Z opublikowanej krzywej Kaplana–Meiera można czasem odtworzyć przybliżone czasy zdarzeń i cenzorowania. To dane zrekonstruowane, nie rzeczywiste wiersze z badania. W pracy Guyot i wsp. dokładność odtworzenia ilorazu hazardów zależała m.in. od dostępności tabeli liczby osób pod ryzykiem lub łącznej liczby zdarzeń. Nie uogólniaj dokładności poza sposób i przykłady sprawdzone w publikacji.

| Karta | Sytuacja fikcyjna | Odpowiedź i uzasadnienie |
|---|---|---|
| KRD1 | Jest czytelna krzywa, ale nie ma tabeli osób pod ryzykiem ani liczby zdarzeń. | Zapisz ograniczenie i nie nazywaj odtworzonego HR dokładnym tylko dzięki czytelnemu wykresowi. |
| KRD2 | Dwie krzywe podpisano A i B, lecz tabela pod wykresem nie ma nazw grup. | Przed użyciem potwierdź zgodność grup tabeli i krzywych; nie przypisuj według położenia. |
| KRD3 | Od autora otrzymano prawdziwą tabelę wyników zbiorczych, a z wykresu odtworzono czasy pojedynczych wierszy. | Zachowaj oddzielnie wyniki raportowane i wiersze odtworzone. |
| KRD4 | W tabeli pod krzywą liczba pod ryzykiem maleje z 50 do 30. | Nie wpisuj automatycznie 20 zdarzeń. Różnica może obejmować zakończenie obserwacji bez zdarzenia. |

[Karta ćwiczeń (CSV)](media/1_7_karta_rekonstrukcja_krzywej.csv). Materiał dydaktyczny, nie zalecenie kliniczne.

1. Higgins JPT, Li T, Deeks JJ, red. Choosing effect measures and computing estimates of effect. Cochrane Handbook; 2024. [§6.8.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06).
2. Guyot P, Ades AE, Ouwens MJNM, Welton NJ. Enhanced secondary analysis of survival data: reconstructing the data from published Kaplan-Meier survival curves. BMC Med Res Methodol. 2012;12:9. [doi:10.1186/1471-2288-12-9](https://doi.org/10.1186/1471-2288-12-9). Odczyt 9 XII 2026.

<a id="wynik-z-wykresu-a-wynik-raportowany"></a>

### 1.7.49.54. Sprawdzaj odtworzony wynik, nie dubluj dowodu

Przed porównaniem odtworzonego wyniku z raportowanym uzgodnij definicję zdarzenia, grupę odniesienia, populację, horyzont i model. Analiza odtworzona z krzywych grup nie przejmuje automatycznie korekt z modelu wielozmiennowego. Jeżeli obie liczby dotyczą tego samego badania, nie traktuj ich jak dwóch niezależnych obserwacji. Rozbieżność zachowaj w rejestrze wraz z metodą i ograniczeniami.

| Karta | Sytuacja fikcyjna | Odpowiedź i uzasadnienie |
|---|---|---|
| WZR1 | Odtworzono medianę bliską raportowanej; nie sprawdzono odtworzonego HR. | Potwierdzono zbieżność median, nie jakość oszacowania HR. |
| WZR2 | Raport podaje skorygowany HR, a z krzywych grupowych uzyskano nieskorygowane porównanie. | Zapisz różne modele. Nie interpretuj różnicy wyłącznie jako błędu odczytu. |
| WZR3 | Wynik raportowany i odtworzony odnoszą się do tej samej populacji i punktu końcowego. | Nie licz ich jako dwóch badań. Zastosuj protokół wyboru oraz opisz ewentualną analizę wrażliwości. |
| WZR4 | Wykres kończy się po roku; raportowany HR obejmuje do dwóch lat. | Nie traktuj oszacowań jak powtórzenia tej samej analizy; zapisz różne okna. |

[Karta ćwiczeń (CSV)](media/1_7_karta_wynik_z_krzywej.csv). Materiał dydaktyczny, nie zalecenie kliniczne.

1. Higgins JPT, Li T, Deeks JJ, red. Choosing effect measures and computing estimates of effect. Cochrane Handbook; 2024. [§6.8.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06).
2. Guyot P, Ades AE, Ouwens MJNM, Welton NJ. Enhanced secondary analysis of survival data: reconstructing the data from published Kaplan-Meier survival curves. BMC Med Res Methodol. 2012;12:9. [doi:10.1186/1471-2288-12-9](https://doi.org/10.1186/1471-2288-12-9). Odczyt 9 XII 2026.

<a id="hr-zmienny-w-czasie"></a>

### 1.7.49.55. Jeden iloraz hazardów nie opisuje efektu w każdej części obserwacji

Proporcjonalność hazardów oznacza w tym kontekście stałość ich ilorazu w czasie, nie stałość hazardu w każdym ramieniu. Gdy dane sugerują, że iloraz zmienia się w czasie, nie przypisuj jednej wartości HR każdemu okresowi ani nie zastępuj nieznanych wyników obliczeniami z wykresu. Sprawdź model, okres obserwacji, sposób oceny założenia i precyzję. Wczesny i późny wynik z tego samego badania nie są wynikami dwóch niezależnych badań. Przykłady uczą odczytu raportu, nie wyboru terapii ani samodzielnego doboru modelu do danych.

| ID | Fikcyjna sytuacja | Klucz do ćwiczenia |
| --- | --- | --- |
| ZHR1 | Oba hazardy maleją w czasie, ale przy każdym rozważanym czasie ich iloraz wynosi 0,7. | Sam spadek hazardów nie narusza proporcjonalności. W przykładzie iloraz pozostaje stały. |
| ZHR2 | Raport podaje HR 0,82 dla całej obserwacji oraz sygnalizuje wyraźnie różne oszacowania w dwóch okresach. | Nie opisuj HR 0,82 jako efektu w każdym okresie. Zapisz okresy, model oraz dostępne przedziały. |
| ZHR3 | Krzywe wyglądają podobnie, ale liczebności w ryzyku pod koniec są małe i nie podano oceny założenia. | Zapisz ograniczenia oceny. Sam wygląd krzywych nie potwierdza proporcjonalności. |
| ZHR4 | Artykuł podaje HR w okresach 0–6 i 6–12 miesięcy dla tej samej randomizowanej próby. | Zachowaj wspólny identyfikator badania. Nie traktuj obu oszacowań jak niezależnych badań. |

**Ćwiczenie:** [karta (CSV)](media/1_7_karta_zmiennosci_hr.csv). Najpierw przygotuj własny zapis, potem porównaj go z kluczem. Przypadki fikcyjne.

1. Higgins JPT, Li T, Deeks JJ. Choosing effect measures and computing estimates of effect. Cochrane Handbook for Systematic Reviews of Interventions. [§6.8.1](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06#section-6-8-1). Odczyt 9 XII 2026.

<a id="rmst-wspolny-horyzont"></a>

### 1.7.49.56. Ograniczony średni czas ma sens tylko z podanym horyzontem

Ograniczony średni czas przeżycia lub czas bez określonego zdarzenia (RMST) to pole pod odpowiednią krzywą do ustalonego punktu czasu. Wynik ma jednostkę czasu. Jego różnica między grupami dotyczy tylko zdefiniowanego zdarzenia i wybranego okresu, nie całego życia. Przed zestawieniem oszacowań zapisz punkt początkowy, zdarzenie, horyzont, kierunek odejmowania i niepewność. Preferuj horyzont ustalony z góry i sprawdź, czy obie grupy mają dane, które pozwalają go wiarygodnie ocenić. Miara nie jest ilorazem hazardów, medianą ani prawdopodobieństwem w jednym punkcie.

| ID | Fikcyjna sytuacja | Klucz do ćwiczenia |
| --- | --- | --- |
| RMT1 | Do 12 miesięcy RMST wynosi 9,5 miesiąca w grupie A oraz 8 miesięcy w B. Oblicz A minus B. | 1,5 miesiąca średniego czasu bez zdarzenia w zakresie do 12 miesięcy. To nie jest różnica czasu u każdej osoby. |
| RMT2 | Dwa artykuły podają różnicę RMST 1,5 miesiąca. Jeden stosuje 12 miesięcy, drugi 24. | Nie utożsamiaj oszacowań. Zapisz horyzont i definicję zdarzenia, zanim zdecydujesz o ich porównywalności. |
| RMT3 | Artykuł ustalił horyzont na 24 miesiące, lecz pod koniec tego okresu jedno ramię ma bardzo nieliczne obserwacje. | Odczytaj liczebności w ryzyku i niepewność. Nie wyliczaj z samego horyzontu pewności oszacowania. |
| RMT4 | W streszczeniu różnicę RMST nazwano różnicą median czasu do zdarzenia. | Rozróżnij pole pod krzywą do ustalonego punktu od czasu, w którym krzywa osiąga 0,5. Nie przeliczaj jednego na drugie bez danych. |

**Ćwiczenie:** [karta RMT (CSV)](media/1_7_karta_rmst_horyzont.csv). Najpierw podpisz zdarzenie oraz granicę czasu, a dopiero potem interpretuj liczbę. Przypadki fikcyjne, bez zaleceń terapeutycznych.

1. Royston P, Parmar MKB. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. BMC Med Res Methodol. 2013;13:152. [Artykuł źródłowy](https://link.springer.com/article/10.1186/1471-2288-13-152). Odczyt 10 XII 2026 czasu polskiego.

<a id="rmst-obliczenie-pola-schodkowego"></a>

### 1.7.49.57. Jak policzyć RMST z krzywej schodkowej

Między kolejnymi zdarzeniami wysokość krzywej schodkowej jest stała. Do ustalonego horyzontu pomnóż długość każdego przedziału przez udział pozostający bez zdarzenia i dodaj pola prostokątów. W zapisie `3:0.8` liczba 0,8 obowiązuje od 3. miesiąca do następnego skoku. Jeżeli horyzont przecina stopień, licz wyłącznie część przedziału do horyzontu. Nie zatrzymuj liczenia na ostatnim widocznym zdarzeniu, jeśli zakres obserwacji pozwala ocenić dalszy odcinek. Nie dopisuj jednak pola poza udokumentowanym horyzontem.

| Karta | Horyzont | RMST A | RMST B | A minus B | Co sprawdzić |
| --- | ---: | ---: | ---: | ---: | --- |
| RPS1 | 6 mies. | 5,4 | 4,8 | 0,6 | Połowa czasu ma różne wysokości, więc pola różnią się o 0,6 miesiąca. |
| RPS2 | 6 mies. | 4,4 | 5,0 | -0,6 | Obie krzywe mają po 0,5 przy horyzoncie, ale B dłużej utrzymuje wyższy odsetek bez zdarzenia. |
| RPS3 | 5 mies. | 4,0 | 4,3 | -0,3 | Dolicz tylko ostatni miesiąc od 4 do 5 w A; skok dokładnie w punkcie 5 w B ma zerowy wkład do pola. |
| RPS4 | 8 mies. | 5,9 | 6,05 | -0,15 | Wcześniejsza przewaga A nie gwarantuje dodatniego RMST A minus B, jeśli po 5. miesiącu przewaga się odwraca. |

**Praca własna:** [karty RPS (CSV)](media/1_7_karta_rmst_pole_schodkowe.csv). W RPS1 dla A: 3 × 1 + 3 × 0,8 = 5,4 miesiąca. Dla B: 3 × 1 + 3 × 0,6 = 4,8 miesiąca. W RPS2 pokaż, dlaczego identyczna wysokość na końcu nie daje identycznego pola. Gdy w RPS4 kończysz rachunek w 5. miesiącu, różnica jest dodatnia (+0,6 miesiąca); przy wspólnym horyzoncie 8 miesięcy staje się ujemna. Pokazuje to zależność wniosku od horyzontu, a nie powód, by wybierać horyzont po obejrzeniu danych. Dane fikcyjne, bez przedziałów ufności i bez wniosku klinicznego.

1. Royston P, Parmar MKB. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. BMC Med Res Methodol. 2013;13:152. [Artykuł źródłowy](https://link.springer.com/article/10.1186/1471-2288-13-152). Odczyt: 10 XII 2026.

<a id="rmst-przedzial-dla-roznicy"></a>

### 1.7.49.58. Przedział dla różnicy RMST a przedziały osobnych grup

Odczytaj **przedział ufności kontrastu**, a nie nakładanie się dwóch osobnych przedziałów. Najpierw potwierdź wspólny horyzont i punkt końcowy, kolejność odejmowania i jednostkę. W tym ćwiczeniu używamy przybliżenia normalnego: gdy oszacowania A i B są niezależne, błąd standardowy B−A wynosi `sqrt(SE_A² + SE_B²)`, a 95% przedział ufności to `(B−A) ± 1,96 × SE`. Przy oszacowaniach zależnych użyj niepewności bezpośrednio dla kontrastu; nie zgaduj kowariancji. Są to przykłady statystyczne o fikcyjnych danych, a nie wyniki badań nad terapią.

| Karta | Fikcyjne dane | Odpowiedź i granica interpretacji |
| --- | --- | --- |
| RPR1 | W obu grupach horyzont 8 mies.; A = 5,00, B = 5,65 mies.; błędy standardowe po 0,20 mies. Grupy niezależne. | B−A = 0,65 mies., 95% PU [0,096; 1,204]. Przedziały obu ramion nachodzą na siebie, a przedział różnicy nie obejmuje zera. |
| RPR2 | W obu grupach horyzont 8 mies.; A = 5,00, B = 5,35 mies.; błędy standardowe po 0,20 mies. Grupy niezależne. | B−A = 0,35 mies., 95% PU [−0,204; 0,904]. Niepewność obejmuje zero; to nie dowodzi równoważności. |
| RPR3 | Punkty jak w RPR1, ale raport nazywa efektem A−B. | A−B = −0,65 mies., 95% PU [−1,204; −0,096]. Zapisz poprawną kolejność i odwróć obie granice oraz ich porządek. |
| RPR4 | Porównano A przy horyzoncie 6 mies. z B przy 8 mies.; podano oddzielne błędy standardowe. | Nie obliczaj z tych liczb kontrastu RMST o wspólnym horyzoncie. Potrzebne oszacowania dla tego samego punktu końcowego i tej samej daty od początku obserwacji. |
| RPR5 | Dwa przewidywania RMST przy horyzoncie 8 mies. pochodzą z jednego wspólnego modelu; ich kowariancji nie podano. | Nie zakładaj niezależności. Potrzebny błąd standardowy kontrastu z modelu albo informacja o zależności oszacowań. |
| RPR6 | Fikcyjny projekt określił oczekiwaną minimalną korzyść jako 1 miesiąc. Odczyt kontrastu jak w RPR1. | Przedział nie obejmuje zera, ale obejmuje wartości poniżej i powyżej jednego miesiąca. Wynik nie potwierdza jednoznacznie przekroczenia progu. |

**Ćwiczenie:** [karty RPR (CSV)](media/1_7_karta_rmst_przedzial_roznicy.csv). Wyjaśnij różnicę między granicą zera a umownym progiem praktycznej ważności. Ten drugi powinien wynikać z kontekstu badania, nie z liczby uzyskanej po analizie.

1. Royston P, Parmar MKB. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. BMC Med Res Methodol. 2013;13:152. [Artykuł źródłowy](https://link.springer.com/article/10.1186/1471-2288-13-152). Odczyt: 10 XII 2026.

<a id="rmst-a-czas-utracony"></a>

### 1.7.49.59. Średni czas bez zdarzenia i średni czas utracony

**Cel ćwiczenia:** dla tego samego pierwszego zdarzenia i wspólnego horyzontu \(h\) przejdź od różnicy średniego czasu bez zdarzenia (RMST) do różnicy średniego czasu utraconego (RMTL), nie zmieniając kolejności grup.

W modelu z jednym rozpatrywanym zdarzeniem RMST to pole pod krzywą prawdopodobieństwa pozostawania bez zdarzenia od 0 do \(h\). Pozostałe pole w prostokącie o wysokości 1 to RMTL: **RMTL = h − RMST**. Odjęcie wyników grup w tej samej kolejności daje **RMTL(A) − RMTL(B) = −[RMST(A) − RMST(B)]**. Dodatnia różnica RMST i ujemna różnica RMTL nie są dwoma niezależnymi wynikami. To dwa opisy tego samego kontrastu wyrażone w jednostkach czasu.

**Zadanie:** zakryj kolumny RMTL i obie różnice. Oblicz je ponownie, a następnie odczytaj znak i jednostkę. Dane są fikcyjne.

| ID | h (mies.) | RMST A | RMST B | RMTL A | RMTL B | ΔRMST A−B | ΔRMTL A−B | Odczyt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| RUT-01 | 12 | 9 | 8 | 3 | 4 | 1 | -1 | A ma średnio o miesiąc więcej bez zdarzenia i o miesiąc mniej utraconego czasu. |
| RUT-02 | 12 | 7 | 9 | 5 | 3 | -2 | 2 | A ma krótszy czas bez zdarzenia i dłuższy czas utracony. |
| RUT-03 | 10 | 8 | 8 | 2 | 2 | 0 | 0 | Obie różnice są zerowe; nie dowodzi to identyczności przebiegu krzywych. |
| RUT-04 | 6 | 6 | 5,25 | 0 | 0,75 | 0,75 | -0,75 | Zerowy oszacowany czas utracony dotyczy tylko wspólnego horyzontu. |
| RUT-05 | 24 | 18,5 | 17 | 5,5 | 7 | 1,5 | -1,5 | Obie miary wyrażono w miesiącach, a nie w punktach procentowych. |
| RUT-06 | 12 | 10 | 9,5 | 2 | 2,5 | 0,5 | -0,5 | Po zamianie kolejności grup odwrócą się oba znaki; pytanie się nie zmieni. |

**Granica wniosku:** nie odejmuj wartości oszacowanych do różnych horyzontów. Nie zastępuj miary czasu utraconego z konkretnej przyczyny sumarycznym \(h-\mathrm{RMST}\) dla wszystkich zdarzeń konkurujących. Znak kontrastu opisuje kierunek, ale nie mówi sam w sobie o precyzji ani o znaczeniu praktycznym.

[Karta RUT do samodzielnych obliczeń (CSV)](media/1_7_karta_rmst_i_rmtl.csv).

**Źródło:** Zhao L, Tian L, Uno H, Solomon SD, Pfeffer MA, Schindler JS, et al. On the restricted mean survival time curve in survival analysis. Biometrics. 2016;72(1):215–221. [doi:10.1111/biom.12384](https://doi.org/10.1111/biom.12384).

<a id="rmtl-zdarzenia-konkurujace"></a>

### 1.7.49.60. Czas utracony przy zdarzeniach konkurujących

**Cel:** rozdziel czas utracony z powodu zdarzenia pierwszego typu od czasu utraconego z powodu dowolnego pierwszego zdarzenia. W tym ćwiczeniu typy Z1 i Z2 są rozłączne: wystąpienie jednego wyklucza przypisanie drugiego jako pierwszego zdarzenia.

Dla każdego typu pola liczymy osobno: **RMTL typu k** to pole pod krzywą skumulowanej częstości pierwszego zdarzenia tego typu do wspólnego horyzontu. Dla dowolnego pierwszego zdarzenia dolicz wszystkie typy. Z definicji otrzymujemy **RMTL(Z1) + RMTL(Z2) = h − RMST bez obu typów zdarzenia**, jeśli Z1 i Z2 wyczerpują kategorie. Samo odjęcie RMST od h nie odpowiada więc na pytanie o jeden typ. W rzeczywistym badaniu z cenzurowaniem nie traktuj zdarzeń konkurujących jak zwykłej utraty obserwacji w celu oszacowania skumulowanej częstości.

**Procedura obliczeń:** dla każdego wiersza h = 12 miesięcy i cztery osoby mają pełną obserwację do pierwszego zdarzenia albo do h. Zapis „2 × 8” to dwie osoby z pierwszym zdarzeniem w 8. miesiącu. Osoba ze zdarzeniem danego typu w chwili t wnosi do licznika tego typu 12 − t miesięcy. Suma wkładów dzielona jest przez cztery, nie przez liczbę osób z danym typem. Dane są fikcyjne. W ostatniej kolumnie sprawdź, czy podany wniosek nie wychodzi poza zaprojektowane okno.

| ID | Z1: liczba × czas (mies.) | Z2: liczba × czas (mies.) | RMTL Z1 (mies.) | RMTL Z2 (mies.) | RMTL ogółem (mies.) | RMST bez obu zdarzeń (mies.) | Interpretacja |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RZK-01 | 1 × 6 | 1 × 4 | 1,5 | 2 | 3,5 | 8,5 | Oba typy wystąpiły u 25% osób, ale Z2 pojawiło się wcześniej i wnosi więcej czasu utraconego. |
| RZK-02 | 1 × 4 | 1 × 8 | 2 | 1 | 3 | 9 | Z1 wnosi 2 mies. na uczestnika. Pozostały miesiąc przypisano Z2. |
| RZK-03 | 2 × 8 | 1 × 8 | 2 | 1 | 3 | 9 | Przy wspólnym momencie zdarzeń rozkład czasu utraconego zależy od liczby zdarzeń każdego typu. |
| RZK-04 | brak | 1 × 0 | 0 | 3 | 3 | 9 | Nie zaobserwowano Z1. Cały czas utracony przypada na Z2. Czas 0 oznacza zdarzenie w chwili wejścia, nie brak zdarzenia. |
| RZK-05 | 1 × 6 | 1 × 12 | 1,5 | 0 | 1,5 | 10,5 | Z2 na granicy horyzontu zwiększa częstość do 12. miesiąca, ale nie wnosi czasu utraconego do tej daty. |
| RZK-06 | brak | brak | 0 | 0 | 0 | 12 | Do 12. miesiąca nikt nie miał zdarzenia. Wynik nie wyklucza zdarzeń później. |

**Sprawdzenie rozumienia:** zasłoń wyniki w wierszach RZK-02 i RZK-03. Oblicz oba pola i wyjaśnij, dlaczego identyczny wynik nie oznacza identycznej częstości ani czasu wystąpienia zdarzenia. Materiał nie służy do prognozowania wyniku u konkretnej osoby.

[Karta RZK do ćwiczeń (CSV)](media/1_7_karta_rmtl_zdarzenia_konkurujace.csv).

**Źródło:** Conner SC, Trinquart L. Estimation and modeling of the restricted mean time lost in the presence of competing risks. Stat Med. 2021;40(9):2177–2196. [Artykuł źródłowy, doi:10.1002/sim.8896](https://pubmed.ncbi.nlm.nih.gov/33567477/). Odczyt: 10 XII 2026.


<a id="cif-a-dopelnienie-kaplana-meiera"></a>

### 1.7.49.61. Dwa różne rachunki: skumulowana częstość a dopełnienie Kaplana–Meiera

**Cel:** sprawdź, jak zmienia się odczyt raportu, gdy zdarzenie drugiego typu potraktowano jak zwykłe cenzorowanie zamiast jak zdarzenie konkurujące. Zdarzenie konkurujące Z2 wyklucza późniejsze odnotowanie Z1 jako pierwszego zdarzenia. To nie to samo co utrata informacji o dalszych losach uczestnika.

W sześciu fikcyjnych czteroosobowych grupach nie ma utraty obserwacji przed h. W tak uproszczonym przykładzie skumulowana częstość Z1 (CIF) do h to liczba osób z pierwszym zdarzeniem Z1 podzielona przez cztery. Strzałki podają kolejność zdarzeń różnych osób, bez remisów. Osoby niewymienione nie miały zdarzenia do h.

Dla porównania odtwórz rachunek **nieodpowiadający temu pytaniu**: usuń z dalszych zbiorów ryzyka osoby z Z2 tak, jakby zostały tylko ocenzorowane. Przy każdym Z1 pomnóż dotychczasowe oszacowanie przeżycia przez `(n − 1)/n`, gdzie n to liczba jeszcze obserwowanych osób bez dotychczasowego zdarzenia przed tym momentem. Odejmij końcowy iloczyn od 1, czyli oblicz `1 − KM`. Ten rachunek nie jest oceną rzeczywistej skumulowanej częstości Z1 przy konkurencji Z2. Przy utracie obserwacji przed h sam prosty iloraz zdarzeń i liczby uczestników także nie zastępuje odpowiedniej estymacji.

| Karta | Kolejność zdarzeń do h | CIF Z1 | 1 − KM po potraktowaniu Z2 jako cenzorowania | Wyjaśnienie |
| --- | --- | --- | --- | --- |
| CKM1 | Z2 → Z1 | 1/4 | 1/3 | Usunięcie Z2 przed Z1 zmniejsza mianownik u ryzyka w celowo nieadekwatnym rachunku. |
| CKM2 | Z1 → Z2 | 1/4 | 1/4 | Z2 występuje po ostatnim Z1, więc tu nie zmienia rachunku. To nie jest uzasadnienie metody. |
| CKM3 | Z2 → Z2 → Z1 | 1/4 | 1/2 | Dwie osoby miały zdarzenie konkurujące przed jedynym Z1. |
| CKM4 | Z2 → Z1 → Z1 | 2/4 | 2/3 | W skumulowanej częstości do h oba Z1 odnosimy do pełnej czwórki. |
| CKM5 | Z2 → Z2 | 0/4 | 0 | Nie obserwowano Z1 w oknie. Nie jest to dowód, że w populacji ryzyko wynosi zero. |
| CKM6 | Z1 → Z1 → Z2 | 2/4 | 1/2 | Ostatnie Z2 nie zmienia wcześniejszych przyrostów. Równość w tym wierszu jest cechą fikcyjnych danych. |

**Ćwiczenie:** [karty CKM (CSV)](media/1_7_karta_cif_i_km.csv). Porównaj CKM1 i CKM2. Liczba zdarzeń każdego typu jest taka sama, ale zmienia się ich kolejność, a wraz z nią wynik drugiej metody. Nie interpretuj różnicy jako efektu terapii.

**Źródło:** Conner SC, Trinquart L. Estimation and modeling of the restricted mean time lost in the presence of competing risks. Stat Med. 2021;40(9):2177–2196. [doi:10.1002/sim.8896](https://pmc.ncbi.nlm.nih.gov/articles/PMC8889377/). Odczyt: 10 XII 2026.


<a id="cif-przy-niepelnej-obserwacji"></a>

### 1.7.49.62. Ryzyko do wspólnej daty przy niepełnej obserwacji

**Cel:** rozdziel liczbę zaobserwowanych zdarzeń od oszacowania ryzyka do określonej daty. Osoba, której obserwacja kończy się przed datą graniczną, wnosi informację do ostatniego momentu, w którym ją obserwowano. Nie wolno potraktować jej jako osoby, o której wiadomo, że do końca okna nie doświadczyła zdarzenia.

W każdym fikcyjnym przykładzie obserwację zaczyna pięć osób, a horyzont wynosi **4 tygodnie włącznie**. Z1 to pierwsze zdarzenie badane, Z2 to zdarzenie konkurujące wykluczające późniejsze Z1 jako pierwsze zdarzenie, a C to utrata obserwacji bez wcześniejszego zdarzenia. W każdym wierszu zdarzenia dotyczą różnych osób, bez remisów; niewymienione osoby obserwowano bez zdarzenia przez całe okno. Prosty ułamek to liczba **zarejestrowanych** Z1 do horyzontu podzielona przez 5, a nie automatycznie ryzyko.

**Rachunek Aalen–Johansena:** zacznij od S = 1. Przed każdym Z1 dodaj do CIF wartość S sprzed tego czasu podzieloną przez liczbę osób jeszcze obserwowanych i wolnych od zdarzeń (n). Następnie przy Z1 lub Z2 pomnóż S przez (n − 1)/n i zmniejsz n o jeden. Przy C zmniejsz tylko n. S oznacza tu oszacowanie prawdopodobieństwa pozostawania bez **obu** typów zdarzeń. W ćwiczeniu estymację oparto na założeniu niezależnego cenzorowania; przy utracie zależnej od nieobserwowanego ryzyka rachunek sam nie usuwa błędu.

| Karta | Tydzień i status | Zarejestrowane Z1 / 5 | Oszacowanie CIF Z1 | Sprawdzenie |
| --- | --- | --- | --- | --- |
| CNO1 | 1:C, 2:Z1, 3:Z2 | 1/5 | 1/4 | Przed Z1 stracono obserwację jednej osoby; cztery osoby są jeszcze w zbiorze ryzyka, a S przed Z1 wynosi 1. |
| CNO2 | 1:Z2, 2:Z1, 3:C | 1/5 | 1/5 | Z2 przed Z1 zmniejsza zarówno S, jak i liczebność zbioru ryzyka. Późniejsze C nie zmienia wcześniejszego przyrostu. |
| CNO3 | 1:Z2, 2:C, 3:Z1 | 1/5 | 4/15 | Przed Z1 mamy trzy osoby w zbiorze ryzyka i S równe 4/5: po Z2 zmalało S, po C nie. |
| CNO4 | 1:Z1, 2:C, 3:Z2, 4:Z1 | 2/5 | 7/15 | Dodaj 1/5 z chwili 1 oraz (4/5 × 2/3)/2 z chwili 4. |
| CNO5 | 1:C, 2:Z2, 3:C, 4:Z1 | 1/5 | 3/8 | Przed ostatnim Z1 są dwie osoby w zbiorze ryzyka, a S wynosi 3/4. |
| CNO6 | 1:C, 2:Z2, 3:Z1, 4:Z1 | 2/5 | 1/2 | Dwa przyrosty wynoszą po 1/4; po pierwszym Z1 maleje i S, i liczba obserwowanych osób bez zdarzenia. |

**Ćwiczenie:** [karty CNO (CSV)](media/1_7_karta_cif_i_cenzorowania.csv). Porównaj CNO2 i CNO3: oba mają po jednym Z1, Z2 i C, ale utrata obserwacji przypada po Z1 w pierwszym wierszu i przed nim w drugim. Opisz, dlaczego samo podanie liczby utraconych uczestników nie wystarcza do odtworzenia ryzyka. Do odczytu rzeczywistego raportu potrzebujesz również daty granicznej, definicji obu zdarzeń i informacji o tym, kiedy oraz dlaczego kończyła się obserwacja. Fikcyjne liczby nie opisują skuteczności ani bezpieczeństwa preparatu.

**Źródło:** Allignol A, Beyersmann J, Schmoor C. Statistical issues in the analysis of adverse events in time-to-event data. Pharm Stat. 2016;15(4):297–305. [doi:10.1002/pst.1739, rycina 2](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.105/News/Allignol_et_al-2016-Pharmaceutical_Statistics.pdf#page=4). Odczyt: 10 XII 2026.


<a id="ryzyko-warunkowe-a-zdarzenie-konkurujace"></a>

### 1.7.49.63. Ten sam odsetek warunkowy, inne ryzyko w grupie wyjściowej

**Cel:** rozdziel pytanie „jaki odsetek osób wciąż zagrożonych ma zdarzenie w tym kroku?” od pytania „jaki odsetek całej grupy miał to zdarzenie do wspólnej daty?”. Zdarzenie konkurujące Z2 wyklucza późniejszy zapis Z1 jako pierwszego zdarzenia. Wcześniejsze Z2 może zmienić liczebność zbioru ryzyka, nawet gdy odsetek Z1 wśród osób pozostających w tym zbiorze jest taki sam.

W każdym fikcyjnym przebiegu jest **6 osób na początku i pełna obserwacja**. W pierwszym kroku zapisujemy tylko Z2, w drugim tylko Z1. Nie ma utraty obserwacji ani wcześniejszych Z1. Odsetek warunkowy obliczamy wśród osób bez obu zdarzeń na początku drugiego kroku. Skumulowana częstość Z1 (CIF) do końca drugiego kroku odnosi się do wszystkich sześciu osób. Można ją tu policzyć również jako udział osób pozostających bez zdarzenia po pierwszym kroku pomnożony przez odsetek warunkowy Z1 w kroku drugim. To model dyskretny, nie obliczenie ciągłego hazardu ani ilorazu hazardów.

| Karta | Z2 w pierwszym kroku | W zbiorze ryzyka przed drugim krokiem | Z1 w drugim kroku | Odsetek warunkowy Z1 | CIF Z1 |
| --- | --- | --- | --- | --- | --- |
| WZK1 | 0 | 6 | 3 | 3/6 | 3/6 |
| WZK2 | 2 | 4 | 2 | 2/4 | 2/6 |
| WZK3 | 0 | 6 | 2 | 2/6 | 2/6 |
| WZK4 | 3 | 3 | 1 | 1/3 | 1/6 |
| WZK5 | 2 | 4 | 2 | 2/4 | 2/6 |
| WZK6 | 4 | 2 | 1 | 1/2 | 1/6 |

**Ćwiczenie:** [karty WZK (CSV)](media/1_7_karta_zbioru_ryzyka_i_cif.csv). Porównaj WZK1 i WZK2, następnie WZK3 i WZK4 oraz WZK5 i WZK6. W każdej parze wskaż, który mianownik zmienia się z powodu zdarzenia konkurującego, a który pozostaje stały. Niższa obserwowana CIF Z1 to nadal informacja o ryzyku populacyjnym w opisanych warunkach, ale sama nie dowodzi korzystnego działania na Z1 ani ogólnej korzyści. Spróbuj podać oba wyniki Z1 i Z2, zanim sformułujesz porównanie. Ćwiczenie nie dotyczy skuteczności ani bezpieczeństwa konkretnego preparatu.

**Źródło:** Troendle JF, Leifer ES, Kunz L. Dealing with competing risks in clinical trials: How to choose the primary efficacy analysis? Stat Med. 2018. [doi:10.1002/sim.7800, sekcja 3.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7371251/). Odczyt: 10 XII 2026.


## 1.7.50. Walidacja kompetencji

Pytania kontrolne: czym różni się randomizacja od zaślepienia? Jak obliczyć NNT? Dlaczego wartość predykcyjna zależy od częstości choroby? Czym różni się mediator od czynnika zakłócającego? Jak interpretować przedział ufności? Jak rozpoznać selektywne raportowanie? Kiedy wynik zastępczy jest niewystarczający? Jak ocenić bezpieczeństwo preparatu? Jak sprawdzić twierdzenie z filmu? Jak przedstawić niepewność pacjentowi?

Proponowane stacje praktyczne obejmują obliczenia ryzyka, ocenę publikacji, wyszukiwanie literatury oraz rozmowę o niepotwierdzonej metodzie. Każda stacja: 10 punktów, proponowany próg 28/40, z obowiązkowym zachowaniem bezpieczeństwa. Jest to projekt dydaktyczny, nie egzamin państwowy.


**Status:** 50 podrozdziałów zasadniczych; rozbudowa i recenzja otwarte.

## Multimedialny warsztat uzupełniający

[Cochrane — What are systematic reviews?](https://www.youtube.com/watch?v=egJlW4vkb1Y) — metadane i zgodność tematyczna sprawdzone 1 grudnia 2026 r.; pełnego odtworzenia nie testowano.

**Zadanie:** Sformułuj pytanie PICO i wyjaśnij różnicę między przeglądem systematycznym a metaanalizą.

```mermaid
flowchart TD
 A[Pytanie badawcze] --> B[Protokół i kryteria]
 B --> C[Wyszukiwanie badań]
 C --> D[Selekcja i ocena ryzyka błędu]
 D --> E[Synteza wyników]
 E --> F[Ocena pewności dowodów]
```
