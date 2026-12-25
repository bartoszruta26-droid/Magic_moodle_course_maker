# 11.6. Sztuczna inteligencja w diagnostyce endokrynologicznej

Materiał edukacyjny do recenzji endokrynologa, specjalisty statystyki medycznej i próbnego importu Moodle. Wszystkie dane są syntetyczne; nie uruchamiamy modelu klinicznego, nie analizujemy prawdziwych obrazów ani dokumentacji pacjentów. Nie podejmujemy decyzji diagnostycznych i terapeutycznych na podstawie ćwiczeń.

## 1. Cele i przygotowanie

Uczestnik odróżnia klasyfikację, predykcję i wspomaganie interpretacji od rozpoznania choroby. Potrafi ocenić jakość danych, obliczyć czułość i swoistość, wyjaśnić wpływ częstości choroby na wartości predykcyjne, rozpoznać niedostateczną kalibrację i ograniczenia przenoszenia modelu do innej populacji. Przygotuj kalkulator, karty fikcyjnych raportów, arkusz macierzy pomyłek i checklisty STARD-AI i TRIPOD+AI. [1,2] To wytyczne raportowania badań, nie certyfikaty skuteczności narzędzia.

## 2. Przykładowe zastosowania

| Obszar | Potencjalna rola systemu | Weryfikacja niezależna |
|---|---|---|
| Wyniki hormonalne | Flaga niespójnych jednostek i braków | Metoda oznaczenia, zakres lokalny, pora, leki, kontekst |
| Klasyfikacja ryzyka | Ocena prawdopodobieństwa z wielu zmiennych | Populacja docelowa, punkt końcowy, kalibracja |
| USG tarczycy | Wspomaganie zaznaczania obszarów obrazu | Pełne badanie i opis odpowiednio uprawnionego lekarza |
| TK/MRI | Porządkowanie danych, pomiary wspomagane | Protokół, rozdzielczość, artefakty, ocena radiologa |
| Predykcja powikłań | Szacowanie ryzyka w określonym horyzoncie | Definicja zdarzenia, obserwacja, walidacja |
| System językowy | Streszczenie fikcyjnego raportu | Sprawdzenie każdego faktu ze źródłem |

Przy badaniu hormonalnym szczególnie istotna jest porównywalność metod i jednostek. Model uczony na oznaczeniach z jednego laboratorium może nie działać poprawnie w innym. Wynik algorytmu nie zastępuje oceny lekarskiej. WHO akcentuje nadzór człowieka, bezpieczeństwo, przejrzystość i sprawiedliwość. [3]

## 3. Pracownia A — macierz pomyłek (30 minut)

W fikcyjnym zbiorze A 1000 raportów, stan docelowy potwierdzono dla 100. Model zaznaczył 80 z nich; spośród 900 pozostałych zaznaczył błędnie 90. Nie są to rzeczywiste dane o chorobie endokrynologicznej ani parametry istniejącego urządzenia.

| Wynik | Stan docelowy obecny | Stan docelowy nieobecny |
|---|---:|---:|
| Dodatni | 80 | 90 |
| Ujemny | 20 | 810 |

- Czułość: 80/(80+20) = 80%.
- Swoistość: 810/(810+90) = 90%.
- PPV: 80/(80+90) = 47,06%.
- NPV: 810/(810+20) = 97,59%.

W zbiorze B 1000 raportów i częstość stanu 2%, załóżmy tę samą czułość i swoistość wyłącznie dla zadania matematycznego. Mamy 16 prawdziwie dodatnich, 4 fałszywie ujemne, 98 fałszywie dodatnich i 882 prawdziwie ujemne. PPV = 16/114 = 14,04%; NPV = 882/886 = 99,55%. Czułość i swoistość w realnym badaniu mogą również zmieniać się zależnie od populacji i spektrum choroby. Niższa PPV nie jest błędem rachunku, lecz skutkiem przyjętych założeń. Wynik dodatni nie przesądza o rozpoznaniu, a ujemny nie wyklucza choroby.

## 4. Pracownia B — kalibracja i przenoszenie modelu (25 minut)

