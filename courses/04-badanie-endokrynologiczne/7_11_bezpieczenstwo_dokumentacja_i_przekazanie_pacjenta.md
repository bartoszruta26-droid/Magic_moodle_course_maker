# 7.11. Bezpieczeństwo, dokumentacja i przekazanie pacjenta

> Wersja robocza do niezależnej recenzji klinicznej. Przykłady uczą przekazu i odpowiedzialności za otwarte zadanie, nie wyznaczają progów klinicznych ani schematów leczenia.

## 🎯 7.11.1. Cele i moment przekazania

Uczestnik odróżnia czas zdarzenia od czasu odczytu, rozpoznaje status wyniku i nazywa odbiorcę, który rzeczywiście przyjął odpowiedzialność za następny krok. Nie utożsamia wpisu w systemie z uzyskaniem odpowiedzi. Jeśli stan pacjenta wskazuje na nagłe zagrożenie, uruchomienie pomocy zgodnie z miejscowym trybem ma pierwszeństwo przed kompletowaniem historii; poza placówką w Polsce pogotowie można wezwać pod 999 lub 112 [1].

## 7.11.2. Karta wyników z więcej niż jedną godziną

| Pole | Co przekazać | Błąd, którego unikać |
|---|---|---|
| Zdarzenie | Początek objawu, jeśli ustalony; w przeciwnym razie godzinę zauważenia i źródło relacji. | Przybliżonej godziny nie nazywaj pewnym początkiem. |
| Pobranie | Czas pobrania i istotny kontekst zapisany w źródle, np. po jakim zdarzeniu albo przed jaką czynnością. | Nie zastępuj czasu pobrania godziną wydruku. |
| Status | Oczekujący, wstępny, ostateczny lub skorygowany, tylko jeśli źródło potwierdza status. | Nie zamieniaj wyniku oczekującego w prawidłowy. |
| Odczyt | Nazwę oznaczenia, jednostkę, metodę lub źródło, jeśli istotne i dostępne; zakresy przytaczaj z raportu, nie z pamięci. | Nie porównuj samych liczb z różnych raportów bez sprawdzenia jednostki i warunków. |
| Przekaz | Czas wysłania i potwierdzenia, odbiorcę, uzgodniony krok oraz co zrobić, gdy nikt nie potwierdzi. | Nie zastępuj odbiorcy listą adresatów ani domniemaniem przejęcia. |

Do zgłoszenia używaj tylko zatwierdzonego kanału i zakresu danych potrzebnych odbiorcy. Fikcyjne ćwiczenia nie wymagają prawdziwych identyfikatorów. Karta z kursu nie zastępuje wymogów dotyczących dokumentacji medycznej ani sposobu wprowadzania sprostowań w systemie placówki.

## 7.11.3. Wynik oczekujący w chwili zmiany zespołu

Stosuj małą listę otwartych pozycji: **czego oczekujemy**, **kto sprawdzi**, **kiedy według procedury lub uzgodnienia** i **jaka jest droga eskalacji przy braku potwierdzenia**. Jeśli zmiana stanu jest już znana, przekaz zaczyna się od niej, a nie od kolejki badań. Lista jest pomocą w rozmowie z odbiorcą: jeśli osoba nie może przejąć pozycji, potrzebny jest inny uzgodniony odbiorca według zasad miejsca. Brak przypisania to osobna informacja, nie powód do wpisania dowolnego nazwiska.

Przegląd AHRQ dotyczący przejść między oddziałem a opieką ambulatoryjną opisuje wyniki oczekujące w chwili wypisu jako problem bezpieczeństwa [2]. Przenosimy do ćwiczenia potrzebę wskazania odpowiedzialności, ale nie zagraniczne warunki organizacyjne, czasy reakcji ani wymagania prawne. Właściwe terminy i funkcje określa miejscowa procedura oraz okoliczności pacjenta.

## 7.11.4. Odczyt, decyzja i działanie to trzy różne ślady

