# 4.1. 🧩 Pracownia pojęciowa: wzorzec, odniesienie i zgodność relacji w różnych materiałach

Samodzielny, nieoceniany materiał dodatkowy do modułu 4, temat 4.1, w którym program wymienia metody oznaczeń, interferencje i porównywalność. **Nie opisuje żadnej procedury laboratoryjnej, oceny próbek ani interpretacji rzeczywistych badań.** Uczymy się znaczenia pojęć na kartach fikcyjnego archiwum. Nie ma materiału biologicznego, urządzeń, danych osób, stężeń, wartości klinicznych, kryteriów diagnostycznych ani progów. Nie wykonuje się rzeczywistych pomiarów, kalibracji, weryfikacji ani eksperymentów. Litery nie kodują nazw analitów ani metod medycznych. Wszystkie relacje są z góry zapisane w tekście jako wynik wymyślonej reguły gry.

## 🎯 Dlaczego znaczenie wzorca nie jest tym samym co zgodność relacji?

W słownictwie metrologicznym materiał odniesienia wiąże się z określonymi cechami, odpowiednią jednorodnością, stabilnością oraz wskazanym zastosowaniem. Certyfikowany materiał odniesienia ma dodatkowo określone udokumentowane wartości cech oraz ich niepewność i spójność pomiarową. Pojęcie komutabilności materiału odniesienia (VIM3 5.15) odnosi się natomiast do tego, czy zależność między wynikami uzyskiwanymi określonymi sposobami dla tego materiału odpowiada relacji obserwowanej dla innych określonych materiałów. Nie jest to synonim stabilności, certyfikacji, identyczności wyników ani uniwersalnej przydatności. Kontekst, rodzaj wielkości i zakres porównania są częścią znaczenia. Te informacje pochodzą z JCGM 200:2012 i objaśnień NIST. Nie przedstawiamy sposobu ustalania komutabilności rzeczywistego materiału ani kryteriów, na których opiera się taka ocena. To specjalistyczna kwestia pozostająca poza niniejszą praktyką.

Spróbujmy odczytać analogiczną, **wyłącznie umowną relację treści**. W bibliotece gier językowych znajdują się zwykłe karty oznaczone O oraz przykładowe karty oznaczone P. Dwa fikcyjne katalogi X i Y przypisują im różne symbole. Reguła R mówi z góry, jakie pary symboli są zgodne z zadanym opisem. Nie obliczamy progów, rozrzutu, tolerancji, czułości ani jakości metod pomiarowych. Nie projektujemy także sposobu wytwarzania kart. Czytamy gotową fabułę i rozróżniamy trzy niezależne właściwości oraz ich zakres.

| Pole | Treść | Czego nie rozstrzyga |
|---|---|---|
| W — właściwość | na karcie określono zadany symbol lub znaną cechę | czy zachowuje relację w dwóch katalogach |
| S — stabilność opisu | treść nie zmienia się w dwóch wskazanych wersjach | czy relacja dotyczy innych kart |
| R — relacja | para odczytów odpowiada z góry zadanej regule | czy każdy katalog ma identyczny symbol |
| Z — zakres | rodzaj kart, nazwy katalogów i wersja reguły | czy można uogólnić na trzeci katalog albo inną kategorię |

W oznacza treść właściwości w zabawie papierowej, nie certyfikat metrologiczny. S oznacza jedynie to, że w opisie występuje deklaracja jej utrzymania w dwóch wersjach. R odpowiada pytaniu, czy karty zachowują relację zdefiniowaną w modelu. Żadna z tych rubryk nie jest badaniem. Opisujemy to, co już wpisano w fikcyjnych danych. W realnej metrologii pojęcia wymagają znacznie większej precyzji i odrębnych źródeł; proste ćwiczenie nie jest ich pełnym odwzorowaniem.

W praktyce rozumienia pojęć najpierw należy wskazać, o której właściwości mowa. Czy twierdzenie dotyczy samej karty odniesienia, sposobu jej opisu przez dwa katalogi, czy też relacji pomiędzy zapisami dla innych kart? Dopóki te pytania pozostają wymieszane, nawet informacja o prawidłowej treści wzorca może prowadzić do nieuprawnionego uogólnienia. 

