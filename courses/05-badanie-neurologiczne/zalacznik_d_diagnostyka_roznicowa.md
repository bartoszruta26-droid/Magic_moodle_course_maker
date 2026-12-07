# Załącznik D. Diagnostyka różnicowa wybranych zespołów

> **Roboczy materiał edukacyjny o rozumowaniu i dokumentacji.** Przykłady są fikcyjne, nie zastępują badania klinicznego i nie służą do samodzielnego rozpoznawania przyczyny. Nie przyznają prawa do przeprowadzania testów specjalistycznych ani wyboru leczenia. Najpierw uwzględnij [objawy alarmowe z załącznika C](zalacznik_c_objawy_alarmowe_w_neurologii.md). W rzeczywistym nagłym zagrożeniu zdrowia lub życia w Polsce dzwoń pod 112 albo 999; nie odraczaj zgłoszenia, by dokończyć różnicowanie [1]. Podane wzorce nie są listą do wykluczania zagrożeń.

**Materiały:** [zestaw par kontrastowych CSV](materialy/zalacznik_d_pary_kontrastowe.csv) · [pytania GIFT](question-bank/zalacznik_d.gift) · [karta obserwacji z A](zalacznik_a_karta_badania_neurologicznego.md) · [ograniczenia skal z B](zalacznik_b_skale_i_narzedzia_kliniczne.md) · [warsztat interpretacji 16.11](16_11_interpretacja_wynikow_i_przypadki_kliniczne.md).

## D.1. Od opisu do roboczego wniosku

Najpierw rozdziel: **dane**, **lokalizację lub kategorię roboczą**, **przyczynę** i **pilność**. Przykład: „prawa stopa opada przy unoszeniu nogi” to obserwacja; „podejrzewam problem w układzie ruchowym, nie ustaliłem poziomu” to wniosek; „do oceny w ścieżce odpowiedniej do nagłości” to kwestia pilności. Przejście od pierwszego do trzeciego pola bez dodatkowych informacji zwykle pomija niepewność. Pilność może być jasna, choć lokalizacja nie jest znana. Odróżniaj też relację osoby od własnego pomiaru.

| Krok | Pytanie do fikcyjnego rekordu | Zapis, który da się sprawdzić |
|---|---|---|
| 1. Bezpieczeństwo | Czy nowy objaw, stan oddechu, stan kontaktu lub inna niepokojąca cecha wymaga przekazania bez zwłoki? | Powód przekazania oraz co nie zostało zbadane, bez odraczania procedury |
| 2. Opis fenotypu | Co się zmieniło, w jakich warunkach, po której stronie i w jakim czasie? | Własna obserwacja i relacja z osobnymi źródłami |
| 3. Hipoteza i konkurencyjne wyjaśnienie | Co wspiera przypuszczenie, a co z nim nie pasuje? | „Bardziej pasuje do…, ale … pozostaje niepewne” |
| 4. Rozróżnienie dowodów | Czy nie ma danych, czy sprawdzono konkretną cechę i jej nie stwierdzono? | Warunki ważnej próby lub przyczyna niewykonania |
| 5. Granica | Jakiej danej potrzebuje odbiorca i jaka ocena leży poza zakresem uczestnika? | Nazwij pytanie do dalszego rozważenia, nie wymyślaj wyniku ani rozpoznania |

```mermaid
flowchart TD
    A["Dane i czas"] --> B{"Czy obraz ma cechę alarmową?"}
    B -->|Tak| C["Zgłoś bez zwłoki bez czekania na rozpoznanie"]
    B -->|Nie ustalono| D["Oznacz brak i sprawdź jego wpływ na bezpieczeństwo"]
    B -->|Nie zaobserwowano w zakresie| E["Nazwij obszar i warunki badania"]
    D --> F["Hipoteza, kontrargument i granica wniosku"]
    E --> F
    F --> G["Przekaż opis, ograniczenia i następny krok"]
    C --> G
```

**Tekst schematu:** zbierz fakty i czasy; w alarmie przekaż informację bez czekania na rozpoznanie. W innych sytuacjach opisz zakres, jakość danych i ograniczenia, a dopiero później przedstaw hipotezę do sprawdzenia. Sformułowanie „nie zaobserwowano w zakresie” nie oznacza „zagrożenie wykluczone”. Przy niepewności co do alarmu nie kieruj się tym wykresem jako algorytmem samodzielnej kwalifikacji.

![Dane, hipoteza i granica wniosku to trzy różne pola zapisu. Alarm nie czeka na objaśnienie przyczyny.](grafiki/zalacznik_d_hipoteza_i_granica.svg)

