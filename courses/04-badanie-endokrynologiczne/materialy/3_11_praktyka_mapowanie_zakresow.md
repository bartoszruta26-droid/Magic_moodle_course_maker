# 3.11 — Słownik dokumentacji: pojęcie źródłowe, zakres docelowy i utrata szczegółu

🗂️ **Ćwiczenie formujące nieoceniane**, moduł dokumentacji wyników badania fizykalnego. Uczymy się na przykładzie fikcyjnego katalogu papierowych plansz, nie na dokumentacji medycznej. Nie stosujemy rzeczywistych klasyfikacji klinicznych ani kodów, nie opisujemy osób, objawów czy rozpoznań, nie wykonujemy badania i nie przygotowujemy dokumentacji dla opieki. Wszelkie symbole są stworzone na potrzeby ćwiczenia. Materiał do recenzji dydaktycznej; nie jest instrukcją wdrożenia systemu informatycznego ani dokumentacji medycznej.

## Rozróżnienie między nazwą a zakresem

Słownik kontrolowany porządkuje nazwy i znaczenia. Zapis określonej kategorii z jednej wersji słownika może mieć odpowiednik w innym słowniku, ale nie każdy odpowiednik zachowuje cały sens pierwotnego pojęcia. Podstawowym zadaniem dokumentacyjnym jest odróżnienie nazwy kategorii od tego, jakie obiekty mieści ona w swoim zakresie. Jeżeli w katalogu wystawy A oznacza wyłącznie małe kartonowe trójkąty, a B w drugim katalogu oznacza wszystkie trójkątne plansze, przejście od A do B może być prawidłowym uogólnieniem w celach prezentacji. Nie umożliwia ono automatycznego powrotu do informacji o wielkości. Sama zgodność słowa „trójkąt” nie wystarcza do uznania obu definicji za identyczne.

W oficjalnym przewodniku SNOMED International po mapowaniu zwrócono uwagę na potrzebę określenia celu mapy, zakresu i kierunku dopasowania kategorii. W definicjach HL7 FHIR R4 ConceptMap rozróżnia się między innymi dopasowania równoważne i takie, w których zakres jest szerszy albo węższy. W3C w standardzie SKOS przedstawia osobne własności do wyrażania powiązań pomiędzy słownikami pojęć. Są to przykłady rzeczywistej metodologii dokumentowania znaczeń, nie zestaw kodów potrzebnych w naszym ćwiczeniu. Stosujemy własne symbole E, S, W, P, N, B, które nie są kodami żadnego z tych standardów.

W tym zadaniu relację określamy zawsze ze źródła do celu:

| Symbol | Relacja | Znaczenie w modelu |
|---|---|---|
| E | równoważna | oba zakresy zawierają dokładnie te same obiekty |
| S | cel szerszy | każde źródło należy do celu, ale cel zawiera jeszcze inne obiekty |
| W | cel węższy | cel stanowi właściwą część źródła |
| P | częściowe pokrycie | obie kategorie mają wspólne obiekty, lecz każda także osobne |
| N | rozłączność | podane definicje nie mają wspólnych obiektów |
| B | brak informacji | nie znamy pełnej definicji, relacja nie jest rozstrzygnięta |

Rozróżnienie N i B jest kluczowe. Przy N wiemy, że obiekty są rozłączne, a przy B nie wiemy, czy takie są. Zastąpienie nieznanej relacji przez potwierdzoną rozłączność zmienia stan informacji. Podobnie przejście ze źródła do szerszej kategorii S może być poprawnym opisem uogólnionym, ale nie wolno w drugą stronę dopisywać szczegółu, którego źródło nie zachowało.

## 📝 Przykład rozwiązany: katalog sześciu kart

Mamy sześć fikcyjnych obiektów papierowych a,b,c,d,e,f. Nie reprezentują anatomii ani rzeczywistych obserwacji. Definicje dwóch wersji katalogu są jawne:

| Źródło I | Zakres | Cel II | Zakres |
|---|---|---|---|
| A1 | a,b | B1 | a,b,c |
| A2 | c | B2 | a,b |
| A3 | d,e | B3 | b,d |
| A4 | f | B4 | f |

A1→B2 ma relację E, ponieważ obie definicje obejmują a i b. A1→B1 ma relację S, gdyż B1 obejmuje również c. Odwrócenie porządku daje B1→A1 relację W: nie każde B1 to A1. Dla A1→B3 istnieje jeden wspólny obiekt b, lecz A1 ma dodatkowo a, a B3 dodatkowo d; relacja P. A4→B3 ma relację N, zaś A4→B4 relację E. Jeżeli katalog nie zawiera definicji B5, dla A1→B5 wybieramy B, nie N. Nie wiemy, czy B5 pokrywa się z A1, czy też jest całkiem odrębna.

Wyobraź sobie sześć kart o identyfikatorach K1–K6, po jednej na każdy obiekt a–f. W słowniku I mamy dwie karty A1, jedną A2, dwie A3 i jedną A4. Jeżeli raport uproszczony przypisuje A1 i A2 do B1, otrzymujemy trzy karty B1. Stara etykieta A1 nie jest już odczytywalna z samego B1. Nie wiadomo, czy pojedyncza karta B1 pochodziła z A1, czy A2, chyba że zachowano osobne pole źródłowe. Znamy jedynie całkowitą liczebność B1. Zapis źródłowy A2→B1 nie jest równoważny, choć każdy c należy do B1. Katalog może więc służyć prezentacji całości bez zachowania pełnej rozdzielczości wcześniejszego opisu.

Z drugiej strony próba przypisania A1 do B3 bez dodatkowej informacji o konkretnym obiekcie nie jest w pełni uzasadniona: A1 obejmuje a i b, a tylko b należy do B3. Częściowe pokrycie nie gwarantuje prawidłowości przypisania każdej karty. Różne cele mogą uzasadniać różne mapy, lecz osoba czytająca musi znać ich przeznaczenie, wersję, kierunek oraz zakres.

```mermaid
flowchart TD
 A["🗂️ Definicja źródłowa A1: a,b"] --> E["E: B2 a,b"]
 A --> S["S: B1 a,b,c"]
 A --> P["P: B3 b,d"]
 A --> B["B: nieznana definicja B5"]
 S --> R["Raport uproszczony"]
 R --> K["Zachowaj osobny zapis źródłowy"]
```

Alternatywa: źródło A1 ma zakres a,b; B2 jest równoważne, B1 je zawiera i dodaje c, B3 tylko częściowo się pokrywa, zakres B5 jest nieznany. Przy uogólnieniu zachowanie osobnego pola źródłowego pozwala odróżnić zapis oryginalny od wtórnej etykiety.

## 🔎 Stacje A–F

Przygotuj kartkę z sześcioma obiektami. Rozwiązuj zadania przy użyciu tabel lub odręcznych opisów. Nie wolno zastępować papierowych kodów rzeczywistymi kodami medycznymi. Przy każdej stacji na końcu dopisz, czy możliwy jest pełny powrót do źródła oraz dlaczego.

### A. Macierz relacji

Przepisz cztery definicje A1–A4 i B1–B4 z przykładu rozwiąznego. Wypełnij cztery wiersze po cztery symbole E/S/W/P/N/B. Pod macierzą wypisz każde dopasowanie równoważne. Wyjaśnij na dwóch konkretnych komórkach, dlaczego relacja S w kierunku źródło→cel zmienia się na W po odwróceniu kierunku. Sprawdź również, czy macierz ma być symetryczna. Pamiętaj, że wiersz i kolumna pochodzą z różnych katalogów i mają własne zakresy, nawet jeśli ich końcowy numer jest jednakowy. Nie nadawaj znaczenia samemu podobieństwu etykiet. Wskaż jedną parę całkowicie rozłączną i jedną o częściowym pokryciu. Jeżeli w macierzy pojawi się symbol B, sprawdź, czy rzeczywiście brakuje którejkolwiek definicji, czy pomyliłeś brak wspólnego obiektu z brakiem wiedzy.

