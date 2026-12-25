# 11.12. Wyzwania i ograniczenia nowoczesnych technologii

> Materiał dydaktyczny do niezależnej recenzji endokrynologicznej, informatycznej i prawnej oraz próbnego importu Moodle. Rozdział dotyczy oceny technologii, które mogą wspierać pracę zespołu medycznego. Wszystkie systemy, koszty, rekordy i przypadki w warsztacie są całkowicie fikcyjne. Nie oceniamy rzeczywistych wyrobów, nie przetwarzamy danych pacjentów, nie wdrażamy narzędzi i nie podejmujemy indywidualnych decyzji diagnostycznych ani terapeutycznych.

## 11.12.1. 🎯 Cele i przygotowanie warsztatu

Po zakończeniu zajęć uczestnik potrafi:

- sformułować jednoznaczny cel technologii i odróżnić jej deklarowane przeznaczenie od możliwości pokazanych w demonstracji;
- rozróżnić poprawność analityczną, związek wyniku z pytaniem klinicznym i dowody dotyczące zastosowania w docelowej populacji;
- porównać wynik algorytmu wraz z zakresem jego zastosowania, rozpoznać brak odpowiedzi i odróżnić błąd od celowej odmowy klasyfikacji;
- opisać ryzyko zmiany metody laboratoryjnej, wersji oprogramowania i sposobu prezentacji informacji;
- przygotować prosty kosztorys obejmujący szkolenia, wsparcie, utrzymanie i dostępność, a nie tylko cenę licencji;
- rozpoznać ograniczenia dostępu cyfrowego, zaproponować dostępny kanał informacji oraz uwzględnić perspektywę osoby zainteresowanej;
- zestawić najważniejsze wymagania dotyczące prywatności, bezpieczeństwa, przejrzystości, odpowiedzialności i konieczności niezależnej oceny.

**Czas:** 110 minut. Wprowadzenie 20 minut; warsztat jakości i zakresu odpowiedzi 25 minut; porównanie kosztów 15 minut; ćwiczenie komunikacji i bezpieczeństwa 20 minut; samodzielna praktyka 20 minut; omówienie 10 minut.

**Wyposażenie:** papierowe karty z oznaczeniami A i B, kalkulator, fikcyjne raporty opisane poniżej, arkusz kontrolny i ołówek. Zajęcia mogą odbyć się bez dostępu do oprogramowania. Nie instalujemy systemów i nie prowadzimy badań bezpieczeństwa na cudzej infrastrukturze. Gdy kursant potrzebuje alternatywnej formy odpowiedzi, należy zapewnić czytelny tekst, dostosowany czas lub inne dostępne narzędzie komunikacji przy zachowaniu tego samego efektu uczenia się.

## 11.12.2. 📖 Przeznaczenie technologii i rodzaje dowodów

W endokrynologii technologie cyfrowe wspierają m.in. porządkowanie wyników z różnych pracowni, prezentację ciągłych zapisów monitorowania, komunikację z zespołem, analizę obrazów oraz dostęp do informacji edukacyjnych. Rozwiązanie przydatne do uporządkowania dokumentacji nie staje się z tej przyczyny dostateczne do rozpoznawania choroby lub prognozowania powikłań.

Rozważ trzy fikcyjne deklaracje:

| Narzędzie | Deklarowany cel | Właściwe pytanie do oceny |
|---|---|---|
| Moduł Tabelka | Pokazuje zapis z raportu w czytelnym układzie | Czy wartości, jednostki i wersja źródłowa są zachowane? |
| Moduł Porządek | Wskazuje brak pola metody lub czasu | Czy wykrywa zdefiniowaną niekompletność, nie dodając nieistniejących danych? |
| Moduł Ryzyko | Deklaruje przewidywanie wyniku klinicznego | Czy istnieją odpowiednie dowody dotyczące docelowego zastosowania, populacji i ryzyka błędu? |

W ostatnim przypadku nie wystarcza techniczna poprawność programu. IMDRF wyróżnia trzy powiązane aspekty oceny klinicznej oprogramowania o przeznaczeniu medycznym: uzasadnienie związku między jego wynikiem a zagadnieniem klinicznym, walidację analityczną oraz walidację kliniczną [1]. Są to podstawy do zrozumienia dowodów, a nie gotowa procedura nadawania statusu wyrobu medycznego przez kursanta.