## D.2. Niedowład ośrodkowy a obwodowy

### D.2.1. Co sugeruje wzorzec, a co zaburza odczyt

Wzorzec ośrodkowy może łączyć osłabienie o określonym rozkładzie ze wzmożonymi odruchami, nieprawidłową reakcją podeszwową lub zmianą napięcia zależną od prędkości ruchu. Obraz dolnego neuronu ruchowego może zawierać obniżone odruchy, osłabienie ograniczone do rozkładu korzenia, splotu lub nerwu oraz zanik albo fascykulacje w odpowiednim czasie. Żadna z tych cech osobno nie wskazuje pewnej przyczyny lub poziomu. Wczesny stan ośrodkowy nie musi od razu mieć klasycznego wzorca napięcia i odruchów. Test ruchu można również przerwać z powodu bólu, a wtedy brak wykonania nie jest automatycznie skalą 0. Podręczniki i materiał Utah pokazują główne mechanizmy lokalizacji [2–3]; nie należy przenosić ich przykładowego obrazu do indywidualnej oceny bez kontekstu.

| Trop dydaktyczny | Co go wzmacnia | Co zmusza do ponownej oceny |
|---|---|---|
| Wzorzec ośrodkowy | Spójny rozkład w kilku obszarach i odrębne cechy ośrodkowe | Pojedyncza, niepowtarzalna albo słabo opisana próba; wczesny stan po nagłej zmianie |
| Wzorzec obwodowy | Rozkład zgodny z częścią łuku odruchowego lub unerwieniem, zbieżny z danymi czuciowymi i odruchami | Zbyt szeroki rozkład na jedną strukturę, cechy mieszane lub ból zamiast mierzalnej utraty siły |
| Ograniczony wynik bez bezpiecznej lokalizacji | Wiadomo, jaka próba była wykonana i co ją ograniczało | Wniosek oparty wyłącznie na pośpiechu, wcześniejszej etykiecie lub chorobie współistniejącej |

**Przykład.** Osoba ma od dawna izolowaną trudność unoszenia stopy, ale od rana pojawia się nowa trudność mówienia. Dwie obserwacje nie muszą mieć tej samej przyczyny. Poprawny zapis nie przerabia nagłej metryki na „kolejną neuropatię”; nowa zmiana ma pierwszeństwo, jak w C.

## D.3. Niezborność móżdżkowa, czuciowa i przedsionkowa

### D.3.1. Co wspólne, co odmienne

Szeroka podstawa i chwiejność są opisem chodu, nie etykietą anatomiczną. W obrazie móżdżkowym można poszukiwać spójnych danych o płynności i dozowaniu ruchu, koordynacji kończyn oraz kontroli tułowia. W obrazie związanym z czuciem głębokim trudność może ujawniać silną zależność od wzroku, której towarzyszą zbieżne dane o czuciu położenia. Objawy przedsionkowe często obejmują wrażenie ruchu, zaburzenia stabilizacji wzroku lub równowagi, ale nie każda osoba określa je tymi słowami. Zawroty albo nudności nie odróżniają samodzielnie pochodzenia obwodowego od ośrodkowego [3–5].

| Co porównywać | Przykład danych wspierających hipotezę | Czego z nich nie wyprowadzać |
|---|---|---|
| Koordynacja kończyny i tułowia | Niecelność ruchu w powtarzanych, bezpiecznych warunkach i chwiejność także przy dostępnej kontroli wzroku | Źródła objawu z samej strony potknięcia |
| Zależność od informacji czuciowej | Spójna relacja o gorszej orientacji kończyn przy ograniczonej widoczności oraz dane o czuciu głębokim | „Dodatni Romberg = móżdżek” lub rozpoznanie tylko na podstawie jednej próby |
| Nagłe zawroty i niestabilność | Zmiana nagła; obecność dodatkowych cech neurologicznych lub nowej niestabilności | Że można bezpiecznie wykluczyć istotną przyczynę bez właściwej oceny |

Na zajęciach nie wykonuj nieasekurowanej próby stania z zamkniętymi oczami, nie nakłaniaj do demonstracji chodu, jeśli pojawiło się ryzyko upadku. Uzupełniając fikcyjny arkusz, możesz odczytać z karty pacjenta gotową obserwację. Testów przedsionkowych nie przeprowadza się w tym ćwiczeniu. NG127 ogranicza HINTS do właściwego obrazu ostrego i przeszkolonych, doświadczonych osób; przy alarmie lektura nagrania nie zastępuje odpowiedniej ścieżki [5].

## D.4. Drżenie a parkinsonizm