### B. Złączenie kategorii w raporcie

W fikcyjnym dziesięciokartowym katalogu R mamy A1 pięć razy, A2 trzy razy, A3 raz i A4 raz. Drugi katalog C ma C1=a,b,c, C2=d,e i C3=f. Zbuduj tabelę przejścia ze źródła do celu i oblicz trzy liczebności raportu C. Dla C1 wypisz wszystkie pary całkowitych liczb nieujemnych, których suma daje jego liczebność. Ustal, czy z samego raportu C można odtworzyć pierwotną liczbę A1 i A2. Powtórz ćwiczenie dla C2 i C3: czy wszystkie kategorie jednakowo tracą informacje? Zapisz krótki podpis raportu bez obietnicy, że każda jego wartość reprezentuje dokładnie tę samą kategorię co wcześniej. Zaproponuj dwa dodatkowe pola, które pozwoliłyby zachować informację o źródłowym przypisaniu bez zgadywania. Są to pola umownej karty wystawy, nie schemat rzeczywistego formularza.

### C. Rozdzielenie z brakiem danych

Nowa wersja D rozdziela A1 na D1=a i D2=b. Karty K7 i K8 zachowały jedynie etykietę A1, nie mają opisu konkretnego obiektu. K9 ma A1 oraz potwierdzony opis a. K10 ma A1 oraz potwierdzony opis b. Policz, ile przypisań D1 i D2 można rozstrzygnąć bez dodatkowych informacji. Wymień możliwe całkowite liczebności D1 i D2 po ewentualnym uzupełnieniu K7 i K8. Ustal, czy wariant D1=4 i D2=0 jest zgodny ze wszystkimi danymi. Jeżeli redaktor proponuje rozdzielenie nierozpoznanych kart po jednej do każdej kategorii, czy jest to potwierdzone odtworzenie danych, czy jedynie jedna z możliwości? Przygotuj tabelę czterech kart z oznaczeniem „rozstrzygnięte” oraz „nierozstrzygnięte” i nie opisuj niewiadomych jako błędów autora.

### D. Częściowe pokrycie i dopisek

Katalog E zawiera E1=a,d,e oraz E2=b,c,f. Każda z sześciu kart ma jeden konkretny obiekt. Dla A1, A2, A3, A4 zapisz relacje do E1 i E2, a potem przypisz znane obiekty a–f do E1/E2. Czy informacja, że jedną kartę oznaczono A1, zawsze pozwala wybrać E1? Uzasadnij. Wymyśl papierową kartę opisaną A1, na której osobne pole stwierdza „obiekt b”. Czy wtedy rozstrzygnięcie jest możliwe? W tabeli rozdziel trzy elementy: informację źródłową, definicję celu oraz osobny dodatkowy opis. Nie traktuj częściowego dopasowania jako deklaracji tożsamości kategorii. Napisz, dlaczego słownik i dodatkowy opis pełnią odmienne funkcje, choć oba mogą być potrzebne dla jednego przypisania.

### E. Dwie kolejne wersje

Mamy mapę A1→B1 z relacją S i B1→F1 ze zbiorem F1=a,b,c,d. Określ relację pomiędzy A1 i F1. Teraz rozważ inną mapę: A1→B3 o częściowym pokryciu, B3→F2=a,d o częściowym pokryciu. Sprawdź relację bezpośrednio z A1 do F2. Następnie zastąp F2 przez F3=d,e i oblicz relację A1→F3. Uzasadnij, dlaczego z dwóch częściowych dopasowań nie wynika jedna określona relacja między początkiem i końcem. W odmiennym przykładzie F4=a,b,d pokrywa B3 w całości; sprawdź, jaka jest relacja do A1. Zwróć uwagę, że każdą relację wyznaczasz z jawnych definicji. Nie proponuj mechanizmów automatycznego przetwarzania dokumentacji.

### F. Raport i poprawka podpisu

