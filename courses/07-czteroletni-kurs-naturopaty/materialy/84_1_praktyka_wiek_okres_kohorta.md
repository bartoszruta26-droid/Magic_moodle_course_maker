# 84.1 – Trzy osie czasu w gerontologii: wiek, okres i kohorta

🧭 **Samodzielne ćwiczenie formujące, bez oceny formalnej.** Materiał uzupełniający z semestru VII czteroletniego kursu. Nie jest instrukcją badania, oceny zdrowia, terapii ani podstawą decyzji klinicznych. Wszystkie dane i instytucje poniżej wymyślono; nie występują prawdziwe informacje o osobach, nie prowadzimy wywiadów, pomiarów ani obserwacji uczestników. Pracujemy na fikcyjnych kartach archiwum bibliotecznego, aby zrozumieć trzy perspektywy czasu w badaniach nad starzeniem.

## Cel i teoria

Gerontologia bada starzenie w wielu wymiarach, w tym społecznych i demograficznych. Zmiany obserwowane z upływem lat nie muszą wynikać ze zmian indywidualnych. Różne warunki historyczne mogą kształtować doświadczenia pokoleń, a zdarzenie zachodzące w jednym okresie może dotyczyć osób w różnym wieku. Trudność metodologiczna polega na tym, że wiek, okres i kohorta nie są trzema niezależnymi zegarami. Jeśli kodujemy wiek A, moment obserwacji P i moment początkowy kohorty C w tej samej jednostce oraz na zgodnej skali, otrzymujemy tożsamość P = A + C.

W badaniach demograficznych moment początkowy to zwykle rok urodzenia; w prostym modelu zrównujemy początek każdej kohorty z chwilą 0, 1, 2 i tak dalej. Kody A, P, C nie oznaczają tu rzeczywistego wieku człowieka. W naszym archiwum C oznacza chwilę umownego zapisania zestawu kart, A liczbę jednostek czasu od zapisu, P chwilę przeglądu. Możemy zachować matematyczną strukturę problemu, nie przypisując żadnych rezultatów ludziom ani opiece.

| Perspektywa | Co porównujemy? | Co jeszcze się zmienia? |
|---|---|---|
| A – wiek modelowy | Różne A przy tym samym P | Kohorta C |
| P – okres | Różne P przy tym samym A | Kohorta C |
| C – kohorta | Te same C w różnych P | Wiek A |
| Porównanie w pełni kontrolowane | Wymaga identycznych pozostałych osi | W prostym modelu nie da się zmienić tylko jednej osi |

