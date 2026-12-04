# 3.2. Ocena parametrów życiowych i utlenowania

> Szkic dydaktyczny: wiarygodność pomiaru, porównywalność zapisu i granice pulsoksymetrii. Nie zawiera docelowych zakresów, instrukcji zmiany tlenoterapii ani sposobu rozpoznawania przyczyny. W rzeczywistej opiece zakres badania i reakcję określa właściwy zespół zgodnie z obowiązującą procedurą.

## 1. Cele i punkt wyjścia

Po ćwiczeniu uczestnik potrafi odróżnić obserwację oddychania od odczytu urządzenia. Potrafi powiedzieć, czego odczyt dotyczy, w jakich warunkach powstał i czego nie dowodzi. Nie wpisuje „prawidłowy” zamiast „nie zmierzono” ani „nie można ocenić”. Rozdział rozbudowuje [obserwację w 3.1](3_1_ocena_ogolna_pacjenta.md): porównuje raporty z dwóch chwil, ale nie sprowadza opisu osoby do jednej liczby.

## 2. Częstość oddechów: liczba z opisem metody

Ustal, czy liczba pochodzi z obserwacji, z monitora czy z wcześniejszego zapisu. Zanotuj godzinę, pozycję i aktywność osoby, okres obserwacji, jednostkę i jakość sygnału. Jeśli rytm jest nieregularny lub przeszkoda uniemożliwiła wiarygodne zliczenie, zapisz to wprost. Nie traktuj liczby oszacowanej z krótkiego, przerwanego fragmentu jako pewnego pomiaru. RCUK w części B podejścia ABCDE odróżnia zliczanie oddechów od oceny ich głębokości, rytmu i ruchu klatki [1]. Używamy tej zasady jako wsparcia dokumentowania; brytyjskie postępowanie i wartości liczbowe nie są tu przenoszone jako polska procedura.

| Pole | Co zanotować w ćwiczeniu | Czego nie dopowiadać |
| --- | --- | --- |
| Czas i okoliczności | Godzina, spoczynek lub bieżąca aktywność, pozycja | Nie nazywaj pomiaru spoczynkowym po mowie lub ruchu bez potwierdzenia |
| Metoda i zakres | Obserwacja lub monitor; czas zliczania oraz rytm, jeśli oceniony | Nie zapisuj wyniku z urządzenia jako pomiaru ręcznego |
| Przerwa lub artefakt | Co utrudniło pomiar oraz czy ponowny zapis był wiarygodny | Nie zamieniaj brakującego wyniku na zero |
| Dane towarzyszące | Tętno, ciśnienie, temperatura i kontakt tylko jako osobne, oznaczone zapisy | Odczyt oddechu nie jest pomiarem pozostałych parametrów |

## 3. SpO₂: oszacowanie, a nie ocena całej wentylacji

Pulsoksymetria pozwala nieinwazyjnie szacować wysycenie hemoglobiny tlenem. Odczyt nie oznacza bezpośredniego pomiaru dwutlenku węgla i nie wyklucza zaburzeń wentylacji [1]. FDA wymienia warunki mogące pogarszać dokładność, w tym słabe krążenie, temperaturę skóry, jej pigmentację i lakier na paznokciach [2]. MHRA podkreśla użyteczność obserwowania trendu i ograniczenie pojedynczego odczytu [3]. Są to źródła odpowiednio z USA i Wielkiej Brytanii. Nie stosujemy ich jako polskich zasad doboru sprzętu ani jako przelicznika do samodzielnego „korygowania” widocznej liczby.

| Różnica między odczytami | Jak ją opisać | Co pozostaje nierozstrzygnięte |
| --- | --- | --- |
| Zmieniła się pozycja, aktywność lub wsparcie | Zapisz oba konteksty, urządzenie lub sposób pomiaru i godzinę | Czy różnica wynika wyłącznie ze zmian stanu osoby |
| Sygnał zmienny lub przerywany | Oznacz odczyt jako niestabilny i wyjaśnij dlaczego | Jaka jest wiarygodna wartość w tej chwili |
| Odczyt stabilny, objawy lub kontakt się pogarszają | Przekaż, co zaobserwowano, nie czekając na zgodność z monitorem w sytuacji alarmowej | Przyczyna pogorszenia i stan wentylacji |

Informację o powietrzu otoczenia albo już stosowanym wsparciu zapisuj na podstawie potwierdzonych danych. Nie zmieniaj wsparcia, by „ujednolicić” próbę. W ćwiczeniu niestabilny odczyt jest opisem jakości, nie pretekstem do odroczenia reakcji na pogorszenie według lokalnej procedury.

