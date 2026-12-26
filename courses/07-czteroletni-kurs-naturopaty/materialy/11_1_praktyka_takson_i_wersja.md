# 11.1. Takson, nazwa i wersja słownika — samodzielna praktyka formująca

🔎 Powiązanie programowe: [11.1. Mikrobiologia medyczna i parazytologia](../11_1_mikrobiologia_medyczna_i_parazytologia.md). Celem jest **czytanie opisów klasyfikacji i porównywanie katalogów**, nie identyfikacja organizmów chorobotwórczych ani interpretacja kliniczna. Wszystkie nazwy, identyfikatory, drzewa i rekordy niżej są fikcyjnymi symbolami z papierowego modelu katalogu. Nie przedstawiają rzeczywistych organizmów, próbek, sekwencji genetycznych ani osób. Nie wykonujemy badań, nie pobieramy materiału, nie hodujemy, nie identyfikujemy żadnego drobnoustroju ani nie ustalamy postępowania medycznego. Nie ma możliwości uzyskania kwalifikacji diagnostycznej przez ukończenie tej pracowni.

To ćwiczenie **nieoceniane**, do indywidualnej nauki i powtórki. Materiał nie należy do formalnego banku zaliczeniowego. W osobnym [kluczu z uzasadnieniami](11_1_praktyka_takson_i_wersja_klucz.md) znajdziesz omówienie czterech stacji i rubrykę samooceny, a w [odrębnym samosprawdzeniu GIFT](11_1_praktyka_takson_i_wersja_samosprawdzenie.gift) dwanaście pytań z informacją zwrotną. Wykonaj pierwszą próbę bez klucza. Zamiast zapamiętywać nazwy symboli, staraj się wyjaśnić własnymi słowami zasady przypisania informacji. Czas sugerowany: 90 minut, ale możesz dowolnie podzielić pracę na krótsze fragmenty.

## Pojęcia: etykieta, takson, ranga i obiekt

Klasyfikacja taksonomiczna porządkuje organizmy w jednostki o określonym zakresie, a nazewnictwo opisuje reguły tworzenia i używania nazw. Rozróżnienie jest istotne: zmiana nazwy lub zakresu klasyfikacji nie oznacza sama w sobie pojawienia się nowego obiektu. W systematyce mogą być używane różne rangi, na przykład rodzina, rodzaj i gatunek. Nie każdy węzeł drzewa musi jednak należeć do standardowej rangi. Dwie bazy mogą różnić się preferowaną nazwą lub granicą jednostki. W naszym modelu węzły nazywamy wyłącznie F, G, S i grupy podrzędne. Nie są to skrócone nazwy rzeczywistych organizmów.

Dokumentacja NCBI Taxonomy opisuje taksonomiczne węzły posiadające stabilne identyfikatory, nazwy aktualne i nazwy dodatkowe. Wybrany identyfikator nie zostaje ponownie przydzielony innemu taksonowi, lecz wpisy mogą być usuwane lub scalane. GBIF rozróżnia między innymi nazwę naukową, rangę, jednostkę klasyfikacji oraz relację nazwy synonimicznej do zaakceptowanego taksonu. W praktyce katalogowej różne systemy nie muszą w dokładnie jednakowy sposób przydzielać identyfikatorów nazwom i pojęciom. Dlatego nie wolno przenosić liczby identyfikatorów z jednego słownika do drugiego bez kontekstu. W tym ćwiczeniu nie korzystamy z rzeczywistych rekordów biologicznych. Linki źródłowe służą wyłącznie poznaniu pojęć metadanych i zasad wersjonowania.

Nazwa synonimiczna może odsyłać w danym katalogu do tej samej jednostki co nazwa aktualna. Ten sam ciąg znaków w innym katalogu lub w innej gałęzi może reprezentować odmienną jednostkę. Wówczas sama zgodność brzmienia nie wystarcza do ustalenia tożsamości. W zadaniu symbol N oznacza etykietę nazwy, T identyfikator węzła taksonomicznego, R rangę, V wersję słownika i O identyfikator obiektu opisu. Liczbę etykiet, liczbę węzłów i liczbę opisanych obiektów trzeba liczyć oddzielnie. Możemy mieć cztery etykiety, trzy węzły i dwa obiekty – samo zestawienie tych liczb nie wskazuje błędu.