Przykład różnicy: funkcja potrafi bezbłędnie przeliczyć jednostki w papierowym zadaniu. Taki rezultat wspiera ocenę jej technicznej poprawności w określonym zakresie. Nie potwierdza jeszcze, że wartość po przeliczeniu wskazuje konkretną chorobę, że metoda oznaczenia jest porównywalna ani że pacjent odniesie korzyść z zastosowania programu. Należy odrębnie ustalić jakość metody, źródło danych oraz sens medyczny przedstawionej liczby.

Równie istotny jest udział człowieka i środowisko użycia. Reguła, która na ekranie laboratoryjnym poprawnie wskazuje brak jednostki, może być inaczej odbierana w aplikacji mobilnej, jeżeli tekst ostrzeżenia nie mieści się na ekranie albo nie jest dostępny dla użytkownika czytnika. Wytyczne IMDRF Good Machine Learning Practice z 2025 r. odnoszą jakość do całego cyklu życia i rzeczywistego kontekstu użytkowania, w tym reprezentatywności danych i współpracy człowieka z narzędziem [2].

## 11.12.3. 🔬 Standaryzacja i śledzenie wersji

Przy przesyłaniu informacji o wynikach hormonalnych pomiędzy systemami trzeba zachować identyfikator źródła, nazwę mierzonej wielkości, metodę, jednostkę, zakres odniesienia, czas pomiaru i status raportu. Jeżeli któryś element jest niedostępny, nie należy go dopisywać na podstawie domysłu.

**Standaryzacja** pomiaru polega na odnoszeniu go do określonych, udokumentowanych podstaw zapewniających porównywalność. **Harmonizacja** dąży do odpowiedniego uzgodnienia wyników między metodami w sytuacji, gdy ich bezpośrednia standaryzacja jest ograniczona [8]. Nie jest to synonim zamiany przecinka na kropkę w pliku. Zmiana formatu może poprawić czytelność bez poprawy właściwości pomiaru. Praktyczne pytania o porównywalność zadaje się właściwemu laboratorium, a nie rozstrzyga na podstawie instrukcji z internetu.

W fikcyjnym raporcie T-17 wartość 120 pkt-model z metody M1 i wartość 120 pkt-model z metody M2 są liczbowo równe. Nie podano dowodu ich porównywalności. System potrafi wyświetlić obie, lecz nie wolno automatycznie uznać ich klinicznego znaczenia za równoważne. Jednostki „pkt-model” nie są stosowane w medycynie.

Zmiana wersji narzędzia jest osobnym zdarzeniem. Jeżeli dokument oceny dotyczył wersji W-1, a system W-2 ma zmieniony sposób mapowania jednostek i inne zasady odrzucania niekompletnych rekordów, wynik pierwszej oceny nie potwierdza automatycznie działania drugiej wersji. Przedstaw w notatce, który cel, wersję, warunki i ograniczenia rzeczywiście zbadano. Test na fikcyjnych danych może wykryć problem techniczny, ale nie jest niezależną walidacją kliniczną.

## 11.12.4. 🧮 Pracownia A — dokładność wśród odpowiedzi i zakres obsługi

Fikcyjny moduł Porządek ma wyłącznie rozpoznawać, czy papierowa karta zawiera wszystkie wymagane pola. Nie analizuje zdrowia żadnej osoby. Przygotowano 100 syntetycznych formularzy z dwiema drogami dostępu: zwykłym formularzem oraz formularzem w dostosowanej wersji o prostszej nawigacji. Niezależny klucz opisuje prawidłowe rozstrzygnięcie każdego formularza.

| Grupa | Wszystkie karty | Zwrócono wynik | Wynik zgodny z kluczem | Wynik niezgodny | Brak odpowiedzi |
|---|---:|---:|---:|---:|---:|
| A — formularz zwykły | 60 | 54 | 51 | 3 | 6 |
| B — wersja dostosowana | 40 | 20 | 18 | 2 | 20 |
| Razem | 100 | 74 | 69 | 5 | 26 |

**Krok 1.** Sprawdź spójność tabeli: każda zwrócona odpowiedź jest poprawna lub błędna. W A 51 + 3 = 54; w B 18 + 2 = 20. Liczby wszystkich kart obejmują także brak odpowiedzi.

**Krok 2.** Oblicz odsetek poprawnych wśród odpowiedzi:

- grupa A: 51/54 × 100% ≈ 94,4%;
- grupa B: 18/20 × 100% = 90%;
- razem: 69/74 × 100% ≈ 93,2%.

