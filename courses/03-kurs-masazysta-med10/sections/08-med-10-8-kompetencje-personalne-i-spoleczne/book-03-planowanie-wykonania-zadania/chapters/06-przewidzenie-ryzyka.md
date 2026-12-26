# 8.3.5. Przewidzenie ryzyka

*Rozdział szczegółowy tematu 8.3 — Planowanie wykonania zadania*

## 🎯 Cztery warstwy kompetencji

- **Wiedza:** odróżniasz zagrożenie, zdarzenie, skutek, niepewność i barierę organizacyjną. Wiesz, dlaczego samo wpisanie ryzyka do tabeli nie wpływa na rzeczywistą sytuację.
- **Umiejętność:** na fikcyjnych kartach zadania identyfikujesz zależności, proponujesz zmianę planu i sprawdzasz, czy dowód wykonania odpowiada przyjętemu kryterium.
- **Bezpieczeństwo:** rozpoznajesz granice kompetencji i zatrzymujesz symulowane zadanie, gdy brakuje warunku koniecznego. Nie przeprowadzasz zabiegów, prób sprzętowych ani kwalifikacji zdrowotnej.
- **Etyka i dokumentacja:** zapisujesz różnicę między zaobserwowanym faktem a hipotezą; nie ujawniasz informacji o osobie, która zwróciła uwagę na nieprawidłowość.

**Czas pracy: 90 minut.** Materiały: papier, ołówek, sześć kart zdarzeń, dziesięć pustych prostokątów oznaczonych literami i atrapy formularzy. Wszystkie osoby, zasoby, terminy i zgłoszenia w rozdziale są wymyślone. Nie wykorzystujemy danych klientów. Ćwiczenie dotyczy zarządzania zadaniami, a nie wykonywania procedur medycznych. W rzeczywistej sytuacji obowiązują właściwe przepisy, zasady pracodawcy, kompetencje personelu i profesjonalna pomoc.

## 1. Ryzyko to nie lista niepokojących słów

Przewidywanie ryzyka jest etapem przygotowania do pracy. Zanim rozpocznie się zadanie, warto ustalić, jakie warunki muszą być spełnione, co może unieważnić plan i kto ma kompetencję do potwierdzenia ich spełnienia. Współczesne podejście do bezpieczeństwa pracy nie ogranicza się do oceniania zachowań pojedynczego pracownika. Obejmuje także organizację przestrzeni, dostępność informacji, komunikację, podział obowiązków i zmiany w czasie.

Państwowa Inspekcja Pracy rozróżnia możliwość wystąpienia niepożądanego zdarzenia oraz następstwa narażenia. Podkreśla potrzebę oceny i dokumentowania ryzyka zawodowego przez pracodawcę, konsultowania działań z pracownikami oraz informowania o sposobach zapobiegania. Brytyjski HSE przedstawia pokrewną metodykę: rozpoznanie zagrożeń, ocenę, wybór środków, zapis i późniejszy przegląd. Zbliżona logika jest przydatna w warsztacie kursu. Nie przenosimy jednak brytyjskich obowiązków prawnych do Polski ani nie traktujemy warsztatu jako ustawowej oceny ryzyka zawodowego.

Wprowadzamy cztery pola robocze, oznaczone Z, E, B, D. **Z** to warunek lub źródło zagrożenia. **E** to możliwe zdarzenie wraz z jego znaczeniem dla zadania. **B** oznacza barierę, czyli zmianę planu lub warunek ograniczający możliwość zdarzenia. **D** odpowiada dowodowi, który odróżnia działanie zadeklarowane od potwierdzonego. Pomyśl o drukowaniu wersji dokumentu dydaktycznego. Jeżeli w folderze istnieją dwa pliki z taką samą nazwą, źródłem ryzyka jest niejednoznaczność wyboru, zdarzeniem wydanie niewłaściwego arkusza, a barierą wskazanie wersji w spisie. Dowód ochrony nie jest tożsamy z obietnicą zmiany nazwy: powinien pokazać, że wersja odpowiada konkretnej pozycji w spisie.

