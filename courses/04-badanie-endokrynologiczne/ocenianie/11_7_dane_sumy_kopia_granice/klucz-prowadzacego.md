# 11.7 | 🔑 Klucz i rubryka: kontrola zgodności papierowego przekazu

Klucz dotyczy wyłącznie fikcyjnej kartoteki zakładek, nie danych pacjentów, systemów telemedycznych ani oceny bezpieczeństwa technicznego. Nie zawiera instrukcji klinicznych ani zaleceń wdrożeniowych. Do samodzielnego przeanalizowania po zakończeniu zadania.

## A. Zgodność różnych relacji

Źródło (1,3,5) ma S=9 i W=1+6+15=22.

| Kopia | S | W | S zgodne | W zgodne | Trójka zgodna |
|---|---:|---:|---|---|---|
| A1 | 9 | 22 | tak | tak | tak |
| A2 | 9 | 20 | tak | nie | nie |
| A3 | 10 | 24 | nie | nie | nie |
| A4 | 9 | 22 | tak | tak | nie |
| A5 | 8 | 19 | nie | nie | nie |

A2 pokazuje ograniczenie S, ponieważ zamiana liczb między dwoma miejscami jej nie zmienia. A4 pokazuje, że poprawność obu wartości kontrolnych nie gwarantuje identyczności pełnej trójki. W przypadku A1 wiemy o pełnej zgodności tylko dlatego, że mamy także oryginalne pola i możemy je porównać. Czytelnik widzący wyłącznie S=9, W=22 może ograniczyć zbiór możliwych trójek, ale nie może stwierdzić, która z nich rzeczywiście była zapisana. Poprawiona wypowiedź: „Obie sprawdzane relacje są zgodne; wierność wszystkich pól wymaga odrębnego dowodu”.

Zgodność matematyczna nie potwierdza prawdziwości pierwotnego zliczenia zakładek. Nawet przy bezbłędnym kopiowaniu autor mógł pomylić liczbę zakładek. To oddzielny poziom informacji, którego nie sprawdzają równania. Rozróżnienie trzech kolumn ma tu wartość dydaktyczną: pokazuje, które twierdzenie jest o sprawdzonej relacji, a które o dokładnym porównaniu całej karty.

## B. Jedno brakujące pole

B1: b=11−2−5=4, W=2+8+15=25. B2: a=9−3−2=4, W=4+6+6=16. B3: c=8−4−1=3, W=4+2+9=15. Wszystkie trzy równania są zgodne przy określonych w zadaniu przesłankach.

B4: z S=9 mamy b=4. Z W=25 mamy 1+2b+12=25, więc b=6. Dwie wartości są niezgodne. Nie ma jednej trójki spełniającej jednocześnie oba równania przy zachowaniu a=1 i c=4. Należy utrzymać status nierozstrzygnięcia i zapisać ten konflikt. W szczególności można sprawdzić w modelu, czy wszystkie pola należą do tej samej wersji, czy pierwotne kontrolne wartości zapisano poprawnie lub czy przepisano a i c bez zmian. Sama rozbieżność nie rozstrzyga, który wpis jest błędny.

Dla B1 proponowane etykiety: V1 a=2 (odczytane), b=? (brak odczytu), c=5 (odczytane), S i W zachowane. V2 b=4 (wyliczone z założenia S=11), sprawdzenie W=25 zgodne. W V1 nie wpisujemy retroaktywnie b=4 jako odczytu, ponieważ ta wartość nie była wówczas znana z karty. Uczeń może wybrać B2 lub B3, pod warunkiem zachowania analogicznego rozróżnienia.

## C. Wszystkie możliwości

Od W odejmij dwukrotność S: W−2S = (a+2b+3c)−2(a+b+c)=c−a. Dla S=9 i W=18 dostajemy c=a. Następnie b=9−2a. Wszystkie wartości pozostają w regule gry (od 0 do 9) dla a=0,1,2,3,4.

| a | b | c |
|---:|---:|---:|
| 0 | 9 | 0 |
| 1 | 7 | 1 |
| 2 | 5 | 2 |
| 3 | 3 | 3 |
| 4 | 1 | 4 |

Pięć możliwości, każdy wiersz to inny fikcyjny rozkład zakładek w trzech pudełkach. Jeśli b=3, pozostaje (3,3,3). Jeśli b=4, nie ma rozwiązania, ponieważ 9−2a przy całkowitym a jest nieparzyste. Jeśli wiadomo jedynie a>2, pozostają (3,3,3) i (4,1,4). Taka informacja ogranicza możliwości, ale jest słabsza niż dokładne b=3. Nie wybieramy bez dodatkowych danych jednego rozwiązania.

Można sprawdzić kompletność odpowiedzi przez podstawienie wszystkich pięciu trójek do obu równań. Przy a=5 otrzymalibyśmy ujemne b, co nie należy do naszej skończonej gry. Przy a ujemnym wykraczamy poza umowne zasady. Wartości 0–9 są wyłącznie liczbami papierowych obiektów w grze, bez znaczenia klinicznego. Odtworzenie całej trójki jest jednoznaczne tylko po dodaniu dodatkowego niezależnego ograniczenia, które odrzuca wszystkie pozostałe możliwości.