Ważny jest także poziom rozdzielczości opisu. Informacja „należy do rodziny F” nie daje podstaw do automatycznego przypisania do jednego określonego rodzaju G, nawet gdy w aktualnie widocznym katalogu wymieniono tylko jedną gałąź. Katalog może być niepełny, a zakres wskazanej jednostki szerszy niż poszczególny potomek. W drugą stronę, jeśli dany węzeł gatunku ma udokumentowanego rodzica na poziomie rodzaju i rodziny, można w ramach tej konkretnej wersji drzewa zgrupować go w jednostce nadrzędnej. Nie oznacza to, że dwa opisy tego samego obiektu na różnych poziomach są dwiema niezależnymi obserwacjami.

![Cztery pola: A etykiety i identyfikatory, B drzewo rang, C scalenie lub rozdzielenie w wersjach, D liczba rekordów i obiektów oraz status luki.](11_1_praktyka_takson_i_wersja.svg)

[H5P — Takson, nazwa i wersja](../h5p/11_1_praktyka_takson_i_wersja.h5p) zawiera cztery pola z objaśnieniami, cztery przełączane plansze, oryginalną czteroklatkową animację i trzy pytania z informacją zwrotną. Tekstowy odpowiednik jest w pakiecie oraz w niniejszym materiale. Sprawdzono strukturę pliku oraz zasoby statycznie; nie dokonywano importu ani testów działania w Moodle.

```mermaid
flowchart TD
 A["🔎 Odczytaj nazwę N i identyfikator T"] --> B["🌳 Sprawdź rangę oraz rodzica"]
 B --> C["🔄 Ustal wersję V i relację mapowania"]
 C --> D["📁 Rozdziel obiekt O, opis i kopię"]
 D --> E["📝 Zachowaj nierozstrzygnięte pozycje"]
```

Alternatywa: najpierw ustalamy etykietę oraz identyfikator jednostki. Następnie sprawdzamy rangę i relację do jednostki nadrzędnej, wersję słownika oraz to, czy mapowanie jest jednoznaczne. Liczymy obiekty osobno od opisów i kopii. Nierozstrzygnięte pozycje pozostawiamy jawne.

### Przykład rozwiązany (zacznij tutaj)

W katalogu A v1 istnieją nazwy N1 i N2. Obie odnoszą się do węzła T1, przy czym N1 jest aktualną etykietą, N2 zaś alternatywną etykietą w tej wersji. N3 opisuje T2. Karta obiektu O1 wskazuje nazwę N2 i identyfikator T1; karta O2 wskazuje nazwę N1 i identyfikator T1. W katalogu mamy trzy nazwy oraz dwa węzły. W kartotece dwóch obiektów oba należą zgodnie z deklaracją do T1. Nie mamy trzeciego obiektu tylko dlatego, że istnieje dodatkowa nazwa. Jeśli nowa wersja katalogu zawiera N4 jako etykietę aktualną T1, lecz relacja identyfikatora pozostaje bez zmian, można odtworzyć związek obiektu O1 z nowym wierszem, zachowując jego oryginalny opis N2 i wersję v1. Jeżeli zamiast jawnego związku pojawi się informacja, że dawny T1 został podzielony na T3 i T4, nie wybieramy losowo potomka dla O1. Taki wybór wymagałby danych, których kartoteka nie zawiera. Właśnie dlatego aktualizacja katalogu i ponowna identyfikacja obiektu są odrębnymi działaniami.

---

## Stacja A — nazwy, homonimy i identyfikatory (zadania podstawowe)

W papierowym katalogu A v1 zapisano:

| Wiersz | Etykieta N | Identyfikator T | Status |
|---|---|---|---|
| 1 | N-A | T10 | aktualna |
| 2 | N-B | T10 | alternatywna dla T10 |
| 3 | N-C | T20 | aktualna |
| 4 | N-D | T30 | aktualna |
| 5 | N-A | T40 | alternatywna w innej rodzinie |
| 6 | N-E | brak | nieuzgodniona |

1. Oblicz liczbę wierszy, różnych ciągów znaków N i różnych ustalonych identyfikatorów T. Dlaczego żaden z tych wyników nie jest automatycznie liczbą opisanych obiektów biologicznych?
2. Które dwie nazwy są jawnie powiązane z T10? Wskaż, dlaczego samo zliczenie nazw mogłoby sztucznie zwiększyć liczbę jednostek. 
3. Wyjaśnij, czemu N-A w wierszach 1 i 5 nie może zostać automatycznie sprowadzona do jednego T. Podaj dodatkowe pola, które pomogłyby odróżnić oba wpisy.
4. Redaktor usuwa wiersz 2 jako „duplikat” i pozostawia wyłącznie bieżące nazwy. Zastanów się, jak utrata historycznej etykiety wpływa na odczyt starego opisu, w którym zachowała się tylko N-B. Zaproponuj zachowanie alternatywnego wpisu bez podwójnego liczenia T10.
5. Dla N-E bez T wskaż, czego nie wiadomo, oraz opisz dwie możliwe dalsze klasy ustaleń (zgodna relacja do istniejącego lub nowego odrębnego węzła). Nie wpisuj żadnej z nich jako fakt. 
6. Sporządź metrykę dwóch niejednoznacznych wpisów: etykieta, identyfikator, wersja, zakres i status. Wniosek nie może określać rzeczywistej tożsamości nieopisanego obiektu.