| Pojęcie | Przykład papierowy | Czego nie wolno wnioskować |
|---|---|---|
| Zagrożenie | Dwa nieodróżnialne wzory | Wydano już błędny wzór |
| Zdarzenie | Wysłano stary formularz | Każdy podobny dokument jest błędny |
| Skutek | Odbiorca nie zna poprawionego terminu | Konkretny błąd spowodował już szkodę |
| Bariera | Wymagana kontrola numeru wersji | Kontrolę rzeczywiście wykonano |
| Dowód | Zgodny numer w dwóch zapisach | Wszystkie inne warunki są spełnione |

Dwie osoby mogą różnie oceniać możliwość wystąpienia zdarzenia, choć zgadzają się co do obserwacji. Nie rozwiązuj rozbieżności głosowaniem nad rzeczywistością. Zapisz wspólny fakt, odrębne założenia i pytanie, które należy przekazać właściwej osobie. Warto rozróżniać częstotliwość zgłoszeń od częstotliwości błędów. Wzrost liczby zgłoszeń może oznaczać sprawniejszy system informowania, niekoniecznie wzrost liczby zdarzeń. Brak zgłoszenia nie jest dowodem bezpieczeństwa. Ten rozdział nie uczy liczbowego prognozowania zdrowia ani wyznaczania granicy ryzyka medycznego.

## 2. Kolejność decyzji i kontrola zależności

Barierę oceniamy według jej związku ze źródłem problemu. Jeżeli można usunąć zbędny krok, który wprowadza niejednoznaczność, warto zacząć od usunięcia przyczyny zamiast dopisywać ostrzeżenia do każdej kolejnej wersji. Napis „sprawdź dokładnie” pomaga mniej niż jednoznaczny identyfikator i przypisany właściciel odpowiedzialności. Niektóre środki ograniczają tylko jedną ścieżkę powstawania błędu. Niekiedy potrzebne są niezależne warstwy. Na przykład wspólny spis wersji i osobne potwierdzenie odbiorcy odpowiadają na różne pytania: czy istnieje właściwa wersja i czy trafiła do właściwego miejsca.

Wynik warsztatu przyjmuje trzy statusy. **Potwierdzony** oznacza, że w modelu papierowym istnieje dowód spełnienia ustalonego warunku. **Oczekujący** oznacza, że potrzebna informacja lub decyzja jeszcze nie nadeszła. **Zablokowany** oznacza, że zadanie nie może być wykonane zgodnie z przyjętym sposobem. Status oczekujący nigdy samoczynnie nie staje się potwierdzonym z upływem czasu. Status zablokowany nie jest oceną moralną osoby odpowiedzialnej. Oba są informacją dla planu.

```mermaid
flowchart TD
 Z["Z: źródło zagrożenia"] --> E["E: możliwe zdarzenie i skutek"]
 E --> B["B: konkretna bariera i właściciel"]
 B --> D{"D: odpowiedni dowód?"}
 D -->|Tak| P["Potwierdzone w modelu"]
 D -->|Nie| O["Oczekujące lub zablokowane"]
 O --> R["Korekta planu i ponowne sprawdzenie"]
 R --> B
 P --> K["Nowa zmiana? Powrót do oceny"]
 K --> Z
```

Alternatywa: najpierw opisujemy obserwowane źródło, potem zdarzenie i skutek, wybieramy konkretną barierę oraz osobę odpowiedzialną. Bez pasującego dowodu nie uznajemy warunku za spełniony. Zmiana okoliczności umożliwia rozpoczęcie ponownej oceny, a nie automatyczne zatwierdzenie zadania.

## 3. 🗂️ Rozwiązany przykład: sześć kart pracowni

Wyobraź sobie kursową pracownię przygotowującą zestawy dokumentów do zajęć z organizacji pracy. Nie będzie kontaktu z klientami ani użytkowania urządzeń. Celem jest udostępnienie sześciu stanowisk papierowych do godziny 10.00. Instruktor prowadzi model, a trzy role w grupie to koordynator K, opiekun materiałów M i osoba sprawdzająca S. Rola oznacza odpowiedzialność w symulacji, nie prawo do podjęcia rzeczywistego działania w gabinecie.

