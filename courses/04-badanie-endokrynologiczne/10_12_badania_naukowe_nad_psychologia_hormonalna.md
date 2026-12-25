# 10.12. Badania naukowe nad psychologią hormonalną

Materiał warsztatowy do recenzji merytorycznej i importu Moodle. Nie jest instrukcją diagnostyki ani leczenia. Dane niżej są całkowicie fikcyjne; nie pobieramy próbek, nie zmieniamy leków i nie zbieramy prawdziwych danych zdrowotnych.

## Cele i przebieg

Po zajęciach uczestnik odróżnia badanie przekrojowe, kohortowe i randomizowane; rozpoznaje ograniczenia pomiaru biomarkerów oraz funkcji poznawczych; identyfikuje czynniki zakłócające; oblicza proste miary efektu; formułuje ostrożne wnioski dla zespołu interdyscyplinarnego. Przygotowanie: trzy wydrukowane fikcyjne raporty, arkusz obliczeniowy, karty czasu i tabele oceny jakości.

## 1. Pytanie badawcze i projekt

Przewlekłe objawy psychiczne mogą współwystępować z zaburzeniami endokrynnymi, ale korelacja nie rozstrzyga, czy przyczyną jest stężenie hormonu, jego leczenie, inne schorzenie, warunki życia, czy wzajemne oddziaływanie wielu czynników. Sformułuj pytanie rozróżniające ekspozycję i wynik. Przykład: czy w fikcyjnej populacji osób pracujących zmianowo wynik testu uwagi wiąże się z przyjętą miarą rytmu kortyzolu po uwzględnieniu wieku i snu?

| Projekt | Co można zbadać | Ograniczenia |
|---|---|---|
| Przekrojowy | Współwystępowanie cech w określonym okresie | Nie ustala kierunku zależności |
| Kohortowy | Następstwo czasowe, zmiany i nowe zdarzenia | Selekcja, utrata obserwacji, zakłócenia |
| Kliniczno-kontrolny | Ekspozycje u osób z wynikiem i bez niego | Dobór grup, błąd pamięci |
| Randomizowany | Porównanie przydzielonych interwencji | Zgoda, etyka, uogólnienie, brak pomiarów |
| Przegląd systematyczny | Synteza wielu badań danego pytania | Heterogeniczność i jakość źródeł |

STROBE wskazuje elementy raportowania badań obserwacyjnych [1], CONSORT 2025 – badań randomizowanych [2]. Są to standardy sprawozdawcze, nie automatyczny certyfikat poprawności metodologicznej. Na karcie oceny najpierw wpisz projekt, ocenianą populację, wynik i moment pomiaru, potem ograniczenia.

## 2. Pracownia A – kontekst biomarkera i testu

Przed interpretacją wyników psychoneuroendokrynologicznych sprawdź rodzaj materiału, czas względem przebudzenia, metodę pomiaru, jednostki, dokumentację procedury oraz okoliczności uczestnika. Badania reakcji kortyzolu po przebudzeniu wymagają szczególnego uwzględnienia rzeczywistej pory pomiarów i przestrzegania protokołu [3]. Pojedynczy parametr nie jest miarą całego stresu ani diagnozą depresji.

| Rekord | Przebudzenie | Odnotowany moment pomiaru | Problem |
|---|---|---|---|
| A | 06:30 | 06:36 | 6 min od przebudzenia |
| B | 07:15 | 07:45 | 30 min od przebudzenia |
| C | brak | 07:20 | Brak czasu odniesienia |
| D | 14:00 | 14:20 | Praca nocna, kontekst do weryfikacji |

Zadanie: oblicz odstępy i wskaż, których rekordów nie wolno automatycznie zestawić jako identycznych punktów czasowych. Klucz: A=6, B=30, C=nieznany, D=20 min. Porównanie wymaga uprzednio ustalonego protokołu i jawnej reguły postępowania z brakami; nie wykluczaj danych wybiórczo dlatego, że wynik jest niewygodny. Nie stosuj tych godzin jako instrukcji samodzielnego badania.