```mermaid
flowchart TD
    A["Zapisz czas i sposób pomiaru"] --> B{"Wiarygodny odczyt?"}
    B -->|Nie| C["Zapisz ograniczenie i przekaż obserwację"]
    B -->|Tak| D["Zapisz liczbę, jednostkę i warunki"]
    D --> E["Oddziel SpO₂ od oceny wentylacji i kontaktu"]
    C --> F["Zestaw ze stanem i udokumentuj przekazanie"]
    E --> F
```

Alternatywa tekstowa: najpierw podaj warunki i źródło pomiaru. Jeśli odczyt jest niestabilny, opisz ograniczenie. Jeśli jest wiarygodny, podaj wartość w kontekście, nie wyciągając z niej wniosków o całej wentylacji. W obu drogach przekaż obserwowany stan.

## 4. Tętno, ciśnienie, temperatura i kontakt: cztery różne informacje

NICE CG50 wymienia w ocenie hospitalizowanych dorosłych m.in. częstość pracy serca, skurczowe ciśnienie, świadomość i temperaturę obok oddychania i utlenowania [4]. To przykład zestawu obserwacji w ostrej opiece w Anglii, a nie gotowa karta, system punktowy lub harmonogram kontroli dla wszystkich polskich placówek. W tej lekcji ćwiczymy wiarygodność osobnych wpisów. Nie przenosimy progów NEWS2 ani decyzji o leczeniu i nie uzupełniamy bieżącej karty wynikiem z innej godziny.

| Pole | Co przenieść z karty pomiaru | Zapis, gdy porównanie byłoby mylące |
| --- | --- | --- |
| Tętno lub częstość pracy serca | Jednostka, czas i metoda; dla tętna rytm tylko wtedy, gdy rzeczywiście go oceniono | „Pulsoksymetr: odczyt zmienny; z odrębnej obserwacji tętno opisano jako nieregularne”. Nie uśredniaj wartości z dwóch metod i nie wpisuj z tego rozpoznania arytmii. RCUK rozdziela obecność, częstość, jakość i regularność tętna [1]. |
| Ciśnienie tętnicze | Czas, jednostka, ramię lub miejsce, pozycja i metoda; dopisz znany błąd aparatu lub niewłaściwy mankiet | „Aparat zgłosił błąd; brak wiarygodnego wyniku w tym momencie”. Warunki założenia mankietu i pozycja wpływają na porównywalność; AHA opisuje je dla pomiaru domowego [5], a nie jako warunki konieczne do rozpoczęcia pomocy nagłej. |
| Temperatura | Czas, wartość i jednostka, miejsce pomiaru i metoda, jeżeli są znane | „Pierwszego pomiaru dokonano inną metodą; zmiana nie jest prostym trendem”. Nie przeliczaj automatycznie różnic między urządzeniami lub miejscami w tym ćwiczeniu. |
| Kontakt i świadomość | Opisz konkretne zachowanie lub odpowiedź, porównanie z wcześniejszym stanem, czas oraz to, kto zaobserwował zmianę | „Według członka zespołu o T1 odpowiadał spójnie; o T2 wymagał powtórzenia polecenia”. Zapis opisu nie zastępuje odpowiednio przeprowadzonej skali. Ocena świadomości jest odrębnym obszarem podejścia RCUK [1]. |

**Oddziel stan, przyrząd i czas.** Dopisek „brak wartości” jest celowy: może oznaczać „nie mierzono”, „pomiar nieudany” albo „wynik nieporównywalny”. Te kategorie nie są zamienne. W meldunku nie podawaj częściowo zebranego kompletu jako „parametrów stabilnych”. Jeśli karta opisuje pogorszenie w trakcie obserwacji, przekaż tę zmianę bez czekania na brakującą liczbę zgodnie z rolą i lokalną procedurą.

### 4.1. Karty E–H: popraw jeden wpis

| Karta | Fikcyjna sytuacja | Co należy zachować w poprawionym wpisie |
| --- | --- | --- |
| E | Monitor wyświetla zmienne tętno podczas ruchu, a późniejsza osobna obserwacja ma zapis metody i czasu. | Dwa czasy i dwie metody; pierwszy sygnał oznacz jako niestabilny, nie twórz średniej. |
| F | Aparat nie kończy pomiaru ciśnienia. Do dyspozycji jest tylko starsza karta z innego stanowiska. | Dzisiejszy brak wiarygodnej wartości oraz starszy pomiar z pierwotną godziną; bez przepisywania go jako bieżącego. |
| G | Wpis T1 pochodzi z pomiaru pachowego, wpis T2 z urządzenia dousznego. | Zachowaj miejsca, metody i godziny. Nie opisuj samej różnicy jako dowodu wzrostu albo spadku temperatury. |
| H | Osoba odpowiada inaczej niż na początku obserwacji. Liczba wyświetlana na monitorze się nie zmieniła. | Zmianę zachowania, czas, źródło i czynność przekazania. Nie czekaj na rozbieżność na ekranie. |