| Karta | Obserwacja o 9.35 | Warunek docelowy |
|---|---|---|
| A | Dwa formularze: V1 i V2, oba w teczce | Spis wskazuje V2 i odbiorca potwierdził V2 |
| B | Dwie grupy oczekują na ten sam komplet kart | Rozdzielono komplety bez podwójnego przydziału |
| C | Zgłoszenie o niedostępnym stanowisku, bez potwierdzenia | Dostępność potwierdzona przez właściwą rolę |
| D | Zapowiedź układu dużym drukiem, brak kopii | Istnieje i jest dostępna żądana wersja |
| E | Zmieniła się osoba odpowiedzialna, brak przyjęcia zadania | Nowy właściciel potwierdził zakres i termin |
| F | Zakończono przygotowanie kompletu, potwierdzony spis | Spis i komplet mają ten sam identyfikator |

Wypełniamy pola Z/E/B/D. Dla A źródłem jest równoczesna obecność dwóch wersji. Zdarzenie to wydanie niewłaściwej karty. Bariera: tylko spis wskazuje wersję obowiązującą w modelu, a M potwierdza przygotowaną kopię. Dowód: porównanie numeru V2 z odbiorem. Dla B problemem jest konkurencja o zasób. Możliwe zdarzenie: jedna grupa zostanie bez kart mimo dwóch wpisów „przygotowane”. Bariera polega na sprawdzeniu identyfikatorów kompletów. Nie wystarczy dopisać drugiej osoby do tego samego zasobu.

C jest szczególnie ważna: brak wiadomości nie oznacza ani dostępności ani rzeczywistej awarii. Ustalenie statusu należy do wyznaczonej roli; uczniowie nie sprawdzają urządzeń. W arkuszu C wstrzymujemy zadanie z tego stanowiska, dopóki nie pojawi się informacja od prowadzącego, i pozostawiamy wolną pozycję w planie. D wymaga dostępności konkretnej wersji materiału, a nie stwierdzenia, że plik istnieje gdzieś w pracowni. E wymaga przyjęcia zadania, nie wysłania wiadomości. W F dowód jest już w komplecie, ale potwierdza wyłącznie warunek identyfikacji, nie inne cechy stanowiska.

| Karta | Możliwe zdarzenie | Bariera w modelu | Właściciel | Status o 9.35 |
|---|---|---|---|---|
| A | Stara wersja | Porównanie spisu i odbioru | M | oczekuje |
| B | Podwójny przydział | Dwa różne identyfikatory kompletów | K | oczekuje |
| C | Plan zależny od niedostępnego miejsca | Decyzja o dostępności lub zmiana planu | K | zablokowany |
| D | Brak dostępnego formatu | Potwierdzony odbiór dostępnej wersji | M | oczekuje |
| E | Brak właściciela | Przyjęcie zakresu i terminu | K | oczekuje |
| F | Pomylenie zestawu | Zgodny spis i identyfikator | S | potwierdzony |

Mamy zatem **1/6 potwierdzonych warunków**, 4 oczekujące i 1 zablokowany. Ten ułamek mierzy kompletność potwierdzeń w zestawie ćwiczeniowym, nie prawdopodobieństwo wypadku ani bezpieczeństwo realnej usługi.

### 3.1. Dwie wersje planu po otrzymaniu wiadomości

O 9.45 instruktor wręcza trzy nowe fikcyjne wiadomości: M potwierdził wydanie V2 dla A, K przydzielił osobne komplety B-01 i B-02; ich identyfikatory znajdują się na karcie. M napisał także „duży druk jest gotowy”, ale odbiorca D jeszcze nie potwierdził dostępności. K nie ma odpowiedzi w sprawie C ani E.

Koordynator przygotowuje plan V2. A i B zmieniają status na potwierdzony; F pozostaje potwierdzony. C nadal zablokowany; D i E oczekują. Otrzymaliśmy 3/6, a nie 4/6. Zdanie „gotowy” nie jest dowodem dostępności dla odbiorcy, jeżeli kryterium mówi o dostępnym odbiorze. Jeśli po kolejnych pięciu minutach D otrzyma potwierdzenie, wynik będzie 4/6. Mówimy o zmianie statusu dla dokładnie określonej karty, nie o poprawie jakości całej pracowni.

