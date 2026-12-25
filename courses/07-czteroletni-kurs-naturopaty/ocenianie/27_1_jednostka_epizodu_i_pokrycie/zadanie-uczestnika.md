# 27.1 — zadanie oceniane: czas pokryty informacją, zdarzenie i nakładanie przedziałów

Powiązanie z lekcją [27.1 — Diagnostyka pulmonologiczna](../../27_1_diagnostyka_pulmonologiczna.md), szczególnie stacjami I, III i IV: kontekst czasowy, jakość raportu i bezpieczne przekazywanie informacji. Uzupełnia pracownię dni i zdarzeń przez ocenę przedziałów czasu, których dotyczy informacja. **80 minut, 12 punktów.** Wszystkie przypadki, wielkości i oznaczenia są sztucznie skonstruowane. Nie wykonujemy żadnych manewrów oddechowych, obserwacji rzeczywistych osób, ekspozycji czy pomiarów. Nie sporządzamy rozpoznania ani zaleceń leczenia. 

## 📘 Wiedza przed zadaniem

Wywiad może zawierać pytania o czas pojawienia się dolegliwości, ich częstotliwość, trwanie i ograniczenia czynności. To odmienne własności informacji. Źródła kliniczne, w tym opracowanie WHO dotyczące astmy, opisują zmienność objawów i ich różne możliwe konteksty. Nie oznacza to, że rozpoznanie choroby wynika z samego rozkładu czasowego ani że dwa identyczne rozkłady mają identyczną przyczynę. FDA opisuje znaczenie okresu retrospekcji w projektowaniu narzędzi raportowania doświadczeń osoby. Pytanie o godzinę, dzień lub tydzień odpowiada na różne pytania. Nie należy samodzielnie zmieniać zakresu zatwierdzonego narzędzia ani przypisywać uzyskanej liczbie znaczenia, którego to narzędzie nie posiada.

W tej pracowni wszystkie przedziały oznaczają abstrakcyjny status X zapisany na osi T. Nie jest to rzeczywisty objaw, stan fizjologiczny, odczyt urządzenia ani obserwacja kliniczna. Jednostki czasu są umowne. Celem jest odróżnienie sumy długości wpisów od długości ich unii oraz wyjaśnienie, dlaczego kompletność czasu nie jest tym samym co kompletność liczby zdarzeń. Tym samym uczymy poprawnego opisu raportów, a nie sposobu prowadzenia klinicznego dziennika.

Przedział [2,5) rozpoczyna się w 2 i kończy tuż przed 5, ma długość 3. Zapis półotwarty służy wyłącznie uniknięciu podwójnego liczenia granicy na osi. Przedziały [2,5) i [4,8) mają wspólną część [4,5), długości 1. Suma długości wpisów wynosi 3 + 4 = 7, a długość unii 6. Suma odpowiada pytaniu o całkowitą długość wszystkich osobnych zapisów, natomiast unia odpowiada pytaniu, przez ile czasu co najmniej jeden zapis obejmował dany punkt. Nie są to zamienne wielkości.

Dla dwóch abstrakcyjnych etykiet X i Y możemy obliczyć część wspólną X ∩ Y, ich unię X ∪ Y oraz fragmenty występujące wyłącznie pod jedną etykietą. Nie oznacza to, że etykiety są dwiema chorobami lub że jedna powoduje drugą. W przypadku dwóch relacji o tym samym zdarzeniu trzeba zachować źródła i rozpoznać wspólny identyfikator, nie deduplikować automatycznie tylko na podstawie nakładania czasu. Zbieżność czasu nie dowodzi identyczności zdarzeń. Brak zapisu nie oznacza potwierdzonej nieobecności.

### Przykład rozwiązany (niepunktowany)

Okno planowane P ma długość 12 (od 0 do 12). Informacja rozstrzygnięta R obejmuje [0,5) oraz [7,12), łącznie 10. W R znane przedziały X obejmują [1,4) i [3,5). Uzupełnienia Y obejmują [2,4) i [7,9). Wszystkie pozostałe jednostki mieszczące się w R są potwierdzone jako nieobjęte daną etykietą. Luka U to [5,7).

