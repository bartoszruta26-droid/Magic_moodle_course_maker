# 7.11 · Praktyka formująca: spis zawartości, obecność, zgodność i sens przekazanej paczki

> Samodzielne, nieoceniane ćwiczenie papierowe. Rozdział kursu 7.11 dotyczy dokumentacji i przekazu, lecz poniższe fikcyjne zadania dotyczą wyłącznie plakatu i materiałów wystawy. Nie są instrukcją postępowania w jakimkolwiek przypadku medycznym, nie służą ocenie stanu osoby, nie zawierają danych rzeczywistych, procedur, terapii ani decyzji klinicznych. Nie stosować modelu do rzeczywistej dokumentacji zdrowotnej. Do nauki w kursie wymagana jest weryfikacja dydaktyczna.

## 🎯 Cztery niezależne właściwości

Wyobraź sobie, że grupa przygotowuje małą wystawę fotografii papierowych. Jedna osoba przekazuje drugiej kopertę oraz listę kart potrzebnych do opisania wystawy. Lista jest osobnym przedmiotem, nie zastępuje wymienionych kart. Uczestnik ma ustalić, czy przekazana koperta zawiera wszystkie zapowiedziane karty, czy porównywane egzemplarze są identyczne według umówionego symbolu, czy należą do właściwego zestawu i czy ich treść nadaje się do określonej wystawy. To cztery różne pytania. Nie można udzielić wspólnej odpowiedzi tylko dlatego, że nadawca napisał „gotowe”.

Spis M określa oczekiwane identyfikatory wraz z oznaczeniem wersji i umownym znakiem zgodności. Odbiór O jest obserwacją fizycznie obecnych kart. Znaki Z są wydrukowanymi symbolami fikcyjnego modelu; nie są rzeczywistą sumą kontrolną ani narzędziem bezpieczeństwa. Sens S to odrębna ocena przydatności treści względem zadania. Na kartach mamy neutralne opisy miejsc, barw, autorów fikcyjnych rysunków, nie rzeczywiste osoby czy dokumenty.

| Pytanie | Dane konieczne | Czego nie rozstrzyga |
|---|---|---|
| Czy lista obejmuje wymagany zakres? | opis celu i wymaganych ról kart | czy karty dotarły |
| Czy otrzymano całą listę? | M i O, sprawdzenie tożsamości | poprawność treści |
| Czy symbol zgodności pasuje? | właściwe identyfikatory, wersja, znaki M i O | prawdziwość opisu |
| Czy dana karta nadaje się do wystawy? | treść, kontekst i cel | automatyczna akceptacja innych kart |

Rozróżnienie między kompletnością a integralnością ma konkretny odpowiednik w dziedzinie archiwizacji cyfrowej. Biblioteka Kongresu opisuje format BagIt: spis obiektów, informacje obliczane dla plików oraz samą zawartość przekazywaną oddzielnie. Można zatem odróżnić obiekt, jego nazwę i informację umożliwiającą kontrolę zgodności. W naszym modelu analogia kończy się na tych pojęciach; nie budujemy oprogramowania, nie używamy rzeczywistych plików, podpisów cyfrowych, kluczy ani algorytmów. Nie twierdzimy, że znak na papierze stanowi zabezpieczenie. Jest tylko umową dydaktyczną zwaną Z.

Znak zgodny sam przez się nie dowodzi kompletności. Jeśli spis przewiduje trzy obiekty, a odbiorca ma dwa o zgodnych znakach, obie obecne karty przechodzą umowne porównanie, jednak trzecia pozostaje nieobecna. Znak niezgodny nie pozwala ustalić przyczyny. Może chodzić o pomylony egzemplarz, źle sporządzony spis albo inne zdarzenie, którego w ogóle nie opisano. Nie wolno na tej podstawie przypisywać komukolwiek winy. Jeśli pole znaku jest puste, wynik porównania pozostaje nieustalony. Nie można zinterpretować pustego pola jako zgodnego.

Osobną komplikacją jest zakres. Lista może być wewnętrznie kompletna i wszystkie jej obiekty mogą się zgadzać, ale jeśli nie przewidziano karty z nazwą wystawy, która jest wymagana przez zadanie, lista jest niekompletna względem celu. Zmiana celu zmienia kryterium zakresu; nie zmienia automatycznie fizycznej zawartości koperty. Zachowuj opis zastosowanego celu i deklarowanej wersji listy.