**Krok 3.** Oblicz zakres zwróconych odpowiedzi wśród wszystkich kart:

- grupa A: 54/60 = 90%;
- grupa B: 20/40 = 50%;
- razem: 74/100 = 74%.

**Krok 4.** Oblicz udział potwierdzonych poprawnych wyników w całej grupie:

- grupa A: 51/60 = 85%;
- grupa B: 18/40 = 45%;
- razem: 69/100 = 69%.

W modelu można zatem przeczytać poprawne zdanie „93,2% zwróconych odpowiedzi było zgodne z kluczem”. Błędem byłoby skrócenie go do „system poprawnie obsłużył 93,2% wszystkich kart”. Ważna jest różnica obsługi dwóch form dostępu. Przyczyny różnicy nie są znane: mogą dotyczyć projektu interfejsu, sposobu dostarczenia danych, innych cech kart albo niejednakowych warunków próby. Bez kontrolowanego porównania nie stwierdzaj konkretnego mechanizmu dyskryminacji. Wynik uzasadnia następne badanie przyczyn i ocenę rozwiązania alternatywnego.

Brak odpowiedzi może oznaczać bezpieczne odrzucenie niewłaściwego wejścia, problem techniczny albo przerwanie działania. Trzeba odróżnić te statusy, a gdy nie da się ustalić przyczyny, wpisać jej brak. Nie wolno rozpatrywać milczenia programu jako potwierdzenia, że formularz jest poprawny ani że stan osoby nie wymaga oceny.

```mermaid
flowchart TD
    A["100 fikcyjnych formularzy"] --> B["74 z wynikiem"]
    A --> C["26 bez odpowiedzi"]
    B --> D["69 zgodnych z kluczem"]
    B --> E["5 niezgodnych"]
    D --> F["69 ze 100 wszystkich kart"]
    D --> G["69 z 74 zwróconych wyników"]
    C --> H["Sprawdź przyczynę braku i dostępność"]
    E --> I["Przekaż błąd do weryfikacji"]
    F --> J["Opis zakresu i ograniczeń"]
    G --> J
    H --> J
    I --> J
```

**Tekst alternatywny:** spośród 100 kart system zwrócił 74 wyniki: 69 poprawnych i 5 błędnych. Bez odpowiedzi pozostało 26 kart. Poprawność wśród odpowiedzi wynosi około 93,2%, natomiast w całym zbiorze potwierdzono poprawność w 69% przypadków. Braki i błędy trzeba wyjaśnić oddzielnie. Nie testowano realnego systemu ani jego skuteczności klinicznej.

## 11.12.5. 💰 Pracownia B — koszty i dostępność w horyzoncie użytkowania

Cena zakupu nie stanowi pełnego kosztu korzystania z technologii. Uwzględnij m.in. szkolenie pracowników i wsparcie użytkownika, dostosowanie kanału informacji, aktualizacje, integrację z istniejącą dokumentacją, przerwy w dostępności i możliwość zakończenia współpracy z dostawcą. NICE opisuje ekonomiczną ocenę technologii cyfrowych w odniesieniu do jej oczekiwanego wykorzystania i zasobów [3]. Stosowanie tej metodyki nie jest rozstrzygnięciem finansowania w Polsce.

W poniższym fikcyjnym kosztorysie dwa rozwiązania mają ten sam planowany roczny okres użytkowania. Jednostka „j.k.” oznacza umowny koszt, nie cenę rynkową.

| Kategoria wydatku | Rozwiązanie A, j.k. | Rozwiązanie B, j.k. |
|---|---:|---:|
| Licencja | 12 000 | 16 000 |
| Szkolenia i organizacja | 4 000 | 2 000 |
| Utrzymanie i aktualizacje | 2 000 | 3 000 |
| Integracja oraz wsparcie dostępności | 6 000 | 4 000 |
| Plan zakończenia i bezpiecznego przejścia | 3 000 | 1 000 |
| Razem | 27 000 | 26 000 |

Przy rozważeniu wyłącznie licencji A wydaje się tańsze o 4 000 j.k. W pełnym modelu A ma większy koszt o 1 000 j.k. Nie znaczy to, że B jest lepsze dla pacjenta: nie znamy jakości, zakresu obsługi ani warunków świadczenia wsparcia. Prostą sumę kosztów należy odróżnić od oceny opłacalności klinicznej; ta druga wymaga dowodów korzyści i wiarygodnego porównania.