## ✅ Rozwiązany przykład – zgodność nie oznacza identyczności

Fikcyjna gra posiada zwykłe karty O1, O2, O3 oraz dwie karty przykładowe P1 i P2. Katalog X używa znaków koło (K) i trójkąt (T), katalog Y używa znaków kwadrat (Q) i romb (D). Reguła R0 podana w instrukcji gry stwierdza, że pary K/Q i T/D odpowiadają sobie; identyczność graficzna nie jest wymagana. Oto zadana treść:

| Karta | Kategoria | X | Y | Opis dodatkowy |
|---|---|---|---|---|
| O1 | zwykła | K | Q | R0 |
| O2 | zwykła | T | D | R0 |
| O3 | zwykła | K | Q | R0 |
| P1 | przykładowa | K | Q | przypisany symbol K; opis stabilny |
| P2 | przykładowa | K | D | przypisany symbol K; opis stabilny |

P1 i P2 mają ten sam przypisany znak K w katalogu X i według fabuły oba zachowały opis bez zmiany. P1 występuje również w parze K/Q, zgodnej z R0. P2 tworzy K/D, której R0 nie przewiduje. Dla tej reguły i tych dwóch katalogów P2 nie reprezentuje zachowania zadanych zwykłych kart. P1 natomiast zachowuje wskazaną relację. Nie stwierdzamy przydatności do jakiegokolwiek rzeczywistego zastosowania; jest to wyłącznie czytanie reguły symbolicznego katalogu.

Redaktor popełnia dwa błędy: „P2 jest stabilna, więc zachowuje R0” oraz „P1 zawiera różne znaki, więc katalogi są niezgodne”. Pierwszy myli S i R. Drugi przyjmuje kryterium identyczności znaków zamiast relacji zapisanej w regule. Wzorcowy podpis: „P2 według danych pozostaje stabilna w X, ale jej para K/D nie odpowiada R0 dla zwykłych kart. P1 ma nieidentyczne znaki K i Q, lecz są one zgodne ze zdefiniowaną relacją”. To rozróżnienie nie wymaga żadnej analizy stężeń, wyznaczania granic błędu ani wykonywania badań.

![Cztery pola: przypisana właściwość, trwałość opisu, zgodność par i zakres katalogów.](../assets/4_1_praktyka_mapa_relacji_wzorca.svg)

```mermaid
flowchart TD
  A["Zadana karta przykładowa"] --> W["W: przypisana cecha"]
  A --> S["S: trwałość opisu"]
  A --> R["R: para zgodna z regułą"]
  Z["Z: wskazane katalogi i kategoria"] --> R
  W --> N["Odrębne wnioski"]
  S --> N
  R --> N
```

Alternatywa tekstowa: cecha przypisana i trwałość opisu nie rozstrzygają relacji. Relację ocenia się wyłącznie dla określonych katalogów i kategorii. Zapis końcowy zachowuje cztery osobne pola.

## Stacja 1. Różne pojęcia, różne opisy

W fikcyjnej redakcji pojawiają się karty A1–A5:

| Karta | Przypisany znak X | Trwałość w opisie | X/Y |
|---|---|---|---|
| A1 | K | tak | K/Q |
| A2 | K | tak | K/D |
| A3 | T | nie podano | T/D |
| A4 | T | tak | T/Q |
| A5 | nie podano | nie podano | K/Q |

Obowiązuje R0 z przykładu. Uzupełnij osobno W (czy przypisano znak?), S (czy opisana trwałość?) i R (czy para odpowiada R0?). Odróżnij nadany wcześniej znak od tego, jaki znak pojawia się w podanej parze. A5 nie ma zadanej wartości przypisanej, chociaż podano jej parę odczytów. Wskaż kartę, dla której pozytywny wynik R występuje mimo braku informacji S, i kartę z potwierdzonymi W/S, ale nieprawidłową parą R. Napisz, dlaczego samo określenie „sprawdzona karta” jest zbyt nieprecyzyjne, nie wskazuje bowiem, jakie pole sprawdzono.