Nie należy zsumować sześciu statusów z 9.35 i sześciu z 9.45 jako dwunastu niezależnych stanowisk: są to dwa pomiary tych samych kart. Uczestnik, który chce policzyć rozwój, powinien podać zmianę 3/6 minus 1/6, czyli dwa dodatkowe potwierdzenia w tej samej szóstce. W procentach to wzrost z około 16,7% do 50%, czyli o 33,3 punktu procentowego. Nie oznacza to redukcji rzeczywistego ryzyka o 33,3%. Różnica pomiędzy miernikiem procesu a wynikiem zdrowotnym jest fundamentalna.

### 3.2. Co zrobić z czasem, którego brakuje?

Przewidywany termin nie może zastąpić sprawdzenia warunków. Zespół ma papierowy budżet 30 osobominut. Przygotowanie dokumentów A/B/D wymaga odpowiednio 6, 8 i 7 minut, a koordynacja C/E 5 i 4. Razem 30 minut. F nie zajmuje dodatkowego czasu, gdyż jego sprawdzenie zapisano wcześniej. To oszacowanie pracy, a nie gwarantowany czas zakończenia. Nie uwzględnia równoległości, kolejki odpowiedzi i wzajemnych zależności.

Następnie prowadzący dodaje zdarzenie: M potrzebuje dodatkowych 4 minut, by potwierdzić D. Plan wzrasta do 34 osobominut. Kandydat 1 proponuje wykreślić potwierdzenie D, by odzyskać 4 minuty. To fałszywa oszczędność: warunek nie znika, bo zniknął z tabeli. Kandydat 2 proponuje przekazać instruktorowi ryzyko niedostarczenia D i uzgodnić późniejszy termin albo równoważny dostępny format. Status D pozostaje oczekujący aż do potwierdzenia. Wybieramy drugi wariant. Kandydat 3 proponuje, by osoby obsługiwały dwa komplety równocześnie, ale nie wiadomo, czy są oddzielnymi zasobami. Taka propozycja wymaga sprawdzenia warunku B; nie działa automatycznie.

Zapis krótkiej wiadomości wewnętrznej: „D: dostępny format niepotwierdzony przez odbiorcę, przewidywane dodatkowe 4 minuty. M potwierdzi wersję do 9.52. Jeśli brak odbioru, K proponuje inny termin; nie wykazujemy D jako gotowego”. Odbiorca nie musi wiedzieć, dlaczego dana osoba potrzebuje większego tekstu. Informacja o formacie wystarcza do rozwiązania organizacyjnego. Nie zbieramy wyjaśnień dotyczących zdrowia.

## 4. 🔄 Symulacja grupowa: mapa zależności i zdarzenie niespodziewane

Każda grupa dostaje dziesięć prostokątów. Oznacza je W (spis wersji), A (odbiór), B1 i B2 (komplety), C (status miejsca), D1 (format), D2 (odbiór formatu), E1 (wskazanie właściciela), E2 (przyjęcie) i F (spis kompletu). Narysuj strzałkę W→A, D1→D2, E1→E2. B1 i B2 muszą oznaczać różne zasoby; C i F są osobnymi warunkami. Grupa nie może zaznaczyć gotowości A, gdy W nie jest potwierdzony.

Prowadzący daje dziewięć wiadomości na kartach: W=V2, A=V2, B1=01, B2=02, C=brak decyzji, D1=plik w dużym druku, E1=przydział, E2=potwierdzenie przez nowego właściciela, F=zgodny spis. D2 jest nieobecny. W modelu A, B, E i F są potwierdzone, D oczekuje, C zablokowane. Oznacza to 4/6, nie 9/10. Liczba otrzymanych wiadomości nie jest liczbą gotowych stanowisk.