Jeśli w modelu A zrealizowano 900 usług organizacyjnych, a w B 650 takich samych usług, koszt na udokumentowaną usługę wynosi odpowiednio 27 000/900 = 30 j.k. oraz 26 000/650 = 40 j.k. Odwróciła się więc ocena zależna od wybranego mianownika. Taki wskaźnik nie jest kosztem poprawy zdrowia; trzeba sprawdzić, czy usługę zdefiniowano tak samo, w jakie potrzeby odpowiada i czy obydwa rozwiązania zachowują porównywalne warunki bezpiecznego udziału.

## 11.12.6. ♿ Równość dostępu: projektowanie dla rzeczywistego użytkownika

Zdalny dostęp może ograniczać wyjazdy i ułatwiać organizację konsultacji, ale nie zawsze jest dostępny dla każdej osoby. Potencjalne bariery to koszt połączenia i urządzenia, język, niedostępny formularz, trudności wzrokowe, słuchowe, ruchowe oraz brak prywatnego pomieszczenia. Nie oznaczają one braku zainteresowania własnym zdrowiem.

WHO i ITU opracowały standard dostępności usług telezdrowia oraz materiały wspierające jego wdrażanie [4]. W ramach warsztatu sprawdzamy sposób prowadzenia komunikacji na kartach: czy w ogóle przewidziano możliwe alternatywy, a nie wymuszamy jednego interfejsu. Dostosowanie formy informacji nie jest równoważne z obniżeniem wymagań bezpieczeństwa.

Przykład rozmowy:

- Osoba: „Nie mogę odczytać wyniku w aplikacji, a w domu nie mam stabilnego internetu”.
- Kursant: „Rozumiem, że problem dotyczy dostępu do informacji. W jakiej formie będzie ona dla Pana/Pani dostępna? Mogę przekazać potrzebę organizatorowi, aby ustalił odpowiedni i bezpieczny kanał”.
- Osoba: „Wolę dostępny tekst niż obraz”.
- Kursant: „Zapiszę tę preferencję. Nie będę jednak zmieniać treści wyniku ani korzystać z niezatwierdzonego komunikatora”.

W przypadku interpretacji medycznej właściwy jest uprawniony zespół. Alternatywny kanał kontaktu ma zapewniać możliwość uzyskania wsparcia także przy niedostępności oprogramowania, nie zastępować konsultacji w sytuacjach, w których wymagany jest bezpośredni kontakt. Nagły stan nie może być pozostawiony bez opieki w oczekiwaniu na ponowne połączenie z aplikacją.

## 11.12.7. 🔐 Prywatność, cyberbezpieczeństwo i odpowiedzialność

Dane dotyczące zdrowia wymagają szczególnej ochrony. RODO określa zasady m.in. ograniczenia celu i minimalizacji danych (art. 5), uregulowania szczególnych kategorii danych (art. 9) oraz odpowiednich środków bezpieczeństwa (art. 32) [5]. Uprawnienia i podstawę prawną przetwarzania ustala administrator danych w konkretnym kontekście. Zgoda na udział w zajęciach, zgodę na konkretną procedurę medyczną i przesłanki prawne przetwarzania danych należy rozróżniać. Nie wystarczy ogólna zgoda, by dowolnie udostępniać wyniki lub wykorzystywać je do innego celu.

Usuwanie nazwiska nie gwarantuje anonimowości. Rzadkie połączenia danych o wieku, wynikach, czasie wizyt i miejscu realizacji świadczenia mogą pozwalać na identyfikację. Pseudonimizacja (zamiana identyfikatora na kod przy zachowaniu możliwości powiązania) nie oznacza, że zbiór przestał zawierać dane osobowe. Na naszym warsztacie stosujemy od początku wymyślone dane, a nie kopie dokumentów z usuniętym nagłówkiem.

Elementy organizacyjnego bezpieczeństwa, o które warto zapytać odpowiedzialny zespół:

- Kto może uzyskać dostęp do informacji, kto zatwierdza uprawnienia i jak ustalany jest ich zakres?
- Czy możliwe jest rozpoznanie, która wersja raportu była użyta i przez kogo zatwierdzono jej zmianę?
- Czy przewidziano sposób zgłaszania nieprawidłowości, niedostępności i podejrzenia naruszenia danych?
- Czy istnieje sprawdzona, uprawniona ścieżka dostępu do potrzebnych informacji przy niedostępności programu?
- Kto odpowiada za przegląd skutków aktualizacji, sposób zakończenia użytkowania i zachowanie odpowiedniej dokumentacji?

