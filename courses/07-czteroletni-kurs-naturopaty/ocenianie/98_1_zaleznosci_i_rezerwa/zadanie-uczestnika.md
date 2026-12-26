# 98.1. Zależności, równoległość i rezerwa czasu — zadanie oceniane z planowania kompleksowej współpracy

Powiązanie programowe: [98.1. Planowanie kompleksowej opieki](../../98_1_medycyna_integracyjna_planowanie_kompleksowej_opieki.md). 📋 W tym zadaniu oceniamy wyłącznie organizację **fikcyjnego projektu edukacyjnego** z papierowymi kartami, a nie rzeczywistą opiekę zdrowotną. Wszystkie czasy, zasoby, identyfikatory i decyzje są wymyślone. Nie ustalamy pilności, kryteriów kwalifikowania osób, terminów świadczeń zdrowotnych, leczenia ani interwencji. Nie wyznaczamy optymalnych ścieżek dla pacjenta i nie przyznajemy żadnych uprawnień. Dydaktyczny cel to poprawne rozpoznanie zależności między dokumentami, kontrolami i zasobami w projekcie.

Czas: 90 minut, cztery stacje po sześć punktów. Pracuj samodzielnie przed odczytaniem klucza. Przy każdym obliczeniu zaznacz jednostkę czasu oraz warunki modelu. Rysunki można zastąpić pełnym opisem zależności. Dopuszczalny jest kalkulator, ale nie jest potrzebna aplikacja do planowania.

## Wprowadzenie pojęciowe

Plan wieloelementowego projektu jest czymś więcej niż spisem kroków. Kolejność logiczna określa, które elementy muszą się zakończyć przed rozpoczęciem innych. Niekiedy dwa kroki można wykonywać równolegle. Niekiedy zaś dwie niezależne logicznie czynności korzystają z jednego wspólnego zasobu i nie mogą odbywać się jednocześnie. Te dwie rzeczy powinny być zapisane rozdzielnie. Sam fakt, że w planie są strzałki między dokumentami, nie przesądza, czy zespół ma dostęp do stanowiska, osoby redagującej lub odpowiedniej wersji materiału.

W modelu metody ścieżki krytycznej (CPM) czas ukończenia projektu jest wyznaczany przez najdłuższy czasowo kompletny łańcuch zależności, jeśli wszystkie ograniczenia ujęto, czasy są znane, a wymagane zasoby dostępne przy zakładanej równoległości. Dłuższy w tym znaczeniu nie oznacza większej wagi etycznej czy merytorycznej. Zadanie o krótkim czasie również może być niezbędne dla jakości. W modelu bez zewnętrznych ograniczeń obliczamy najwcześniejszy moment rozpoczęcia ES i zakończenia EF, a następnie najpóźniejszy dopuszczalny moment rozpoczęcia LS i zakończenia LF, przy zachowaniu modelowego terminu projektu. Różnica LS−ES lub LF−EF jest całkowitą rezerwą czasu zadania. Rezerwa dotyczy konkretnego grafu i przewidywanej daty zakończenia, nie każdej przyszłej wersji projektu.

Przy przejściu od początku grafu: ES to największa z wartości EF wszystkich obowiązkowych poprzedników, ponieważ węzeł może zacząć się dopiero po ich ukończeniu. W modelu bez opóźnień EF=ES+czas wykonania. Przy przejściu wstecz: LF to najmniejsza z wartości LS bezpośrednich następców. Najpóźniejszy start wynika z odjęcia czasu wykonania od LF. Gdy więcej niż jeden łańcuch ma tę samą najdłuższą długość, możliwych jest kilka dróg krytycznych. Skrócenie jednej z nich nie musi wówczas zmienić terminu całego projektu. Rezerwy zadań na tej samej drodze nie są po prostu niezależnymi porcjami czasu, które można sumować.

W ćwiczeniu nie wykorzystujemy CPM do rozstrzygania potrzeb zdrowotnych. Odwołanie do ram WHO dotyczących współpracy zorientowanej na potrzeby osób pomaga rozumieć, dlaczego kompletność działań, koordynacja, udział zainteresowanych i organizacja zasobów są odrębnymi zagadnieniami. Nasz matematyczny graf stanowi model przygotowania materiałów do hipotetycznych zajęć, nie realizację zaleceń klinicznych. Zatwierdzenie harmonogramu dydaktycznego nie potwierdza wyniku edukacyjnego. Jeżeli element zmieniono po uzyskaniu danych zwrotnych, należy ustalić wersję oraz zależności aktualne dla tej wersji, a nie przypisywać dawnemu planowi nowej treści.