Powtórzenie zwrotne według TeamSTEPPS polega na tym, że odbiorca odtwarza najważniejszą informację, a nadawca potwierdza albo koryguje odczyt [3]. W ćwiczeniu sprawdza się nazwę oznaczenia, status raportu i zamierzony następny krok. Powtórzenie jednostki przez odbiorcę nie dowodzi wykonania działania; podobnie potwierdzenie odbioru nie jest interpretacją wyniku. Sprostowanie powiąż z poprzednią wersją w sposób widoczny dla osób, do których trafiła, z użyciem procedury placówki. Nie usuwaj śladu w karcie ćwiczeniowej.

```mermaid
flowchart TD
    A["Wynik dostępny lub nadal oczekiwany"] --> B["Zapisz status, czas i źródło"]
    B --> C["Przekaż wskazanemu odbiorcy"]
    C --> D{"Czy odbiór i następny krok potwierdzono?"}
    D -->|Nie| E["Zastosuj uzgodnioną ścieżkę eskalacji"]
    D -->|Tak| F["Oddziel potwierdzenie odbioru od wykonania"]
    E --> C
    F --> G["Zapisz rzeczywiste działanie lub pozostaw zadanie otwarte"]
```

Alternatywa tekstowa: zapisz stan wyniku i jego źródło, przekaż informację odbiorcy, poproś o potwierdzenie i uzgodnij następny krok. Przy braku potwierdzenia zastosuj miejscową eskalację. Nie zamykaj zadania na podstawie samego odbioru.

## 7.11.5. Warsztat: ustal, co jeszcze jest otwarte

| Scena fikcyjna | Właściwy zapis w ćwiczeniu |
|---|---|
| A. Wysłano prośbę do zespołu o sprawdzenie oczekiwanego raportu. Nie ma odpowiedzi. | Wysłano, brak potwierdzenia przejęcia; potrzebna miejscowa ścieżka przy braku odpowiedzi. |
| B. W raporcie skorygowano jednostkę oznaczenia, a oddział zna tylko pierwszą wersję. | Zapisz wersję i czas korekty; wskaż ponowny przekaz do właściwego odbiorcy oraz potwierdzenie. |
| C. Dwa dokumenty podają tę samą liczbę, lecz pomiar miał miejsce o innych porach. | Odtwórz pochodzenie i kontekst obu wyników; nie opisuj bez sprawdzenia jako kontynuacji tego samego pomiaru. |
| D. Odbiorca prawidłowo powtórzył treść, lecz nie potwierdził przyjęcia dalszej oceny. | Potwierdzono poprawne zrozumienie, nie przejęcie zadania; uzgodnij odpowiedzialność. |

[Karta ćwiczeń CSV](materialy/7_11_karta_otwartych_wynikow.csv). W parach zaproponuj pierwsze zdanie przekazu, określ jedną niewiadomą i zapisz, na jakiej podstawie zadanie pozostaje otwarte albo jest zamykane. Warunek zaliczenia: czas, źródło i następny krok są odtwarzalne, a zapis nie obiecuje wykonania, którego nie potwierdzono.

## 🚦 7.11.6. Od oceny zagrożenia do właściwej odpowiedzialności

### Po co standaryzować przekaz?

W stanach nagłych endokrynologii problemem bywa nie tylko niepewność przyczyny pogorszenia, lecz również fakt, że informacje trafiają do kilku osób w innym czasie. Jeden zespół zna historię przyjmowania hormonów, drugi otrzymuje raport laboratoryjny, a kolejny widzi osobę w chwili zmiany jej stanu. Jeżeli żadna osoba nie połączy tych informacji, pełna dokumentacja rozproszona między systemami nie zapewni bezpieczeństwa. Przekaz nie powinien polegać na przypadkowym odczytywaniu wszystkich zapisów po kolei.

Uczymy się rozpoznawać trzy odrębne zadania organizacyjne:

- **Uzyskanie właściwej pomocy:** gdy istnieje bezpośrednie zagrożenie, uruchomienie pomocy ma pierwszeństwo, niezależnie od tego, czy rozpoznano przyczynę endokrynną. Przykładowe sytuacje alarmowe obejmują nagłą utratę przytomności, drgawki, silną duszność i gwałtowne pogorszenie stanu. Podstawą organizacyjną w Polsce jest system opisany przez Ministerstwo Zdrowia [1] i Rzecznika Praw Pacjenta [4]. Poza placówką stosuje się numer 999 lub 112 i instrukcje dyspozytora. Nie czeka się na zamknięcie formularza ani odczyt kolejnego wyniku.
- **Przekaz informacji:** odbiorca potrzebuje krótkiego opisu aktualnej sytuacji i danych mających znaczenie dla dalszego działania. Jeśli nie znasz przyczyny, powiedz to wprost. Nie należy zmieniać objawu w nazwę choroby.
- **Przejęcie opieki i dalsza obserwacja:** zespół właściwy dla danego miejsca potwierdza przejęcie odpowiedzialności. Decyzje o hospitalizacji, monitorowaniu, rozpoznaniu i leczeniu pozostają w kompetencjach odpowiednich profesjonalistów, zgodnie z aktualnymi procedurami.

Warto odróżniać „nie wiem, co jest przyczyną” od „nie wiem, czy trzeba powiadomić”. Przy podejrzeniu bezpośredniego zagrożenia niepewność diagnostyczna sama w sobie nie jest argumentem za opóźnieniem kontaktu z pomocą. Praca na tym rozdziale nie obejmuje wykonywania czynności medycznych, interpretacyjnych progów leczenia, podaży leków, pomiarów na uczestnikach ani ćwiczeń z prawdziwymi danymi.

### Co z informacją o nieprawidłowym wyniku?

W dokumentacji endokrynologicznej mogą wystąpić różne sytuacje: raport oznaczony jako krytyczny przez laboratorium, raport poza zakresem referencyjnym bez oznaczenia krytyczności, raport oczekujący, zgłoszone pogorszenie bez dostępnego pomiaru. Nie da się stworzyć uniwersalnej kolejności pilności wyłącznie na podstawie tych etykiet. Należy uwzględnić bieżącą sytuację i zastosować odpowiednie zasady placówki. Zakres odniesienia służy interpretacji określonej metody; nie jest automatycznie zestawem progów hospitalizacji.

W przypadku przekazywania zgłoszenia o nagłym pogorszeniu najpierw podaje się tę zmianę, nawet jeżeli starszy wynik został wpisany do systemu jako prawidłowy. W ćwiczeniu nie wolno wnioskować, że stan jest bezpieczny tylko dlatego, że monitor wyświetlił zielony kolor. Z drugiej strony brak raportu nie dowodzi jego nieprawidłowości. Informacja „oczekuje na wynik” jest statusem, a nie interpretacją.

## 🗣️ 7.11.7. SBAR w praktyce organizacyjnej

SBAR to narzędzie zorganizowanej komunikacji zespołowej. Światowa Organizacja Zdrowia omawia standaryzowany przekaz między zespołami [5], a AHRQ przedstawia sposób wykorzystania SBAR i powtórzenia zwrotnego [6]. W polskim ćwiczeniu nie przejmujemy obcych reguł zawodowych; korzystamy z logicznej organizacji wiadomości.

| Pole | Treść potrzebna odbiorcy | Przykład krótkiego komunikatu fikcyjnego |
|---|---|---|
| S – sytuacja | Co się właśnie dzieje? Kogo dotyczy? Co jest najpilniejsze? | „Osoba A, dotąd kontaktowa, nagle przestała odpowiadać na pytania”. |
| B – tło | Najważniejsze potwierdzone informacje, nie cała historia. | „W karcie wcześniejszej wizyty znajduje się informacja o leczeniu hormonalnym. Bieżące stosowanie nie zostało jeszcze potwierdzone”. |
| A – ocena / obawa | Co rzeczywiście zaobserwowano i dlaczego sytuacja wymaga pomocy? | „Obawiam się gwałtownego pogorszenia. Przyczyna nie została ustalona”. |
| R – prośba / zalecany następny krok | Czego oczekujemy od właściwego odbiorcy, zgodnie z rolą i lokalnymi zasadami? | „Proszę o niezwłoczną ocenę przez właściwy zespół; przekażę dostępne informacje, nie opóźniając pomocy”. |