Ułóż dwa krótkie komunikaty do czytelnika: jeden o A3, drugi o A2. Powinny różnić się nie tylko oznaczeniem karty, ale także treścią uzasadnienia. Nie dopisuj wzorcowej certyfikacji ani aktualności w innym katalogu, jeśli nie ma ich w zadaniu. 

## Stacja 2. Ta sama relacja, inna kategoria

W innym rozdziale gry zwykłe karty należą do kategorii ilustracja I albo tekst Tt. Dwa katalogi X i Y stosują odmienne, już zadane reguły: dla ilustracji R1 pary K/Q i T/D; dla tekstu R2 pary K/D i T/Q. Nie ustalamy tych reguł z danych, nie weryfikujemy żadnych rzeczywistych metod. Porównujemy jedynie zapisane przykłady.

| Karta | Kategoria w modelu | X/Y |
|---|---|---|
| B1 | I | K/Q |
| B2 | Tt | K/Q |
| B3 | I | T/D |
| B4 | Tt | T/Q |
| B5 | brak informacji | K/Q |

Przy każdej karcie wpisz właściwą regułę, a następnie „odpowiada”, „nie odpowiada” lub „nie da się określić”. Wyjaśnij różne statusy B1 i B2 mimo identycznej pary symboli. W przypadku B5 nie wybieraj automatycznie reguły ilustrowanej tylko dlatego, że wtedy otrzymujemy pozytywny wynik. Zaproponuj dwa hipotetyczne uzupełnienia metadanych i zapisz wynik zależny od każdego z nich. Nie nazywaj karty „uniwersalnie zgodną” lub „uniwersalnie niezgodną”.

Przeredaguj zdanie: „Każda para K/Q jest zgodna”. Zachowaj dokładną regułę, kategorię i zakres tej wypowiedzi. Pokaż, że to nie zmiana znaku ani nie zmiana trwałości karty odpowiada tutaj za różnicę w ocenie relacji, lecz zmiana kontekstu.

## Stacja 3. Dwa katalogi nie są trzema

Katalog Z stosuje znaki M i N. W fikcyjnym modelu podano dwie niezależne relacje: X/Y według R0, X/Z według R3 (K/M i T/N). Karty C1–C4:

| Karta | X | Y | Z |
|---|---|---|---|
| C1 | K | Q | M |
| C2 | K | Q | N |
| C3 | T | D | nie podano |
| C4 | T | Q | N |

Rozstrzygnij osobno R0 i R3. C2 pokazuje, że poprawność w X/Y nie przesądza poprawności X/Z. C3 pozwala rozstrzygnąć tylko R0; nie odgaduj Z ze znaku Y. C4 ma odwrotną kombinację do C2. W każdym przypadku napisz krótki wniosek z nazwami katalogów, których ten wniosek dotyczy.

Następnie redaktor wprowadza zdanie „C1 ma zgodność pomiędzy wszystkimi trzema katalogami”. Zwróć uwagę, czy faktycznie zdefiniowano relację Y/Z. W modelu istnieją tylko X/Y i X/Z. Choć można w szczególnych modelach zdefiniować regułę pochodną na podstawie tych relacji, nie wynika to z samego nieprecyzyjnego hasła „wszystkie trzy”. Przygotuj ostrożniejszy wniosek. Nie rozszerzaj zakresu na inne wersje i nie utożsamiaj dwóch sprawdzeń z trzecim, niewykazanym sprawdzeniem.

## Stacja 4. Korekta wersji, a nie zmiana właściwości

Karta D1 ma symbol X=K, Y=Q i przypisaną cechę K, opisaną jako trwała. R0: K/Q i T/D. W nowej wersji instrukcji R4 przewiduje K/D i T/Q. Właściwości D1 i jej para w obu wersjach pozostają takie same. D2 natomiast w R0 miała K/Q, a późniejsza karta D2' podaje K/D, przy czym instrukcja R0 pozostaje niezmieniona.

Dla D1 rozdziel zmianę reguły od zmiany treści karty. Dla D2/D2' rozdziel zmianę pary od zmiany reguły. W obu sytuacjach wynik relacji może przejść z „odpowiada” do „nie odpowiada”, lecz nie jest to dowód tej samej przyczyny. Wersja D1 nie wykazuje fizycznej zmiany obiektu; zmieniła się zasada oznaczania. D2' ma inną informację w zapisanej parze, ale nie ustalamy z tej informacji, dlaczego ją zmieniono. 