![Cztery pola: A dwie rozpoczynające się równocześnie gałęzie, B najdłuższy łańcuch, C wspólny zasób ogranicza równoległość, D zmiana planu i nowa wersja.](../../materialy/98_1_zaleznosci_i_rezerwa.svg)

[H5P — Zależności i rezerwa](../../h5p/98_1_zaleznosci_i_rezerwa.h5p): cztery pola z objaśnieniami, cztery przełączane plansze, oryginalny GIF czteroklatkowy oraz trzy pytania z informacją zwrotną. Alternatywa tekstowa jest w pakiecie i w treści ćwiczenia. Materiał do recenzji; sprawdzono strukturę pliku oraz zasoby statycznie, nie wykonywano importu ani testów działania na żywej instalacji Moodle.

```mermaid
flowchart TD
 A["📦 Wykaz zadań i czas"] --> B["🔗 Zależności obowiązkowe"]
 B --> C["⏳ Najdłuższy łańcuch i rezerwy"]
 C --> D["👥 Dostępność zasobów"]
 D --> E["🔄 Aktualizacja po zmianie warunku"]
 E --> F["📝 Raport z wersją i ograniczeniami"]
```

Alternatywa: najpierw podajemy czynności i czasy, potem ustalamy, jakie zadania zależą od innych. Najdłuższy łańcuch i rezerwy wyliczamy przy jawnych założeniach. Oddzielnie sprawdzamy zasoby. Jeśli zmieniła się dostępność lub zakres, przeliczamy aktualny model zamiast wyciągać wnioski ze starej wersji.

## Przykład rozwiązany (niepunktowany)

Zespół fikcyjnego warsztatu przygotowuje zestaw opisów papierowych. A – spis tematu, 2 jednostki czasu; B – projekt tekstu, 4 jednostki po A; C – projekt diagramu, 3 jednostki po A; D – scalenie tekstu z diagramem, 1 jednostka po B i C. Zespół ma dwóch niezależnych wykonawców. Zakładamy, że wszystko rozpoczyna się w czasie 0. A kończy się w 2. B trwa od 2 do 6, C od 2 do 5. Najwcześniejszy start D to maksimum z 6 i 5, czyli 6. Zakończenie w 7. Droga A–B–D ma długość 7, A–C–D długość 6. C może zacząć się w 3 zamiast 2 i zakończyć w 6 bez opóźnienia D. Rezerwa C wynosi 1. Nie oznacza to, że jego zawartość jest mniej potrzebna. Jeśli B i C wymagają tej samej osoby, nie mogą być równoległe; wtedy łączny czas wynosi 2+4+3+1=10. Wynik zmienił się pomimo niezmienionych czasów poszczególnych zadań. Nie jest to dowód, że ktoś mniej sprawnie pracował: zmieniła się możliwość współbieżności.

---

## Stacja A — przejście w przód i wstecz (6 pkt)

Otrzymujesz siedem kart fikcyjnego przygotowania neutralnej wystawy edukacyjnej. Milestone X oznacza odbiór kompletnego zestawu papierowych materiałów. Każde zadanie ma jeden określony wytwór, nie dotyczy medycznych czynności. Wszystkie czasy stanowią jednostki τ. Zakładamy nieograniczoną dostępność odrębnych zasobów i brak obowiązkowych przerw między zadaniami.

| Karta | Czynność | Czas | Obowiązkowi poprzednicy |
|---|---|---:|---|
| A | spis tematu | 2 | brak |
| B | redakcja tekstu | 4 | A |
| C | szkic infografiki | 3 | A |
| D | sprawdzenie bibliografii | 2 | B |
| E | przegląd dostępnego opisu | 4 | C |
| F | złożenie zestawu | 1 | D, E |
| X | odbiór kontrolny | 0 | F |