Suma długości dwóch wpisów X wynosi 3 + 2 = 5, natomiast unia [1,5) ma długość 4. Wśród czasu rozstrzygniętego 4/10 = 40% obejmuje X. W całym planowanym oknie potwierdzone X obejmuje 4/12 = 33,33%, a logiczny zakres rzeczywistego udziału X, gdyby stan mógł występować lub nie występować w luce U, wynosi od 4/12 do 6/12. To jedynie zakres niekompletności papierowej, nie przedział ufności.

Y ma długość 4 (dwie jednostki w pierwszym odcinku i dwie w drugim). Wspólny znany fragment X i Y to [2,4), długości 2. Unia obu etykiet ma długość 4 + 4 − 2 = 6. Wśród czasu rozstrzygniętego jedna lub obie etykiety występują w 6/10, czyli 60%. Wciąż nie wiadomo, ile osobnych zdarzeń opisano: dwa wpisy X mogą częściowo obejmować jedno, ale mogą mieć również inne identyfikatory. Przykład nie służy wyznaczeniu progu działania.

```mermaid
flowchart TD
 A["Ustal okno planowane P"] --> B["Zaznacz zakres rozstrzygnięty R i lukę U"]
 B --> C["Zachowaj źródła i identyfikatory"]
 C --> D["Zbuduj unię przedziałów X"]
 D --> E["Oblicz udział w R oraz znany udział w P"]
 D --> F["Porównaj z Y: część wspólna i unia"]
 E --> G["Raportuj niepewność i mianownik"]
 F --> G
 G --> H["Oddziel liczbę zdarzeń od czasu"]
```

**Alternatywa tekstowa:** wyznacz okres planowany i rozstrzygnięty oraz luki. Zachowaj źródła i identyfikatory. Oblicz długość unii przedziałów X, przedstaw ją względem czasu rozstrzygniętego i planowanego, a dla Y oblicz odrębnie część wspólną. Liczbę zdarzeń ustal tylko z podstaw identyfikacji. Raport nie jest rozpoznaniem klinicznym.

## 📝 Część oceniana

### 1. Okna P i R (2 pkt)

Nowa karta P obejmuje [0,20). Rozstrzygnięty zakres R zawiera [0,8) oraz [11,20). Luka U pozostaje nieznana. Potwierdzone X to [1,5), [3,7) i [13,15); pozostałe części R, niezawarte w X, są potwierdzone jako nieobjęte X.

Naszkicuj oś, oblicz długość P, R i U, sumę długości wpisów X i długość ich unii. Napisz, dlaczego nakładanie wpisów nie dowodzi, że dwa opisy odnoszą się do jednego zdarzenia. 

### 2. Mianowniki i zakres niepewności (2 pkt)

Dla karty z zadania 1 oblicz udział rozstrzygniętego czasu w całym P, udział X w R i znany udział X w P. Oblicz logiczne granice udziału X w P przy założeniu, że tylko U pozostaje nierozstrzygnięte. Wyjaśnij różnicę między tym zakresem a przedziałem ufności. Nie przyjmuj, że każdy brak informacji ma ten sam powód, i nie dopowiadaj liczby E.

### 3. Dwa zbiory i współwystępowanie (2 pkt)

Do danych zadania 1 dodano Y: [4,8) oraz [12,14). Zapisz długość części wspólnej X i Y oraz ich unii w R. Oblicz, ile czasu obejmuje tylko X, tylko Y, co najmniej jedna etykieta oraz żadna z etykiet w R. Sprawdź, czy cztery rozłączne kategorie (tylko X, tylko Y, oba, żaden) sumują się do R. Wskaż, dlaczego wspólny czas nie jest wystarczającym dowodem zależności przyczynowej.

### 4. Korekta źródeł i wersji (2 pkt)