W rozmowie między profesjonalistami pole A może zawierać ocenę kliniczną stosowną do kompetencji mówiącego. W tym kursie ćwiczymy wyłącznie opis faktów i wskazanie obawy; nie przyznajemy uczestnikowi prawa do wydawania zaleceń klinicznych. R nie jest skierowaniem sporządzanym bez upoważnienia ani propozycją modyfikacji dawkowania.

Istotne znaczenie ma jednoznaczne odniesienie do czasu. „Wynik wczorajszy” może znaczyć pobranie poprzedniego dnia albo tylko publikację poprzedniego dnia. Przekazując informacje, ustal i nazwij właściwą datę i rodzaj czasu. W przypadku niepewności podaj źródło: „według relacji opiekuna”, „według raportu udostępnionego o…”, „czas początku nieustalony”. Nie dopisuj cyfr, żeby karta wyglądała kompletnie.

### Rozróżnienie rozmowy i dowodu wykonania

```mermaid
sequenceDiagram
    participant N as Nadawca
    participant O as Odbiorca
    participant K as Karta ćwiczeniowa
    N->>O: Sytuacja, tło i obawy
    N->>O: Prośba o następny krok
    O-->>N: Powtórzenie najważniejszej informacji
    N-->>O: Potwierdzenie lub korekta
    O-->>N: Przyjęcie zadania lub informacja o braku możliwości
    N->>K: Zapis stanu, czasu i uzgodnienia
    Note over N,O: Sam odbiór nie oznacza wykonania
    O-->>K: Potwierdzone wykonanie albo zadanie nadal otwarte
```

**Tekst alternatywny:** nadawca przedstawia sytuację i tło, zgłasza obawę oraz prosi o stosowny następny krok. Odbiorca powtarza kluczowy element wiadomości; nadawca go potwierdza lub koryguje. Odbiorca mówi, czy może przejąć odpowiedzialność, a nadawca zapisuje stan, godzinę oraz uzgodnienie. Po wykonaniu powstaje odrębne potwierdzenie. Dopóki go nie ma, wykonanie nie jest dowiedzione. Przy braku potwierdzonego odbiorcy postępuje się zgodnie z miejscową procedurą eskalacji.

## 🧷 7.11.8. Lista leków, karta ratunkowa i ciągłość informacji

Z punktu widzenia organizacji opieki lista leków jest użyteczna, kiedy wiadomo, czy pochodzi z bieżącej deklaracji, dokumentacji wcześniejszej czy uzgodnionego wykazu medycznego. Nazwa handlowa może występować w kilku postaciach; uczestnik nie powinien domyślać się substancji na podstawie podobieństwa opakowania. W ćwiczeniach stosujemy tylko oznaczenia fikcyjne A, B i C. Brak danych o ostatniej dawce pozostaje brakiem danych, nie wartością zero.

Przydatne pola do przekazania:

| Pozycja | Co jest istotne | Jak zapisać niepewność |
|---|---|---|
| Nazwa leku lub preparatu | Nazwa z wiarygodnego źródła, forma i informacje z dokumentacji, jeżeli są dostępne. | „Nazwa podana ustnie, nie zweryfikowano”. |
| Aktualność | Czy wykaz opisuje bieżące stosowanie, wcześniejszą receptę, czy plan przyszły? | „Lista z poprzedniej konsultacji; stosowanie aktualne nieustalone”. |
| Zmiana | Zgłoszenie przerwy, pominięcia albo zmiany, tylko jeśli osoba lub dokument to potwierdza. | „Osoba zgłasza zmianę, nie umie podać daty”. |
| Karta lub plan ratunkowy | Czy osoba ma kartę; jaka instytucja ją wystawiła, czy jest dostępna do przekazu? | „Osoba informuje o posiadaniu karty; nie jest obecnie dostępna”. |
| Przekaz | Do kogo skierowano informację; kto przyjął dalsze uzgodnienie? | „Wpis w systemie istnieje; nie potwierdzono odbioru”. |