## Stacja B — drzewo rang i zakres wniosku (zadania średnio trudne)

W katalogu X v2 obowiązuje kompletne drzewo papierowych symboli:

| Węzeł | Ranga | Rodzic |
|---|---|---|
| F1 | rodzina | wspólny korzeń |
| F2 | rodzina | wspólny korzeń |
| G1 | rodzaj | F1 |
| G2 | rodzaj | F1 |
| G3 | rodzaj | F2 |
| S1 | gatunek | G1 |
| S2 | gatunek | G1 |
| S3 | gatunek | G2 |
| S4 | gatunek | G3 |

Kartoteka opisuje obiekty: O1:S1, O2:S2, O3:G1, O4:F1, O5:S4, O6:brak. Zakres węzła obejmuje wszystkich potomków w tej wersji.

1. Narysuj drzewo lub sporządź hierarchiczną listę rodziców i dzieci. Wypisz wszystkich udokumentowanych potomków F1 i F2.
2. Dla każdego obiektu ustal najwęższy udokumentowany poziom. Osobno zaznacz, które można przypisać do G1 oraz F1 bez dodawania nowej informacji. 
3. Ile obiektów ma zapis na poziomie gatunku, rodzaju, rodziny lub brak? Podaj liczbę obiektów o znanej rodzinie, nie podwajając tych opisanych na niższej randze.
4. Dodatkowy zapis O1:F1 pochodzi z drugiej karty tego samego obiektu. Czy zwiększa liczbę obiektów o znanej rodzinie? Ile opisów teraz mamy, a ile unikatowych O?
5. Ktoś przekształca O3:G1 do S1, bo S1 jest pierwszym dzieckiem na liście. Wskaż co rzeczywiście wiadomo o O3 i przedstaw drugą zgodną możliwość w modelu. Analogicznie wyjaśnij różnicę między F1 a G2.
6. Wypisz trzy oddzielne metryki kompletności: odsetek kart z dowolnym węzłem, z udokumentowanym poziomem gatunku, oraz z rodziną możliwą do ustalenia z drzewa. Prowadź rozdzielnie poziomy, oznacz O6 jako nieznany.

## Stacja C — aktualizacja słownika i zmiana zakresu (zadania trudniejsze)

Katalog v1 zawiera węzły T1,T2,T3,T4,T5. W katalogu v2 udokumentowano następujące relacje:

| Dawny węzeł | Zapis zmiany w v2 |
|---|---|
| T1 | ta sama jednostka, bieżąca nazwa zmieniona |
| T2 | scalony z T3, bieżący identyfikator T3 |
| T3 | zachowany, przejmuje relację T2 |
| T4 | rozdzielony na dwa nowe węzły T6 i T7 |
| T5 | usunięty, brak udokumentowanego następcy |

W starej kartotece O1:T1, O2:T2, O3:T3, O4:T4, O5:T5, O6:T4. Nie mamy dodatkowych cech obiektów. Relacje pochodzą z fikcyjnego słownika.

1. Dla każdego O utwórz kolumny „oryginał v1”, „możliwy zapis v2” i „status pewności”. Które można mapować jednoznacznie, a które nie?
2. Policz odrębne ustalone węzły w całej kartotece v1 i w jednoznacznie zmapowanej części v2, oraz liczbę obiektów O. Dlaczego zmiana liczby węzłów nie jest dowodem zmiany samych obiektów?
3. Porównaj sytuacje O2 oraz O3 po scaleniu. Czy można traktować je jako jeden obiekt? Wskaż jednostkę, która się scaliła, a jednostkę, której identyfikator zachowujemy oddzielnie.
4. Dla O4 oraz O6 dawne T4 ma dwóch możliwych następców. Wypisz konfiguracje hipotetyczne, w których obydwa trafiają do T6, do różnych jednostek lub obydwa do T7. Dlaczego nie można ustalić faktycznej liczby węzłów przypisanych tym obiektom na podstawie starej kartoteki?
5. T5 jest usunięty bez zadanego następcy. Czy to dowód, że O5 nie istnieje? Sformułuj zapis, który nie myli historii słownika z istnieniem obiektu.
6. Opracuj podsumowanie migracji: liczba jednoznacznych odwzorowań obiektów, liczba wieloznacznych, liczba bez znanego odwzorowania. Zapisz zakres wersji i nie zamieniaj braków na losowe identyfikatory.