## 🧩 Legenda i przykład rozwiązany

Przyjmijmy, że potrzebne są: tytuł T, legenda L, plan P. W spisie A widnieją T1 znak koło, L2 znak romb, P1 znak kwadrat. W kopercie leży T1 koło, L2 trójkąt, P1 kwadrat. Czwarta karta D1 gwiazda to zapasowy dekoracyjny rysunek, niewymieniony w spisie. Każdy identyfikator obejmuje literę i numer wersji. Symbol porównujemy wyłącznie dla tej samej wersji. Nie wolno zastąpić L2 przez L1 tylko dlatego, że są to karty o podobnym przeznaczeniu.

| Element | Obecność | Symbol względem M | Zakres |
|---|---|---|---|
| T1 | jest | zgodny | rola tytułu przewidziana |
| L2 | jest | niezgodny | rola legendy przewidziana |
| P1 | jest | zgodny | rola planu przewidziana |
| D1 | nadmiar | brak spodziewanego symbolu | poza listą A |

Wszystkie zapowiedziane identyfikatory są obecne, ale L2 nie przechodzi porównania symbolu, D1 nie należy do oczekiwanego zestawu. Uczciwy opis mówi, że obecność trzech kart potwierdzono, zgodność dwóch kart potwierdzono, zgodność trzeciej nie została potwierdzona, a dodatkowy egzemplarz pozostaje poza spisem. Nie ma informacji, czy napisy na kartach są prawidłowe ani czy wystawa jest gotowa. Nie należy przerzucać odpowiedzialności na nadawcę za samą różnicę znaku.

Jeżeli wystawa wymaga również podpisu autora fikcyjnego rysunku, litera A, spis nie obejmuje wymaganej funkcji. Można zachować ten wniosek obok informacji o obecności. Nie usuwa on wcześniejszego wyniku dla trzech identyfikatorów. Oceniając paczkę nie zmieniaj znaczenia słowa „kompletna” w połowie zdania. Użyj dopełnienia: kompletna względem listy A albo względem celu wystawy.

```mermaid
flowchart TD
    G["🎯 Cel wystawy"] --> M["Spis oczekiwanych ról / wersji"]
    M --> O["📦 Czy właściwe karty są obecne?"]
    O --> Z["🔎 Porównaj umowne znaki"]
    Z --> S["Treść właściwa dla celu?"]
    S --> R["📝 Oddziel cztery wyniki i niewiadome"]
```

Alternatywa tekstowa: najpierw ustala się cel i spis, potem niezależnie obecność, umowną zgodność i sens treści. Wyniki opisuje się oddzielnie, nie zwija w jeden komunikat. [Mapa SVG](7_11_praktyka_spis_obecnosc_zgodnosc.svg), [pakiet H5P](../h5p/7_11_praktyka_spis_obecnosc_zgodnosc.h5p). Materiały są oryginalne. GIF pokazuje cztery kolejne fazy, nie zapętla się, informacje pozostają na statycznych obrazach, hotspotach i w tekście. To pakiet treści zgodny statycznie z lokalnym wzorcem; render Moodle nie był testowany. Nie trzeba uruchamiać go, aby wykonać zadania.

## 🧪 Sześć stacji papierowych

### A. Dwie paczki i jeden spis

Spis B wymaga kart R1 (koło), G2 (romb), W1 (gwiazda). Pakiet P zawiera R1 koło, G2 romb, W1 gwiazda. Pakiet Q zawiera R1 koło, G2 romb, W2 gwiazda. Na stole znajduje się również protokół z odręcznym zdaniem „trzy karty”. Nie wiadomo, którego pakietu dotyczy to zdanie. Nie zakładaj, że W2 jest późniejszą albo lepszą wersją niż W1; numer jest wyłącznie oznaczeniem modelu.

Sporządź osobną macierz dla P i Q. Dla każdej zapowiedzianej wersji oznacz fizyczną obecność, wynik porównania symbolu, możliwość oceny treści. Dopisz wykryte nadmiary. Wyjaśnij dlaczego równy rozmiar obu kopert jest niewystarczającą podstawą do stwierdzenia ich równoważności. Następnie zapisz dwa zdania do fikcyjnego opiekuna wystawy, bez oceny osobistej żadnego uczestnika. W drugim zdaniu wskaż, która informacja jest niedostępna. Nie proponuj sposobu zabezpieczenia lub dostępu do plików.