Nie opisujemy metod przełamywania zabezpieczeń, nie próbujemy odtwarzać awarii na cudzych systemach i nie wysyłamy danych do niezaufanych usług. W ćwiczeniu nie posiadamy żadnych rzeczywistych uprawnień, a wszystkie sytuacje analizujemy jako karty. Wytyczne ENISA dotyczące cyberbezpieczeństwa przy zakupie usług i produktów medycznych pokazują, że bezpieczeństwo należy uwzględnić już podczas organizacji rozwiązania, nie dopiero po wystąpieniu incydentu [6].

WHO wskazuje znaczenie nadzoru człowieka, ochrony autonomii, przejrzystości i sprawiedliwości w rozwijaniu AI dla zdrowia [7]. W praktycznej ocenie nie wystarczy wskazać „człowiek zatwierdza”. Trzeba ustalić, czy odbiorca może sprawdzić dane źródłowe, ma czas odpowiedzieć na ostrzeżenie i wie, jak skorzystać z innej ścieżki w razie niezgodności. Pokazanie decyzji w interfejsie nie jest dowodem, że została ona właściwie oceniona. Odpowiedzialność kliniczna, odpowiedzialność za produkt i zarządzanie przetwarzaniem danych to odrębne zadania, których zakres określają właściwe role oraz obowiązujące przepisy w konkretnym kontekście.

### Przykład rozwiązany — zmiana modelu bez pełnego potwierdzenia

Fikcyjny producent modułu Porządek zgłasza wersję P-2. Ocena wcześniejszej wersji P-1 obejmowała 100 papierowych kart w warunkach warsztatowych. W P-2 zmieniono sposób przyjmowania danych z dostosowanego formularza. W dokumentacji brakuje porównywalnego testu i potwierdzenia dostępności alternatywnego kanału.

Nie twierdzimy, że P-2 na pewno działa źle. Nie twierdzimy też, że wykazano jej gotowość. Zapis audytu może brzmieć: „Dostępny dowód dotyczy wersji P-1 i testu organizacyjnego. W P-2 zmieniono istotny element przepływu danych; brakuje dowodów działania w dostosowanej formie oraz potwierdzenia alternatywnej ścieżki. Potrzebny przegląd przez właściwy zespół”. W razie rzeczywistego incydentu należy korzystać z uzgodnionych procedur placówki; kursant nie przeprowadza samodzielnie wdrożenia, wyłączania ani ponownego uruchomienia systemu klinicznego.

## 11.12.8. 📝 Zadania do samodzielnego rozwiązania

1. **Zakres odpowiedzi.** W modelu zapisano 50 kart, narzędzie odpowiedziało na 40, a 36 odpowiedzi było zgodnych z kluczem. Oblicz udział zwróconych odpowiedzi, poprawność wśród odpowiedzi i poprawność w całej puli. 
2. **Porównanie wersji.** Ocena dotyczyła wersji F-1, w której używano jednej metody źródłowej. F-2 dodaje nieznaną metodę, lecz oferuje identyczny ekran. Wprowadź odpowiednie zastrzeżenie do notatki odbioru.
3. **Koszt.** W fikcyjnym rozwiązaniu C koszty wynoszą 9 000 licencja, 4 000 szkolenie, 3 000 utrzymanie, 6 000 dostępność i 2 000 zakończenie, wszystko j.k. Oblicz sumę i odnieś do 600 udokumentowanych, równoważnych usług organizacyjnych.
4. **Dostępność i prywatność.** Rozmówca nie może odczytać obrazu wyniku i prosi o przesłanie go na prywatny komunikator. Napisz odpowiedź, która respektuje potrzebę i nie sugeruje korzystania z niezatwierdzonej usługi.
5. **Krytyczna ocena mediów.** Wybierz jeden materiał z tabeli źródeł. Wskaż instytucję, język, rodzaj przekazu oraz jedno pytanie o dowody, na które nie można odpowiedzieć na podstawie samej zapowiedzi filmu lub prezentacji.

### 🔑 Klucz i rubryka samosprawdzenia

