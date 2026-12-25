# 11.5. 🧮 Zadanie oceniane: pary wartości, czas obserwacji i granice modelu

**Powiązana lekcja:** [11.5. Pacjent w ciąży](../../11_5_pacjent_w_ciazy.md). Czas 75 minut, maksymalnie 12 pkt według osobnego klucza. Bank samokontroli: [11_5.gift](../../question-bank/11_5.gift). Projekt do recenzji klinicznej i dydaktycznej; nie zmienia wag ocen w Moodle.

## Cel i bezpieczeństwo

Uczestnik rozróżnia iloczyn dwóch równoczesnych wielkości od iloczynu średnich, średnią ważoną czasem od średniej liczanej po oknach oraz brak wyniku od wyniku zerowego. Potrafi wyjaśnić, co w modelu jest obliczalne, a czego nie da się ustalić ze skróconego raportu. Wyjaśnia, dlaczego żaden taki wynik nie zastępuje oceny nowej duszności podczas ciąży lub po porodzie.

Ćwiczenie na papierze nie obejmuje ludzi, prawdziwych wyników, wykonywania badań oddechowych, oddechów według wskazówek, prób wysiłkowych, urządzeń, leków ani porad położniczych. Nie ujawniamy historii zdrowia, ciąży lub porodu uczestniczek. Punkty P, cykle kart i takty czasu są umowne i nie odpowiadają litrom, oddechom lub minutom rzeczywistych badań. Nie wyznaczamy norm, parametrów postępowania ani progów klinicznych.

## 📚 Teoria: pary i wagi

W kontekście teoretycznym lekcji 11.5 wentylacja minutowa opisuje objętość powietrza przemieszczaną w jednostce czasu. Zależy między innymi od objętości oddechowej i częstości oddychania. Badanie Kolarzyk i współautorów z 2005 r. [1] jest przykładem pracy opisującej zmiany parametrów oddechowych u kobiet w ciąży. Wynik obserwowany w grupie nie jest indywidualnym rozpoznaniem, a zależność między wielkościami nie pozwala zastąpić pełnej oceny sytuacji klinicznej. W fikcyjnym modelu zbadamy wyłącznie właściwości średnich.

Wyobraź sobie zestaw kart przewożonych przez papierowe pudełko. V oznacza liczbę punktów w jednej karcie, R liczbę kart na jeden takt, T liczbę taktów, a W wynik modelowy na takt, czyli V × R. Gdy w danym oknie wszystkie te wielkości są stałe, całkowita liczba punktów, którą przypisano temu oknu, wynosi W × T. Na przykład 4 P na kartę i trzy karty na takt dają 12 P na takt. W ciągu pięciu taktów otrzymujemy 60 P. To czysta arytmetyka przepływu umownych kart, bez fizjologicznej interpretacji liczb.

Jeżeli mamy kilka okien o różnym czasie trwania, średnia liczona po oknach nie jest z definicji średnią po czasie. Należy wskazać, czy każde okno ma identyczną wagę, czy też wagą jest czas jego pokrycia. W pierwszym przypadku dodajemy wyniki okien i dzielimy przez liczbę okien. W drugim sumujemy iloczyny wyniku i czasu, a potem dzielimy przez sumę czasów. Ta druga definicja odzwierciedla modelowe punkty na takt w pełnym obserwowanym okresie. Jeśli jedno okno jest długie, jego wpływ na średnią czasową jest większy niż wpływ krótkiego okna.

Istotne jest też parowanie. Średnia wartości V pomnożona przez średnią R nie zawsze równa się średniej rzeczywistych iloczynów V × R. Zależność między V i R w poszczególnych oknach wpływa na wynik. Zmieszanie V z jednego okna z R z innego tworzy fikcyjną parę, której nie zaobserwowano. W realnej dokumentacji wielkości powinny mieć właściwe odniesienie czasowe i metodologiczne, a ocenę ich znaczenia przeprowadza uprawniony personel.