### B. Pełny zakres, niepełna lista

Cel C wymaga tytułu T, dwóch opisów przedstawiających oddzielne miejsca M i N oraz klucza symboli K. Pierwszy spis C1 przewiduje T1, M1, K1. W zestawie znajdują się dokładnie te trzy egzemplarze, a wszystkie znaki są zgodne. Drugi spis C2 przewiduje T1, M1, N1, K1. Druga koperta zawiera T1, M1, N1; znaki zgodne. Trzecia koperta zawiera T1, M1, N1, K1, ale znak N1 jest nieustalony, ponieważ nie ma go na wydrukowanej karcie.

Narysuj tabelę z trzema niezależnymi kolumnami: pokrycie wymaganych ról przez spis, obecność względem tego spisu, umowna zgodność kart. Nie uśredniaj odpowiedzi. Każdy wiersz opisz z odniesieniem do C1 lub C2. Wyjaśnij, dlaczego kompletność koperty pierwszej względem jej własnego spisu może współistnieć z brakiem wymaganej roli. Gdy na sali pojawi się nowy cel C', w którym karta N jest dodatkowa, opisz dokładnie, które wcześniejsze stwierdzenie zmienia się, a które pozostaje ważne.

### C. Zgodność fragmentu a brak całego obiektu

Spis D wymaga dwuetapowego plakatu P1 i osobnej legendy L1. P1 ma modelowe części a, b i c; znak dla całego plakatu to trójkąt. W kopercie Dα leży tylko część a ze znakiem trójkąt oraz legenda L1 z poprawnym znakiem. Koperta Dβ zawiera wszystkie części plakatu a, b, c i legendę; znaku całego P1 nie zapisano. W Dγ znajduje się cały P1 ze zgodnym znakiem, lecz brak L1. Założenie: znak pojedynczej części nie jest znakiem całości, nawet gdy wygląda tak samo.

Dla każdego przypadku zapisz status obu oczekiwanych obiektów. Ustal, czy można porównać znak całości z oczekiwanym znakiem, kiedy fizycznie obserwujemy tylko fragment. Rozróżnij obecność części od obecności kompletnego obiektu. Pokaż, jak zmienia się wynik, gdy spis zamiast P1 przewiduje samodzielnie P1a, a nie cały plakat. Wyjaśnij, dlaczego oznaczenie zakresu jest potrzebne także w podpisie pod rysunkiem. Użyj pojęcia „nieustalone” tam, gdzie brakuje informacji i nie zamieniaj go na „błąd”.

### D. Karta zgodna, treść sprzeczna z celem

Dwie koperty E1 i E2 mają identyczny spis, identyfikatory i znaki, a w fikcyjnym modelu każdy odczyt tych znaków jest zgodny. Celem wystawy jest opis ilustracji K i L oznaczonych literami. Karta opisu O1 znajduje się w obu kopertach i mówi „ilustracja K przedstawia papierowy most”. Karta O2 mówi „ilustracja L przedstawia papierowy most”. Na planszy celu zapisano, że K przedstawia most, L makietę łodzi. Obie koperty zatem posiadają ten sam zestaw kart, ale opis L jest niezgodny z podanym wzorcem zadania.

Utwórz dwa poziomy opisu: wynik kontroli symboli oraz wynik porównania treści z celem. Ustal, czy różne koperty mogą zawierać tę samą błędną treść. Następnie zmień w wyobraźni cel tak, aby potrzebny był tylko opis K. Które twierdzenia pozostaną prawdziwe o obu kopertach? Czy dodatkowa karta O2 przestaje istnieć? Czy łatwiejszy cel automatycznie zmienia jej treść? Napisz wyjaśnienie dla osoby, która myli zgodność znaku z prawdziwością zdań.

### E. Przepisana lista i powtórzony obiekt

Przed Tobą dwie kopie spisu F, jedna oznaczona ręcznym podpisem „egzemplarz dla wystawy”, druga bez podpisu. Obie wymieniają A1 koło, B1 romb, C1 gwiazda. Koperta zawiera dwa egzemplarze A1 koło, jeden B1 kwadrat, jeden C1 gwiazda. Brak danych, z której kopii listy korzystała osoba przygotowująca kopertę. Nie ma też informacji o tym, czy oba egzemplarze A1 mają identyczną treść; jedynie ich identyfikator i znak w modelu są takie same.