### D.4.1. Opis ruchu przed przypisaniem choroby

Zapisz, czy drżenie widziano w spoczynku, podczas utrzymania pozycji lub ruchu, czy jest symetryczne i czy obok występuje spowolnienie lub inna zmiana ruchowa. Te warunki się nie wykluczają: ten sam pacjent może wykazywać drżenie w więcej niż jednej sytuacji. W kryteriach MDS parkinsonizm ruchowy wymaga bradykinezji współwystępującej ze sztywnością lub drżeniem spoczynkowym; sama etykieta parkinsonizmu nie rozstrzyga przyczyny [6]. Kryteria odnoszą się do badania klinicznego, nie do klipu i samodzielnej interpretacji wyniku przez kursanta. NG127 i NG71 opisują brytyjskie wskazówki do specjalistycznego różnicowania, m.in. dla drżenia asymetrycznego i współistniejącego spowolnienia [5, 7]. W warsztacie nie zmienia się leków ani nie inicjuje leczenia.

**Dwa komunikaty do porównania.** „Rozpoznałem chorobę Parkinsona, bo ręka drżała” nie uwzględnia ani warunków, ani alternatyw. „W opisie odnotowano jednostronne drżenie w spoczynku i nowe spowolnienie przy wykonywaniu zadań; rozpoznanie wymaga oceny” zachowuje poziom pewności i wskazuje dane. O spowolnieniu trzeba powiedzieć, czy mogły je ograniczać np. ból, niezrozumienie polecenia lub mechaniczna przeszkoda. W razie alarmowej dynamiki nie traktuj powyższego przykładu jako instrukcji planowej ścieżki.

## D.5. Zaburzenia świadomości, omdlenie i napad

Oddziel dłużej trwającą zmianę kontaktu od przemijającej utraty przytomności. Obie mogą towarzyszyć stanom neurologicznym lub innym problemom; sama nazwa „wyłączenie” nie pozwala określić przyczyny. Nowe splątanie różni się od utrwalonej trudności poznawczej, jeśli wiarygodny informator może porównać sytuację z zachowaniem typowym. W stanie nagłego zagrożenia nie odracza się decyzji, by przeliczyć GCS (zobacz B i C).

| W opisie epizodu | Dane przed, w trakcie, po | Ograniczenie |
|---|---|---|
| Omdlenie jest jedną z możliwości | Pozycja, sytuacja, odczucia poprzedzające, sposób powrotu do wcześniejszego stanu | Krótkie ruchy mogą wystąpić również podczas omdlenia; nie dowodzą same przez się padaczki [8] |
| Napad jest jedną z możliwości | Rodzaj i czas ruchów, zachowanie oraz tempo odzyskania kontaktu, stan po; relacja świadka | Nieobecny świadek nie potwierdza „braku objawów”; prawdziwy pierwszy napad lub pogorszenie wymaga oceny według lokalnych zasad |
| Niejasna utrata świadomości podczas wysiłku lub z inną cechą zagrożenia | W jakim momencie wysiłku; co wiadomo o oddechu, urazie i obecnym stanie | Nie zamykać różnicowania do neurologii; potrzebna ocena możliwych przyczyn pozaneurologicznych [8] |

CG109 użyto do porównania cech opisu, nie do przenoszenia do Polski sposobu skierowania. Przy podejrzeniu napadu zapisz, czy było pełne odzyskanie kontaktu i skąd o tym wiadomo. Przykład: po długim staniu ktoś zbladł, osunął się, krótko poruszył kończynami i szybko odpowiedział. Jest to zadanie o odtworzeniu przebiegu, nie polecenie uznania przyczyny za łagodną lub zaniechania pomocy. W drugiej scence ten sam opis pozbawiono danych o wybudzeniu; pewność spada, a obserwator ma to powiedzieć bez wymyślania brakującej relacji [8–9].

## D.6. Ból neuropatyczny, ból korzeniowy i radikulopatia

NeuPSIG wiąże ból neuropatyczny z uszkodzeniem lub chorobą somatosensorycznego układu nerwowego. Zwraca uwagę na zgodność anatomiczną, wywiad i dane czuciowe oraz dostępny dowód choroby lub uszkodzenia. Metodę stopniowania stosuje się z uwzględnieniem ograniczeń. Sam przymiotnik „palący”, wynik kwestionariusza albo obraz zmiany w badaniu obrazowym nie oznaczają dowodu tego mechanizmu u danej osoby [10–12]. Pytaj, **gdzie ból się pojawia, co mu towarzyszy, czy rozkład jest spójny i jaka jest relacja czasu**, a nie czy pasuje do pojedynczego słowa.