| Symbol | Interpretacja w zadaniu | Założenie |
|---|---|---|
| V | Punkty przypisane każdej karcie | Stałe w danym oknie |
| R | Karty przypadające na takt | Stałe w danym oknie |
| T | Liczba taktów okna | Znane, okna nie zachodzą na siebie |
| W | Punkty na takt | W = V × R tylko dla tej pary |
| S | Punkty w oknie | S = W × T przy powyższych założeniach |

### 🗺️ Diagram pracy z raportem

~~~mermaid
flowchart TD
 A["Ustal bezpieczeństwo i kontekst"] --> B{"Nagłe zagrożenie?"}
 B -->|Tak| C["Natychmiastowa pomoc"]
 B -->|Nie w modelu| D["Sprawdź pary i czas"]
 D --> E{"Kompletna para w oknie?"}
 E -->|Nie| F["Oznacz brak, nie wpisuj zera"]
 E -->|Tak| G["Oblicz W i S"]
 G --> H["Średnia po oknach lub po czasie"]
 F --> I["Podaj zakres pokrycia i ograniczenie"]
 H --> I
~~~

Alternatywa tekstowa: sytuacja wymagająca natychmiastowej pomocy zawsze wyprzedza obliczenia. W pozostałym ćwiczeniu sprawdza się, czy każda para dotyczy tego samego okna. Brak danych oznacza się jako brak; dla pełnych par oblicza się W i S. Wybiera się właściwą średnią i podaje czas, który rzeczywiście pokryły dane. Model nie służy do oceny bezpieczeństwa osoby.

## 🧩 Przykład rozwiązany, inny niż zadanie

Dwie karty opisują dwa osobne okna. Pierwsze: V = 2 P/kartę, R = 6 kart/takt, T = 1 takt. Drugie: V = 6 P/kartę, R = 2 karty/takt, T = 3 takty. W obu oknach W wynosi 12. Całkowita suma to 12 × 1 + 12 × 3 = 48 P. Średnia czasowa to 48/4 = 12 P/takt. Średnia po dwóch oknach również wynosi 12, ponieważ oba mają identyczne W, choć różne T. Średnie V i R liczane po oknach wynoszą 4 i 4. Ich iloczyn wynosi 16, nie 12. Pary rzeczywiste były odwrotne: wartości V małe łączyły się z dużym R i odwrotnie. Średnia nie zachowała tej informacji.

Gdyby dla drugiego okna ktoś przedłożył tylko V i T bez R, nie moglibyśmy obliczyć W ani S dla tego okresu. Średnia dostępnych W opisywałaby jedno okno, a nie całą sekwencję. Czas pełnych par pokrywałby wówczas tylko 1/4 taktów. Nie zastępujemy brakującej wielkości zerem, bo nie zaobserwowano zera. Wniosek modelowy powinien nazwać zarówno wartość, jak i zakres.

## ✍️ Zadanie do oddania

Otrzymujesz pięć kart fikcyjnego raportu. Prowadzący zapewnia ich wersję tekstową dla osób korzystających z technologii wspomagających. Kolejne okna A–D nie pokrywają się. E to notatka z innego raportu, nie dodatkowy okres sekwencji A–D.

| Okno | V P/kartę | R kart/takt | T takty | Uwagi |
|---|---:|---:|---:|---|
| A | 3 | 4 | 2 | Kompletna para A |
| B | 8 | 1 | 4 | Kompletna para B |
| C | 2 | 9 | 1 | Kompletna para C |
| D | 5 | brak | 3 | W tej parze R nieustalone |
| E | brak | 7 | brak | Inny raport, brak związku z D |

Moduł I. Oblicz W i S dla A, B i C. Podaj sumę punktów i całkowity czas potwierdzonych okien. Uzasadnij zapis jednostek, aby nie pomylić punktów z punktami na takt.