Testy funkcji poznawczych powinny mieć określony zakres, język, warunki i interpretację. Przykładowo wynik uwagi po nieprzespanej nocy może nie świadczyć o trwałej zmianie poznawczej. Uczestnik zapisuje, czy w raporcie opisano odpowiednie narzędzie, warunki testowania, praktykę powtórnego pomiaru, możliwe efekty uczenia się oraz niepełne dane.

## 3. Pracownia B – zakłócenia i proste obliczenia

W fikcyjnym badaniu przekrojowym porównano dwie grupy zgodnie z uprzednio zdefiniowaną kategorią biomarkera A i B. Wysoki wynik zmęczenia zgłosiło 24/60 osób w A i 15/50 w B.

- Proporcja A: 24/60 = 40%.
- Proporcja B: 15/50 = 30%.
- Różnica wynosi 10 punktów procentowych.
- Iloraz proporcji: 0,40/0,30 = 1,33 (w przybliżeniu).

To opis współwystępowania, nie miara przyczynowego ryzyka. Wniosku o istotności statystycznej nie wyciągamy z samego ilorazu. Jeżeli grupy różnią się snem, wiekiem, zmianowym zatrudnieniem, lekami lub współchorobowością, potrzebne są odpowiednie dane i plan analizy. Dokładność pomiaru i czas obserwacji mają znaczenie. Brak informacji o lekach nie oznacza, że ich wpływ wykluczono.

```mermaid
flowchart TD
 S[Warunki snu] --> H[Pomiar biomarkera]
 S --> P[Wynik zmęczenia]
 H -. Badana zależność .-> P
```

Opis: sen może wpływać na obie mierzone cechy; sam związek między nimi nie oznacza, że jedna wywołuje drugą. Schemat to hipotetyczny model, nie udowodniony mechanizm. W kolejnym kroku zaproponuj inne możliwe zakłócenie, uzasadnij, czy może poprzedzać ekspozycję i wynik. Nie kontroluj odruchowo wszystkich zmiennych, ponieważ niektóre mogą być mediatorami albo zmiennymi selekcyjnymi.

### 3.1. 📊 Pracownia metodologiczna: odwrócenie kierunku zależności po agregacji i wspólne wagi

**Czas:** 105 minut. **Materiały:** wydruk abstrakcyjnych tablic A–C, kalkulator, papierowa karta z dwiema warstwami, koperta z późniejszą informacją. Nie przeprowadzamy rzeczywistych badań psychologicznych ani hormonalnych, nie pobieramy materiału, nie stosujemy kwestionariuszy klinicznych, nie zbieramy informacji zdrowotnych i nie zmieniamy sposobu leczenia. Wszystkie liczby odnoszą się do fikcyjnego modelu statystycznego z etykietami X i Y. Nie są wynikami biologicznymi lub klinicznymi.

**Cele:** uczestnik potrafi obliczyć proporcje w dwóch warstwach oraz po ich agregacji, rozpoznaje odwrócenie kierunku zależności (paradoks Simpsona), odróżnia liczebność warstwy od jej wagi w wybranej populacji odniesienia. Potrafi wyjaśnić, że rachunek po standaryzacji nie dowodzi związku przyczynowego. Odróżnia zmienną poprzedzającą ekspozycję, wspólny skutek i modyfikator zależności. Przygotowuje uczciwy raport z kompletem mianowników, założeń oraz braków, bez przypisywania ludziom cech psychologicznych na podstawie kategorii biomarkera.

#### Teoria — agregat jest średnią ważoną, nie odpowiedzią na każde pytanie

W badaniach nad związkami między układem hormonalnym i psychiką istotna jest ocena kontekstu pomiaru, kolejności zdarzeń oraz możliwych zakłóceń. Grupowanie obserwacji może być przydatne, ale wynik po zsumowaniu grup nie musi być identyczny z wynikami w poszczególnych podgrupach. STROBE omawia potrzebę przejrzystego raportowania metod statystycznych, analiz w podgrupach oraz postępowania z czynnikami zakłócającymi [1,4]. Dokument jest standardem raportowania, nie gwarancją, że każda zapisana analiza jest poprawna.