W wersji v1 wpisy X1 i X2 z zadania 1 mają wspólny identyfikator E11, ale pochodzą z dwóch różnych raportów. X3 ma identyfikator E12. W wersji v2 pojawia się potwierdzona informacja: przedział [8,11) był cały rozstrzygnięty i nie zawierał X ani Y. Podaj liczbę potwierdzonych identyfikatorów E związanych z X, liczbę wpisów X, długość X oraz nowy udział X w czasie rozstrzygniętym. Czy dodano nowe E? Zapisz przyczynę zmiany wskaźnika i informację o poprzedniej wersji.

### 5. Porównanie dwóch okien (2 pkt)

Karta M zawiera planowany zakres długości 20, w całości rozstrzygnięty, z unią X długości 8. Karta N ma ten sam planowany zakres 20, ale rozstrzygnięty zakres 10; znana unia X ma również długość 8. Policz odsetki X w R oraz znany udział w P dla M i N. Podaj zakres logiczny udziału X w N. Czy można z tego udowodnić pogorszenie lub poprawę u rzeczywistej osoby? Wyjaśnij związek między kompletnością, wyborem okna i ograniczeniem interpretacji.

### 6. Profesjonalne przekazanie raportu (2 pkt)

Napisz 100–150 słów do fikcyjnego prowadzącego, odnosząc się do v1 i v2 z zadań 1–4. Zawrzyj długość P i R, liczby wpisów i potwierdzonych identyfikatorów, długość X, udział względem R i P, wyjaśnienie korekty oraz ograniczenie przyczynowości. Dodaj osobną informację: w rzeczywistym przypadku ciężkiej nagłej duszności nie opóźnia się pilnej pomocy w celu uzupełniania dokumentacji. W Polsce przy bezpośrednim zagrożeniu zdrowia lub życia właściwe są 112 lub 999. Nie formułuj instrukcji medycznych. 

### 🌍 Źródła i materiały pogłębiające

1. FDA, [Patient-Reported Outcome Measures](https://www.fda.gov/media/77832/download), EN, 2009, rozdział o okresie retrospekcji; metodologia w kontekście badań, nie instrukcja kliniczna.
2. WHO, [Asthma](https://www.who.int/news-room/fact-sheets/detail/asthma), EN, 2026; zmienność dolegliwości i ograniczenie swoistości objawów.
3. Polska, [Wezwanie na ratunek](https://pacjent.gov.pl/aktualnosc/wezwanie-na-ratunek), PL, 2020; właściwe numery alarmowe w Polsce.
4. Czechy, NZIP, [Astma: příznaky a průběh](https://www.nzip.cz/clanek/1094-astma-priznaky-a-prubeh), CS; przykład opisu zmiennego czasu występowania objawów. Nie wykonywać symulacji ograniczenia oddychania opisanych w źródle.
5. Słowacja, MZ SR, [Vestník 15.12.2025](https://health.gov.sk/Zdroje?%2FSources%2Fdokumenty%2Fvestniky_mz_sr%2F2025%2Fvestnik-15-12-2025-osobitne-vydanie.pdf=#page=231), SK, 2025; konteksty kaszlu, wyłącznie materiał porównawczy.
6. WHO, [Астма](https://www.who.int/ru/news-room/fact-sheets/detail/asthma), RU i [哮喘](https://www.who.int/zh/news-room/fact-sheets/detail/asthma), ZH, 2026. Te same materiały w dwóch językach, nie dwa niezależne badania.
7. Australia, Healthdirect, [Shortness of breath](https://www.healthdirect.gov.au/symptoms/shortness-of-breath), EN; zróżnicowanie przyczyn i znaczenie pilnej pomocy. Obowiązują lokalne numery alarmowe, nie australijskie.
8. WHO, oficjalny YouTube, [Science in 5: Asthma – what you need to know](https://www.youtube.com/watch?v=gjkChn9CsjM), EN, 02.08.2024. Zweryfikowany publiczny opis i wydawca, nie odtwarzano materiału, nie stwierdzono praw do kopiowania ani użycia nagrania. Link dodatkowy bez wymogu obejrzenia.

Sprawdzenie bibliograficzne 25.12.2026. Materiał do recenzji pulmonologicznej i dydaktycznej; przed publikacją wymaga sprawdzenia importu. 