1. 40/50 = 80%; 36/40 = 90%; 36/50 = 72%. Te odsetki mają różne mianowniki i nie powinny być używane zamiennie. Cztery odpowiedzi były niezgodne, dziesięć kart pozostało bez wyniku.
2. Dowód F-1 nie obejmuje nowej metody wejściowej w F-2. Identyczność ekranów nie potwierdza zgodności przetwarzania. Należy wskazać potrzebę odrębnego sprawdzenia zakresu przez zespół.
3. 24 000 j.k. razem; 24 000/600 = 40 j.k. na udokumentowaną usługę. Nie jest to koszt uzyskania określonej korzyści klinicznej.
4. „Zapiszę, że potrzebna jest czytelna wersja tekstowa. Przekażę prośbę do właściwego zespołu, aby dostępnie i bezpiecznie udostępnił informację. Nie przesyłamy dokumentacji kanałem bez potwierdzonych uprawnień i zasad ochrony danych”.
5. Przykład: Česká televize, CZ, wywiad edukacyjny o AI w ochronie zdrowia. Materiał nie potwierdza, czy opisywany system działa prawidłowo dla rzeczywistych oznaczeń hormonalnych w konkretnej placówce. Dopuszczalne inne poprawne źródło i uzasadnienie.

Za każdą odpowiedź 0–2 punkty: dwa za poprawny rezultat i ograniczenie, jeden za poprawny fragment, zero za brak rozróżnienia lub nieuzasadnione twierdzenie. Maksimum 10 pkt; cel samosprawdzenia 8 pkt. Sugestia udostępnienia danych bez podstawy, zastąpienia oceny klinicznej niezweryfikowanym algorytmem lub uznania braku odpowiedzi za wynik wymaga ponownego omówienia. Wynik kursowy nie jest kwalifikacją do wdrażania technologii klinicznej.

## 11.12.9. 📌 Słownik i podsumowanie

- **Przeznaczenie:** cel i warunki, dla których oceniono produkt.
- **Walidacja analityczna:** sprawdzenie, czy z wejścia uzyskuje się prawidłowo określony wynik techniczny.
- **Walidacja kliniczna:** odrębne dowody związane z celem medycznym w odpowiedniej populacji i warunkach.
- **Zakres obsługi:** udział określonych wejść, dla których narzędzie rzeczywiście zwraca wynik.
- **Koszt całkowity:** wydatki związane z całym analizowanym okresem użytkowania.
- **Pseudonimizacja:** zachowanie możliwości powiązania danych z osobą za pomocą odrębnych informacji, mimo zastąpienia identyfikatora.
- **Nadzór człowieka:** realna możliwość przejrzenia wyniku, rozpoznania ograniczenia i podjęcia właściwej decyzji przez uprawnioną osobę.

Dobra ocena technologii łączy dowody, bezpieczeństwo, dostępność, koszty i odpowiedzialność. Nieprzekraczalną granicą jest zachowanie praw i interesów osoby korzystającej z opieki. Wysoka dokładność wybranych wyników, niska cena lub efektowna prezentacja nie zastąpią odpowiedniej oceny przydatności technologii.

## 11.12.10. 📚 Bibliografia i międzynarodowe materiały medialne

Źródła metodyczne (weryfikacja 25.12.2026):