Paradoks Simpsona nazywa sytuację, w której zależność po agregacji może różnić się od zależności w warstwach, nawet odwracając kierunek. Hernán, Clayton i Keiding (2011) podkreślają w analizie metodologicznej znaczenie struktury przyczynowej dla wyboru interpretacji i ostrzegają przed rozstrzyganiem problemu wyłącznie statystycznie [5]. Nie każda zmienna związana z obydwoma wynikami jest czynnikiem, który należy kontrolować. Podręcznik Cochrane opisuje, że kontrolowanie zmiennych zależnych od badanej ekspozycji albo interwencji może wprowadzać dodatkowe błędy [6]. Dlatego nie wolno utożsamiać stratygrafii z automatycznym usunięciem zakłócenia.

Na potrzeby ćwiczenia A i B są dwoma abstrakcyjnymi kategoriami X, Y oznacza wystąpienie określonej symbolicznej cechy, a W1 i W2 są dwoma poziomami warunków organizacyjnych odnotowanych w papierowym zadaniu. Nie odpowiadają one stężeniom hormonów, rozpoznaniom, płci, wiekowi, grupie terapii ani rzeczywistym predyktorom zdrowotnym. Autor modelu celowo dobiera liczby, aby pokazać zależność między proporcjami warstw a wynikiem sumarycznym. 

W najprostszym przypadku, gdy znamy wszystkie liczebności warstw, odsetek ogólny jest ilorazem sumy liczników i sumy mianowników. Można go również zapisać jako średnią proporcji warstw, ważoną udziałami liczebności tych warstw w danej grupie. Gdy grupy A i B mają różne udziały warstw, porównujemy ich średnie obliczone z różnymi wagami. Osobną operacją jest zastosowanie do obu grup tego samego, wcześniej określonego rozkładu wag. Wtedy otrzymujemy proporcje odnoszące się do wspólnego hipotetycznego składu, nie odsetki faktycznie zliczone w pierwotnych grupach.

#### 🔢 Przykład rozwiązany 1: dwa wyniki warstwowe i odwrócony agregat

| Warstwa | A: liczba Y / liczba kart | Odsetek A | B: liczba Y / liczba kart | Odsetek B |
|---|---:|---:|---:|---:|
| W1 | 9/10 | 90% | 80/100 | 80% |
| W2 | 20/100 | 20% | 1/10 | 10% |
| Razem | 29/110 | 26,36% | 81/110 | 73,64% |

**Krok 1:** porównujemy A z B w W1: 90−80 = +10 punktów procentowych. W W2: 20−10 = +10 p.p. Żaden z tych odsetków nie jest informacją o osobach rzeczywistych.

**Krok 2:** porównujemy agregaty. W A: 29/110 ≈ 26,36%; w B: 81/110 ≈ 73,64%. Różnica agregatów A−B wynosi około −47,27 p.p. Kierunek jest odwrotny względem obu porównań warstwowych.

**Krok 3:** analizujemy skład. A zawiera 10 kart W1 i 100 kart W2, podczas gdy B ma 100 kart W1 i 10 kart W2. W1 cechuje się w modelu większym udziałem Y. Zatem A jest złożona głównie z W2, a B głównie z W1. Wyniki łączne odpowiadają na pytanie o faktyczne proporcje w tych dwóch odmiennie złożonych grupach. Nie są błędne arytmetycznie; ich interpretacja jako porównania w identycznych warunkach byłaby nieuprawniona.

**Krok 4:** przyjmujemy fikcyjną, wspólną populację odniesienia z równą wagą W1/W2. Standaryzowana proporcja A = 0,5 × 90% + 0,5 × 20% = 55%. B = 0,5 × 80% + 0,5 × 10% = 45%. Różnica = +10 p.p. Nie oznacza to, że 55% ze 110 kart A miało Y. Jest to wynik ważony w hipotetycznym rozkładzie, nie liczebność faktycznie zaobserwowana.