Model predykcji fikcyjnego zdarzenia w ciągu roku przypisuje 50 raportom ryzyko 20%. Zdarzenie wystąpiło u 15 osób, czyli 30%. Oczekiwana liczba wynosi 10, obserwowana 15, różnica 5 zdarzeń, a różnica odsetka +10 punktów procentowych. W tej grupie model zaniża ryzyko. Nie wyciągaj z jednej grupy wniosku o całym modelu: potrzebne są większe zbiory, krzywa kalibracji i oszacowanie niepewności. Sama miara zdolności rozróżniania (np. AUROC) nie zastępuje oceny zgodności ryzyka przewidywanego z obserwowanym.

Przykład rozdzielenia zbiorów: raporty jednej osoby nie mogą trafiać jednocześnie do zbioru treningowego i niezależnego testowego w sposób powodujący przeciek informacji. Dane z innej placówki i okresu pozwalają badać przenośność. Raportowanie obejmuje wersję modelu, definicję punktu końcowego, kryteria włączenia, braki danych i metodę oceny. [1,2,4]

## 5. Pracownia C — stronniczość i kontrola obrazu (25 minut)

W fikcyjnej grupie A model przeoczył 6 z 60 raportów z obecnym stanem docelowym, w grupie B 8 z 20. Czułość odpowiednio 54/60 = 90% i 12/20 = 60%. Różnica 30 punktów procentowych wymaga zbadania, ale liczby są małe, a różnica może zależeć od składu populacji, jakości danych i innych czynników. Nie ustalaj progów indywidualnych wyłącznie na podstawie przynależności do grupy.

Karta jakości syntetycznego opisu USG: brak wersji aparatu, nieznana skala, częściowo obcięty opis i ocena AI bez uzasadnienia. Zadanie: wskazać luki i poprosić o pełny raport. Wyjaśnialność modelu (np. mapa wskazywanego obszaru) może pomóc prześledzić uwagę algorytmu, ale nie potwierdza poprawności diagnozy. Nie analizujemy faktycznych obrazów.

### 5.1. 🧠 Warsztat: brak odpowiedzi algorytmu, pokrycie i pozorna poprawa dokładności

**Cel:** rozwinąć krótką pracownię oceny jakości AI przez nauczenie czytania przypadków, w których system nie podał etykiety, odmówił odpowiedzi albo wystąpił błąd przetwarzania. Uczestnik odróżni pokrycie całego zbioru od dokładności wśród rozstrzygniętych odpowiedzi, niezależny wynik odniesienia od przewidywania modelu oraz brak odpowiedzi od wyniku ujemnego. Potrafi wyjaśnić, dlaczego poprawa odsetka poprawnych odpowiedzi może współwystępować ze spadkiem liczby osób, dla których odpowiedź jest dostępna.

**Organizacja i bezpieczeństwo:** 60 minut analizy wymyślonych tabel. Nie uruchamiamy modelu klinicznego lub generatywnego, nie korzystamy z oprogramowania diagnostycznego ani nie przesyłamy dokumentacji medycznej. Nie uczymy trenowania, strojenia parametrów, wdrażania lub zatwierdzania systemów AI. Wykonujemy wyłącznie czytanie i rachunek papierowych kart. Stany „A” i „B”, liczebności oraz wyniki są całkowicie abstrakcyjne; nie oznaczają chorób, rzeczywistej sprawności systemu, progów klinicznych ani zaleceń. W rzeczywistej opiece wynik systemu nie zastępuje odpowiedzialności człowieka i nie opóźnia pilnej pomocy.

##### 📚 Dlaczego odpowiedź „nie wiem” nie jest wynikiem ujemnym?

Kiedy system klasyfikacji ma rozróżnić dwie kategorie, zwykle omawia się wyniki dodatnie i ujemne oraz ich zgodność z wynikiem odniesienia. Cztery pola klasycznej macierzy pomyłek są użyteczne wtedy, gdy każda oceniana pozycja ma jednoznaczny wynik systemu i odpowiedni niezależny wynik odniesienia. Jednak rzeczywiste raporty mogą zawierać także inne statusy: brak etykiety, niejednoznaczność, odrzucenie danych wejściowych, błąd urządzenia albo brak późniejszego potwierdzenia. W takiej sytuacji prosta czteropolowa macierz przestaje przedstawiać cały przepływ obserwacji.