Niekiedy ból promieniuje do kończyny bez wykazanej utraty funkcji korzenia. Z drugiej strony objawy radikulopatii odnoszą się do zaburzeń funkcji korzenia i nie muszą być tożsame z nasileniem bólu. Rozróżnienie jest ważne w dokumentacji: „ból promieniuje” jest zgłoszeniem, „stwierdzono zmianę siły i odruchu w opisywanym rozkładzie” jest wynikiem z określonych warunków, a nazwanie mechanizmu wymaga dalszej oceny. Nie zastępuj jednego pojęcia drugim tylko dlatego, że oba kojarzą się z nerwem [12]. Nowa dysfunkcja zwieraczy lub czucia w kroczu przy ostrym bólu jest osobną bramką bezpieczeństwa, nie kryterium czekania na formalne przypisanie bólu do skali neuropatycznej [5].

## D.7. Osiem par do wspólnego omówienia

W każdej parze oba opisy mogą być prawdziwe; wybór pytania zależy od cechy, która zmienia tok rozumowania. Odpowiedź ma podać **różnicę istotną, niepewność i ograniczenie**. CSV zawiera treść obydwu wersji i klucz, nie model rozpoznawania choroby.

| Para | Istotny kontrast | Klucz do omówienia |
|---|---|---|
| D01. Osłabienie | Nagła zmiana mowy przy opadającej stopie vs. dawne izolowane opadanie stopy | Oddziel nowy alarm od starego i nie przypisuj obu tej samej przyczynie |
| D02. Ruch przerwany | Widoczna utrata utrzymywania kończyny vs. odmowa dokończenia z powodu bólu | „Próba nieinterpretowalna” nie jest siłą 0 |
| D03. Równowaga | Długo rozwijająca się zależność od wzroku vs. nagła niestabilność z dwojeniem | Nie wymuszaj próby; różnice pilności są ważniejsze niż nazwanie mechanizmu |
| D04. Drżenie | Obustronne drżenie podczas utrzymania pozycji vs. jednostronne spoczynkowe ze spowolnieniem | Rozdziel opis i parkinsonizm, nie przypisuj automatycznie choroby; zapisz kontekst próby |
| D05. Kontakt | Stałe trudności pamięci vs. nowa nagła dezorientacja świadcząca o zmianie | Stary opis nie jest uzasadnieniem pominięcia nowej obserwacji |
| D06. Utrata przytomności | Krótkie ruchy przy utracie kontaktu i szybki powrót vs. nieznany stan po epizodzie | Same ruchy nie rozstrzygają; odnotuj brak wiadomości o powrocie |
| D07. Ból kończyny | „Palenie” bez ustalonego rozkładu vs. zgodny opis rozkładu i objawów czuciowych | Jeden przymiotnik nie daje dowodu; nawet zgodna para wymaga dalszej oceny |
| D08. Promieniowanie | Ból promieniujący bez wyniku badania funkcji korzenia vs. nowa dysfunkcja pęcherza podczas silnego bólu | W pierwszym przypadku nie wyciągaj wniosku o badaniu, w drugim nie czekaj na klasyfikację z powodu alarmu |

**Runda informacji zwrotnej:** każde rozpoznanie w odpowiedzi podkreśl na czerwono lub oznacz tekstem „hipoteza”, a każdą obserwację poprzyj źródłem. Zadanie uznaj za zaliczone w zakresie dokumentacji, jeśli odbiorca odróżnia „dane niepełne” od „wynik ujemny” i wie, co należy bez zwłoki przekazać. Nie ocenia to kompetencji klinicznych. Przy braku informacji zapis brzmi „nie ustalono” i ma jasne następne pytanie.

## Materiały audiowizualne i źródła internetowe

Sprawdzenie adresów i metadanych: **4.12.2026**. Opisów wydawcy użyto jako materiału pomocniczego; nie potwierdzono odtwarzania, ścieżki napisów ani praw do ponownego użycia. Filmy są wyłącznie linkami, nie kopiami. Transkrypcja wydawcy to osobny tekst, a nie potwierdzenie zgodności z nagraniem. Nie odtwarzaj pokazywanych prób na nieasekurowanym pacjencie.

