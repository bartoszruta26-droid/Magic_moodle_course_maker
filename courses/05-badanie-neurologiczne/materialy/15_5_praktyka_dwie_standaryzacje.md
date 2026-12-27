# 📊 15.5 — Warsztat: standaryzacja bezpośrednia i pośrednia na kartach kolekcji

**Ćwiczenie formujące, bez oceniania**, samodzielny materiał do tematu 15.5 Globalne obciążenie chorobami neurologicznymi. Cel całego pakietu około 3500 słów. Umiejętność: odróżnić liczbę oznaczonych elementów, udział surowy, udział standaryzowany bezpośrednio i wskaźnik obserwowane/oczekiwane, rozpoznawać ograniczenie porównania przy różnych strukturach kategorii.

Wszystkie liczby odnoszą się wyłącznie do fikcyjnej kolekcji wydrukowanych kart muzealnych. Kategorie K i L oznaczają dwa typy papieru, nie wiek, chorobę, człowieka ani kraj. Znak X jest umownym znacznikiem redakcyjnym. Nie są to dane medyczne, nie ma pomiarów, rozpoznawania, leczenia, ryzyka indywidualnego ani wniosków o populacji zdrowotnej. Uczymy się arytmetycznej struktury publikowanych zestawień w neutralnym modelu, aby świadomie odróżniać jednostki analizy i definicje miar.

## 🎯 Cztery wielkości

Kolekcja A zawiera nK kart typu K oraz nL kart typu L. Każda karta może mieć jeden znak X lub go nie mieć. Liczby oznaczonych kart to xK i xL. Liczba całkowita X=xK+xL informuje o wielkości zbioru oznaczonego. Udział surowy P=X/(nK+nL) jest odsetkiem X we własnej kolekcji. Zależy nie tylko od udziałów w poszczególnych kategoriach, ale także od struktury liczebności. Dwie kolekcje mogą mieć identyczne udziały w każdej kategorii i odmienny udział zbiorczy, gdy jedna zawiera więcej kart typu K, a druga typu L.

Udział bezpośrednio standaryzowany D odpowiada innemu pytaniu: jaki byłby udział znaków, gdyby porównywane kolekcje miały wspólnie zdefiniowaną strukturę kategorii S? Wybieramy wagi wK i wL z sumą 1, jawnie oznaczamy standard S i stosujemy te same wagi do udziałów kategorii w każdej kolekcji. Obliczamy D=wK·pK+wL·pL, gdzie pK=xK/nK, pL=xL/nL. Nie jest to rzeczywisty udział całej własnej kolekcji, chyba że struktura własna i standard są identyczne albo przypadkowo dają ten sam wynik. Nie można dodawać tak otrzymanych udziałów jako rzeczywistej liczby znaków.

Standaryzacja pośrednia korzysta z innych informacji. Mamy własne liczebności nK i nL oraz referencyjne udziały rK i rL. Liczba oczekiwana E=nK·rK+nL·rL określa, ile znaków zawierałaby kolekcja o swojej własnej strukturze, gdyby stosowała udziały z referencji. Znamy obserwowaną sumę O=xK+xL, nawet jeśli nie znamy podziału tej sumy na typy. Obliczamy I=O/E, o ile E>0. To bezwymiarowy iloraz, nie odsetek kart z X. I=1 oznacza równość liczby obserwowanej i oczekiwanej w modelu. I większe od 1 oznacza więcej oznaczonych kart niż w modelowym oczekiwaniu; nie jest to próg, klasyfikacja lub interpretacja zdrowotna.

| Miara | Potrzebne dane | Znaczenie |
|---|---|---|
| O | liczby oznaczonych kart | rzeczywista liczba w zbiorze |
| P | O oraz całkowita liczebność | rzeczywisty udział |
| D | własne udziały kategorii oraz wspólne wagi S | hipotetyczny udział przy wspólnej strukturze |
| E | własne liczebności kategorii i referencyjne udziały | hipotetyczna liczba |
| I | O i E, dodatnie E | iloraz własnej liczby przez oczekiwaną |