Karta informacyjna może być ważna w niektórych endokrynopatiach. Przykładem są karty dotyczące ryzyka niewydolności nadnerczy, omawiane przez Society for Endocrinology [7] i Endocrine Society [8]. Wskazują one na znaczenie identyfikacji ryzyka i poinformowania personelu. W Polsce zakres edukacji oraz wystawiania dokumentu ustala właściwy zespół medyczny. Nie można z zagranicznego wzoru wyprowadzać polskich uprawnień, schematów leczenia lub samodzielnych zmian terapii. Kurs nie zawiera instrukcji wstrzyknięć, podawania hormonów ani modyfikacji leczenia. W symulacji używa się zwykłej kartki z napisem „FIKCYJNA KARTA”, bez podobieństwa do autentycznego dokumentu.

## 🧪 7.11.9. Przykład rozwiązany krok po kroku

**Scena ćwiczeniowa.** Na karcie osoby A zapisano cztery zdarzenia:

- godz. 09:00 – wcześniejszy raport hormonalny oznaczony jako ukończony;
- godz. 10:25 – osoba towarzysząca zauważa nagłe pogorszenie kontaktu;
- godz. 10:28 – przekaz do właściwej pomocy zostaje uruchomiony;
- godz. 10:32 – nowy raport pojawia się w systemie ze statusem wstępnym; dwie minuty później osoba B potwierdza jedynie otrzymanie wiadomości.

Uczestnik ma podać, co jest priorytetem, uporządkować czasy i powiedzieć, które zadania pozostają otwarte. Nie wolno mu samodzielnie oceniać przyczyny ani decydować o leczeniu.

**Rozwiązanie:**

1. Priorytetem jest pogorszenie stanu, nie status dawniejszego raportu. Pomoc uruchomiono o 10:28; w ćwiczeniu nie przypisujemy temu zdarzeniu wyniku klinicznego.
2. Czas 10:25 dotyczy zauważenia pogorszenia przez osobę towarzyszącą, a nie pewnego początku objawu. Różnica pomiędzy zaobserwowaniem a zgłoszeniem wynosi trzy minuty; nie znamy rzeczywistego czasu trwania objawu.
3. Raport z godziny 10:32 jest wstępny. Godzina ta nie jest automatycznie godziną pobrania próbki.
4. Osoba B potwierdziła odczyt wiadomości, ale nie potwierdziła przyjęcia dalszej oceny. W stanie otwartym pozostaje udokumentowanie właściwego odbiorcy, przejęcia zadania i działania.
5. Odbiorcy przekazuje się chronologię, najważniejszą aktualną zmianę oraz informację, że raport jest wstępny. Nie wolno dodawać twierdzeń „stan opanowany”, „wynik ostateczny” ani nazwy choroby, bo nie wynikają z karty.

**Wariant rozwiązany – sprostowanie po zmianie zespołu.** O godzinie 11:10 laboratorium zastępuje wcześniejszą wersję raportu nową. W poprzednim przekazie uwzględniono tylko wersję pierwszą. Prawidłowy zapis obejmuje obie wersje i datę sprostowania, źródło zmiany, właściwego adresata oraz ślad ponownego potwierdzenia. Jeżeli odbiorca powtórzył nową wersję, zapisujemy poprawne zrozumienie, nie przypisujemy leczenia ani poprawy pacjenta. Na karcie ćwiczeniowej dawnego wpisu nie usuwamy; w prawdziwym systemie stosuje się obowiązującą procedurę zmian.

## 🎲 7.11.10. Pracownia czynników ludzkich i zapobiegania błędom

Czas: 35 minut. Potrzebne: kartki, stoper, długopis i karta CSV z poprzedniej części. W grupie trzech osób jedna odgrywa nadawcę, druga odbiorcę, trzecia obserwatora. Role nie odpowiadają rzeczywistym funkcjom klinicznym. Wszyscy czytają scenariusz, z wyjątkiem tego, że obserwator ma kartę oryginalną, a pozostałe osoby dysponują jej niepełnymi fragmentami. Nie wykonuje się prawdziwych połączeń alarmowych ani nie kontaktuje się z placówkami.

- **5 minut:** zapoznaj się z fikcyjną kartą, oznacz dane pewne i niewiadome.
- **7 minut:** przeprowadź rozmowę SBAR, z powtórzeniem informacji przez odbiorcę.
- **7 minut:** odbiorca odmawia podjęcia jednego zadania, ponieważ nie ma do niego dostępu. Zapisz brak przejęcia bez wskazywania przypadkowego zastępcy.
- **8 minut:** wprowadź poprawiony raport. Porównaj wersje, wskaż, kto znał pierwszą, i zamodeluj przekaz nowej.
- **8 minut:** podsumuj różnice pomiędzy zamkniętym przekazem a zweryfikowanym wykonaniem. Obserwator wskazuje błąd w procesie, nie winę uczestnika.