**Krok 5:** zapisujemy wniosek: „Różnica w obu warstwach to +10 p.p., natomiast w pierwotnych, nierówno złożonych grupach wynosi −47,27 p.p. Przy wspólnych wagach 50/50 różnica wynosi +10 p.p. Kierunek agregatu zależy od składu grup. Model nie ustala przyczyn, nie szacuje efektu hormonalnego ani psychologicznego”.

#### Przykład rozwiązany 2: inna populacja docelowa, inny kontrast ważony

Karta K opisuje A i B w W1 oraz W2. W W1 proporcja A to 60%, B 40%, zatem różnica +20 p.p. W W2 A to 30%, B 40%, zatem różnica −10 p.p. 

W fikcyjnej populacji P, gdzie W1 ma wagę 80%, a W2 20%, otrzymujemy A = 0,8 × 60% + 0,2 × 30% = 54%, B = 40%, różnicę +14 p.p. W populacji Q, gdzie W1 ma wagę 20%, W2 80%, A = 0,2 × 60% + 0,8 × 30% = 36%, B = 40%, różnicę −4 p.p. 

W modelu stosowano te same proporcje warstwowe, lecz zmieniono hipotetyczny skład populacji. Znak kontrastu ważonego się zmienił, bo różnica A i B jest odmienna w obu warstwach. To pokazuje, jak ważne jest określenie, do jakiej hipotetycznej populacji odnosi się oszacowanie. Nie można wybierać rozkładu wag po obejrzeniu wyników tylko w celu wygenerowania pożądanego kierunku. W rzeczywistych analizach zasady i wybór populacji docelowej wymagają uzasadnienia metodologicznego. 

#### Przykład rozwiązany 3: pochodzenie zmiennej warstwowej

Rozważmy dwa odrębne, hipotetyczne diagramy. W pierwszym W może poprzedzać X oraz Y i wpływać na obie zmienne. W drugim W jest wspólnym skutkiem X i Y; przykładowo do fikcyjnego wykazu trafiają karty, które spełniły jedno z dwóch zależnych od X/Y kryteriów. Jeżeli wybierzemy tylko karty z takim W, możemy stworzyć zależność poprzez selekcję, nawet jeżeli w całym zbiorze jej nie było. Matematyczna możliwość policzenia proporcji w warstwie W nie mówi, który diagram opisuje rzeczywisty mechanizm. Odpowiedź wymaga odrębnych informacji o procesie powstawania danych i odpowiedniego modelu przyczynowego. 

```mermaid
flowchart TD
 A["Ustal pytanie, X, Y i pochodzenie W"] --> B["Osobno policz proporcje w warstwach"]
 A --> C["Oblicz proporcje surowe i skład grup"]
 B --> D["Porównaj kierunki i jawne mianowniki"]
 C --> D
 D --> E{"Czy wspólne wagi są uzasadnione?"}
 E -->|Tak w modelu| F["Policz kontrast ważony i opisz populację odniesienia"]
 E -->|Nie| G["Zachowaj wyniki osobno i zaznacz brak podstawy"]
 F --> H["Odrębnie oceń założenia przyczynowe"]
 G --> H
 H --> I["Raportuj niepewność bez wniosku klinicznego"]
```

**Tekst alternatywny:** zacznij od definicji pytania, X, Y i pochodzenia W. Oblicz proporcje w warstwach oraz w całych grupach, ze składem i mianownikami. Jeżeli wspólne wagi mają uzasadnienie, zastosuj je do obu grup i nazwij populację odniesienia. W przeciwnym wypadku zachowaj wyniki warstwowe osobno. Założenia przyczynowe rozpatruj niezależnie od wykonania rachunku, a ograniczenia przekaż jawnie.

#### ✍️ Praktyka samodzielna (40 minut)

