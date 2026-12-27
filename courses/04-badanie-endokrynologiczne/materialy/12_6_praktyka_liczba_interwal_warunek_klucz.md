# 12.6. Klucz samodzielny — liczba zdarzeń i odstęp czasu

Materiał nieoceniany, formujący, bez progu. Rozwiązania dotyczą wyłącznie jawnych fikcyjnych reguł dokumentacji symboli. Nie są poradą o zachowaniu, zdrowiu ani technikach zmiany zachowania.

## 🔑 Stacja 1

| Katalog | Wielkość warunkująca | Stały/zmienny | Model |
|---|---|---|---|
| B1 | trzy E | stały | R-S |
| B2 | lista 1, 3, 2 E | zmienny | R-Z |
| B3 | cztery jednostki t | stały | I-S |
| B4 | lista 2, 5, 1 jednostek t | zmienny | I-Z |
| B5 | nie podano | nie ustalono | nie ustalono |

W B1 i B2 warunek nie mówi, w jakich chwilach E wpisano. W B3 i B4 upływ czasu jest konieczny, ale sam w sobie nie jest wystarczający do przypisania ★: wymagany jest jeszcze odpowiedni wpis E. B5 zawiera jedynie rezultat, bez reguły i danych wejściowych. Możemy skonstruować dwa formalne katalogi dające taki sam rezultat: niech sześć E występuje w kolejnych chwilach 1–6. R-S o liczbie 2 daje ★ przy E2, E4, E6 w chwilach 2, 4, 6. I-S o odstępie 2 daje te same miejsca. Odstęp czasu i odstęp pozycji pokrywają się w tym szczególnym katalogu, ale nie są pojęciowo identyczne.

Nie wolno na tej podstawie ogłaszać, że wszystkie reguły liczby zdarzeń i czasu są równoważne. Tabela zawiera tylko pewien skończony układ. Istnieje wiele możliwych katalogów, w których E nie występują w każdym kroku czasu. Oddziel też zapis „nie ma danych o regule” od „wiadomo, że reguły nie było”. Pierwsze zdanie dotyczy informacji w dokumentacji; drugie wykracza poza to, co podano.

## 🔑 Stacja 2

R-S o liczbie 2: E2, E4, E6, E8, w chwilach 2, 5, 8, 12. Łącznie cztery ★. I-S o interwale 3 pierwszą dostępność ma przy t = 3; E3 przypada w chwili 4, więc dopiero tam przypisujemy ★. Od tej chwili następny warunek czasu zachodzi po trzech jednostkach, czyli przy 7. Najbliższym dostępnym E jest E6 w chwili 8. Kolejny interwał od 8 daje dostępność przy 11 i faktyczny zapis przy E8, czyli 12. Otrzymaliśmy trzy ★.

| I-S | Pierwszy zapis | Drugi zapis | Trzeci zapis |
|---|---:|---:|---:|
| chwila dostępności | 3 | 7 | 11 |
| chwila ★ | 4 | 8 | 12 |
| odległość od ostatniego ★ lub początku | 4 | 4 | 4 |

Wydruk nie ma E przy 3, 7 ani 11, więc w tych chwilach spełniony jest warunek czasu, ale nie warunek wspólnego wpisu. Każdy wymagany odstęp jest równy 3. Każdy faktyczny odstęp wynosi tutaj 4. To dobra ilustracja rozróżnienia, mimo że wszystkie odstępy faktyczne również są stałe. W innym katalogu mogą się różnić. Po ostatnim ★ przy 12 następna formalna dostępność w I-S przypadłaby przy 15, ale nie podano wpisów E po 12. Zatem nie wolno dopisać faktycznego symbolu ani stwierdzić, że nigdy później go nie będzie.

## 🔑 Stacja 3

Średnia wszystkich trzech list wynosi 3, sumy 12. Cztery wartości warunku wystarczą do czterech ★ w zamkniętym katalogu D. Ich pozycje są jednak różne.

| Lista | Pozycje ★ | Liczba już zapisanych po E6 |
|---|---|---:|
| D1 | 3, 6, 9, 12 | 2 |
| D2 | 1, 6, 8, 12 | 2 |
| D3 | 4, 6, 11, 12 | 2 |

Wszystkie trzy listy mają tutaj dwie ★ przy końcu pozycji 6, choć pierwsza chwila zapisu różni się. Na przykład po E2 D2 ma jeden symbol, natomiast D1 i D3 nie mają jeszcze żadnego. Po E9 D1 i D2 mają po trzy, D3 dwa. Pokaż konkretny krok dla kontrprzykładu, nie ograniczaj się do ogólnego zdania „kolejność ma znaczenie”. Średnia nie przenosi informacji o miejscu wystąpienia poszczególnych wartości.