### Samodzielne zadania formatywne z kluczem

Najpierw rozwiąż bez czytania odpowiedzi.

1. Osoba C okazuje starą kartę dotyczącą ryzyka zaburzeń hormonalnych. Aktualna lista leków jest nieznana. Jak przekażesz tę informację?
2. Zespół zgłasza, że wynik pojawił się w portalu, ale odbiorca nie ma dostępu do portalu. Jakie stwierdzenie jest uzasadnione?
3. Po zmianie zespołu przekazano wynik wstępny. Nową, skorygowaną wersję opublikowano później. Jakie elementy muszą znaleźć się w zapisie ćwiczebnym?
4. Rozpoznaj różnicę między zdaniami „skonsultowano z zespołem” i „zespół otrzymał prośbę o konsultację”. Jakich danych brakuje, aby potwierdzić konsultację?
5. W fikcyjnym scenariuszu członek rodziny informuje o gwałtownym pogorszeniu osoby. Nadal kompletowana jest lista leków. Co ma pierwszeństwo?

**Klucz:** (1) Podaj istnienie i pochodzenie karty oraz nieustaloną aktualność leków, bez odtwarzania dawkowania. (2) Publikacja nastąpiła, ale dostęp lub odbiór nie są potwierdzone; trzeba zastosować właściwą drogę przekazania informacji. (3) Wskaż pierwotną i skorygowaną wersję, godziny, źródło, osobę otrzymującą informację i potwierdzony kolejny krok. (4) Drugie zdanie dowodzi tylko przekazania prośby; pierwsze wymaga potwierdzenia, że kontakt i ocena rzeczywiście nastąpiły, oraz udokumentowanego rezultatu w zakresie swojej roli. (5) Uruchomienie pomocy w trybie właściwym dla stanu nagłego; kompletowanie listy nie może go opóźniać.

### Rubryka (10 punktów, samoocena)

| Kryterium | 0 pkt | 1 pkt | 2 pkt |
|---|---|---|---|
| Bezpieczeństwo | Odkładanie pomocy albo arbitralne rozpoznanie | Obawa zauważona niejasno | Pilność i właściwy przekaz rozpoznane bez tworzenia diagnozy |
| Chronologia | Pomylone czasy | Większość rozdzielona | Czas zdarzenia, zauważenia, publikacji i przekazu rozdzielony |
| Dane źródłowe | Uzupełnianie niewiadomych | Niepełny opis | Dokładne określenie źródła, statusu i niepewności |
| Komunikacja | Brak uzgodnienia z odbiorcą | Samo powtórzenie | Powtórzenie i odrębne potwierdzenie przejęcia |
| Ciągłość | Nieuzasadnione zamknięcie | Wskazanie niewiadomej | Poprawny zapis otwartego zadania lub udokumentowanego wykonania |

Przy każdym błędzie związanym z opóźnieniem pomocy albo samodzielnym leczeniem wróć do scenariusza bezpieczeństwa, niezależnie od sumy punktów. Wynik 8–10 oznacza opanowanie modelu organizacyjnego na kartach, nie kompetencje medyczne.

## 🔍 7.11.11. Doskonalenie procedur i komunikowanie po zdarzeniu

Analiza procesu nie polega na wskazaniu jednej osoby jako źródła każdego błędu. Dobry warsztat zaczyna się od osi czasu, ustala, które źródła są pewne, i oddziela to, co zdarzyło się rzeczywiście, od przypuszczeń. Przykładowo raport trafił do portalu, ale właściwy odbiorca nie był powiadomiony. Wniosek nie powinien brzmieć „odbiorca nieuważny”. Pytamy raczej, czy istniał uzgodniony kanał powiadamiania, czy pozwalał uzyskać potwierdzenie i czy na wypadek nieobecności określono zastępstwo.