1. W1: A 18/20, B 72/90. W2: A 18/90, B 2/20. Oblicz proporcje w warstwach, agregaty i odpowiadające im różnice A−B. Czy kierunek jest taki sam?
2. Z danych zadania 1 oblicz proporcje A/B z wagami W1=25%, W2=75% oraz z wagami 75%/25%. Oblicz różnice. Dlaczego otrzymane proporcje nie są odsetkami faktycznych kart A i B?
3. Karta M: w W1 A=70%, B=40%; w W2 A=20%, B=40%. Oblicz kontrasty przy wspólnych wagach 80/20 i 20/80. Wskaż różnicę celu populacji odniesienia i ograniczenie wnioskowania.
4. W tabeli N nieznana jest proporcja Y w A w warstwie W2. Recenzent podstawia 0, by wyliczyć standaryzację z wagą W2=50%. Oceń działanie. Dla niezależnej, hipotetycznej karty z W2 kompletną wyjaśnij różnicę między warstwowaniem według W poprzedzającego X/Y a wspólnego skutku X/Y.
5. Przygotuj raport 100–150 słów do prowadzącego o zadaniu 1 i modelu K. Podaj proporcje, kierunki i wagi oraz konsekwencję odmiennych populacji docelowych. Nie przypisuj związku psychologicznego konkretnej grupie biologicznej, nie proponuj badań na osobie ani zaleceń klinicznych.

#### 🔑 Klucz i rubryka 12 pkt

1. W1: 90% i 80%, +10 p.p.; W2: 20% i 10%, +10 p.p. Razem A=36/110≈32,73%, B=74/110≈67,27%, różnica około −34,55 p.p. Kierunek agregatu jest przeciwny do obu warstw.
2. Przy wagach 25/75 A=37,5%, B=27,5%, różnica +10 p.p.; przy wagach 75/25 A=72,5%, B=62,5%, różnica +10 p.p. Są to ważone proporcje odnoszące się do przyjętego składu, nie do faktycznego rozkładu kart.
3. 80/20: A=60%, B=40%, +20 p.p. 20/80: A=30%, B=40%, −10 p.p. Zmienność kontrastu zależy od wspólnych wag i różnego kontrastu w warstwach. Nie ma podstawy do przypisania tej różnicy mechanizmowi hormonalnemu.
4. Brak danych nie jest zerem. Nie obliczamy pełnego kontrastu przy użyciu podstawionej wartości. W wariancie drugim, gdzie W jest wspólnym skutkiem X i Y, warstwowanie może wprowadzać zależność selekcyjną. W przypadku wspólnej przyczyny kontrolowanie odpowiednio zdefiniowanego W może być istotne, ale wymaga uzasadnienia i nie gwarantuje braku innych zakłóceń.
5. Raport powinien zawierać wszystkie mianowniki, odwrócenie +10 w warstwach i −34,55 łącznie, a także +14/−4 p.p. z modelu K przy różnych wspólnych wagach. Wyraźnie określa, że w modelu nie oszacowano związku przyczynowego. 

Punktacja: zadanie 1 — 3 pkt; 2 — 2; 3 — 2; 4 — 3; 5 — 2. Próg formatywny proponowany 9/12, po korekcie błędów krytycznych związanych z przypisywaniem przyczyn klinicznych, stygmatyzacją lub samodzielnym projektowaniem badań na osobie. Nie jest to egzamin kwalifikacji klinicznych.

#### 🌍 Literatura i materiały wielojęzyczne