1. Narysuj graf, w którym karty są węzłami, a obowiązkowi poprzednicy wskazują strzałkami następników. Przy węźle X zaznacz, że to punkt odbioru o zerowym czasie trwania, nie zapomniane zadanie.
2. Oblicz ES i EF każdego węzła. Szczególnie wyjaśnij użycie maksimum przy F, do którego wchodzą dwie gałęzie. Nie sumuj końcowych czasów obydwu gałęzi.
3. Podaj najwcześniejszy termin odbioru. Oblicz długości obu kompletnych dróg od A do X i wskaż ścieżkę krytyczną. Uzasadnij wybór konkretnymi liczbami.
4. Od terminu X oblicz dla każdego zadania LS i LF oraz rezerwę całkowitą. Przy A wyjaśnij regułę minimum z wartości najpóźniejszych startów następników, ponieważ A musi zakończyć się na czas dla obu.
5. Załóż, że B zaczęło się jedną jednostkę później. Sprawdź najwcześniejsze zakończenie projektu. Następnie rozważ opóźnienie B o dwie jednostki. Porównaj, co dzieje się z rezerwą gałęzi B–D.
6. Zapisz dwa zdania do raportu: wynik liczbowy i ograniczenie modelu. Nie przedstawiaj ścieżki krytycznej jako wykazu najważniejszych treści ani uzasadnienia usuwania kontroli jakości.

## Stacja B — dwie równorzędne ścieżki (6 pkt)

Nowy projekt papierowy uwzględnia dwa niezależne materiały. Czas τ liczony jest od zera. Żadne zadanie nie może zostać pominięte. Wszystkie zasoby początkowo dostępne.

| Karta | Czas | Poprzednik |
|---|---:|---|
| G | 1 | brak |
| H | 5 | G |
| J | 3 | G |
| K | 2 | H |
| L | 4 | J |
| M | 2 | K, L |
| Z | 0 | M |

1. Oblicz ES/EF wszystkich węzłów i termin projektu. Wskaż obie najdłuższe drogi. Ustal, czy jedna z nich jest krótsza od drugiej i jak wpływa to na interpretację rezerw.
2. Skróć wyłącznie H z pięciu do czterech jednostek w nowej wersji modelu. Przelicz termin i wskaż, która ścieżka pozostaje krytyczna. Czy skrócony czas pojedynczego zadania daje natychmiast taką samą oszczędność czasu całego projektu?
3. W następnej hipotetycznej wersji skróć ponadto L z czterech do trzech jednostek. Przelicz ponownie termin i rezerwy dróg. Opisz różnicę wobec pierwotnego harmonogramu.
4. Rozważ niezależne zdarzenie: L z pierwotnej wersji wydłuża się o dwie jednostki, reszta pozostaje bez zmian. Oblicz termin, wskaż nową drogę krytyczną i rezerwę gałęzi H–K. Nie dopisuj klinicznego uzasadnienia: to czysto rachunkowe ćwiczenie.
5. Wskaż, dlaczego rezerwa 2 w dwóch kolejnych zadaniach tej samej gałęzi nie oznacza możliwości przesunięcia każdego z nich niezależnie o 2, bez wpływu na termin końcowy. Przedstaw konkretną sekwencję przesunięć na podstawie wariantu z wydłużonym L.
6. W raporcie wersji zaznacz wszystkie cztery czasy zakończenia: pierwotny, po skróceniu H, po skróceniu obu gałęzi, oraz wariant z wydłużeniem L. Podaj, dlaczego wyniki odnoszą się do różnych modeli i nie należy mieszać ich w jednym zestawieniu bez identyfikatorów wersji.

## Stacja C — zasób wspólny, nie zależność treści (6 pkt)

W trzecim projekcie przygotowuje się dwie karty dydaktyczne. Start w 0. A ustala indeks (2τ), B tworzy pierwszą kartę po A (4τ), C tworzy drugą po A (3τ), D weryfikuje zestaw po obu (2τ). B i C można początkowo wykonywać równolegle, jeśli mają dwóch wykonawców z odpowiednimi kwalifikacjami do zadania redakcyjnego. Działania są całkowicie fikcyjne.

1. Oblicz termin i ścieżkę krytyczną w modelu przy dwóch niezależnych wykonawcach. Podaj, kiedy kończą się B i C.
2. W nowej wersji zespół ma jednego wykonawcę B/C, który może wykonać tylko jedną czynność w danym momencie i nie dzieli zadań. Oblicz najwcześniejszy termin D i zakończenie projektu w obu wariantach kolejności B→C lub C→B.
3. Ktoś dopisuje strzałkę B→C jak gdyby druga karta logicznie wymagała pierwszej. Czy odpowiada to prawdziwemu powiązaniu treści? Zaznacz różnicę między wybraną kolejnością wykorzystania zasobu i warunkiem logicznym projektu. Wymień, co stanie się z dodatkową strzałką po przywróceniu dwóch wykonawców.
4. W tabeli zasobów D ma innego wykonawcę, ale dostępny dopiero od czasu 10. Podaj termin przy dwóch wykonawcach B/C oraz przy jednym. Rozdziel opóźnienie z powodu zasobu D od tego, które wynikało z ułożenia B/C.
5. Ustal, czy dodanie kolejnego niezależnego wykonawcy do C zawsze skraca całość. Uzasadnij na podstawie wariantu, w którym D dostępne jest od 10. Ile wynosi potencjalny czas oczekiwania przed D?
6. Przygotuj krótką metrykę wersji: graf logiczny, liczba wykonawców, dostępność D, czas końcowy i ograniczenia. Nie zamieniaj wyliczonego minimalnego czasu w obietnicę faktycznego ukończenia projektu.