| Materiał | Wydawca, platforma i zakres kontroli | Zadanie i ograniczenie |
|---|---|---|
| [Gaits Examination](https://www.youtube.com/watch?v=FFki8FtaByw) | Stanford Medicine 25, YouTube, EN; [strona z osadzeniem i transkrypcją](https://stanfordmedicine25.stanford.edu/the25/gait.html) | Z tekstu wybierz dwa odrębne opisy chodu i niezależnie podaj cechy obserwowalne bez rozpoznawania choroby. Publikacja demonstracyjna z USA; nie jest protokołem kierowania ani samodzielnym testem wykluczającym |
| [The Approach to Tremor](https://www.youtube.com/watch?v=myQdK6BuBws) | Stanford Medicine 25, YouTube, EN; [strona z odrębnym materiałem i transkrypcją](https://stanfordmedicine25.stanford.edu/the25/involuntary-movements-and-tremors.html) | Porównaj okoliczności drżenia spoczynkowego i posturalnego. Terminologię i kryteria rozpoznania sprawdź oddzielnie w MDS. Transkrypcja zawiera uproszczenia edukacyjne; nie kopiujemy fragmentów ani nie przyjmujemy całej strony jako aktualnej wytycznej |

## Piśmiennictwo (Vancouver)

1. Ministerstwo Zdrowia i Narodowy Fundusz Zdrowia. Kiedy wezwać karetkę [Internet]. [cyt. 4 gru 2026]. [Pacjent.gov.pl](https://pacjent.gov.pl/kiedy-wezwac-karetke).
2. Khan Assir MZ, Das JM. How to localize neurologic lesions by physical examination [Internet]. StatPearls [cyt. 4 gru 2026]. [NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK493159/).
3. University of Utah, Eccles Health Sciences Library. Neuroanatomy Video Lab: Motor Systems i katalog [Internet]. [cyt. 4 gru 2026]. [Archiwum uczelni](https://library.med.utah.edu/publishing/collection/neuroanatomy-video-lab-brain-dissections/).
4. Stanford Medicine 25. Gait Abnormalities i Cerebellar Exam [Internet]. [cyt. 4 gru 2026]. [Chód](https://stanfordmedicine25.stanford.edu/the25/gait.html); [móżdżek](https://stanfordmedicine25.stanford.edu/the25/cerebellar.html).
5. National Institute for Health and Care Excellence. Suspected neurological conditions: recognition and referral. NG127 [Internet]. [cyt. 4 gru 2026]. [Zalecenia dla osób >16 r.ż.](https://www.nice.org.uk/guidance/ng127/chapter/Recommendations-for-adults-aged-over-16).
6. Postuma RB, Berg D, Stern M, Poewe W, Olanow CW, Oertel W, i wsp. MDS clinical diagnostic criteria for Parkinson's disease. Mov Disord. 2015;30(12):1591–601. [DOI](https://doi.org/10.1002/mds.26424).
7. National Institute for Health and Care Excellence. Parkinson’s disease in adults. NG71, § 1.2 [Internet]. [cyt. 4 gru 2026]. [Zalecenia](https://www.nice.org.uk/guidance/ng71/chapter/recommendations).
8. National Institute for Health and Care Excellence. Transient loss of consciousness in over 16s. CG109, § 1.1–1.2 [Internet]. [cyt. 4 gru 2026]. [Zalecenia](https://www.nice.org.uk/guidance/cg109/chapter/recommendations).
9. Ministerstwo Zdrowia i Narodowy Fundusz Zdrowia. Jak reagować na atak epilepsji? [Internet]. [cyt. 4 gru 2026]. [Pacjent.gov.pl](https://pacjent.gov.pl/jak-reagowac-na-atak-epilepsji).
10. Finnerup NB, Haroutounian S, Kamerman P, Baron R, Bennett DLH, Bouhassira D, i wsp. Neuropathic pain: an updated grading system for research and clinical practice. Pain. 2016;157(8):1599–606. [PubMed](https://pubmed.ncbi.nlm.nih.gov/27115670/).
11. Truini A, Aleksovska K, Anderson CC, Attal N, Baron R, Bennett DL, i wsp. Joint EAN–EFIC–NeuPSIG guidelines on neuropathic pain assessment. Eur J Neurol. 2023;30(8):2177–96. [DOI](https://doi.org/10.1111/ene.15831).
12. Schmid AB i wsp. Recommendations for terminology and the identification of neuropathic pain in people with spine-related leg pain. Pain. 2023;164(8):1693–704. [PubMed](https://pubmed.ncbi.nlm.nih.gov/37235637/).

Źródła NICE opisują brytyjską praktykę, materiały Stanford i Utah są pomocami demonstracyjnymi z USA, a publikacje MDS i NeuPSIG są kryteriami lub opracowaniami specjalistycznymi. Nie zastępują polskich zasad organizacji pomocy ani niezależnej recenzji klinicznej w tym kursie. Nie wykonano testu z grupą i importu Moodle.