- [4] STROBE, [Explanation and Elaboration](https://journals.plos.org/plosmedicine/article?id=10.1371%2Fjournal.pmed.0040297), EN, 2007; przejrzyste raportowanie.
- [5] Hernán MA, Clayton D, Keiding N. [The Simpson's paradox unraveled](https://pubmed.ncbi.nlm.nih.gov/21454324/), EN, 2011; kontekst przyczynowy w interpretacji.
- [6] Cochrane Handbook, [Chapter 25: Assessing risk of bias in a non-randomized study](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-25), EN; zakłócenie, selekcja i ograniczenia.
- STROBE, [Translations](https://www.strobe-statement.org/translations/), zestaw wersji językowych z wydaniami m.in. chińskim; przekłady nie są niezależnymi badaniami.
- Cochrane Polska, [Jak interpretować przeglądy systematyczne?](https://poland.cochrane.org/pl/jak-interpretowac-przeglady-systematyczne), PL; miary efektu i niejednorodność.
- Cochrane, [行业赞助和研究结局](https://www.cochrane.org/zh-hans/evidence/MR000033_industry-sponsorship-and-research-outcome), ZH, 2017; inny przykład problemu wiarygodności i kontekstu, bez przypisywania wyniku do naszego modelu.
- McGill University, [Confounding and Standardization, BIOS601](https://www.medicine.mcgill.ca/epidemiology/hanley/bios601/ch-chapterPlusNotes-14.pdf), EN, Kanada, 2022; materiał dodatkowy o standaryzacji.
- Harvard Statistics 110, [Lecture 6: Monty Hall, Simpson's Paradox](https://www.youtube.com/watch?v=fDcjhAKuhqQ), YouTube, EN, 2013; zweryfikowano publiczny opis, nie odtwarzano materiału ani nie potwierdzono praw kopiowania. Alternatywa tekstowa: źródła 4–6.

Dostęp 25.12.2026. Nie zweryfikowano dopasowanych materiałów CS/SK/RU w tym przebiegu, nie zastępujemy ich anonimowymi źródłami. Materiał wymaga recenzji metodologa, endokrynologa i prowadzącego; nie testowano importu Moodle.

## 4. Pracownia C – sześć recenzji miniaturowych raportów

| Raport fikcyjny | Pytanie kontrolne | Wniosek do obrony |
|---|---|---|
| Jednorazowy pomiar i kwestionariusz nastroju | Czy znana jest kolejność zdarzeń? | Nie; wyłącznie związek przekrojowy |
| Kohorta 100 osób, 25 bez obserwacji końcowej | Kto i dlaczego odpadł? | 25% braków; możliwa selekcja |
| Próba randomizowana, wynik niezgodny z protokołem | Czy zmieniono wynik główny? | Sprawdzić rejestr i transparentność |
| Dwa laboratoria, inne metody | Czy wyniki są porównywalne? | Wymagana ocena zgodności metod |
| Wiele testów poznawczych, podano jeden dodatni | Ile było porównań? | Możliwe selektywne raportowanie |
| Wąska grupa studentów, wniosek o wszystkich pacjentach | Do kogo odnoszą się dane? | Ograniczona możliwość uogólnienia |

Z każdej karty przygotuj trzyzdaniowe podsumowanie: obserwacja, ograniczenie i warunek dalszego badania. Nie przypisuj osobom cech psychicznych na podstawie hormonów, płci ani jednego wyniku; unikaj stygmatyzacji. W zespole klinicznym znaczenie wyniku i ewentualną potrzebę diagnostyki ocenia właściwy specjalista, uwzględniając stan pacjenta.

## 5. Karta oceny końcowej

W formularzu zapisz: pytanie, projekt, populację, wynik główny, moment pomiaru, czynnik zakłócający, sposób obsługi braków, miarę efektu z niepewnością (jeśli podana), ograniczenie uogólnienia i zdanie o zastosowaniu. Wspólne omówienie powinno rozdzielać obserwację od hipotezy. Po 0–2 punkty za każde z pięciu kryteriów: projekt, jakość pomiaru, obliczenia, krytyka oraz granice praktyczne. Dla zaliczenia przykładowo 8/10, bez błędu przyczynowego i bez propozycji samodzielnego leczenia. Badania z udziałem ludzi wymagają właściwych procedur etycznych, ochrony danych i uprawnionego zespołu; kurs ich nie zastępuje.

## Literatura

1. STROBE Initiative. [Checklists for observational studies](https://www.strobe-statement.org/checklists/).
2. CONSORT Group. CONSORT 2025 statement: updated guideline for reporting randomised trials. BMJ. 2025;389:e081123. [Publikacja](https://www.bmj.com/content/389/bmj-2024-081123).
3. Stalder T, et al. Assessment of the cortisol awakening response: expert consensus guidelines. Psychoneuroendocrinology. 2016;63:414–432. doi:10.1016/j.psyneuen.2015.10.010. [PubMed](https://pubmed.ncbi.nlm.nih.gov/26563991/).

Dostęp: 24.12.2026. Materiał do niezależnej recenzji i próby importu.