## Stacja D — opis, kopia oraz samodzielny audyt zapisów

Otrzymano siedem papierowych wpisów katalogowych. Informacje o obiekcie O oraz numerze opisu pozwalają odróżnić powtórne doręczenie od aktualizacji. Wszystkie rangi odnoszą się do tego samego modelowego drzewa X v2 ze stacji B.

| Wpis | Obiekt | Opis | Węzeł | Uwagi |
|---|---|---|---|---|
| 1 | O1 | r1 | G1 | pierwotny |
| 2 | O2 | r1 | S2 | pierwotny |
| 3 | O1 | r1 | G1 | kopia wpisu 1 |
| 4 | O3 | r1 | F1 | pierwotny |
| 5 | O1 | r2 | S1 | nowy opis |
| 6 | O4 | r1 | brak | pierwotny |
| 7 | O2 | r1 | S2 | kopia wpisu 2 |

1. Policz wpisy, identyfikatory unikatowych obiektów i różne pary O–opis. Który licznik odpowiada na pytanie o liczbę obiektów?
2. W nowej wersji raportu wybierz ostatni opis każdego obiektu zgodnie z numeracją r1,r2. Wypisz cztery pozycje O1–O4 i ich aktualny węzeł, zachowując brak.
3. Dla aktualnego wykazu policz odsetek obiektów z poznaną rodziną i odsetek z poziomem gatunku. Czy można uznać, że różnica między tymi wartościami to liczba obiektów, których opis jest biologicznie błędny?
4. Policz, jaki odsetek wpisów ma rangę gatunku, jeśli użyjesz siedmiu wierszy jako mianownika. Porównaj z odsetkiem unikatowych obiektów w ostatnim opisie na poziomie gatunku. Wyjaśnij, dlaczego mianowniki dają inne odpowiedzi.
5. Przy nowym opisie O3:r2:G2 sprawdź, które liczniki zmienią się i jaka będzie nowa kompletność na poziomie rodziny i rodzaju. Odróżnij nowy opis od zmiany rzeczywistej tożsamości obiektu.
6. Sporządź dwie noty: pierwsza opisuje historię doręczeń i wersji, druga aktualny katalog obiektów. W obu zaznacz brak O4 i nie opisuj go automatycznie jako obiekt nieistniejący.

### Zweryfikowane źródła i multimedia

- [NCBI Taxonomy overview](https://www.ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/taxonomy-processing/taxonomy/), NCBI, USA, EN; dokumentacja struktury węzła, identyfikatora i dodatkowych nazw.
- [NCBI Taxonomy FAQ](https://www.ncbi.nlm.nih.gov/books/NBK54428/), NCBI, USA, EN; zasady stabilności i scalania identyfikatorów.
- [GBIF, Data quality recommendations](https://techdocs.gbif.org/en/data-publishing/data-quality-recommendations), GBIF, międzynarodowe, EN; rozróżnianie rang, nazw, identyfikatorów i relacji.
- 📺 [Funcionamiento del servicio Species Matching de GBIF](https://www.youtube.com/watch?v=sErO3_PMHn4), GBIF Spain, Hiszpania, 20.04.2022, ES.
- 📺 [Global Biodiversity Information Facility (GBIF) walkthrough](https://www.youtube.com/watch?v=Y-VYv4MGSko), Nic Tippery, 07.04.2021, EN.
- 📺 [Taxonomy and scientific names](https://www.youtube.com/watch?v=kZPGOPh-xyk), Khan Academy, USA, EN, publikacja ok. 2026 według metadanych; pomocniczy podstawowy poziom. 

Publiczne strony i ich opisy sprawdzono przy tworzeniu materiału. Nie odtwarzano nagrań, nie potwierdzono indywidualnych licencji i napisów, nie kopiowano grafik, nagrań ani muzyki. Pracownia nie wymaga uruchamiania narzędzi źródłowych, wyszukiwania rzeczywistych organizmów ani oglądania filmu.