Uwaga: w statystyce medycznej występują konkretne definicje wskaźników standaryzowanych bezpośrednio i pośrednio. Nasze papierowe oznaczenia D i I są autorskim modelem struktury obliczeń z udziałami kart, nie oficjalnym wskaźnikiem medycznym ani procedurą analizowania rzeczywistych danych. Porównując dwa ilorazy I, uwzględnij, że oczekiwania E bazują na różnych strukturach własnych zbiorów. Nawet przy wspólnej referencji ilorazy mogą odmiennie ważyć różnice pomiędzy kategoriami. Nie zastępują automatycznie standaryzacji bezpośredniej.

![Cztery karty: surowy udział, wspólny standard, oczekiwana liczba, iloraz](15_5_praktyka_dwie_standaryzacje.svg)

~~~mermaid
flowchart TD
 A["Kolekcja: liczebności i znaki X"] --> B["O i P rzeczywiste"]
 A --> C["Własne udziały K/L"]
 C --> D["Wspólne wagi S: D"]
 A --> E["Własne liczebności K/L"]
 E --> F["Referencyjne udziały: E"]
 B --> G["I = O/E"]
 F --> G
~~~

Alternatywa: oblicz O i P z własnej kolekcji. W metodzie bezpośredniej użyj własnych udziałów kategorii oraz wspólnych wag. W metodzie pośredniej użyj własnych liczebności kategorii i referencyjnych udziałów, aby uzyskać oczekiwaną liczbę E; następnie podziel O przez E. Nie mieszaj wyników i jednostek.

## 📝 Przykład rozwiązany

A: nK=80, xK=8; nL=20, xL=8. O=16, P=16/100=16%. Udziały kategorii: pK=8/80=10%, pL=8/20=40%. Dla wspólnego standardu S o równych wagach K i L, D=0,5·0,10+0,5·0,40=25%. Własny zbiór zawiera 16 oznaczonych kart, nie 25; D odpowiada strukturze 50 na 50, a nie rzeczywistemu rozkładowi 80 na 20.

Referencja R ma udziały rK=5%, rL=30%. E=80·0,05+20·0,30=4+6=10 oznaczonych kart. I=16/10=1,6. Nie zapisujemy 1,6% kart z symbolem X. To iloraz obserwowanej liczby do oczekiwanej; wartość 1,6 oznacza 16 względem modelowych 10. Udział P=16% obliczono z własnego mianownika 100, a iloraz I z modelowego oczekiwania 10. Obie liczby są poprawne i dotyczą różnych pytań.

Kolekcja B: nK=20, xK=2; nL=80, xL=32. O=34, P=34%, udziały w K i L identyczne jak w A (10%, 40%). D przy wspólnym S wynosi również 25%. E=20·0,05+80·0,30=25. I=34/25=1,36. Różne I mimo identycznego profilu kategorii wynika tu z różnych struktur nK/nL. Właśnie dlatego nie można automatycznie interpretować uporządkowania po I jako tego samego uporządkowania co po D.

## 🧩 Pięć stacji praktycznych

Wszystkie dane podano w tekstowych tabelach; nie potrzebujesz urządzeń ani danych spoza materiału. Zapisuj każdy wynik z definicją i jednostką. Nie obliczaj wielkości, gdy brak niezbędnego mianownika albo E=0. Klucz otwórz po własnym rozwiązaniu; samoocena nie jest zaliczeniem.

### Stacja A — własna liczba a wspólny rozkład

| Kolekcja | nK | xK | nL | xL |
|---|---:|---:|---:|---:|
| A1 | 90 | 9 | 10 | 5 |
| A2 | 10 | 1 | 90 | 45 |

S ma wagi 0,5 i 0,5. Referencja R: rK=0,1, rL=0,25.