## D. Niezależność i wersja

D1 ma S=6,W=2+2+9=13, zgodne. D2 ma S=7,W=2+4+9=15, zgodne. D3 ma te same dane co D2, lecz S,W z V1. Ponowne obliczenie daje 7,15; wykazujemy niezgodność względem starych pól, nie wniosek o błędzie samych trzech wartości. D4 ma S=7, W=3+2+9=14, zgodne z ponownie obliczonymi wartościami. Nie ma jednak danych identycznych z D2: różni się a i b. Źródło kontrolne D4 jest zależne od tej samej kopii, dlatego nie dostarcza niezależnego dowodu wierności V2.

| Wiersz | Własny rachunek | Porównanie z właściwym źródłem |
|---|---|---|
| D1 | zgodny | źródło V1 |
| D2 | zgodny | źródło V2 |
| D3 | niespójny | dane V2 i kontrola V1 |
| D4 | zgodny | trójka różna od V2 |

W rozstrzygnięciu przyczyny potrzebny jest odrębny zapis wersji ze źródłową trójką i informacją o korekcie w fikcyjnym katalogu. Z samego rachunku można wskazać różnice, nie intencję autora ani moment ich powstania. Zaktualizowanie wersji i przeliczenie sum po świadomej zmianie jest innym zdarzeniem niż przypadkowa zmiana pola podczas kopiowania. Odpowiedź powinna wskazać tę różnicę bez przypisywania komuś winy.

## E. Raport

Pierwsze zdanie obala A2: S=9 pozostaje niezmienione, lecz W zmienia się z 22 na 20. Drugie obala A4: obydwie sumy zgodne, ale dane nieidentyczne. O prawdziwości znaczenia zakładek nie można wnioskować z arytmetyki. Trzecie obala C, pięć rozwiązań spełnia dwa równania. Czwarte obala D4, ponieważ sumy przeliczono z kopii i przez to są zależne od niej, a trójka różni się od V2. Piąte obala B1: brakujące b jest wyliczone przy określonych przesłankach, nie odczytane. Zachowujemy historię wersji i warunek obliczenia.

Przykład własnej pary: (1,2,3) ma S=6,W=14; (2,1,3) ma S=6,W=13. Oba zapisy zawierają tyle samo zakładek, ale w innym rozkładzie. Formularz może mieć pola obiekt/wersja, trzy wartości źródłowe, wartości kontrolne źródła i kopii, wynik testu, dostępność pełnego zapisu oraz ograniczenie wniosku. Przy braku pierwotnej trójki nie wpisujemy „identyczne” jako sprawdzonego faktu. Przy konflikcie nie wskazujemy przyczyny bez podstawy. Raport odróżnia zgodność rachunkową od tożsamości i prawdziwości treści.

## 🎨 Interaktywny materiał

[Rzeczywista treść H5P](../../h5p/11_7_cztery_warstwy_przekazu.h5p) oparta na zweryfikowanym lokalnym wzorcu kursu zawiera cztery punkty odkrywania, cztery fazy nawigacji, opcjonalny krótki jednorazowy GIF i trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy:

1. Dane: papierowa trójka a,b,c z wersją.
2. Sumy: S=a+b+c, W=a+2b+3c.
3. Kopia: sprawdzenie tych samych równań z wartościami źródłowymi.
4. Granice: zgodność relacji nie gwarantuje identyczności, a ponowne przeliczenie kopii nie zastępuje niezależnego źródła.

Każde pytanie można rozwiązać bez grafiki ani animacji. Autorski [SVG](../../assets/11_7_dane_sumy_kopia_granice.svg) ma tekstową alternatywę. Pakiet sprawdzono statycznie; import i render Moodle nie zostały wykonane. Dodatkowy [bank GIFT](../../question-bank/11_7.gift) stanowi odrębne pytania z informacją zwrotną, sprawdzone statycznie, bez importu.

## Rubryka (12 pkt)

- **2 pkt:** poprawna tabela A, rozdzielenie zgodności S, W i trójki.
- **2 pkt:** odtworzenie B1–B3, wykazanie konfliktu B4 i oznaczenie warunkowego wyliczenia.
- **2 pkt:** wszystkie pięć rozwiązań C, dodatkowe ograniczenia i uzasadnienie kompletności.
- **2 pkt:** poprawne ponowne obliczenia D, odróżnienie V1 od V2 i zależności kopii.
- **2 pkt:** pięć korekt E oraz poprawny nowy kontrprzykład.
- **2 pkt:** precyzyjny ograniczony raport, rozdzielający dane, obliczenia, źródło i wersję.

W każdej części 2 punkty za poprawne rozwiązanie i uzasadnienie, 1 za rozwiązanie częściowe lub bez pełnej argumentacji, 0 za brak użytecznej odpowiedzi. Wynik dotyczy tego papierowego zadania, nie kompetencji do świadczenia usług medycznych. Podstawa pojęciowa: [CS Unplugged, Error Detection](https://classic.csunplugged.org/activities/error-detection/) oraz [GS1 Glossary](https://ref.gs1.org/glossary/). Metadane czterech multimediów dostępne w zadaniu uczestnika.
