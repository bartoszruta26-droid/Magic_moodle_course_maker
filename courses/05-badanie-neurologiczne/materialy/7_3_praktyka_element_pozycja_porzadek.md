# 7.3 — Pamięć: tożsamość elementu, pozycja i porządek względny

## 🎯 Samodzielna praktyka formująca (nieoceniana)

**Przeznaczenie:** Moduł 7, temat 7.3, uczenie się i odtwarzanie informacji. Celem jest odróżnienie informacji o tożsamości elementu od informacji o jego miejscu i relacjach kolejności w już zapisanych, fikcyjnych sekwencjach. Materiał nie jest testem pamięci, badaniem przesiewowym ani zadaniem rozpoznawania zaburzeń. Nie prosimy nikogo o zapamiętywanie lub odtwarzanie materiałów. Wszystkie ciągi pozostają dostępne do czytania. Są sztucznie skonstruowanymi rekordami, nie odpowiedziami ludzi. Nie wykorzystujemy norm, wartości odcięcia, procedur klinicznych ani rzeczywistych danych.

Po ćwiczeniu potrafisz:

- obliczyć zgodność zbioru unikatowych symboli z listą odniesienia;
- odróżnić tę zgodność od zgodności przypisania symboli do ponumerowanych miejsc;
- porównać porządek względny wspólnych symboli, nie traktując braku symbolu jako zamiany kolejności;
- rozpoznać, kiedy powtórzenie i brak jawnej pozycji uniemożliwiają jednoznaczne przyporządkowanie;
- przedstawić profil kilku wyników wraz z warunkami ich obliczenia bez przypisywania przyczyn biologicznych.

Pracuj z kartkami, ołówkiem i tabelą. Nie mierz czasu wykonania, nie zapisuj ocen osób, nie porównuj własnej sprawności z innymi. Widząc w źródłach pojęcia psychologii eksperymentalnej, pamiętaj, że niniejsze ćwiczenie dotyczy jedynie analizy struktury zapisów. Wnioski kliniczne, interpretacja rzeczywistych wyników i dobór narzędzi wymagają odrębnych kompetencji i specjalistycznej oceny. Treść wymaga przeglądu merytorycznego przed wykorzystaniem w rzeczywistych zajęciach.

## 📖 Krótka teoria: trzy informacje w jednej sekwencji

W literaturze psychologii poznawczej rozróżnia się informacje o elementach i informacje o ich kolejności. Guitard, Saint-Aubin oraz Cowan opisali badania eksperymentalne dotyczące relacji tych dwóch rodzajów informacji [1]. Odrębne strategie badawcze mogą wymagać identyfikowania elementów albo rekonstrukcji ich porządku. Dla tej pracowni zapożyczamy jedynie rozróżnienie pojęciowe, a nie procedurę eksperymentalną. Używamy umownych liter na papierze. Nie zakładamy, że dwie miary odpowiadają niezależnym miejscom w mózgu; wynik rachunku nie jest dowodem lokalizacji funkcji.

Przyjęte jednostki analizy:

| Własność | Co porównujemy? | Warunek |
|---|---|---|
| Zgodność elementów E | Liczbę różnych symboli wspólnych z listą wzorcową | Najpierw ustalamy, które napisy oznaczają ten sam symbol |
| Zgodność miejsc M | Liczbę poprawnie przypisanych, jawnie ponumerowanych miejsc | Musimy mieć wspólne indeksy pozycji |
| Porządek par P | Liczbę wspólnych par symboli występujących w tym samym porządku względnym | Symbole muszą mieć jednoznaczne wystąpienia |
| Sąsiedztwo S | Czy elementy stoją bezpośrednio obok siebie w danym zapisie | Nie jest tym samym co relacja „wcześniej niż” |

Jeśli ciąg wzorcowy to A B C D, a drugi to B A C D, zbiór symboli jest taki sam, lecz A i B zmieniły kolejność. Na miejscu 1 stoi B, na miejscu 2 A; miejsca 3 i 4 są zgodne. Jedna z sześciu par o różnych symbolach ma odwróconą kolejność. E, M i P odpowiadają na trzy pytania i nie należy dodawać ich do siebie. Wykorzystanie słowa „zgodność” nie oznacza, że wyniki są wskaźnikami psychometrycznymi.