1. Oblicz O, P, pK i pL dla obu kolekcji. Opisz, dlaczego identyczność udziałów kategorii nie gwarantuje identyczności P. Wypisz wagi rzeczywiste K i L obu zbiorów.
2. Oblicz D dla każdej kolekcji z wagami S. Podaj, co byłoby licznikiem w hipotetycznej kolekcji standardowej 100 kart po 50 każdego typu. Oddziel go wyraźnie od O oryginalnej kolekcji.
3. Wyznacz E i I dla każdej kolekcji przy tej samej referencji. Sprawdź, czy nierówność I podąża za nierównością D. Przy każdym ilorazie wpisz, jakie oczekiwanie znajduje się w mianowniku.
4. Redaktor pokazuje tylko „A1 14, A2 46”. Przygotuj tabelę nowych podpisów O, P, D i I. Wyjaśnij różnicę między rzeczywistą liczbą, odsetkiem i modelowym ilorazem, nawet gdy w zbiorze 100 kart pewne liczby przypadkowo wyglądają podobnie.

### Stacja B — kiedy nie znamy udziałów kategorii

Kolekcja B ma nK=60, nL=40, O=20. Nie ma podziału oznaczonych kart na K i L. R zawiera rK=0,1, rL=0,2. S ma wagi 0,5 i 0,5.

1. Wskaż, które z O, P, E, I, D można obliczyć dokładnie z podanych informacji. Wypisz brakujące dane dla któregokolwiek wyniku, którego nie można ustalić.
2. Oblicz E i I. Zwróć uwagę, że do E potrzebujesz własnych liczebności i referencyjnych udziałów, nie własnych xK oraz xL. Opisz, co oznacza wynik I w języku kart, bez wnioskowania o osobach.
3. Zaproponuj dwa możliwe podziały O=20: pierwszy xK=12 i xL=8, drugi xK=4 i xL=16. Oblicz D obu hipotetycznych profili. Czy I zmienia się mimo różnic D? Nie oznaczaj żadnego przykładowego profilu jako rzeczywistego.
4. Redaktor chce wpisać D=20%, ponieważ P=20%. Przygotuj wyjaśnienie, dlaczego ta zamiana nie jest uzasadniona bez dodatkowego podziału. Jeśli pewien profil dałby jednak D=20%, czy to czyni taki zapis potwierdzonym faktem oryginalnego zbioru?

### Stacja C — zmiana standardu wspólnych wag

| Kolekcja | pK | pL |
|---|---:|---:|
| C1 | 0,10 | 0,50 |
| C2 | 0,30 | 0,30 |

S1 ma wagi 0,75 K i 0,25 L. S2 ma wagi 0,25 K i 0,75 L. S3 ma wagi równe. Brak własnych liczebności, nie znamy O.

1. Oblicz D dla C1 i C2 w każdym z trzech standardów. Sprawdź kolejność kolekcji w każdym standardzie. Czy porównanie wyniku C1 z S1 i C2 z S2 byłoby wspólną standaryzacją?
2. Oblicz różnicę D(C1)−D(C2) w S1, S2 i S3. Wyjaśnij, dlaczego zmiana znaku wynika z wyboru wag przy przeciwnych różnicach kategorii. To nie jest zmiana oznaczenia rzeczywistych kart.
3. Zapisz krótki wniosek o zależności porównania od przyjętego S. Zaproponuj tabelę, w której wszystkie standardy są jawne i nie da się ukryć, że różnice kategorii biegną w przeciwnych kierunkach.
4. Jeśli publikacja pokazuje jedynie jeden standard i liczbę D, czego nie możemy odtworzyć z tego pojedynczego wyniku? Podaj co najmniej dwa możliwe profile zgodne z D=30% przy równych wagach. Nie wnioskuj z D o liczbie rzeczywistych znaków.

### Stacja D — referencja i oczekiwanie zero

D1: nK=30, nL=70, O=21; R1: rK=0,1, rL=0,3. R2: rK=0,2, rL=0,4. R3: oba udziały 0. D2: nK=30, nL=70, O=0, R3.

