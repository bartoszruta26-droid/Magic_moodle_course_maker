# 114.1 — zadanie oceniane: wcześniejsze wykrycie a zmiana wyniku

🎯 **Cel:** rozpoznaj, jak zmiana początkowej daty liczenia oraz zmiana mianownika wpływają na obraz skuteczności programu profilaktycznego. Uzasadnij wniosek na papierowym modelu i przygotuj neutralną informację dla odbiorcy. Czas 60–80 min. Wszystkie dane dotyczą fikcyjnych kopert w archiwum, bez osób, chorób, próbek, testów klinicznych lub dostępu do systemów medycznych. Zadanie nie służy kwalifikowaniu do badań ani ustalaniu ich harmonogramu.

## 1. Przygotowanie teoretyczne

W badaniach przesiewowych odróżnia się wcześniejsze wykrycie określonej cechy, a następnie jej ewentualne potwierdzenie, od osiągnięcia rzeczywistej korzyści zdrowotnej. Są to różne punkty końcowe. Wcześniejsze wykrycie może umożliwić korzystne dalsze postępowanie, ale samo przesunięcie daty rozpoznania nie dowodzi, że zmieniło się końcowe zdarzenie. Można to zrozumieć bez jakiegokolwiek doświadczenia medycznego.

National Cancer Institute opisuje błąd czasu wyprzedzenia rozpoznania (lead-time bias). Gdy w grupie badanej wykrycie nastąpiło wcześniej, okres liczony od rozpoznania może być dłuższy, nawet jeśli czas końcowego zdarzenia nie uległ zmianie. W ocenie programów należy badać znaczące wyniki w odpowiedniej populacji i z odpowiednim odniesieniem. NCI wskazuje również problem nadrozpoznawalności, gdy wykryte zmiany nie spowodowałyby klinicznego problemu za życia danej osoby. Te dwa zjawiska nie są tym samym: pierwsze dotyczy rozpoczęcia zegara wcześniej, drugie również zmienia zbiór rozpoznanych przypadków.

WHO w przewodniku po programach przesiewowych zwraca uwagę na konieczność oceny korzyści, szkód, organizacji oraz jakości dowodów. Nie wystarczy wykazać, że program znalazł więcej zmian. Nie oznacza to też, że przesiew jest z zasady nieskuteczny; ocena zależy od konkretnego programu, populacji, metody i wyników. Odpowiednia informacja pozwala osobie dokonać świadomego wyboru bez wywierania presji.

Wszystkie dalsze rachunki są wyłącznie modelem pozaklinicznym. Koperty nie mają cech biologicznych. Nie obliczamy prawdopodobieństwa choroby ani nie wyznaczamy dat badań dla osób.

## 2. Przykład rozwiązany 🗓️

Fikcyjna redakcja zaczyna katalogować dokumenty w umownym dniu 0. Zdarzenie W to zauważenie znacznika na kopercie, a zdarzenie Z to planowe przekazanie jej do następnej szuflady. W modelu pierwszej koperty kolumny przedstawiają dwa niezależnie zdefiniowane warianty tego samego scenariusza.

| Wariant koperty A | Początek programu | Czas W | Czas Z |
|---|---:|---:|---:|
| P | 0 | 6 | 12 |
| Q | 0 | 2 | 12 |

Od wykrycia znacznika do przekazania koperty upłynęło 12 − 6 = 6 dni w wariancie P oraz 12 − 2 = 10 dni w Q. Różnica wynosi cztery umowne dni. Od wspólnego początku programu do przekazania w obu wariantach minęło jednak dokładnie 12 dni. Zdarzenie Z nastąpiło tego samego dnia. Zatem wydłużenie okresu liczonego od W nie dowodzi przesunięcia Z.

Nie można wyciągnąć z tego wniosku, że wcześniejsze wykrywanie nigdy nie zmienia zdarzenia końcowego. W innym, odpowiednio zbadanym scenariuszu może nastąpić zarówno wcześniejsze W, jak i zmiana Z. Tabela pokazuje tylko logiczną możliwość, że wzrasta odstęp od wykrycia mimo identycznego końcowego terminu. Metodologiczna pułapka polega na potraktowaniu tego odstępu jako dowodu rzeczywistej zmiany końcowego wyniku.

~~~mermaid
flowchart LR
    A["Wspólny start 0"] --> B["Q: wykrycie 2"]
    B --> C["P: wykrycie 6"]
    C --> D["Oba warianty: zdarzenie Z w 12"]
    B --> E["Q: odstęp od W do Z wynosi 10"]
    C --> F["P: odstęp od W do Z wynosi 6"]
~~~

**Opis alternatywny:** wspólny początek w dniu 0, wcześniejsze wykrycie w Q w dniu 2, późniejsze wykrycie w P w dniu 6, końcowe zdarzenie Z w obu dnia 12. Odcinki liczone od wykrycia są różne, lecz wspólny czas Z jest taki sam.

### 3. Materiały do pracy samodzielnej

Wypełnij odpowiedzi z zachowaniem symboli i jednostek. Każdy wariant przedstawia fikcyjny scenariusz, a nie parę rzeczywistych obserwacji. Nie ustalaj przyczyny na podstawie samych różnic liczb. W obliczeniach przyjmij, że dzień 0 jest rzeczywiście wspólnym początkiem, a oba zdarzenia z określonym czasem są stwierdzone dokładnie. Jeśli czas podano jako brak, nie ustalaj go samodzielnie.

**Zadanie A — dwa zegary (3 pkt).**

| Wariant | Wspólny start | W | Z |
|---|---:|---:|---:|
| X | 0 | 8 | 20 |
| Y | 0 | 3 | 20 |