Ułóż dwa sprostowania oznaczone identyfikatorem wersji. Jedno ma zawierać „zmiana reguły interpretacji”, drugie „zmiana zapisanej pary”. Nie usuwaj wcześniejszego wyniku, jeśli był poprawny w poprzedniej wersji. W katalogu zachowujemy historię znaczenia tekstów, nie dane rzeczywistych próbek.

## Stacja 5. Recenzja uniwersalnego zapewnienia

Fikcyjny wydawca przedstawia reklamową kartę E: „Nasza przykładowa karta ma przypisany symbol i jest trwała, zatem zachowuje identyczny wynik w każdym katalogu”. Do dyspozycji masz wynik P1 z przykładu. Napisz recenzję, w której osobno nazwiesz W, S, R i Z. Wzorcowy kierunek: nie identyczność znaków, ale zgodność relacji dla wskazanych dwóch katalogów w określonym rodzaju kart. Ustal, których elementów zdania E nie wynika z podanej relacji. W szczególności sprawdź, czy podano dowód dotyczący „każdego katalogu”. 

Następnie przygotuj trzy opisy: pierwszy wiernie opisuje przypisaną właściwość, drugi opisuje jej deklarowaną trwałość, trzeci precyzuje zakres pary zgodnej z R0. Dodaj granicę: model karty P1 nie potwierdza żadnej właściwości laboratoryjnej. Nie wyciągaj wniosków o metodach medycznych, ich przydatności, rzeczywistych materiałach, zgłoszeniach lub wynikach ludzi. 

## 🎮 Interaktywna samokontrola i materiały

[H5P: mapa W/S/R/Z](../h5p/4_1_praktyka_mapa_relacji_wzorca.h5p), cztery hotspoty, cztery fazy, własny GIF bez dźwięku oraz trzy pytania z feedbackiem. Pakiet sprawdzony statycznie; importu i działania w Moodle nie potwierdzono. Pełny odpowiednik tekstowy w przykładzie, diagramie i kluczu. [Klucz do ćwiczeń](4_1_praktyka_relacja_wzorca_zakres_klucz.md), [samotest 12 pytań](4_1_praktyka_relacja_wzorca_zakres_samotest.md). Są poza bankami egzaminu; nie przyznajemy ocen.

🌍 **Źródła i multimedia**:

- JCGM, [VIM3 5.13](https://jcgm.bipm.org/vim/en/5.13.html), [5.14](https://jcgm.bipm.org/vim/en/5.14.html) i [5.15](https://jcgm.bipm.org/vim/en/5.15.html), EN, wydanie 2012, metrologiczne definicje, nie procedury tego warsztatu.
- NIST, [Reference materials](https://www.nist.gov/reference-materials), EN, ogólne rozróżnienie pojęć materiałów odniesienia.
- NIST, [What is a Standard Reference Material or SRM?](https://www.youtube.com/watch?v=CiTcXpOWcr8), EN, ok. 2022 według metadanych, data dokładna niewskazana; ogólna rola materiałów odniesienia.
- NIST, [NIST Traceability](https://www.youtube.com/watch?v=yhAXEp-CvO4), EN, ok. 2012 według metadanych, dokładna data niewskazana; kontekst spójności pomiarowej w technice, nie procedura kliniczna.
- IFCC/JCTLM, [IFCC eNews, czerwiec 2018, s. 6](https://cms.ifcc.org/media/477356/ifccenewsjune2018.pdf#page=6), EN, informacja o dwóch webinarach Vincenta Delatoura (Francja); odsyłacz do publikacji zapowiadającej media, nie zweryfikowano playera. Dla czytelnika jedynie kontekst terminologii, nie plan badania.
- Weryfikacja obejmuje publiczne metadane i opisy, bez oglądania. Licencji na kopiowanie materiałów medialnych nie potwierdzono. Nie osadzamy filmów, dźwięku lub cudzych grafik. Własne wizualizacje przedstawiają umowne pary znaków; nie są obrazami laboratoryjnymi.