Następnie instruktor zamienia W z V2 na V3. Dowód A=V2 nie dotyczy już przyjętego warunku. A wraca do oczekiwania, wraz z pytaniem do M o wydanie aktualnej wersji. B, E i F pozostają potwierdzone, ponieważ zmiana W nie dotyczy ich warunków. Nie resetujemy całego planu bez powodu. Wynik zmienia się 4/6→3/6. Zapis: „Wersja wymagana od 9.48: V3. Poprzedni odbiór V2 pozostaje udokumentowany, ale nie potwierdza aktualnego A”.

Grupa otrzymuje potwierdzenie D2. Wynik znów 4/6, ale teraz potwierdzone są B, D, E, F. Jest to **ten sam ułamek, inny zbiór kart**. Jeżeli koordynator patrzył wyłącznie na licznik, mógł nie zauważyć utraty aktualności A. W raporcie należy zachować identyfikatory i czas. Uczestnicy porównują listę punkt po punkcie, a następnie proponują jedno zdanie dla osoby kierującej zajęciami. Dobre zdanie opisuje zarówno zakres gotowości, jak i brakujące warunki, bez przypisywania winy.

| Zmiana | Potwierdzone karty | Liczba |
|---|---|---:|
| Pierwszy zbiór dowodów | A, B, E, F | 4/6 |
| Nowa wymagana wersja | B, E, F | 3/6 |
| Potwierdzono D2 | B, D, E, F | 4/6 |

Jeśli jedna grupa przedstawi cztery karty jako gotowe, a druga poda te same cztery karty i wyraźnie wskaże brak C, ich licznik jest identyczny. Druga dostarcza jednak więcej informacji wymaganych do podjęcia decyzji. Zmiana wersji powinna mieć datę, właściciela i dowód powiadomienia właściwych osób. Nie jest wystarczające, że autor zmiany sam zna nową wersję.

### 4.1. Dwie bariery, jeden dowód?

W tej samej pracowni instruktor wręcza grupom nowy zestaw sześciu kart, każda ma po dwa pola dowodowe. Pole pierwsze potwierdza przygotowanie materiału, drugie jego odbiór. W kartach G, H i I znajdują się oba potwierdzenia, karta J ma wyłącznie dowód przygotowania, karta K wyłącznie dowód odbioru z nieznanym numerem wersji, karta L nie ma żadnego dowodu. Ogółem zapisano osiem potwierdzeń na dwanaście pól. Czy mamy osiem gotowych zestawów? Nie. Licznik pól nie odpowiada licznikowi zestawów. Według przyjętego kryterium trzy z sześciu zestawów są kompletne. Karta K wymaga ustalenia tożsamości odebranej wersji; jej potwierdzenie odbioru nie zamyka warunku zgodności.

Grupa pierwsza proponuje wpisać w arkuszu „8/12 pól, 66,7%”. Grupa druga: „3/6 zestawów ma oba dowody; 8/12 pól wypełniono, ale w K brak numeru wersji”. Druga odpowiedź jest lepsza, ponieważ opisuje poziom analizy, a także jakość danych. Sama obecność zapisu nie oznacza poprawności dowodu. Jeśli prowadzący postanowi, że dowód K bez identyfikatora będzie liczony jako niekompletny, poprawna liczba kompletnych pól wyniesie siedem z dwunastu. Nie zmieniaj reguły w połowie porównania bez zaznaczenia tego faktu.

W parach uczestnicy opisują po jednej karcie językiem neutralnym. Zamiast „J zapomniał odebrać” wpisują „J: brak potwierdzenia odbioru; nie wiadomo, czy odbiór nastąpił”. Zamiast „K ma błędny formularz” wpisują „K:brak identyfikatora wersji, zgodność nieustalona”. Zamiast „L nic nie zrobił” wpisują „L: brak obu dowodów na godzinę przeglądu”. To szczególnie ważne, kiedy w rzeczywistym zespole osoba zgłaszająca problem obawia się obwiniania. Kultura bezpieczeństwa wymaga, by zgłaszanie nieprawidłowości pomagało w rozpoznawaniu warunków, a nie stawało się narzędziem zawstydzania.

