# 36.1 — Ćwiczenie formujące: ta sama cecha czy ta sama metoda? Macierz MTMM

**Semestr III kursu czteroletniego.** Nieoceniany samodzielny materiał do [Diagnostyki biofizycznej, psychofizjologicznej i komplementarnej — ocena wiarygodności pomiaru](../36_1_diagnostyka_biofizyczna_psychofizjologiczna_i_komplementarna.md). Uczymy się krytycznego odczytu struktury informacji. Wszystkie znaki, współczynniki i wartości są fikcyjnymi zapisami na papierowych kartkach geometrycznych. Nie opisują osób, cech psychologicznych ludzi, parametrów fizjologicznych, aparatury, metod medycznych, rzeczywistych badań ani decyzji o leczeniu. Ćwiczenie nie jest procedurą pomiarową ani eksperymentem na osobach, nie dowodzi przydatności żadnej metody medycznej.

## 🎯 Co będziesz umieć?

- Odróżniać pary opisujące to samo pojęcie w różnych formatach od par opisujących dwa pojęcia w jednym formacie.
- Czytać cztery rodzaje pól w macierzy cecha–metoda, zamiast sprowadzać jej wyniki do jednej największej liczby.
- Rozpoznawać wzorzec zbieżności dla tej samej cechy i wzorzec pozornej zgodności wynikającej ze wspólnej metody.
- Wyjaśniać, dlaczego identyczna kopia nie dostarcza odrębnego dowodu.
- Uwzględniać zmianę kierunku kodowania oraz niepewność brakującego pola, bez automatycznego rozstrzygania trafności.

## 1. Co oznacza MTMM?

Campbell i Fiske przedstawili w 1959 r. sposób analizowania relacji kilku cech ocenianych za pomocą więcej niż jednej metody: multitrait-multimethod matrix (MTMM). Idea polega na porównywaniu różnych typów korelacji, a nie na traktowaniu jednej zgodnej pary jako wystarczającego dowodu. W badaniach nad trafnością znaczące jest zarówno to, czy różne sposoby opisu postulowanej samej cechy są ze sobą powiązane, jak i to, czy opisy, które mają dotyczyć różnych cech, można od siebie odróżnić. Związek między dwiema liczbami nie musi wynikać z tego, co zapisano w ich nazwach. Dodatkowo Reichardt i Coleman zwracali uwagę, że ogólne kryteria MTMM zależą od przyjętej struktury modelu. Nie istnieje w tym ćwiczeniu jedna uniwersalna granica liczbowa, której przekroczenie potwierdzałoby trafność jakiejś rzeczywistej metody.

Dydaktyczny model papierowy będzie celowo deterministyczny. Oznaczamy dwie umowne cechy znaków jako X i Y oraz dwa sposoby ich tworzenia jako A i B. Cztery etykiety XA, YA, XB, YB zawierają odpowiednio nazwę cechy i nazwę sposobu zapisu. Nie muszą być dobrymi opisami danej cechy tylko dlatego, że mają takie etykiety.

| Rodzaj pola | Przykład | Pytanie |
|---|---|---|
| Ten sam zapis | XA–XA | Samo porównanie wektora ze sobą |
| Ta sama cecha, różne metody | XA–XB | Czy wspólny składnik cechy wyjaśnia podobieństwo? |
| Różne cechy, ta sama metoda | XA–YA | Czy wspólna metoda zwiększa podobieństwo? |
| Różne cechy, różne metody | XA–YB | Czy istnieje związek mimo odmiennych etykiet? |

W prawdziwej macierzy MTMM używa się między innymi korelacji obserwowanych wskaźników; diagonalne pola mogą służyć przedstawieniu oszacowań rzetelności. My nie tworzymy danych obserwacyjnych. Zamiast tego używamy podobieństwa iloczynu skalarnego znormalizowanych czteroskładnikowych wektorów. Każda krotka (x,y,a,b) jest fikcyjną receptą na narysowanie znaku i informacją o wspólnych abstrakcyjnych składnikach, nie zestawem odpowiedzi osoby. Ustalamy, że osie X, Y, A, B są wzajemnie prostopadłe, a kwadraty czterech współrzędnych każdej krotki sumują się do jedności. Wtedy podobieństwo dwóch wektorów to suma iloczynów odpowiadających współrzędnych:

s(U,V) = uX × vX + uY × vY + uA × vA + uB × vB.

Dla tej umownej konstrukcji s(U,U) = 1. Nie nazywamy tego rzetelnością test–retest: jest to matematyczna własność wektora jednostkowego. s(U,V) = 0 oznacza prostopadłość wektorów w modelu, nie dowód braku związku w rzeczywistych populacjach; s może też być ujemne, jeśli znaki mają przeciwne kierunki.

## 2. Rozwiązany przykład W

Karty X i Y są osiami cechy, A i B osiami metody. Wybieramy p = 4/5 oraz q = 3/5; p² + q² = 1. Cztery zapisane wektory:

| Wektor | X | Y | A | B |
|---|---:|---:|---:|---:|
| XA | 4/5 | 0 | 3/5 | 0 |
| YA | 0 | 4/5 | 3/5 | 0 |
| XB | 4/5 | 0 | 0 | 3/5 |
| YB | 0 | 4/5 | 0 | 3/5 |

Dla XA i XB wspólna jest pierwsza współrzędna, zatem s = 16/25. Dla XA i YA wspólna jest trzecia, więc s = 9/25. Dla XA i YB wszystkie odpowiadające sobie iloczyny są zerowe, więc s = 0. Tak otrzymujemy symetryczną tabelę.

| s | XA | YA | XB | YB |
|---|---:|---:|---:|---:|
| XA | 1 | 9/25 | 16/25 | 0 |
| YA | 9/25 | 1 | 0 | 16/25 |
| XB | 16/25 | 0 | 1 | 9/25 |
| YB | 0 | 16/25 | 9/25 | 1 |

W tej jawnej, uproszczonej konstrukcji podobieństwo tej samej cechy w różnych metodach wynosi więcej niż podobieństwo dwóch cech w tej samej metodzie. Nie ma tu granicy zaliczenia ani empirycznej decyzji. Znamy osie i wszystkie składniki, bo sami je zadaliśmy. Gdyby widoczne były tylko cztery etykiety i macierz, nie moglibyśmy automatycznie rozstrzygnąć, że źródłem podobieństwa jest dokładnie ta jedna wyobrażona struktura.

![Macierz W, pola 16/25 oznaczają podobieństwo jednej cechy w dwóch metodach, 9/25 dwóch cech w jednej metodzie, 0 różnych cech i metod.](36_1_praktyka_cecha_i_metoda_mtmm.svg)

```mermaid
flowchart TD
 X["Cecha X"] --> XA["Znak XA"]
 X --> XB["Znak XB"]
 Y["Cecha Y"] --> YA["Znak YA"]
 Y --> YB["Znak YB"]
 A["Metoda A"] --> XA
 A --> YA
 B["Metoda B"] --> XB
 B --> YB
 XA --> M["Macierz podobieństw"]
 YA --> M
 XB --> M
 YB --> M
```

Alternatywa: każda z dwóch cech współtworzy dwa znaki, każda z dwóch metod także współtworzy dwa znaki. Wszystkie sześć odrębnych par wchodzi do macierzy. Gdy dwa znaki mają wspólną cechę lub metodę, obliczamy jej udział w iloczynie skalarnym; gdy nie mają wspólnego składnika, suma wynosi zero.

## 3. Cztery stacje samodzielnej pracy

Rysuj osobne macierze. W każdym zadaniu rozpoznaj najpierw parę na podstawie dwóch części etykiety, potem oblicz podobieństwo i uzasadnij wynik. Nie używaj żadnych rzeczywistych pomiarów ani testów. Wszystkie wektory są zadane i normowanych krotek nie wolno przenosić do klinicznych interpretacji.

### A — Kiedy podobieństwo grupuje metody zamiast cech?

W modelu A zmieniamy proporcje: p = 3/5, q = 4/5. Wektory pozostają w tej samej strukturze co W, czyli XA = (p,0,q,0), YA = (0,p,q,0), XB = (p,0,0,q), YB = (0,p,0,q).