Jeśli w drugim ciągu brakuje B, lecz jest A C D, kolejność zachowanych par jest zgodna z listą A B C D. Nie wynika z tego zgodność pełnej listy. Informacja o B nie jest ocenialna w porównaniu par. Gdy karta określa, że A C D to zapis zwarty bez miejsc, możemy porównać E i P, ale nie M. Gdy jawnie podano A, pustą pozycję 2, C, D, indeksy pozostają przypisane i M można obliczyć. Puste pole traktujemy jako „bez wpisu”, nie jako obserwację procesu pamięciowego ani stwierdzenie, dlaczego wystąpił brak. Słowo „pominięcie” oznacza tu jedynie brak symbolu w zapisanym ciągu.

W klasycznej literaturze opisuje się także zależność wyników od pozycji elementu w prezentowanej sekwencji, m.in. prace Murdocka [2]. To inny konstrukt niż odwrócenie porządku względnego. Rozkład zbiorczy zgodności na kolejnych pozycjach nie pozwala bez odrębnych danych określić mechanizmu ani przyczyny. W stacji czwartej zobaczysz, jak sztuczna tablica może mieć ten sam wynik zbiorczy, a inny rozkład miejsc. Dane nie imitują wyników badania; rozkłady konstruujemy wyłącznie do nauki czytania tabel.

## 🗺️ Infografika i schemat decyzji

![Cztery karty: wzorzec AB CD, zamiana BA CD, brak B, porządek wspólnych par.](7_3_praktyka_element_pozycja_porzadek.svg)

```mermaid
flowchart TD
 A["Odczytaj wzorzec i drugi zapis"] --> B["Porównaj zbiory unikatowych symboli"]
 B --> C{"Jawne wspólne pozycje?"}
 C -->|Tak| D["Policz M"]
 C -->|Nie| E["M nieustalone"]
 D --> F{"Jednoznaczne wystąpienia wspólnych symboli?"}
 E --> F
 F -->|Tak| G["Porównaj kolejność par"]
 F -->|Nie| H["Zapisz niejednoznaczność przypisania"]
 G --> I["Raportuj E, M, P oddzielnie"]
 H --> I
```

Alternatywa: najpierw ustalasz zbiory, potem sprawdzasz, czy miejsca są jawne. Na końcu ustalasz jednoznaczność wspólnych wystąpień i porównujesz kolejność par. Każdy zakres raportujesz oddzielnie, a wynik nieustalony opisujesz zamiast wymieniać na zero.

## ✍️ Przykład rozwiązany krok po kroku

Wzorzec jest ponumerowany: 1:A, 2:B, 3:C, 4:D, 5:E. Karta R ma 1:A, 2:C, 3:B, 4:—, 5:E, gdzie kreska oznacza pusty wpis na wskazanej pozycji. Są cztery różne wspólne symbole A, B, C, E, a brakującym symbolem jest D. E = 4/5. Na pozycjach 1 i 5 są zgodne wpisy, więc M = 2/5; pozycje 2 i 3 zawierają zamienione B i C, a pozycja 4 nie ma wpisu. Wspólnymi parami są AB, AC, AE, BC, BE i CE. Relacja B–C jest odwrócona, pozostałe pięć zachowanych. P = 5/6. Para z D nie wchodzi do tego porównania, ponieważ nie ma dwóch odpowiadających sobie wystąpień. Po usunięciu pustego pola lista zwarta to A C B E. Nie użyj jej indeksów w miejsce oryginalnych miejsc: E zmieniłoby wtedy numer pozycji z 5 na 4, mimo że zapis nie został zmieniony treściowo. Wniosek: cztery elementy wspólne, dwa miejsca zgodne, pięć z sześciu par zgodnych. W raporcie dopisz, jaka konwencja definiuje pełne miejsca i pary. Nie opisuj tego jako właściwości pamięci człowieka.

## 🧩 Stacja 1. Elementy i miejsca

| Indeks | Wzorzec T | Karta U | Karta V | Karta W |
|---|---|---|---|---|
| 1 | K | K | K | L |
| 2 | L | M | L | K |
| 3 | M | L | M | M |
| 4 | N | N | — | N |
| 5 | O | O | O | O |

1. Dla U, V i W wypisz zbiory symboli wspólnych i wskaż brakujące symbole; podaj E jako liczbę i ułamek. Karty są fikcyjnymi zapisami tabelarycznymi.
2. Dla każdej karty oblicz M, wskazując numery wszystkich zgodnych miejsc. Nie policz pustej pozycji jako poprawnej.
3. Dla U i W ustal, czy identyczne E i M oznaczają identyczny typ niezgodności. Zapisz konkretną parę, która jest odwrócona w każdej karcie.
4. Dla V napisz, dlaczego nie wolno po usunięciu kreski uznać, że O zmieniło pozycję w pierwotnej tabeli. Rozróżnij tabelę o jawnych miejscach i zwarty ciąg.