Świadomą abstencją (abstention) nazywa się w literaturze sytuację, w której system zgodnie ze zdefiniowaną metodą powstrzymuje się przed wydaniem określonej predykcji. Nie jest to synonim awarii, utraty łączności ani braku danych wejściowych. Wszystkie te sytuacje mogą jednak łączyć się z niedostępnością etykiety dla odbiorcy końcowego. Ocena badań powinna rozróżniać przyczyny. Nie klasyfikujemy przypadku odmowy jako ujemnego: odmowa mówi o działaniu systemu, a nie o obecności lub braku stanu biologicznego.

Drugim problemem jest brak informacji odniesienia. Model może podać etykietę, lecz niezależne sprawdzenie wyniku może nie być dostępne. Wówczas odpowiedź zwiększa pokrycie systemu, ale nie jest automatycznie poprawna. Wykonanie odpowiedzi, poprawność odpowiedzi i jej przydatność kliniczna to różne pytania. Kiedy raport nie podaje, dla jakiej liczby przypadków ustalono wynik odniesienia, nie można interpretować odsetka zgodności jako dokładności dla wszystkich uczestników badania.

Wytyczne STARD-AI z 2025 roku wspierają przejrzyste raportowanie badań trafności diagnostycznej wykorzystujących AI, a TRIPOD+AI z 2024 roku dotyczą raportowania modeli predykcyjnych. Dokument WHO z 2021 roku wskazuje między innymi na potrzebę nadzoru człowieka, przejrzystości, odpowiedzialności i uwzględniania równego dostępu. Żadna lista raportowania sama nie dowodzi bezpiecznego działania urządzenia. Publikacja *Second opinion needed: communicating uncertainty in medical machine learning* omawia niepewność i selektywne przewidywanie. Korzystamy z tych materiałów w celu nauczenia rzetelnej lektury, nie wdrożenia mechanizmu abstencji.

##### 🔎 Zdefiniuj pola, zanim wybierzesz mianownik

| Status karty | Czy system podał etykietę? | Czy znamy jej poprawność? |
|---|---|---|
| Odpowiedź i wynik odniesienia | Tak | Tak, w zakresie zdefiniowanego porównania |
| Odpowiedź, brak wyniku odniesienia | Tak | Nie ustalono |
| Jawna abstencja | Nie | Nie przypisujemy etykiecie poprawności |
| Błąd techniczny lub brak danych | Nie | Nie przypisujemy etykiecie poprawności |
| Raport niekompletny | Nie ustalono | Nie ustalono |

W tym ćwiczeniu pokrycie odpowiedzi oznacza iloraz liczby kart z wydaną etykietą przez liczbę wszystkich kart w badanej kohorcie. Dokładność warunkowa oznacza liczbę poprawnych etykiet przez liczbę etykiet, dla których znamy wynik odniesienia. W literaturze mogą być stosowane inne definicje, dlatego przy porównaniach zawsze trzeba ustalić, jakie przypadki włączono do mianownika. Nie używamy słowa „dokładność” bez informacji o rozstrzygniętych i nierozstrzygniętych przypadkach.

W szczególności błąd techniczny nie jest prawdziwie ujemnym ani fałszywie ujemnym wynikiem w zwykłej macierzy etykiet. Brak etykiety to oddzielny status. Jeżeli badanie ocenia cały proces w sposób z góry zdefiniowany i klasyfikuje brak odpowiedzi jako niepowodzenie procesu, wynik tego podejścia ma odrębną definicję. Nie wolno samodzielnie przenosić tej klasyfikacji na każdą analizę. W naszych kartach celowo pozostawiamy powody braku odpowiedzi oddzielnie i nie przypisujemy rezultatu klinicznego.

##### 🧮 Przykład rozwiązany: lepszy procent w rozstrzygniętych kartach

Dwie hipotetyczne wersje tabeli A i B dotyczą tych samych stu fikcyjnych rekordów. Zapisane etykiety mają w obu wariantach w pełni dostępny wynik odniesienia. Karty bez etykiety pozostają w pierwotnym zbiorze. Nie uruchomiono żadnego systemu.

| Kategoria | Wariant A | Wariant B |
|---|---:|---:|
| Poprawna etykieta | 72 | 54 |
| Niepoprawna etykieta | 28 | 6 |
| Jawna abstencja | 0 | 30 |
| Błąd lub brak odpowiedzi | 0 | 10 |
| Wszystkie karty | 100 | 100 |