[Karty E–H (CSV)](materialy/3_2_karta_porownywalnosci_parametrow.csv) powtarzają tekst z tabeli i można je rozdzielić między zespoły. Uczestnik podaje w jednym zdaniu czas i źródło, w drugim ograniczenie oraz następny krok. Obserwator wskazuje, czy poprawiony zapis nie wprowadził wniosku, którego na karcie nie ma.

## 5. Przypadki i pytania do omówienia

| Kod | Czas | Fikcyjna sytuacja | Zapis lub działanie | Czego nie przyjmować |
| --- | --- | --- | --- | --- |
| A | T1 | Urządzenie pokazuje zmienny odczyt podczas ruchu dłoni | Zapisz niestabilny sygnał i warunki | Nie utrwal jednej liczby jako pewnej |
| B | T2 | Drugi odczyt wykonano w innej pozycji i po udokumentowanej zmianie wsparcia | Zachowaj oba wyniki wraz z różnicą warunków | Nie przypisuj zmiany wyłącznie poprawie choroby |
| C | T3 | Rytm opisano jako nieregularny; brak czasu obserwacji | Zapisz rytm i brak okresu zliczania | Nie przedstawiaj niepełnej wartości jako zweryfikowanej |
| D | T4 | Wyświetlana liczba jest stabilna; w scenariuszu pogarsza się kontakt | Przekaż zmianę kontaktu i nie traktuj liczby jako uspokajającej | Nie wnioskuj o wentylacji z samego SpO2 |

[Karta pomiarów A–D (CSV)](materialy/3_2_karta_pomiarow.csv) powtarza klucz tabeli. Dla każdej sytuacji ułóż jedno zdanie o pomiarze i jedno o tym, czego nie wiadomo. Nie dopisuj przedziałów dopuszczalnych ani decyzji o leczeniu. Przy scenariuszu D porównaj pilność według obowiązującej ścieżki szkoleniowej, nie przez samą liczbę na ekranie.

## 6. Materiały internetowe i piśmiennictwo Vancouver

1. Resuscitation Council UK. [The ABCDE Approach: Breathing (B)](https://www.resus.org.uk/library/abcde-approach#breathing-b) [Internet; cyt. 4 gru 2026]. Oficjalny tekst po angielsku, Wielka Brytania. Ćwiczenie: wskaż, w których zdaniach odrębnie opisano częstość, rytm i ograniczenie pulsoksymetru.
2. U.S. Food and Drug Administration. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics) [Internet; cyt. 4 gru 2026]. Tekst regulatora USA, po angielsku. Ćwiczenie: podaj dwa źródła niedokładności i odróżnij je od opisu symptomów.
3. Medicines and Healthcare products Regulatory Agency. [The use and regulation of pulse oximeters](https://www.gov.uk/guidance/the-use-and-regulation-of-pulse-oximeters-information-for-healthcare-professionals) [Internet; cyt. 4 gru 2026]. Tekst regulatora brytyjskiego, po angielsku. Ćwiczenie: zapisz, dlaczego trend wymaga porównywalnych okoliczności.

4. National Institute for Health and Care Excellence. [Acutely ill adults in hospital: recognising and responding to deterioration. CG50, rozdział o obserwacjach fizjologicznych](https://www.nice.org.uk/guidance/cg50/resources/acutely-ill-adults-in-hospital-recognising-and-responding-to-deterioration-pdf-975500772037#page=11) [Internet; cyt. 4 gru 2026]. Oficjalne zalecenia po angielsku, Anglia; zakres: dorośli w ostrych warunkach szpitalnych, nie samodzielna interpretacja w domu.
5. American Heart Association. [Home Blood Pressure Monitoring](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home/) [Internet; cyt. 4 gru 2026]. Materiał edukacyjny stowarzyszenia, USA, po angielsku; przykład wpływu pozycji i doboru mankietu na pomiar, nie procedura dla ostrej opieki w Polsce. Nie kopiowano rycin; alternatywa tekstowa jest w tabeli §4.

Parafrazy polskie i karta są opracowaniem dydaktycznym. Odsyłacze prowadzą do tekstów źródłowych; nie kopiowano grafik ani nagrań. Niezależna recenzja kliniczna i próba importu Moodle pozostają przed akceptacją materiału.