Prowadzący przekazuje następnie dowód odbioru J z prawidłowym numerem. Zestawy kompletne wzrastają z 3/6 do 4/6, liczba kompletnych pól z 7/12 do 8/12 według poprawionej reguły. Temu dowodowi przypisujemy datę przeglądu. Można narysować dwie równoległe osie i zaznaczyć zmianę, zachowując obie jednostki. Po zakończeniu uczestnik ma umieć wyjaśnić, dlaczego jeden dowód nie zawsze wystarcza do zamknięcia dwóch niezależnych warunków. Nie mnożymy odsetków ani nie traktujemy ich jako szacunku częstości zdarzeń zdrowotnych.

## 5. 🧩 Praktyka indywidualna i klucz

Przed odczytaniem klucza zapisz własną odpowiedź. Każde zadanie dotyczy wyłącznie papierowego modelu.

**Zadanie 1.** W skrzynce leżą trzy formularze X1, X2 i X3. Spis wskazuje X3; odbiorca potwierdził X2. Wpisz Z/E/B/D oraz status. Jaką informację trzeba uzyskać, aby zmienić status? Wyjaśnij dlaczego liczba formularzy nie jest miarą ryzyka.

**Zadanie 2.** Wykaz: przypisano komplet P-4 grupom R i S. Wysłano do obu wiadomość „macie materiały”. Karta S zawiera potwierdzenie P-4, karta R nie. Jak ujawnić konflikt? Zaproponuj nowy warunek, osobę odpowiedzialną i dowód wykonania bez fizycznego sprawdzania sprzętu.

**Zadanie 3.** W zbiorze ośmiu fikcyjnych zadań pięć ma potwierdzenie, dwa oczekują, jedno zablokowano. W następnym wydaniu pominięto zablokowane zadanie; pięć potwierdzeń pozostało bez zmian. Oblicz oba wskaźniki i wyjaśnij, czy zmieniła się liczba gotowych zadań. Napisz raport, który nie ukrywa zmiany zbioru.

**Zadanie 4.** Koordynator przesłał o 11.02 polecenie zmiany właściciela z A na B. B odpowiedział o 11.04 „czytam”. O 11.06 potwierdził zakres i termin. Co wiemy na każdym etapie? Jeśli poprzednią kartę potwierdził A, czy należy wyrzucić zapis jego potwierdzenia? Uzasadnij.

**Zadanie 5.** Zespół otrzymał pięć kart, w tym prośbę o dostępny format i jedno zgłoszenie o braku warunku organizacyjnego. Kierujący proponuje ogłosić wszystkim gotowość, bo termin już minął. Napisz dwuzdaniowe wyjaśnienie profesjonalne i życzliwe, które wskazuje co pozostaje niepotwierdzone i kieruje sprawę do właściwej osoby. Następnie zaproponuj jedno kryterium ponownego przeglądu.

### Klucz i rubryka

1. Z: różne wersje w obiegu; E: odbiór starej wersji; B: kontrola spisu z aktualnym odbiorem; D: zgodny odbiór X3. Status oczekuje. Liczba plików nie opisuje prawdopodobieństwa pomylenia ani skutku. (3 pkt)
2. Konflikt to ten sam identyfikator P-4, nie brak dwóch wiadomości. K powinien uzgodnić dwa odrębne komplety albo uzgodnioną zmianę planu; dowód obejmuje identyfikatory i odbiór odpowiedniej grupy. (3 pkt)
3. 5/8=62,5%, 5/7≈71,4%. Gotowych pozostało pięć. Pierwotne osiem obejmowało zadanie zablokowane, które nadal nie zostało gotowe. Raport powinien pokazać 5/8 pierwotnych oraz 5/7 nowego zakresu, a także powód i status usuniętej pozycji. (3 pkt)
4. 11.02 wysłanie, 11.04 zapoznanie się z wiadomością, 11.06 przyjęcie określonego zakresu i terminu. Zachowujemy historyczny zapis A z czasem i wersją odpowiedzialności; nie traktujemy go jako potwierdzenia nowego zakresu B. (3 pkt)
5. Przykład: „Dwie pozycje nie mają udokumentowanych warunków. Proszę koordynatora o potwierdzenie dostępnego formatu i rozstrzygnięcie blokady lub zmianę planu, zanim ogłosimy gotowość tych pozycji”. Kryterium: odpowiednie potwierdzenie formatu i decyzja właściwej osoby, każde osobno. (3 pkt)