W A pokrycie etykiet wynosi 100/100 = 100%, a poprawność warunkowa 72/100 = 72%. W B pokrycie wynosi (54+6)/100 = 60%, a poprawność wśród etykiet 54/60 = 90%. Jeżeli porównamy tylko 72% z 90%, drugi wariant wygląda korzystniej. Jednak 40 kart nie ma odpowiedzi, a liczba potwierdzonych poprawnych etykiet w całej kohorcie zmniejszyła się z 72 do 54. Odsetek potwierdzonych poprawnych etykiet w całej kohorcie wynosi 54/100 = 54%. Nie jest to to samo co dokładność warunkowa 90%. Nie można także stwierdzić, jaki byłby wynik kliniczny pozostałych 40 osób, ponieważ nie ma żadnych takich danych. Nie nazywamy tego „skutecznością leczenia” ani nie uznajemy na tej podstawie żadnego wariantu za właściwy klinicznie.

Ważne jest zachowanie osobnego licznika abstencji i błędu technicznego. Jeżeli wszystkie 40 kart bez odpowiedzi przedstawiono by jako celową ostrożność systemu, zniknęłaby informacja o dziesięciu błędach lub brakujących danych. Jeżeli natomiast wszystkie zaklasyfikowano by jako błędy etykiety, nie odróżnilibyśmy przypadków powstrzymania się od wydania etykiety. Odmienność tych kategorii może mieć znaczenie dla organizacji opieki, ale nie rozstrzygamy tutaj, jak taki proces kliniczny powinien przebiegać.

##### ✏️ Drugi przykład: odpowiedź wydana, ale brak weryfikacji

Fikcyjna tabela C składa się z 50 kart. Etykietę wydano dla 40. Wśród nich 30 ma niezależny wynik odniesienia; 24 odpowiedzi są poprawne i sześć niepoprawne. Pozostałe dziesięć etykiet nie ma potwierdzenia. Dziesięć kart z całej kohorty nie otrzymało etykiety.

Pokrycie odpowiedzi wynosi 40/50 = 80%. Pokrycie rozstrzygnięcia poprawności wśród wydanych etykiet wynosi 30/40 = 75%. Dokładność warunkowa przy ustalonym wyniku odniesienia wynosi 24/30 = 80%. Potwierdzone poprawne etykiety w całej kohorcie to 24/50 = 48%. Dwie liczby 80% powtarzają się, ale dotyczą innych liczników i mianowników. Nie wolno traktować ich zamiennie. Logiczny zakres poprawności wśród wydanych 40 etykiet, bez żadnego założenia o dziesięciu niezweryfikowanych, wynosi od 24/40 do 34/40, czyli 60–85%. Nie jest to statystyczny przedział ufności ani ocena skuteczności procesu klinicznego. Nie ustalamy poprawności kart, którym nie przypisano żadnej etykiety; odpowiedź nie została wydana i nie jest możliwa do porównania.

Przykładowy wpis: „W kohorcie 50 kart etykietę uzyskało 40 (80%). Wynik odniesienia dla wydanej etykiety ustalono w 30 (75% wydanych). Zgodność potwierdzono w 24 z 30 (80% zweryfikowanych). Dziesięć wydanych etykiet pozostaje niezweryfikowanych, a dziesięć kart bez etykiety. Nie można z tych danych wywnioskować poprawności wszystkich odpowiedzi ani ich przydatności klinicznej”.

##### 🗺️ Diagram czytania fikcyjnego raportu

```mermaid
flowchart TD
 A["Wszystkie fikcyjne rekordy w ocenie"] --> B{"Uzyskano etykietę modelu?"}
 B -->|Tak| C["Odpowiedź dodatnia lub ujemna"]
 B -->|Nie| D["Odmowa, błąd lub brak odpowiedzi osobno"]
 C --> E{"Znany niezależny wynik odniesienia?"}
 E -->|Tak| F["Ocena zgodności na rozstrzygniętych"]
 E -->|Nie| G["Brak weryfikacji, nie zaliczaj do poprawnych"]
 D --> H["Raportuj pokrycie i przyczyny"]
 F --> H
 G --> H
 H --> I["Opis bez decyzji klinicznej"]
```