1. Wypisz cztery wektory i wykaż, że każdy ma sumę kwadratów równą jeden. Dlaczego podobieństwo diagonalne pozostaje takie samo mimo zmiany proporcji?
2. Oblicz sześć unikalnych pól poza główną przekątną. Dla każdego wskaż, które składniki współrzędnych mają niezerowy iloczyn.
3. Zapisz całą macierz, rozdzielając pary tej samej cechy w różnych metodach od par różnych cech w tej samej metodzie. W których parach podobieństwo jest teraz większe?
4. Porównaj W i A: jeśli ktoś pokazuje tylko XA–YA, co zasugeruje wzrost tego pola? Jakie inne pola trzeba porównać, aby ocenić wzorzec powiązania z etykietą cechy?
5. Zaznacz różnicę między s(XA,XB) a s(XA,YA) w obu konstrukcjach. Przyjmij znak różnicy, nie wartość bezwzględną. Co mówi odwrócenie porządku, a czego nie dowodzi o świecie poza kartami?
6. Wyjaśnij, dlaczego diagonalne jedynki, jednakowe we W i A, nie rozstrzygają kwestii zbieżności tej samej cechy w różnych metodach.

### B — Gdy druga metoda jest tylko kopią

Zachowujemy XA i YA z W. Drugi format ma teraz dokładnie te same wektory, ponieważ ktoś wydał kopię XA pod nazwą XB oraz kopię YA pod nazwą YB. Informacja o kopii jest jawna.

1. Wypisz wektory formalnie oznaczone XB i YB. Porównaj je z modelem W: który składnik metody został powielony?
2. Oblicz oba pola tej samej cechy w różnych etykietach metody. Czy uzyskana jedynka jest nowym niezależnym źródłem informacji?
3. Oblicz cztery pola dotyczące różnych cech: XA–YA, XB–YB, XA–YB, YA–XB. Dlaczego są takie same, choć dwa z nich mają różne nazwy metod?
4. Porównaj macierz B z W. Czy można powiedzieć, że B ma większą zbieżność liczbową tej samej cechy w obu etykietach? Czy równocześnie oznacza to lepsze niezależne potwierdzenie cechy?
5. Zaproponuj dwie historie archiwalne zgodne z identycznością zapisów XA i XB: oznaczone kopiowanie oraz hipotetyczne dwa niezależne identyczne wektory. Wyjaśnij, jak jawna informacja o pochodzeniu rozstrzyga pomiędzy nimi w stacji B.
6. Przygotuj krótką notatkę, która mówi o podobieństwie dokładnie tego, co odczytano, bez przypisywania kopii mocy niezależnej weryfikacji.

### C — Zbliżone cechy, różne metody

W modelu C zmieniamy inne założenie. Dwie etykiety cech X i Y mają teraz dokładnie tę samą abstrakcyjną oś X. Nie zmieniamy metod A i B; zachowujemy p = 4/5 oraz q = 3/5. Wektory: XA = YA = (p,0,q,0), XB = YB = (p,0,0,q). Nazwy X i Y nadal są różne.

1. Oblicz s(XA,XB) i s(YA,YB). Czy obie pary tej samej etykiety cechy zachowują wartość znaną z W?
2. Oblicz s(XA,YB) i s(YA,XB). Na jakiej wspólnej współrzędnej opiera się teraz wartość tych par?
3. Oblicz s(XA,YA) i s(XB,YB). Porównaj je z właściwymi polami W. Czy różne nazwy cechy oznaczają tutaj różne wektory?
4. Ułóż pełną macierz C i porównaj ją z B. Czy historie „powielono metodę” i „dwie etykiety dotyczą tej samej osi” dają taką samą macierz, jeśli zachowamy porządek etykiet?
5. Rozpoznaj strukturalny problem rozróżniania cech w tym zadanym modelu. Czy sama zgodność XA–XB jest wystarczająca, by uznać że etykieta Y opisuje odrębny wymiar? Dlaczego nie?
6. Opisz różnicę między dowodem równości dwóch wektorów w naszej konstrukcji a wnioskiem o realnym istnieniu albo braku odrębności jakiejś cechy. Nie przenoś matematycznego rezultatu do rzeczywistych ocen ludzi.

### D — Znak kierunku i brak pola