Dla regularnego E w każdej chwili od 1 do 12 reguła I-Z o interwałach 1, 5, 2, 4 daje chwile 1, 6, 8, 12, identyczne z D2. Po usunięciu E w chwili 5 pozostałe E tworzą ciąg 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12. Reguła R-Z przy tych samych liczbach zapisze ★ na pozycjach kolejno 1, 6, 8, czyli w chwilach 1, 7, 9. Czwarty zapis wymaga dwunastego E, którego w wydruku nie ma. Natomiast I-Z nadal zapisuje w chwilach 1, 6, 8, 12, bo wszystkie chwile wymagane przez tę regułę mają wpis E. Nie powstał nowy model psychologiczny, jedynie rozdzieliły się dwie formalne własności wcześniej nakładające się w regularnym katalogu.

## 🔑 Stacja 4

W F symbole ★ przy E2, E4, E6 odpowiadają chwilom 3, 6, 9. R-S o liczbie 2 jest zgodne z dokumentacją. I-S o wymaganym odstępie 3 również: dostępności 3, 6, 9 zbiegają się z faktycznymi wpisami. Sama zgodność z jednym wydrukiem nie identyfikuje modelu. Drugi wydruk Fbis zawiera E w każdej chwili od 1 do 9. R-S o liczbie 2 dawałoby chwile 2, 4, 6, 8, nie zaś 3, 6, 9. I-S o odstępie 3 nadal odpowiada widocznym symbolom.

Jeżeli założymy dokładnie te dwie alternatywy i brak zmiany reguły, z nich pozostaje tylko I-S. To nie jest twierdzenie o wykluczeniu wszelkich innych możliwych reguł. Również wariant, w którym specyfikacja zmieniłaby się między katalogami, wymagałby odrębnej dokumentacji. W raporcie należy podać jawnie założenie stałości reguły, zbiór rozpatrywanych alternatyw i dane, na podstawie których jedną z nich odrzucono. Nie trzeba przypisywać tej zgodności żadnemu rzeczywistemu procesowi.

## 🔑 Stacja 5

W I-S pierwsza dostępność 3 daje zapis przy 4. Kolejne dostępności przy 7, 11, 16, 19 prowadzą do zapisów w chwilach 8, 13, 16, 20. Po ostatnim zapisano by formalną dostępność przy 23, lecz nie mamy następnych E. Otrzymano pięć ★.

| I-S | wymagane | rzeczywiste od początku/ostatniego ★ |
|---|---:|---:|
| 4 | 3 | 4 |
| 8 | 3 | 4 |
| 13 | 3 | 5 |
| 16 | 3 | 3 |
| 20 | 3 | 4 |

Faktyczna średnia odstępów wynosi 20/5 = 4, pomimo niezmiennego warunku długości 3. W I-Z pierwszy wymagany odstęp 1 daje znak przy 2, drugi odstęp 5 prowadzi do dostępności przy 7 i znaku przy 8. Następny odstęp 2 daje dostępność przy 10 i znak przy 13. Ostatni odstęp 4 daje dostępność przy 17, znak przy 20. Lista warunków została wyczerpana i nie definiuje kolejnej wartości.

| I-Z | wymagane | rzeczywiste |
|---|---:|---:|
| 2 | 1 | 2 |
| 8 | 5 | 6 |
| 13 | 2 | 5 |
| 20 | 4 | 7 |

Średnia warunków to 12/4 = 3, faktyczna 20/4 = 5. Różnicę wytwarza układ położenia E w gotowym wydruku; jest to wyłącznie własność modelu. Oba zestawy opisują różne wielkości. Możemy porównać liczbę i miejsca zapisów, ale nie przypisujemy im wartości ani skuteczności. W danych nie ma żadnego zachowania, reakcji ani celu oddziaływania.

## 🧭 Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawna klasyfikacja czterech reguł w B oraz wstrzymanie wniosku dla B5.
- **2 pkt:** poprawne pozycje i chwile R-S i I-S w C.
- **2 pkt:** oddzielenie dostępności od faktycznego zapisu oraz wyjaśnienie końca wydruku.
- **2 pkt:** poprawne średnie, kolejność i kontrprzykład D/E po usunięciu jednego E.
- **2 pkt:** rozpoznanie dwu zgodnych modeli w F i ograniczenie wniosku po Fbis do jawnych założeń.
- **2 pkt:** obliczenie obydwu ścieżek G, odrębne średnie oraz raport bez twierdzenia o skuteczności.

Nie traktuj punktów jako oceny człowieka, wyniku egzaminu, normy ani kryterium klinicznego. Są wyłącznie informacją, do których elementów samodzielnego rozwiązania warto wrócić. [12 pytań samosprawdzenia](12_6_praktyka_liczba_interwal_warunek.gift) ma odrębne uzasadnienia, a [H5P](../h5p/12_6_praktyka_liczba_interwal_warunek.h5p) powtarza cztery fazy z tekstową alternatywą. Zakończ jednym zdaniem o różnicy między opisem struktury zapisów i wnioskiem o zjawisku, którego w ogóle nie mierzono.