Moduł II. Oblicz średnią W po trzech oknach i średnią ważoną czasem. Następnie oblicz iloczyn średniego V i średniego R po tych samych trzech oknach bez ważenia. Porównaj wyniki, wyjaśniając, dlaczego nie są to definicje zamienne. Zaokrąglaj dopiero końcowy zapis do dwóch miejsc po przecinku.

Moduł III. Oblicz pokrycie czasowe pełnych par spośród zaplanowanych okien A–D. Oceń twierdzenie: „Brak R w D można zastąpić 7 z E i w ten sposób poznać średnią dla całego raportu”. Wskaż, której informacji brakuje, i napisz krótką notatkę przekazową ograniczoną do tego, co uzasadnione. Nie ma podanego zakresu możliwych wartości R w D, więc nie wymyślaj granic.

Moduł IV. Druga fikcyjna kartka nie zawiera liczb: „Osoba po niedawnym porodzie zgłasza nagłą silną duszność i ból w klatce piersiowej”. Kolega proponuje, by zdobyć brakujące dane i obliczyć średnią przed wezwaniem pomocy. Napisz, dlaczego nie należy czekać, co przekazać o stanie i okresie ciąży lub czasu od porodu, jakie są granice Twojej roli. Nie określaj przyczyny, nie wybieraj badań ani leczenia.

Oddaj cztery odpowiedzi z rachunkiem lub krótkim uzasadnieniem. Wynik końcowy nie zastąpi rozumowania. Dopuszczalne jest zachowanie ułamków zamiast wartości dziesiętnych. Oceniane są obliczalność, źródło, znaczenie mianownika oraz właściwe granice działania.

## 🌍 Źródła i materiały

- [1] Kolarzyk E, Szot WM, Lyszczarz J. [Lung function and breathing regulation parameters during pregnancy](https://pubmed.ncbi.nlm.nih.gov/15616844/), 2005, polscy autorzy, artykuł w języku angielskim. Przykład odrębnych parametrów oddechowych; korzystamy z abstraktu, nie przenosimy wyników na jednostkowy przypadek.
- [2] CDC, [Urgent Maternal Warning Signs and Symptoms](https://www.cdc.gov/hearher/maternal-warning-signs/), USA, angielski, aktualizacja 15.05.2024. Informacja o potrzebie niezwłocznej pomocy w razie objawów alarmowych podczas i po ciąży.
- [3] Pacjent.gov.pl, [Kiedy wezwać karetkę](https://pacjent.gov.pl/kiedy-wezwac-karetke), Polska, polski, aktualna strona publiczna o polskich numerach 112/999.
- [4] [Dušnost](https://www.nzip.cz/rejstrikovy-pojem/65), NZIP, Czechy, czeski, portal publiczny; słownictwo i znaczenie pilnego potraktowania ostrej duszności.
- [5] Centers for Disease Control and Prevention, [Hear Her: Dr. Wanda Barfield](https://www.youtube.com/watch?v=JeHyF4Xt6Ok), USA, angielski, film kampanii edukacyjnej z 2022 r. Opis materiału dotyczy rozpoznawania sygnałów alarmowych i komunikacji, nie doboru leczenia.
- [6] [Longitudinal Changes in Upper and Lower Airway Function in Pregnancy](https://pubmed.ncbi.nlm.nih.gov/36411003/), Australia, angielski, 2022, publikacja dotycząca zmian funkcji dróg oddechowych. Dodatkowy przykład związku kontekstu i rodzaju parametru.

Źródła i opisy odnośników sprawdzono 25.12.2026 w dostępnych wynikach. Nie odtworzono filmu ani nie kopiowano treści. Nie znaleziono wystarczająco sprawdzonych bezpośrednio związanych materiałów słowackich, rosyjskojęzycznych, chińskich, afrykańskich i z Ameryki Południowej; nie zastępowano ich przypadkowymi adresami. Przykłady liczbowe są autorskie.