Zachowujemy model W, ale teraz kartka YB jest opisana przy użyciu przeciwnego kierunku: jej cztery współrzędne mnożymy przez −1. XA, YA i XB pozostają bez zmian. Następnie informacja o parze YA–YB zostaje zasłonięta w obu symetrycznych polach kopii tabeli.

1. Wypisz nowy YB, sprawdź jego sumę kwadratów i oblicz trzy pola między nim a pozostałymi kartami. Wskaż, które zmieniają znak, a które pozostają zerem.
2. Ułóż macierz z aktualnym znakiem kierunku. Czy patrząc na moduły wszystkich pól można odróżnić ją od W?
3. Opisz konsekwencję odrzucenia znaku kierunku. Dlaczego wartość −16/25 nie jest tą samą informacją co +16/25, nawet jeśli ich moduły są równe?
4. Jeżeli w archiwum jawnie zapisano odwrócenie kodowania, jaki byłby wynik po przywróceniu kierunku W na papierowym wektorze? Wyjaśnij, dlaczego nie wolno dokonywać automatycznego odwrócenia tylko na podstawie ujemnej wartości bez informacji o znaczeniu kodu.
5. Przy zasłoniętym YA–YB najpierw zapisz „nieznane”, a potem oblicz wartość w modelu W z odwróconym wektorem. Oddziel informację obserwowaną na kopii tabeli od wartości wyprowadzonej ze znanej recepty.
6. Napisz wniosek w trzech zdaniach: który wzorzec wynika z etykiet cechy i metody, jaka jest rola jawnego kierunku osi oraz dlaczego nasza macierz nie jest dowodem trafności realnych badań.

## 4. Materiały

🧩 [H5P: cecha i metoda MTMM](../h5p/36_1_praktyka_cecha_i_metoda_mtmm.h5p) — cztery hotspoty, cztery przewijane fazy, autorski GIF 300 × 160 z czterema klatkami po 1,8 s bez zapętlenia, trzy pytania i alternatywa tekstowa. Zadania można wykonać bez obrazów. Sprawdzenie statyczne, bez importu do Moodle lub potwierdzenia renderu.

[Klucz i rubryka samooceny](36_1_praktyka_cecha_i_metoda_mtmm_klucz.md); [12 pytań samosprawdzenia](36_1_praktyka_cecha_i_metoda_mtmm_samosprawdzenie.gift), nie egzamin.

### Źródła i materiały multimedialne

- Campbell D.T., Fiske D.W., 1959, [Convergent and discriminant validation by the multitrait-multimethod matrix](https://pubmed.ncbi.nlm.nih.gov/13634291/), Psychological Bulletin 56(2), DOI 10.1037/h0046016, EN, USA, praca metodologiczna pierwotna. Publiczny rekord bibliograficzny; kontekst dwóch typów trafności, nie skala oceny osób.
- Reichardt C.S., Coleman S.C., 1995, [The Criteria for Convergent and Discriminant Validity in a Multitrait-Multimethod Matrix](https://pubmed.ncbi.nlm.nih.gov/26790046/), DOI 10.1207/s15327906mbr3004_3, EN; publiczny abstrakt krytycznej analizy zależności kryteriów od struktury.
- Research Methods and Statistics (FMG, UvA), [4.5 Measurement validity](https://www.youtube.com/watch?v=RmZwXXsv3M8), EN, Holandia, 2016 według indeksu; omówienie rodzajów trafności i MTMM.
- Mikko Rönkkö, [Convergent and discriminant validity](https://www.youtube.com/watch?v=VYsrbAn9jNQ), 2020-12-11, EN, Finlandia; kontekst metodologiczny, nie źródło progów.
- Flor González, [Análisis para validez de constructo y de criterio](https://www.youtube.com/watch?v=A8f3SqNAOjk), 2024-03-08, ES; według metadanych fragmenty dotyczące zbieżności i różnicowania. Korzystamy z terminologii, nie z procedur testowania.

Weryfikacja 27.12.2026: publiczne strony, tytuły i opisy multimediów, bez odtwarzania filmów. Dokładna data pierwszego filmu, dostępność napisów, prawa do ponownego użycia i region dostępu niepotwierdzone. Nie kopiujemy chronionych nagrań, muzyki ani grafik. Diagram i wektory są autorskimi pomocami dydaktycznymi.