Wylicz odstępy W–Z dla X i Y. Podaj różnicę między nimi oraz różnicę czasu do Z od wspólnego startu. Sformułuj jedno zdanie, które zapobiega utożsamieniu wcześniejszego W z przesunięciem Z. Następnie zapisz, dlaczego potrzebujemy informacji także o Z, jeśli chcemy wnioskować o zmianie rzeczywistego punktu końcowego. Nie używaj słowa „korzyść” bez wskazania konkretnej miary.

**Zadanie B — zmiana obu dat (3 pkt).**

| Wariant | Wspólny start | W | Z |
|---|---:|---:|---:|
| K | 0 | 8 | 20 |
| L | 0 | 5 | 24 |

Oblicz odstępy W–Z i różnicę odstępów. Rozdziel ją na składową wynikającą z wcześniejszego W oraz składową zmiany Z. Porównaj oba czasy Z od wspólnego początku. Wyjaśnij, dlaczego nawet gdy Z zmienia się w tym modelu, do stwierdzenia przyczyny w rzeczywistych badaniach potrzeba odpowiedniego projektu i porównywalnych grup. Zaproponuj neutralne zdanie opisujące wynik fikcyjnej redakcji.

**Zadanie C — wspólny mianownik oraz inne grono przypadków (3 pkt).**

Dwie fikcyjne redakcje rozpoczynają z setką kopert każda. W dniu 20 kończą obserwację. Zdarzenie Z jest w pełni znane dla wszystkich kopert, a każda koperta występuje raz. Ustalono:

| Zbiór | Liczba wszystkich kopert | Znaleziono W do dnia 20 | Koperty z Z do dnia 20 | Koperty z W i Z do dnia 20 |
|---|---:|---:|---:|---:|
| P | 100 | 20 | 10 | 10 |
| Q | 100 | 40 | 10 | 10 |

Oblicz odsetek Z w obu pełnych zbiorach oraz odsetek Z wśród kopert z potwierdzonym W. Wyjaśnij, dlaczego drugi mianownik zmienia wynik choć licznik pozostaje identyczny. Zapisz, czy znamy powód różnicy liczby wykrytych W. Czy wykrycie większej liczby znaczników samo wystarcza do ustalenia, że powstała rzeczywista korzyść? Wskaż jedną przyczynę, dla której nie należy wnioskować z papierowej tabeli o wartości jakiegokolwiek konkretnego programu ochrony zdrowia.

**Zadanie D — ocena komunikatu i niewiedza (3 pkt).**

Fikcyjny plakat informuje: „Nasz program daje siedem dni więcej od wykrycia, zatem przesuwa zdarzenie końcowe o siedem dni. Nie ma też powodu do uwzględniania innych wyników ani ewentualnych szkód”. Podaje tylko odstępy od W do Z, bez dat W, Z i wspólnego początku. 

1. Wskaż, czego brakuje, aby rozstrzygnąć, jaka część różnicy wiąże się z wcześniejszym W, a jaka ze zmianą Z.
2. Przeredaguj materiał tak, aby jasno opisać zakres danych i nie obiecywać skuteczności ani bezpieczeństwa.
3. Napisz dwa pytania do autora fikcyjnego raportu: o populację i odpowiednio dobrany rzeczywisty wynik końcowy oraz o szkody i dalsze etapy. Wskaż, jak wyjaśnić odbiorcy, że w razie nowych niepokojących objawów nie należy czekać na rutynowy przesiew.

Nie kontaktuj się z rzeczywistymi organizacjami i nie pozyskuj danych osób. Zadanie ma charakter krytycznej lektury materiałów edukacyjnych.

## 4. Forma odpowiedzi

Oddaj osobno obliczenia A–C z określeniem początku i mianownika, poprawiony komunikat D oraz krótką notatkę o ograniczeniach. Kryteria oceny: każda część po 3 pkt, maksymalnie 12 pkt. Proponowany próg 9/12 po poprawieniu błędów merytorycznych. Zadanie nie potwierdza uprawnień klinicznych.

## 5. Materiały źródłowe 🌍

- Polska, [Pacjent.gov.pl: Profilaktyczne badania przesiewowe](https://pacjent.gov.pl/artykul/profilaktyczne-badania-przesiewowe), urzędowy materiał po polsku wyjaśniający zakres profilaktyki.
- WHO, Region Europejski, 2020, [Screening programmes: a short guide](https://www.who.int/publications/i/item/9789289054782), angielski przewodnik o podstawach programów, korzyściach i szkodach.
- NCI, USA, [What Cancer Screening Statistics Really Tell Us](https://www.cancer.gov/about-cancer/screening/research/what-screening-statistics-mean), angielski materiał instytucjonalny o błędzie czasu wyprzedzenia i właściwym znaczeniu wskaźników.
- University of Canterbury, Nowa Zelandia, 19.08.2014, [What if... Cancer screening can cause harm as well as benefit?](https://www.youtube.com/watch?v=dtXo_n8C9_0), angielski wykład prof. Ann Richardson, przydatny do dyskusji o równowadze korzyści i szkód.
- IARC, wykład Partha Basu na konferencji w Petersburgu w 2017 r., publikacja w serwisie YouTube 07.10.2020 przez rosyjski ośrodek onkologiczny im. N.N. Pietrowa, [Principles of cancer screening](https://www.youtube.com/watch?v=SQfjm1FcWVw), materiał konferencyjny z angielskim tytułem, do oceny znaczenia celów przesiewu. Języka całości nagrania nie potwierdzono.

Sprawdzono adresy i opisy 25.12.2026. Nagrania są odsyłaczami edukacyjnymi; nie stanowią dowodu o danym programie i nie były kopiowane. Nie potwierdzono precyzyjnego czeskiego, słowackiego lub chińskiego materiału dla dokładnie tego modelu. Nie dodano przypadkowych adresów.