1. Oblicz E oraz I D1 względem R1 i R2. Co oznacza zmiana I, jeśli O i struktura zbioru pozostają identyczne? Podpisz referencję obok każdego wyniku.
2. Oblicz E względem R3 dla D1 i D2. Czy można wyliczyć I odpowiednio 21/0 albo 0/0? Zapisz wynik jako nieokreślony, nie jako wartość zerową, nieskończoność lub umowne maksimum.
3. Zaproponuj hipotetyczną referencję R4 o rK=rL=0,21. Oblicz E i I dla D1. Wyjaśnij, dlaczego I=1 nie jest dowodem, że własne udziały K i L są równe referencji. Podaj dwa różne podziały 21 znaków zgodne z podaną sumą.
4. Przygotuj komunikat dla czytelnika, który widzi jedynie I<1 i nie zna E. Wskaż, że porównanie wymaga opisanej referencji, struktury i niezerowego oczekiwania. Nie traktuj I<1 jako oceny jakości kolekcji.

### Stacja E — samodzielny raport

| Kolekcja | nK | xK | nL | xL |
|---|---:|---:|---:|---:|
| E1 | 60 | 12 | 40 | 16 |
| E2 | 20 | 2 | 80 | 24 |

S: wagi 0,5 i 0,5. R: rK=0,1 oraz rL=0,2.

1. Uzupełnij tabelę O, P, pK, pL, D, E oraz I dla obu kolekcji. Nie pomijaj jednostek: O i E wyrażamy w liczbie kart; P i D w odsetku; I bezwymiarowo.
2. Zestaw kolejność E1 i E2 według O, P, D i I. Czy wyniki muszą mieć identyczne kolejności we wszystkich pytaniach? Uzasadnij konkretną arytmetyką, a nie ogólnym stwierdzeniem o potrzebie ostrożności.
3. Zmień S na wagi 0,8 K i 0,2 L, nie zmieniając R. Przelicz D obu kolekcji. Czy E i I podlegają temu samemu przeliczeniu? Wyjaśnij, dlaczego w tym modelu stosują zupełnie inne dane.
4. Opracuj zwięzłe zestawienie do fikcyjnego katalogu: liczba znaków, udział surowy, wspólny standard S, udziały poszczególnych kategorii, referencja R oraz I. Dodaj jedno zdanie o tym, czego taki raport nie rozstrzyga, np. przyczyny oznaczenia X czy znaczenia poza wymyślonym zbiorem.

## 📚 Źródła i materiały multimedialne

- [WHO, Age Standardization of Rates: A new WHO Standard (2001)](https://cdn.who.int/media/docs/default-source/gho-documents/global-health-estimates/gpe_discussion_paper_series_paper31_2001_age_standardization_rates.pdf), EN, publikacja metodologiczna; koncepcja wspólnych wag.
- [CDC NCHS, Age adjustment](https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm), EN; standaryzowany indeks nie jest rzeczywistym udziałem populacji.
- [IARC, Statistical methods for registries](https://publications.iarc.who.int/_publications/media/download/3523/ee33be978ff8031c5613f293298ae01d8347bb33.pdf), EN, metody bezpośrednia i pośrednia.
- [NTU OpenCourseWare, Principles of Epidemiology 07: Standardization & Lifetable](https://www.youtube.com/watch?v=zlN0jXCCjag), Taiwan, wykład, 06.09.2024, metadane wskazują licencję ograniczoną do NTU OCW, wyłącznie link.
- [Data Sources Used in Epidemiology](https://www.youtube.com/watch?v=vzGuV2KPjoI), EN, kurs University of Alaska według opisu, ok. 2024, koncepcja różnic struktury i standaryzacji.
- [Age standardised mortality rate](https://www.youtube.com/watch?v=zObgZu54mJw), EN, ok. 2021, materiał dodatkowy o dwóch metodach, nie źródło kliniczne.

Strony/metadane zweryfikowane 27.12.2026, odtwarzanie i prawa ponownego użycia niepotwierdzone. Nie skopiowano danych epidemiologicznych, ilustracji ani filmów. Autorski papierowy model, SVG i rzeczywista animacja GIF. W kursie brak zgodnego zweryfikowanego wzorca H5P, storyboard jest wyłącznie nieoperacyjną specyfikacją. Brak importu do Moodle i recenzji klinicznej; materiał nie służy analizie rzeczywistych danych zdrowotnych.