To ostatnie zdanie mówi o zależności algebraicznej, nie o niemożności prowadzenia badań. Badacz może badać hipotezy o zmianach nieliniowych, korzystać z informacji dodatkowej, jawnych założeń modelu i analiz wrażliwości. Nie powinien jednak zakładać, że dowolny program statystyczny odzyska z samej tablicy jedno rozdzielenie wszystkich trzech trendów. Holford, Fosse i Winship oraz inne prace metodologiczne omawiają to ograniczenie; w szczególności [Age-period-cohort analysis with a constant-relative-variation constraint](https://pmc.ncbi.nlm.nih.gov/articles/PMC6922428/) podkreśla, że ograniczenia modelu wpływają na rozwiązanie. Naszym celem nie jest stosowanie konkretnego modelu do danych rzeczywistych, tylko pokazanie, gdzie zaczyna się konieczność jawnego założenia.

## Przykład rozwiązany: skośna linia tej samej kohorty

Wyobraź sobie fikcyjne archiwum, w którym każde pole tabeli zawiera punkty za organizację katalogu kart. Punktacja nie mierzy zdolności człowieka ani jego zdrowia. Na osi x zaznaczamy okres P; na osi y wiek katalogu A. W komórce o współrzędnych A, P wpisujemy C = P − A. Czytając jedną kolumnę, widzimy różne wieki w tym samym okresie; czytając jeden wiersz, widzimy różne okresy dla równego wieku; idąc po przekątnej z jeden w prawo i jeden w górę, zachowujemy tę samą kohortę.

| A\P | 2 | 3 | 4 |
|---|---:|---:|---:|
| 0 | C2 | C3 | C4 |
| 1 | C1 | C2 | C3 |
| 2 | C0 | C1 | C2 |

Zatem C2 występuje trzykrotnie: (A0,P2), (A1,P3), (A2,P4). Jeśli w tych trzech polach wpisano odpowiednio 10, 12 i 14 punktów, wzrost wynosi 2 punkty na jednostkę kroku czasowego. Nie wiemy, czy przyczyną jest zmiana ze względu na A, zmiana ze względu na P lub kombinacja mechanizmów. Wzdłuż tej przekątnej oba wskaźniki przyrastają równocześnie. Zachowano C, ale nie P i A.

Model M1 przypisuje wzrost wyłącznie A: wynik = 10 + 2A. Model M2 przypisuje ten sam wzrost wyłącznie P: wynik = 6 + 2P. Dla tej przekątnej oba dają dokładnie 10, 12 i 14, ponieważ P = 2 + A. Poza przekątną mogą dawać inne wartości. W większej tablicy również można skonstruować modele z trzema współczynnikami, które dają identyczne przewidywania we wszystkich punktach. Zrobimy to w stacji C. Ta właściwość nie jest problemem obliczeniowym; wynika z budowy zmiennych.

[Autorska infografika SVG](84_1_praktyka_wiek_okres_kohorta.svg) przedstawia trzy osie czytania tej samej tablicy i równanie C = P − A. Kolory mają znaczenie pomocnicze; wszystkie pola opisano tekstowo.

```mermaid
flowchart LR
 A["Wiek A"] --> R["P = A + C"]
 C["Kohorta C"] --> R
 R --> P["Okres P"]
 P --> W["Tablica: wiersze, kolumny, przekątne"]
 W --> Z["Wniosek wymaga jawnego założenia"]
```

Alternatywa tekstowa: wiek modelowy i kohorta wyznaczają okres; komórkę tabeli można czytać względem trzech osi. Obliczenie różnicy nie rozstrzyga mechanizmu wpływu.

## 📝 Praca samodzielna: sześć stacji

Potrzebujesz kartki, ołówka oraz powyższej tabeli. Wszystkie potrzebne informacje podano. Dla każdej stacji przygotuj wynik, interpretację oraz jedno ograniczenie. Nie twórz analogii klinicznych. Można odpowiadać tekstem, nie trzeba rysować.

### A. Od dwóch dat do trzeciej osi

Na kartach K1–K6 zapisano następujące dane. Puste pole uzupełnij, jeśli pozostałe dwa wskazania na to pozwalają.

| Karta | A | P | C |
|---|---:|---:|---:|
| K1 | 2 | 5 | ? |
| K2 | ? | 5 | 1 |
| K3 | 3 | ? | 4 |
| K4 | 1 | 4 | 3 |
| K5 | 0 | 6 | 5 |
| K6 | ? | ? | 2 |

W K5 wpisano trzy wartości; sprawdź ich zgodność. Jeśli wynik jest niespójny, nie wybieraj automatycznie, które pole poprawić. Wyjaśnij, dlaczego K6 ma wiele dopuszczalnych uzupełnień, i podaj dwa. Następnie wskaż wszystkie karty o wspólnym C3, których dane są zgodne. Czy występują w tej samej kolumnie? Czy mają jednakowy modelowy wiek? Odpowiedź nie powinna wykorzystywać słowa „lepszy” ani odnosić się do wartości ludzi.

### B. Przekroje tej samej tabeli

W tablicy T zapisano punkty katalogu:

| A\P | 2 | 3 | 4 |
|---|---:|---:|---:|
| 0 | 6 | 9 | 12 |
| 1 | 7 | 10 | 13 |
| 2 | 8 | 11 | 14 |

Porównaj trzy komórki z P3, następnie trzy z A1, a następnie trzy z C2. Dla każdego przebiegu wyznacz zmianę od pierwszej do ostatniej obserwacji. Zapisz, które dwie osie zmieniają się w każdym porównaniu. Nie nazywaj wzrostu wzdłuż C2 skutkiem starzenia; jest to różnica punktów w tym modelu, któremu nie przypisano żadnej przyczyny.

Dodatkowo wykreśl komórkę (A1,P3). Oblicz średnią dwóch dostępnych pól tej przekątnej. Czy średnia staje się obserwacją brakującej komórki? Odpowiedź powinna rozdzielić wartość wyliczoną pod założeniem interpolacji od odczytu. Gdy odzyskano kartę z wynikiem 15, sporządź korektę raportu bez zmiany tożsamości kohorty.

### C. Dwa wyjaśnienia o tych samych przewidywaniach

Model liniowy zapisujemy Y = 6 + aA + pP + cC. Przyjmij M: a=1, p=2, c=0. Następnie N: a=0, p=3, c=−1. Oblicz prognozy dla (A1,P3,C2), (A2,P4,C2) i (A2,P3,C1). Sprawdź, czy są identyczne. Wyprowadź różnicę N−M w postaci sumy trzech składników i użyj tożsamości P=A+C.

Teraz zbuduj trzeci model O przez dodanie 2 do a, odjęcie 2 od p i dodanie 2 do c. Czy zmieniły się wszystkie współczynniki? Czy zmieniła się którakolwiek prognoza? Na koniec opisz, dlaczego sześć dodatkowych wierszy z idealnie zgodnymi kodami A/P/C nie wybierze jednego z tych modeli. Nie chodzi o liczbę pomiarów, lecz o to, że każda zgodna obserwacja spełnia tę samą zależność.

### D. Rozbieżne definicje chwili

Archiwum X zapisuje P w chwili początku okresu, natomiast archiwum Y zapisuje P na końcu, o jedną jednostkę później. Obydwa zapisują A na początku okresu oraz ten sam kod kohorty C. Dla pierwszego raportu X otrzymano (A2,P5,C3). Raport Y opisuje ten sam moment porównania w przyjętym sposobie etykietowania, lecz na karcie widnieje (A2,P6,C3). Wyjaśnij pozorną niezgodność, nie usuwając oryginalnego zapisu.

Na osobnym arkuszu utwórz pola „P w źródle”, „konwencja” i „P przeliczone do początku”. Nie przeliczaj żadnych rzeczywistych dat. Przedstaw tabelę po harmonizacji i sprawdź równanie w obu wierszach. Następnie dodaj raport Z bez podanej konwencji, (A2,P6,C3). Czy masz podstawę automatycznie zastosować przeliczenie Y? Uzasadnij brak rozstrzygnięcia.

### E. Dodatkowe założenie w nagłówku

Dwa fikcyjne zespoły przedstawiają ten sam rozkład Y. Zespół R zakłada zerowy współczynnik kohorty, zespół S – zerowy współczynnik wieku. Na podstawie modeli ze stacji C nazwij, który zespół wybrał M, a który N. Przygotuj dwie wersje nagłówka raportu. Pierwsza ma oddawać to, co opisano w tabeli, np. „Wzdłuż kohorty C2 zmieniają się punkty katalogu”. Druga może opisywać wynik przy jawnie określonym modelu, np. „Przy założeniu ... składniki liniowe przypisano ...”. Odróżnij ten nagłówek od stwierdzenia, że jeden mechanizm został wykazany.

Następnie wyjaśnij, jakie dodatkowe informacje mogłyby uzasadniać wybór założenia w badaniu organizacji archiwum: niezależny zapis zmiany reguły katalogowania, udokumentowana wersja schematu punktowania czy wcześniejsza wiedza o budowie modelu. Żadna z tych informacji nie jest podana w naszym zbiorze. Nie twórz rzeczywistych zaleceń zdrowotnych lub oceny osób na podstawie ich kohort.

### F. Przeniesienie wiedzy: cztery zdania do korekty

Popraw cztery zdania w hipotetycznym materiale edukacyjnym: F1 – „Porównanie osób w jednej chwili dowodzi zmiany u tej samej osoby”; F2 – „Wiek i kohorta są stałe, kiedy okres rośnie”; F3 – „Wystarczy zebranie większej liczby punktów, aby rozdzielić dowolne trendy”; F4 – „Brak obserwacji w komórce oznacza, że jej wartość wynosi zero”. Każde zdanie zastąp informacją opisową i wyjaśnij, jakiego dodatkowego dowodu byłoby potrzeba. Z wiekiem nie wiążemy oczekiwania określonej sprawności, zdolności czy wartości człowieka. Tabela grupowa nie może być zastępczą wiedzą o konkretnej osobie.

Na koniec przygotuj dwuzdaniowy wniosek do notatki z gerontologii: pierwszy o zależności tych trzech osi, drugi o ograniczeniu interpretacji. Użyj danych symbolicznych, nie przywołuj prawdziwych danych demograficznych. Zestaw odpowiedzi porównaj z [osobnym kluczem](84_1_praktyka_wiek_okres_kohorta_klucz.md) i [12 pytaniami samosprawdzenia](84_1_praktyka_wiek_okres_kohorta_samosprawdzenie.gift) z informacją zwrotną. Nie jest to bank oceniania.

## 🎞️ Interakcja

[H5P: mapa wiek–okres–kohorta](../h5p/84_1_praktyka_wiek_okres_kohorta.h5p) zawiera cztery hotspoty, cztery nieruchome etapy i jednorazową animację odkrywania pól oraz dwa pytania kontrolne. Alternatywa tekstowa: A jest wiekiem modelowym, P okresem, C kohortą; P=A+C; wzdłuż jednej kohorty zmieniają się A i P; modele mogą dawać identyczne przewidywania. Nie potwierdzono renderu ani importu Moodle. Bez audio.

## Źródła i materiały medialne

- [Age-period-cohort analysis with a constant-relative-variation constraint](https://pmc.ncbi.nlm.nih.gov/articles/PMC6922428/), artykuł metodyczny 2019, EN; nie stosujemy modelu do rzeczywistych danych.
- [The uses and abuses of an age-period-cohort method](https://pmc.ncbi.nlm.nih.gov/articles/PMC8386917/), artykuł metodyczny, EN.
- California Center for Population Research: [Fosse and Winship – Models of Social Change: Principles and Methods of Age-Period-Cohort Analysis](https://www.youtube.com/watch?v=bCP1LDZE--8), ok. 2021, EN, opis seminarium.
- [Ted Holford PhD: Age-period-cohort modeling (conceptual)](https://www.youtube.com/watch?v=xNOLYGZzIpA), ok. 2022, EN, opis wykładu, dokładny wydawca i data niepotwierdzeni.
- Estadistiqueando: [Lexis Diagram (Part 1)](https://www.youtube.com/watch?v=JVAvJr3_0t0), 18.12.2024, tytuł EN, język mówiony niepotwierdzony.
- Estadistiqueando: [Lexis Diagram (Part 2)](https://www.youtube.com/watch?v=VughvKOkJJM), 20.12.2024, tytuł EN, język mówiony niepotwierdzony.

Sprawdzono publiczne opisy, nie obejrzano nagrań. Licencje filmu i grafiki niepotwierdzone; podano wyłącznie odsyłacze, nie pobierano mediów. Polskojęzyczne, czeskie i inne źródła wideo dopasowane do problemu identyfikacji pozostają do weryfikacji. Własne diagramy są niezależnymi materiałami tego ćwiczenia. Materiał do recenzji dydaktycznej; nie służy do udzielania świadczeń zdrowotnych.