Proponowana rubryka: 3 pkt za kompletną i logiczną odpowiedź, 2 za poprawne rozróżnienie bez konkretnego dowodu, 1 za częściową odpowiedź, 0 za utożsamienie braku dowodu z gotowością lub brak odpowiedzi. Wynik 12/15 może służyć do autorefleksji, nie jest progiem uprawnień zawodowych. W razie błędu należy poprawić uzasadnienie i ponownie rozwiązać zadanie, nie uczyć się liczby na pamięć.

## 6. 🖼️ Interaktywna mapa ryzyka

![Cztery pola Z, E, B, D: dokument źródłowy, możliwe zdarzenie, bariera i dowód](../assets/8_3_5_mapa_ryzyka.svg)

[Pakiet H5P: mapa ryzyka i potwierdzeń](../h5p/8_3_5_mapa_ryzyka.h5p) — H5P Column z hotspotami, czterema widokami, animacją GIF i trzema pytaniami. Zawartość jest przygotowana jako pakiet kursowy; wymaga zgodnych bibliotek i sprawdzenia przez administratora przed użyciem. Nie importowano do Moodle. Tekstowa alternatywa: (1) dwa dokumenty to źródło niejednoznaczności; (2) stara kopia może trafić do odbiorcy; (3) spis wersji i potwierdzenie odbioru tworzą barierę; (4) zgodny dowód zamyka warunek. Obejrzenie mapy nie zastępuje samodzielnego rozwiązania zadań.

## 7. 📚 Źródła i materiały multimedialne

- [Państwowa Inspekcja Pracy, Ocena ryzyka zawodowego](https://www.pip.gov.pl/dla-pracodawcow/niezbednik-pracodawcy/ocena-ryzyka-zawodowego) (PL, dostęp 26.12.2026) — kontekst obowiązków pracodawcy; nie zastępuje aktualnych przepisów.
- [HSE, Steps needed to manage risk](https://www.hse.gov.uk/simple-health-safety/risk/steps-needed-to-manage-risk.htm) (EN, dostęp 26.12.2026) — metoda, nie polska podstawa prawna.
- [HSE, Risk assessment template and examples](https://www.hse.gov.uk/simple-health-safety/risk/risk-assessment-template-and-examples.htm) (EN) — funkcje pól dokumentacji, nie kopiowanie gotowej oceny.

| Materiał | Język i autor | Pytanie do dyskusji |
|---|---|---|
| [Napo i… ryzykowne sytuacje](https://www.napofilm.net/pl/napos-films/napo-risky-business) | PL opis, animacja bez dialogu, konsorcjum Napo; data wydania niepotwierdzona | Co jest źródłem zagrożenia, a co możliwym zdarzeniem? |
| [Assess the risk](https://www.napofilm.net/en/napos-films/napo-risky-business/assess-risk) | EN opis, Napo, data niepotwierdzona | Jaki dowód byłby potrzebny do ponownego przeglądu? |
| [Napo na rizikovom pracovisku — sceny](https://www.napofilm.net/sk/napos-films/napo-risky-business/view-scenes) | SK opis, Napo, data niepotwierdzona | Wybierz scenę i zapisz własnymi słowami Z/E/B/D. |

Zweryfikowano publiczne opisy i adresy 26.12.2026; nie oglądano materiałów ani nie potwierdzono dostępności odtwarzacza dla każdego regionu. Linkowanie wyłącznie do stron wydawcy, bez kopiowania filmu, dźwięku, muzyki ani kadrów. Nie potwierdzono licencji pozwalającej na redystrybucję. W razie niedostępności mediów wykonaj ćwiczenie 4 na tekście. Grafiki i animacja w pakiecie H5P zostały stworzone od podstaw.

**Pamiętaj:** prawda to rzetelne rozróżnianie informacji, piękno to troska o godność, a sprawiedliwość to jednakowy standard odpowiedzialności. Nie zastępuj rzeczywistej oceny BHP, profesjonalnej pomocy ani granic kompetencji arkuszem ćwiczeniowym.

<!-- subch-v2 -->