## Stacja D — warunek odbioru i ograniczony zakres raportu (6 pkt)

Pierwotna wersja P1 obejmuje A (2τ), B (3τ po A), C (2τ po A), D (2τ po B i C), X odbiór (0τ po D). W nowej wersji P2 z powodu wymagania dostępności dochodzi karta E: niezależna weryfikacja opisu (3τ po C, przed D). Wersje są odrębnymi projektami papierowymi.

1. Oblicz czasy P1 i P2 oraz ścieżki krytyczne. Pokaż, dlaczego nowa karta E nie musi zwiększyć wcześniejszego terminu dokładnie o trzy jednostki, mimo że właśnie tyle trwa.
2. W P2 skrócenie B o jedną jednostkę nie zmienia automatycznie końca. Sprawdź, czy rzeczywiście skraca termin; porównaj z wariantem skrócenia E o jedną jednostkę. Zaznacz, że to hipotetyczne zmiany czasu, nie zgoda na pominięcie treści.
3. Zespół raportuje „wykonano 4 z 5 kart P1 i 4 z 6 P2, projekt jest w 80% gotowy”. Zidentyfikuj odmienne mianowniki. Czy zeroczasowy punkt X należy liczyć tak samo jak czynność, jeżeli pytanie dotyczy nakładu pracy? Sformułuj własne dwa osobne wskaźniki i zastrzeżenia.
4. Raport P2 pokazuje zakończenie A,B,C,D, bez E, oraz brak X. Według grafu D wymaga E. Czy można zatwierdzić kompletność? Podaj co opis może potwierdzać (np. zapis o D), a jakiej relacji nie potwierdza. Wymień dwie możliwe klasy przyczyn: pominięty wpis E lub D według starej wersji, bez rozstrzygania.
5. Zapisz alternatywną metrykę, w której stan „gotowe do przeglądu” odróżniony jest od „przegląd zakończony” i „odbiór X”. Zaproponuj niewymuszające jakości wyrażenie dla modelowych 4 kart z 6; nie traktuj odsetka jako dowodu ukończenia.
6. Sporządź końcową notę koordynacyjną w czterech zdaniach, zawierającą wersję, warunek odbioru, modelowy harmonogram i brak dowodu. Nie utożsamiaj administracyjnego porządku tworzenia papierowej pomocy z planem klinicznym.

### Źródła i publiczne multimedia

- [GAO-16-89G, Schedule Assessment Guide, Best Practices for Project Schedules](https://www.gao.gov/assets/690/687052.pdf), U.S. Government Accountability Office, 2015, EN; wytyczne 6–7, ścieżka krytyczna i rezerwa w projekcie.
- [WHO, Integrated people-centred care](https://www.who.int/health-topics/integrated-people-centered-care), WHO, EN; ramy koordynacji i udziału osób, nie źródło progów klinicznych ani uprawnień.
- [MIT OpenCourseWare, System Project Management – Lecture Notes](https://www.ocw.mit.edu/courses/esd-36-system-project-management-fall-2012/pages/lecture-notes/), MIT, USA, kurs 2012, EN; materiały teoretyczne do porównania znaczenia rezerwy.
- 📺 [Lec-34 Critical Path Method](https://www.youtube.com/watch?v=H58TPQNr2kM), G. Srinivasan, IIT Madras/NPTEL, Indie, 29.01.2010, EN.
- 📺 [Critical Path Method](https://www.youtube.com/watch?v=qSwhrn2c5AA), Bagchi, IIT Kharagpur, Indie, EN, publikacja ok. 2011 (metadane wyszukiwania).
- 📺 [Lecture 20: Critical Path Method (CPM)](https://www.youtube.com/watch?v=fDh0K3SYT6A), IIT Roorkee, Indie, 17.01.2024, EN.

Sprawdzono publiczne strony i metadane. Nie odtwarzano materiałów, nie potwierdzono indywidualnych licencji i dostępności napisów ani nie kopiowano treści. Zadanie można wykonać bez korzystania z nagrań. 