Autor plakatu zachował jedynie liczebności 8,1,1 w kategoriach C1–C3 z zadania B, a następnie podpisał „Odtworzono szczegółowy katalog I”. Sprawdź, co istotnie odtworzono, a czego nie. Zaproponuj podpis, który wskazuje cel raportu, wersję słownika i ograniczenie szczegółu. Dopisz osobny przykład zapisu brakującej definicji D5, której nie wolno zastępować przypadkowym dopasowaniem. Wymyśl dwie różne liczebności A1 i A2, które prowadzą do tego samego C1=8, i zachowaj A3 i A4. Wyjaśnij, dlaczego błędny podpis nie dowodzi, że podane liczby są arytmetycznie niepoprawne. Oddziel korektę opisu od korekty liczb. W zakończeniu opisz dwa pytania, które warto zadać autorowi fikcyjnego plakatu: o zachowanie źródła i o wersje definicji, nie o rzeczywiste dane osobowe.

## 🎨 Wizualne materiały i źródła

[Autorski SVG](3_11_praktyka_mapowanie_zakresow.svg) zawiera mapę czterech relacji ze źródłowej A1; [H5P](../h5p/3_11_praktyka_mapowanie_zakresow.h5p) przewiduje cztery punkty informacyjne, cztery fazy, pojedynczą animację GIF oraz pytania z feedbackiem. Pełny dostępny zamiennik bez animacji stanowi tabela przykładu i opis E/S/W/P/N/B. [Klucz](3_11_praktyka_mapowanie_zakresow_klucz.md), [12 pytań samosprawdzenia](3_11_praktyka_mapowanie_zakresow_samosprawdzenie.gift) stanowią odrębne zasoby, bez oceny. Pakiet weryfikowany statycznie, nie zaimportowano do Moodle.

Źródła pierwotne: [SNOMED International Mapping Guide – Introduction](https://docs.snomed.org/snomed-ct-practical-guides/snomed-ct-mapping-guide/introduction/1-introduction), [Mapping Rules](https://docs.snomed.org/snomed-ct-practical-guides/snomed-ct-mapping-guide/developing-use-case-and-requirements/5.3.2-mapping-rules), [HL7 FHIR R4 ConceptMap Definitions](https://www.hl7.org/fhir/R4/conceptmap-definitions.html), [W3C SKOS Reference](https://www.w3.org/TR/2009/REC-skos-reference-20090818/). Korzystamy z ogólnych pojęć zakresu i kierunku, nie z rzeczywistych kodów.

Metadane publicznych filmów sprawdzone 27.12.2026 (tytuły i opis EN, nie odtwarzano materiałów ani nie potwierdzono licencji do powielenia):
1. SNOMED International, [TUTORIAL: Get Started with Mapping – Linking SNOMED CT to other code systems](https://www.youtube.com/watch?v=EezXs7o0jaQ), ok. rok przed sprawdzeniem, dokładna data niepotwierdzona. Pytanie: dlaczego określa się źródło, cel i zakres?
2. SNOMED International, Kylynn Loi, [Snap-2-SNOMED – Developing a simple mapping tool for the SNOMED community](https://www.youtube.com/watch?v=8dzTdJl5UQ0), temat 202106, publikacja ok. pięć lat przed sprawdzeniem; dokładna data niepotwierdzona. Pytanie: jak odróżniać narzędzie od metodologii?
3. [Terminology Services on FHIR](https://www.youtube.com/watch?v=3ursz6nyDh4), ok. osiem lat przed sprawdzeniem, dokładny autor i data niepotwierdzone, tytuł/opis EN. Pytanie: czym różni się zbiór kategorii od mapy pomiędzy zbiorami?

Są to wyłącznie odsyłacze do kontekstu terminologicznego, nie instrukcje stosowania rzeczywistej dokumentacji. Nie znaleziono sprawdzonych odpowiedników PL/CZ/SK/RU/ZH/JA o wystarczających metadanych. Wszystkie grafiki pakietu są oryginalne.