W symulacji zaproponuj jedno usprawnienie, np. pole „potwierdzono przejęcie” oddzielone od „wysłano wiadomość”. Ponownie przeprowadź ten sam scenariusz. Sprawdź, czy nowe pole pozwoliło zauważyć otwarte zadanie; jeśli nie, zmień warunki ćwiczenia. Nie używaj liczby zaznaczonych pól jako jedynej miary jakości komunikacji. Nawet idealnie wypełniony formularz nie udowadnia, że pacjent otrzymał pomoc.

**Podsumowanie:** zadanie otwarte ma status; przekaz ma odbiorcę; wykonanie ma potwierdzenie. Niepewność trzeba nazywać, nie maskować. Bezpieczeństwo uzyskania pomocy jest nadrzędne wobec kompletności notatki.

**Słownik:** *SBAR* – uporządkowany schemat komunikacji; *check-back* – potwierdzenie poprawności odczytanej wiadomości; *handoff* – przekazanie opieki wraz z uzgodnieniem odpowiedzialności; *status wstępny* – oznaczenie raportu przed zatwierdzeniem; *sprostowanie* – odnotowana zmiana wcześniejszej informacji; *zadanie otwarte* – czynność, której ukończenie nie zostało potwierdzone; *eskalacja* – skorzystanie z określonej drogi uzyskania właściwej pomocy lub odpowiedzi.

## Bibliografia