Alternatywa tekstowa: zaczynamy od wszystkich kart. Rozdzielamy karty z wydaną etykietą i bez etykiety, a w tej drugiej kategorii rozróżniamy przyczyny. Dla kart z wydaną etykietą sprawdzamy, czy istnieje niezależny wynik odniesienia. Jeśli tak, można opisać zgodność w podzbiorze; jeśli nie, oznaczamy brak weryfikacji. Raportujemy pokrycie, przyczyny braków i ograniczenia, nie podejmując decyzji klinicznej.

##### 📝 Ćwiczenia

1. **Pokrycie:** w 80 kartach jest 50 etykiet poprawnych, 10 błędnych i 20 przypadków bez etykiety. Wynik odniesienia jest znany dla wszystkich wydanych etykiet. Oblicz pokrycie, poprawność warunkową i odsetek potwierdzonych poprawnych etykiet w całym zbiorze.
2. **Brak odniesienia:** system wydał 30 etykiet w zbiorze 40 kart. Wśród nich 20 zweryfikowano i 16 uznano za poprawne. Oblicz pokrycie i poprawność wśród zweryfikowanych etykiet. Podaj logiczne granice poprawności wśród wszystkich 30 odpowiedzi.
3. **Przyczyny braku:** w tabeli F brak odpowiedzi wystąpił u 12 kart: w pięciu jawna abstencja, w czterech błąd techniczny, a w trzech przyczyna nieznana. Czy wolno opisać, że system „ostrożnie odmówił” w dwunastu przypadkach? Podaj poprawny zapis.
4. **Równe odsetki, odmienny dostęp:** grupa G i H liczą po 20 kart. W G wydano 20 etykiet, z czego 18 jest poprawnych; w H wydano 10 etykiet, z czego 9 poprawnych. Oblicz oba wskaźniki i wyjaśnij, dlaczego sama poprawność warunkowa nie opisuje różnicy między grupami.
5. **Raport bez fałszywej pewności:** popraw hasło „algorytm ma 90% skuteczności dla wszystkich pacjentów” dla wariantu B z przykładu. Zachowaj mianowniki, statusy i granice.

##### ✅ Klucz odpowiedzi

1. Pokrycie = 60/80 = 75%. Poprawność warunkowa = 50/60, około 83,3%. Potwierdzone poprawne w całości = 50/80 = 62,5%. Trzy różne wskaźniki.
2. Pokrycie = 30/40 = 75%; poprawność w zweryfikowanych = 16/20 = 80%. Logiczne granice wśród wydanych = 16/30, około 53,3%, do 26/30, około 86,7%. Nie jest to przedział ufności.
3. Nie. Pięć abstencji, cztery błędy techniczne i trzy nieustalone przyczyny, razem 12 kart bez etykiety. Tylko pięć zostało oznaczonych jako celowe powstrzymanie predykcji.
4. G: pokrycie 100%, poprawność 90%. H: pokrycie 50%, poprawność 90%. Choć odsetek zgodności wśród wydanych jest równy, w H połowa kart nie ma etykiety. Nie ustalamy przyczyny na podstawie grupy i nie obliczamy progów dla konkretnych osób.
5. „W fikcyjnym wariancie B wydano 60 etykiet na 100 kart; 54 z tych 60 były zgodne z wynikiem odniesienia (90%). Trzydzieści kart ma status abstencji, dziesięć błąd/brak odpowiedzi. Wynik opisuje poprawność wśród wydanych etykiet, nie skuteczność kliniczną dla całej kohorty”.

**Rubryka (10 punktów dydaktycznych):** po dwa punkty za ćwiczenie, jeden za prawidłowy rachunek lub klasyfikację, drugi za uzasadnienie i jawne ograniczenia. Odpowiedzi proponujące użycie rzeczywistego modelu do decyzji medycznej, przesłanie danych pacjentów lub automatyczne utożsamienie braku wyniku z brakiem choroby wymagają korekty niezależnie od punktów. Akceptujemy odpowiedź ustną albo tekstową; diagram nie musi być renderowany.

##### 🌍 Źródła i materiały uzupełniające