Sprawdź wynik według wierszy i symboli. W tym zestawie pojedynczych wystąpień zgodne miejsce oznacza obecność elementu; nie przenoś tego na tablice z powtórzeniami.

## 🧩 Stacja 2. Kolejność par i sąsiedztwo

Wzorzec Q to F G H J. W zapisie zwartym L występuje F H J G; M zawiera G J, a N zawiera J G. Nie ma informacji o pełnych indeksach pozycji, a identyczność symboli jest jednoznaczna. Zbuduj tabelę par FG, FH, FJ, GH, GJ, HJ. Dla każdej karty wpisz „zgodna”, „odwrócona” lub „nieporównywalna”. Zgodność dotyczy tylko relacji poprzedzania, a nie bezpośredniego sąsiedztwa.

1. Oblicz P dla L i wypisz pary odwrócone.
2. Dla M i N oblicz P oraz E. Porównaj ich zakres, nie traktuj 1/1 jako wyniku odpowiadającego 6/6.
3. Które spośród par FH i HJ są sąsiadujące w L, a które były sąsiadujące w Q? Dlaczego odpowiedź może się różnić od zgodności porządku?
4. Opracuj zwięzły opis wyniku M: jakie informacje są dostępne, których par nie włączasz i dlaczego nie obliczasz M pozycyjnego dla zwartego zapisu.

Na osobnym fragmencie kartki narysuj strzałkę z F do H w Q i w L. Strzałka oznacza „wcześniej” i może przebiegać nad innym symbolem. Następnie obrysuj wyłącznie bezpośrednich sąsiadów. Dwie operacje mają różne znaczenie. Nie próbuj oceniać sprawności poznawczej na podstawie rysunku; porównujesz formalną relację dwóch napisów.

## 🧩 Stacja 3. Powtórzenie, identyfikator i brak indeksu

Wzorzec to A₁ B A₂ C, a dolne indeksy określają dwa różne wystąpienia tego samego symbolu A. Karta P zawiera zwarty zapis A C A B, bez dolnych indeksów. Karta R zawiera A₂ C A₁ B. Karta S zawiera A₁ C A₂ B. Dwie ostatnie mają jawne identyfikatory wystąpień, ale nie mają przypisanych numerów miejsc z wzorca. Nie można odzyskać identyfikatorów P z samej postaci A. Dla tej stacji wykonaj dwie osobne analizy: zbiory typów symboli A, B, C oraz kolejność identyfikowanych wystąpień.

1. Policz E dla typów symboli w P, R, S. W trzech kartach zbiór typów jest identyczny, mimo różnej kolejności identyfikowanych wystąpień.
2. Wypisz dwie możliwe interpretacje P, przypisując dolne indeksy w dwojaki sposób. Nie wybieraj domyślnie tej, która daje najwyższy wynik.
3. Dla R i S ustal porządek wszystkich sześciu par wystąpień A₁, B, A₂, C; policz P.
4. Napisz, jakie nowe dane są potrzebne, aby obliczyć P dla P jako jednoznaczny wynik, oraz dlaczego M nie jest dostępne w żadnej z tych kart.

W razie trudności zamień A₁ w umowną literę X, a A₂ w Y dopiero po uzyskaniu identyfikatora. To ćwiczenie redakcyjne, nie zadanie dla osoby badanej. Pomyłka w oznaczeniu wystąpienia wpływa na porządek, lecz nie zmienia zbioru typów. Zapis „nierozstrzygnięte przypisanie” jest dopuszczalnym, pełnoprawnym wynikiem analizy, a nie jej niepowodzeniem.

## 🧩 Stacja 4. Rozkład pozycji mimo tej samej sumy

Dwie serie sztucznie przygotowanych tabel zawierają cztery wiersze z pięcioma ponumerowanymi miejscami. Symbol + oznacza zgodny wpis z wzorcem, − niezgodny wpis, nie ma pustych pól. Nie wiadomo, czy niezgodność dotyczy zamiany, dodatkowego symbolu czy innego rodzaju wpisu — danych o tożsamości nie podano.

| Wiersz | A: 1–5 | B: 1–5 |
|---|---|---|
| 1 | + + − − + | + − + − + |
| 2 | + − − + + | − + + + − |
| 3 | + − − − + | + + − − − |
| 4 | − + − + + | − − + + + |