1. Ministerstwo Zdrowia. System Państwowe Ratownictwo Medyczne [Internet; cyt. 4 gru 2026]. [Zasady wezwania pomocy w Polsce](https://www.gov.pl/web/zdrowie/system-panstwowe-ratownictwo-medyczne).
2. Agency for Healthcare Research and Quality. Inpatient-to-Outpatient Transitions [Internet; cyt. 4 gru 2026]. [Przegląd bezpieczeństwa przekazu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-care-transitions5.html).
3. Agency for Healthcare Research and Quality. TeamSTEPPS: Check-Back (or Repeat-Back) [Internet; cyt. 4 gru 2026]. [Instrukcja metody](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html).

4. Rzecznik Praw Pacjenta, [Pomoc Zespołu Ratownictwa Medycznego](https://nawigatorpacjenta.rpp.gov.pl/nawigator/system-ochrony-zdrowia-w-polsce/pomoc-zespolu-ratownictwa-medycznego/), polski serwis informacyjny; stan sprawdzony 25.12.2026.
5. WHO, [Communication during patient handovers](https://www.who.int/docs/default-source/patient-safety/patient-safety-solutions/ps-solution3-communication-during-patient-handovers.pdf), 2007, angielski, materiał o bezpiecznym przekazie i organizacji komunikacji.
6. AHRQ, [SBAR](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/sbar.html) oraz [Handoff](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/handoff.html), angielski, materiały TeamSTEPPS, dostęp 25.12.2026.
7. Society for Endocrinology, [Adrenal crisis](https://www.endocrinology.org/clinical-practice/clinical-guidance/adrenal-crisis/), angielski, zasoby kliniczne i organizacyjne dotyczące karty ratunkowej, dostęp 25.12.2026.
8. Endocrine Society, [Primary Adrenal Insufficiency Guideline Resources](https://www.endocrine.org/clinical-practice-guidelines/primary-adrenal-insufficiency), 2016, angielski, wytyczne specjalistyczne, w tym znaczenie identyfikacji chorych wymagających opieki w stanie nagłym.

## 🎬 Materiały porównawcze z różnych regionów

| Region, autor, język i data | Odsyłacz i wartość dydaktyczna |
|---|---|
| Polska, Związek Przedsiębiorców i Pracodawców, polski, 18.03.2024 | [Numer 112 i 999 – Nie bójmy się ratować, film YouTube](https://www.youtube.com/watch?v=0Vq0iqYXp3Q), wymieniony w [scenariuszu Ośrodka Rozwoju Edukacji](https://zpe.gov.pl/pobierz/RQ2J4Z86BVQVT#page=7). Analiza zgłoszenia i informacji dla dyspozytora. |
| Czechy, praskie pogotowie ratunkowe, czeski, dostęp 25.12.2026 | [Volání na linku 155](https://www.zzshmp.cz/prvni-pomoc/volani-na-linku-155/), oficjalna informacja o rozmowie z operatorem i rozróżnianiu obserwacji od hipotez. Numer 155 dotyczy Czech, nie zastępuje polskich numerów. |
| Słowacja, Uniwersytet Pawła Józefa Safárika, słowacki, publikacja 2020 | [Komunikácia v zdravotníckej praxi](https://unibook.upjs.sk/img/cms/2020/lf/komunikacia-v-zdravotnickej-praxi.pdf#page=86), podręcznik akademicki o słuchaniu i empatii; użyj do analizy zrozumiałości komunikacji. |
| WHO, rosyjskojęzyczny, 2024 | [Basic Emergency Care – karty szybkiego odniesienia, część SBAR](https://cdn.who.int/media/docs/default-source/integrated-health-services-%28ihs%29/csy/bec-quick-cards/bec-quick-cards_ru.pdf#page=14). Porównaj wyłącznie strukturę przekazu; materiał kliniczny jest przeznaczony dla odpowiednio wykwalifikowanych osób. |
| Chiny, pekiński urząd medycyny chińskiej / Szpital Wangjing w Pinggu, chiński, 07.04.2026 | [Opis wdrożenia SBAR](https://zyj.beijing.gov.cn/sy/jcdt/202604/t20260407_4575681.html), oficjalna relacja z ćwiczeń personelu. To przykład organizacji, nie niezależny dowód skuteczności klinicznej ani potwierdzenie innych metod leczniczych. |
| Wielka Brytania, Oxford University Hospitals NHS Foundation Trust, angielski, 2015 | [Clinical Handover – Care 24/7, film YouTube](https://www.youtube.com/watch?v=Agp-BncZFrQ), opis standaryzowanego przekazu między zespołami. |
| USA, AHRQ, angielski, dostęp 25.12.2026 | [Additional Videos for TeamSTEPPS 3.0](https://www.ahrq.gov/teamstepps-program/resources/additional/index.html), zbiór filmów z przykładami SBAR, potwierdzania i komunikacji zespołu. |
| Indonezja, RSUD dr. R. Koesma Tuban, 02.05.2024 | [Effective Communication Using the SBAR Method, film YouTube](https://www.youtube.com/watch?v=GnbE7nHtQHw), opis angielski, język nagrania niepotwierdzony; ćwiczenia komunikacji o wynikach i przekazie. |
| Australia, Australian Commission on Safety and Quality in Health Care, angielski, 2010 | [OSSIE Guide to Clinical Handover Improvement](https://www.safetyandquality.gov.au/sites/default/files/resources/attachments/ossie_guide_to_clinical_handover_improvement.pdf#page=34), poradnik organizacyjny, model iSoBAR i uzgadniania planu. |
| Republika Południowej Afryki, National Department of Health, angielski, plik opublikowany 2024 | [Adult Hospital Chapter 23: Critical Care – materiał wspierający, s. 89](https://www.health.gov.za/wp-content/uploads/2024/04/Adult-Hospital-Chapter-23-Critical-Care_2020-3-with-supporting-NEMLC-report-1.pdf#page=89), opis standaryzacji faz przekazu; do porównania organizacji, nie procedur klinicznych. |

**Zadanie porównawcze:** wybierz jeden film i jeden oficjalny tekst. Wskaż nazwę autora, język, kraj oraz zdanie dotyczące potwierdzenia odbioru. Odpowiedz, czy opisuje ono przyjęcie odpowiedzialności, czy wykonanie zadania, i jak sprawdziłbyś to na fikcyjnej karcie. Nie przenoś zagranicznych systemów prawnych, numerów lokalnych lub zaleceń klinicznych do polskich warunków bez weryfikacji. Jeśli film jest niedostępny albo język uniemożliwia zrozumienie, użyj dwóch dostępnych tekstów. Adresy i opisy sprawdzono 25.12.2026; nie potwierdzono pełnego odtwarzania, napisów ani praw do kopiowania filmów. Uczymy się krytycznej oceny treści, nie traktujemy nagrania ani liczby odsłon jako dowodu medycznego.