Rozdziel liczebność egzemplarzy od obecności wymaganych identyfikatorów. Przyjmij, że zadanie wymaga po jednym egzemplarzu każdego identyfikatora, a dodatkowa kopia nie jest wymagana. Opisz dodatkowy A1 jako drugi egzemplarz, a nie nową wymaganą rolę. Ustal wynik dla B1 oraz stan wiedzy o treści obu A1. Napisz neutralną notatkę, która pozostawia nierozstrzygnięte pochodzenie kopii i przyczynę różnicy znaku. Czy znajomość podpisu na liście wystarcza do wyjaśnienia przyczyny?

### F. Zamknięcie rundy wystawowej bez fikcyjnej pewności

Przyjmij, że opiekun wystawy otrzymał paczkę H opisaną jako „kompletna i poprawna”. Cel wymaga planu, legendy i trzech opisów. Spis H1 przewiduje P1, L1, D1, E1, ale nie opis F1. Obecne są P1, L1, D1, E2 i F1. Oznaczenia P1, L1 oraz D1 zgodne. Nie zapisano oczekiwanego znaku F1. E2 ma znak, ale spis wymaga E1. Treść D1 odpowiada celowi; dla innych kart nie ma niezależnego wzorca treści. Nie zakładaj, że E1 i E2 mają tę samą treść.

Przygotuj jednozdaniowy wynik dla każdego z czterech pojęć: zakres spisu, obecność, znak, treść. Rozstrzygnij, co można stwierdzić o F1, a czego nie można. Wskaż, dlaczego po dodaniu F1 do nowego spisu H2 nadal potrzebna byłaby informacja o jego oczekiwanym znaku, a dodanie go do spisu nie zmienia przeszłej zawartości H1. Sformułuj końcowy komunikat bez słowa „wszystko”, z konkretną listą niewiadomych. Porównaj swoją odpowiedź z kluczem dopiero po samodzielnym wykonaniu.

## 📚 Źródła i materiały uzupełniające

Library of Congress, [BagIt at the Library of Congress](https://blogs.loc.gov/thesignal/2019/04/bagit-at-the-library-of-congress/), 2019, EN, oraz [Protect Your Data: File Fixity and Data Integrity](https://blogs.loc.gov/thesignal/2014/04/protect-your-data-file-fixity-and-data-integrity/), 2014, EN: podstawy analogii archiwalnej, nie medycznej. 

- [BagIt: Transferring Content for Digital Preservation](https://www.youtube.com/watch?v=l3p3ao_JSfo), Library of Congress, 6.08.2009, EN, USA.
- [BagIt Tutorial #1: Introduction](https://www.youtube.com/watch?v=14ZPtYLtUYA), State Archives of North Carolina, 25.05.2011, EN, USA.
- [The Checksum and the Digital Preservation of Oral History](https://www.youtube.com/watch?v=Emom_ncMqu0), Doug Boyd, 10.05.2012, EN, USA.
- [Digital Preservation Theory 101](https://www.youtube.com/watch?v=r8ZIB8vZcI0), NDF National Digital Forum, 15.12.2024, EN, Nowa Zelandia.

Sprawdzone metadane publicznych stron oraz opis, nie odtwarzano materiałów. Brak potwierdzonej licencji do kopiowania, dlatego podano wyłącznie odsyłacze, nie pobierano filmów, grafik ani dźwięku. Nie znaleziono w tym przebiegu porównywalnego źródła PL/CZ/SK/RU/ZH; nie zastępowano materiałami niezweryfikowanymi. Żaden film nie jest wymagany do zadań. Nie instalujemy ani nie uruchamiamy przy nich oprogramowania. Terminologia BagIt ma jedynie służyć analogii, nie przenosi się automatycznie do dokumentacji medycznej.

[Klucz i rubryka samooceny](7_11_praktyka_spis_obecnosc_zgodnosc_klucz.md) · [12 pytań samosprawdzenia](7_11_praktyka_spis_obecnosc_zgodnosc_samosprawdzenie.gift) (nie importowano i nie oceniano).