1. Policz zgodne miejsca w każdym wierszu w obu seriach, a następnie sumę.
2. Zsumuj znaki + według kolumn osobno dla A i B. Narysuj dwa wykresy słupkowe z czterema możliwymi zgodnymi wpisami w każdej kolumnie.
3. Opisz różnicę układu kolumn. Nie interpretuj jej jako efektu psychologicznego: liczby zbudowano umownie.
4. Co możemy wyliczyć z tych tablic, a czego nie (E i P)? Wskaż minimalne brakujące dane: identyfikatory symboli i ich porządek w każdym wierszu.

Jeśli dwa rozkłady mają taką samą sumę, można nadal badać, gdzie powstały różnice. Obliczenie liczby poprawnych pozycji nie informuje, czy niezgodność wynika z przesunięcia symbolu, zamiany dwóch symboli, czy zupełnie innego wpisu. Nie dodawaj wartości kolumn z obu serii, jeśli zadanie polega na ich porównaniu. Nie twórz uśrednionego wyniku osobowego.

## 🧩 Stacja 5. Raport z granicami

Otrzymujesz kartę Z z wzorcem R S T U V, zwartym zapisem R T S V i notatką „brak informacji o indeksach pełnych”. Autor fikcyjnego podsumowania pisze: „cztery symbole są prawidłowe, więc uzyskano cztery prawidłowe miejsca; kolejność jest bardzo dobra, co wyjaśnia przyczynę błędów”. Zadanie polega na oddzieleniu rachunku od dopisanej interpretacji.

1. Policz E i P dla tej karty. Pary obejmujące U nie są porównywalne.
2. Wskaż oba błędy pierwszego zdania: zgodność symboli nie dowodzi zgodności miejsc, a brak indeksów uniemożliwia obliczenie M.
3. Popraw drugie zdanie, podając liczbę zgodnych i odwróconych par oraz ich zakres bez wartościującego określenia.
4. Napisz końcowy raport w dwóch zdaniach, zawierający wyniki oraz informację, czego nie można ustalić. Dodaj wyraźne stwierdzenie, że fikcyjna karta nie pozwala określić przyczyny ani stanu pamięci osoby.

## 🔗 Źródła i materiały uzupełniające

1. Guitard D., Saint-Aubin J., Cowan N., [Asymmetrical Interference between Item and Order Information in Short-Term Memory](https://pmc.ncbi.nlm.nih.gov/articles/PMC7963515/), 2020/2021, EN, publikacja badawcza; rozróżnienie informacji o tożsamości i porządku.
2. Murdock B. B., [The serial position effect of free recall](https://doi.org/10.1037/h0045106), 1962, EN, artykuł badawczy; rekord DOI i metadane. Nie kopiowano materiału eksperymentalnego.
3. Concordia University, [Memory Models and Systems](https://opentextbooks.concordia.ca/psyc205/chapter/memory-models-and-systems/), EN, publiczny podręcznik; dodatkowy kontekst terminologii.

| Multimedia | Język, wydawca, data | Wartość i ograniczenie |
|---|---|---|
| [Retrieval: Free recall, cued recall, and recognition](https://www.khanacademy.org/v/retrieval-free-recall-cued-recall-and-recognition) | EN, Khan Academy, data niepotwierdzona | Pojęcia odtwarzania i rozpoznawania; strona wskazuje CC BY-NC-SA, nie kopiujemy fragmentu |
| [Remembering and Forgetting: Crash Course Psychology #14](https://www.youtube.com/watch?v=HVWbrNls-Kw) | EN, CrashCourse, 2014 | Popularyzacja wprowadzająca, nie dowód kliniczny |
| [Cognitive Psychology – Long Term Memory Pt1 – Serial Position](https://www.youtube.com/watch?v=sJ17-X6n5wI) | EN, wykład kursowy, około 2023 | Metadane wskazują temat pozycji seryjnej; nie potwierdzono autora i licencji, link pomocniczy |

Adresy i opisy sprawdzono 26.12.2026; nagrań nie odtwarzano, napisów i licencji nie potwierdzono. Nie znaleziono trafnych innych regionów. Nie wykonuj pokazów eksperymentalnych; ćwiczenie jest kompletne na papierze.

## 🛠️ Materiały towarzyszące

- [Klucz i rubryka samooceny](7_3_praktyka_element_pozycja_porzadek_klucz.md)
- [12 pytań samosprawdzenia](7_3_praktyka_element_pozycja_porzadek_samosprawdzenie.md)
- [Storyboard H5P — nieoperacyjna specyfikacja](7_3_praktyka_element_pozycja_porzadek_storyboard.md)
- [Cztery stany grafiki GIF](7_3_praktyka_element_pozycja_porzadek_etapy.gif); animacja pomocnicza, dostępna także jako tekst w storyboardzie. Nie jest pakietem H5P.