1. IMDRF, [Software as a Medical Device: Clinical Evaluation](https://www.imdrf.org/documents/software-medical-device-samd-clinical-evaluation), N41 FINAL:2017, EN, międzynarodowe ramy oceny.
2. IMDRF, [Good machine learning practice for medical device development: Guiding principles](https://www.imdrf.org/documents/good-machine-learning-practice-medical-device-development-guiding-principles), N88 FINAL:2025, EN, jakość w całym cyklu życia.
3. NICE, [Evidence standards framework for digital health technologies](https://www.nice.org.uk/corporate/ecd7/resources/evidence-standards-framework-for-digital-health-technologies-pdf-1124017457605), EN, metodyka dowodów i kosztów.
4. WHO/ITU, [Global standard for accessibility of telehealth services](https://www.who.int/publications/i/item/9789240050464), 2022, oraz [Implementation toolkit](https://www.who.int/publications/i/item/9789240094161), 2024, EN.
5. Parlament Europejski i Rada, [Rozporządzenie (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679), wielojęzyczne, m.in. art. 5, 9 i 32. Przed użyciem produkcyjnym potrzebna jest niezależna ocena prawna konkretnego rozwiązania.
6. Komisja Europejska, [ENISA: Procurement Guidelines for Cybersecurity in Hospitals](https://digital-strategy.ec.europa.eu/en/news/enisa-procurement-guidelines-cybersecurity-hospitals), 2021, EN, opis wskazówek organizacyjnych.
7. WHO, [Ethics and governance of artificial intelligence for health](https://www.who.int/publications/i/item/9789240029200), 2021, EN.

8. Association for Diagnostics & Laboratory Medicine, [Harmonization of clinical laboratory test results](https://myadlm.org/advocacy-and-outreach/position-statements/2021/harmonization-of-clinical-laboratory-test-results), 2021, EN, stanowisko dotyczące porównywalności metod i odniesienia do materiałów referencyjnych.

Materiały medialne do krytycznej analizy organizacji i komunikacji; nie są certyfikatami technologicznymi ani indywidualnymi zaleceniami.

| Region i autor | Materiał, język, data | Pytanie do analizy |
|---|---|---|
| Polska, Centrum e-Zdrowia | [Centrum wsparcia – filmy](https://pacjent.gov.pl/centrum-wsparcia-filmy), PL z PJM, katalog filmów, dostęp 25.12.2026 | Które formy komunikacji poszerzają dostęp i czego nie widać na demonstracji? |
| Czechy, Česká televize / Michal Pěchouček, ČVUT | [Vliv umělé inteligence na zdravotnictví](https://edu.ceskatelevize.cz/video/12268-vliv-umele-inteligence-na-zdravotnictvi), CS, nagranie wywiadu, dostęp 25.12.2026 | Jak odróżnić potencjał algorytmu od dostatecznego dowodu działania w placówce? |
| Słowacja, NCZI | [eZdravie a ochrona danych](https://www.nczisk.sk/AKTUALITY/Pages/eZdravia-a-ochrana-udajov.aspx), SK, informacja instytucjonalna, dostęp 25.12.2026 | Co oznacza możliwość zobaczenia źródła i czasu dostępu? Nie przenoś automatycznie słowackich zasad prawnych. |
| Rosja, Uniwersytet Sieczenowa | [Вопрос науки — Достижения цифровых технологий в медицине](https://sechenov.ru/news/videos/programma-vopros-nauki/programma-vopros-nauki-dostizheniya-tsifrovykh-tekhnologiy-v-meditsine/), RU, opis audycji, dostęp 25.12.2026 | Jakiego rodzaju niezależne dowody byłyby potrzebne dla opisanych rozwiązań? |
| Chiny, Komisja Zdrowia prowincji Hubei / Health News | [个性化服务破解门诊困境](https://wjw.hubei.gov.cn/bmdt/mtjj/mtgz/202605/t20260519_5939069.shtml), ZH, reportaż, 19.05.2026 | Odróżnij sprawniejsze organizowanie informacji od dowodów na wynik kliniczny i ochronę danych. |
| Europa, WHO European Region | [Advancing equity in digital health: from principles to practice](https://www.youtube.com/watch?v=L35PK1rEJ1k), EN, webinar, 05.06.2026 | Jakie grupy mogą nie korzystać z technologii mimo poprawnego działania dla pozostałych? |
| Afryka i inne regiony, World Bank Group | [How Digital Health and AI Can Expand Access to Care at Scale](https://www.youtube.com/watch?v=cGn5idN10lU), EN, dyskusja 16.04.2026, w tym doświadczenia z Senegalu | Co odróżnia rozbudowę zasięgu od jakości i trwałości świadczeń? |
| Australia, Therapeutic Goods Administration | [Evidence requirements for software using AI](https://www.tga.gov.au/products/medical-devices/software-and-artificial-intelligence-ai/manufacturing/artificial-intelligence-ai-and-medical-device-software-regulation/evidence-requirements-software-using-ai), EN, informacja urzędowa, dostęp 25.12.2026 | Jak odróżnić rodzaje dowodów, nie przenosząc lokalnych wymagań prawnych? |

Sprawdzono publiczne strony lub dostępne w wyszukiwarce metadane. Nie pobierano filmów, nie potwierdzono odtwarzania i nie kopiowano ścieżek dźwiękowych. Wszystkie zadania można wykonać bez korzystania z materiałów zewnętrznych. Recenzja kliniczna, informatyczna, prawna i test importu Moodle pozostają wymagane przed użyciem materiału jako części rzeczywistego szkolenia.