**Zawodowe i naukowe:** [STARD-AI, 2025](https://www.nature.com/articles/s41591-025-03953-8) oraz [EQUATOR Network](https://equator-network.org/reporting-guidelines/stard-ai/), angielski: zakres raportowania badań trafności; [TRIPOD+AI, 2024](https://www.bmj.com/content/385/bmj-2023-078378), angielski: jawne raportowanie predykcji; [WHO, Ethics and governance of AI for health, 2021](https://www.who.int/publications/i/item/9789240029200), angielski; [Second opinion needed, 2020](https://www.nature.com/articles/s41746-020-00367-3), angielski: rozróżnienie niepewności i selektywnej predykcji. Nie proponujemy implementacji metod z publikacji.

**Media:** [Radio Naukowe – Czy możemy ufać sztucznej inteligencji?, 09.09.2026](https://www.youtube.com/watch?v=Zbc1-fSZQq0), polskojęzyczna rozmowa z Przemysławem Bieckiem z Politechniki Warszawskiej o wiarygodności i niezależnej weryfikacji; [AI w medycynie – wykład prof. Grzegorza Nalepy](https://www.youtube.com/watch?v=US9gH82kGDI), polski, indeksowany jako materiał z 2023 r., edukacyjny kontekst wyzwań AI w medycynie; [STARD AI Checklist for Diagnostic Accuracy Study](https://www.youtube.com/watch?v=6yOsOkmizPg), opis anglojęzyczny, Joseph Liyaskar według tytułu, indeksowany jako materiał z 2025 r. Ostatni materiał nie ma dostatecznie pełnej informacji o afiliacji, służy wyłącznie jako pomoc w odnalezieniu terminologii, nie źródło twierdzeń zawodowych. Sprawdzono indeksowane adresy i opisy 25.12.2026, filmów nie odtwarzano w całości. Nie znaleziono odpowiednio zweryfikowanych filmów czesko-, słowacko-, rosyjsko- ani chińskojęzycznych w tym wąskim zagadnieniu; pominięto je.

**Wniosek:** dobra liczba warunkowa nie oznacza dobrego pokrycia. Pełny raport pokazuje, ile było kart, ile odpowiedzi, ile niezależnych weryfikacji oraz dlaczego pewnych przypadków nie rozstrzygnięto.

## 6. Sześć przypadków

| Fikcyjna sytuacja | Właściwa odpowiedź |
|---|---|
| Model myli nmol/l z inną jednostką | Zablokuj wykorzystanie wyniku, zweryfikuj źródło i jednostki. |
| Algorytm pomija porę pobrania hormonu | Uzupełnij metadane; nie interpretuj wyniku bez kontekstu. |
| Model oceniony wyłącznie przez twórców na danych treningowych | Wymagaj niezależnego testu i oceny populacji. |
| System wskazuje zmianę obrazową bez raportu radiologa | Nie uznawaj flagi za diagnozę; konieczna ocena specjalistyczna. |
| Program językowy dopisuje nieistniejącą wartość | Porównaj z oryginałem, oznacz błąd, nie przekazuj niezweryfikowanego raportu. |
| Osoba zgłasza nagłe ciężkie objawy, model daje niski wynik | Priorytet oceny klinicznej i pilnej pomocy, nie wyniku AI. |

## 7. Karta audytu i ocena

Zapis: cel systemu, wersja, dane wejściowe, typ błędu, populacja docelowa, niezależny wynik, ograniczenia, osoba odpowiedzialna, sposób zgłoszenia nieprawidłowości. Dane pacjentów nie trafiają do niezatwierdzonych systemów. Zasady GMLP opisują potrzebę kontroli jakości przez cały cykl życia urządzenia, z uwzględnieniem interakcji człowieka z modelem. [4] Pięć kryteriów po 0–2: poprawne obliczenia, jakość danych, ocena generalizacji, świadomość stronniczości, granice zastosowania. Próg dydaktyczny 8/10; decyzja kliniczna bez nadzoru wymaga ponownego omówienia. Nie oznacza kwalifikacji do wdrażania urządzenia medycznego.

## 8. Źródła

1. STARD-AI Group. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence. Nat Med. 2025. [Publikacja](https://www.nature.com/articles/s41591-025-03953-8).
2. Collins GS i wsp. TRIPOD+AI statement. BMJ. 2024;385:e078378. [Publikacja](https://www.bmj.com/content/385/bmj-2023-078378).
3. WHO. Ethics and governance of artificial intelligence for health. 2021. [Wytyczne](https://www.who.int/publications/i/item/9789240029200).
4. FDA/IMDRF. Good Machine Learning Practice for Medical Device Development: Guiding Principles. 2025. [FDA](https://www.fda.gov/medical-devices/software-medical-device-samd/good-machine-learning-practice-medical-device-development-guiding-principles).
