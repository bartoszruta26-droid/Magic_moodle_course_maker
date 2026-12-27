# 5.5. Klucz prowadzącego: rozkład ortogonalny i pozostałość

## 🧭 Cel oceniania

Klucz dotyczy jedynie rozkładania abstrakcyjnych wektorów na papierze. Oceniane są obliczenia oraz umiejętność wyjaśnienia, kiedy otrzymany zapis stanowi pełną rekonstrukcję, a kiedy tylko część ograniczoną do wybranych wzorców. Nie posługujemy się obrazem, sygnałem, urządzeniem, modelem fizycznym ani rzeczywistymi danymi. Żadne obliczenie nie jest instrukcją MRI, oceny klinicznej ani czynności medycznej. Rubryka nie stanowi formalnej certyfikacji i nie określa uprawnień do pracy z urządzeniami.

W kluczu „ortogonalny” oznacza zerowy iloczyn skalarny w zadanym zwykłym iloczynie skalarnym. Nie oznacza automatycznie zestawu pełnego ani tym bardziej zestawu niezależnego w sensie statystycznym. „Pozostałość” jest wektorem różnicy między wejściem a częścią odtworzoną; nie nazywamy jej szumem, błędem urządzenia, zmianą biologiczną ani artefaktem. To jedynie składnik abstrakcyjnego rozkładu.

### Stacja 1. Sprawdzenie warunku

| Para | Iloczyn wzorców | Kwadrat długości pierwszego | Kwadrat długości drugiego |
|---|---:|---:|---:|
| A | 1·2+2·(−1)=0 | 1+4=5 | 4+1=5 |
| B | 2·1+1·1=3 | 4+1=5 | 1+1=2 |
| C | 0·1+0·(−1)=0 | 0 | 1+1=2 |

Wyłącznie para A spełnia jednocześnie oba warunki: wzorce nie są zerowe i są ortogonalne. W przestrzeni dwuelementowych wektorów dwie takie niezerowe listy rozpinają całą przestrzeń. Para C ma zerowy iloczyn skalarny, ale pierwszy wzorzec nie jest dozwolonym członem bazy. Jego kwadrat długości wynosi zero, więc mianownik współczynnika byłby zerem. Nie można odzyskać niezależnego kierunku, którego wzorzec nie reprezentuje.

Dla pary B wzorce są niezerowe, ale nie są ortogonalne. Jeśli w=αu+βv, to w·u=α(u·u)+β(v·u); drugi składnik nie znika automatycznie. Dzielenie tylko przez u·u daje α plus dodatkowy składnik zależny od β. Nie możemy utożsamić wyniku z α bez dalszych warunków. To wyjaśnienie jest istotniejsze od samego obliczenia trzech iloczynów.

Jeśli uczestnik zauważył, że w parze B kierunki są różne, lecz mimo to chce użyć wzoru ortogonalnego, warto podkreślić różnicę między byciem bazą a byciem bazą ortogonalną. W przestrzeni dwuelementowej para B rzeczywiście jest liniowo niezależna, ponieważ żaden wzorzec nie jest wielokrotnością drugiego. Współczynniki można ustalić przez zwykły układ równań, ale nie według prostej niezależnej formuły ortogonalnej. Oba pojęcia nie są synonimami.

### Stacja 2. Pełna baza o nierównych długościach

u·v=2·0+0·3=0. u·u=4, v·v=9. Wektor w=(8,−6) daje w·u=16 oraz w·v=−18. Zatem α=16/4=4, β=−18/9=−2. Odtworzenie to 4(2,0)+(−2)(0,3) = (8,0)+(0,−6)=(8,−6).

Gdyby ktoś zapisał same liczniki 16 i −18 jako współczynniki, odtworzyłby 16(2,0)−18(0,3)=(32,−54). To inna karta od w. Błąd nie wynika z nieznajomości znaków tylko z pominięcia długości wzorców. Wzorzec u o kwadracie długości 4 zwraca przy iloczynie skalarnym czterokrotność swojego współczynnika w tym rozkładzie. Wzorzec v o kwadracie długości 9 zwraca dziewięciokrotność. Dzielniki przywracają poprawne wartości współczynników.

Gdyby wzorce były wersjami jednostkowymi (1,0) oraz (0,1), odpowiednie współczynniki dla w wynosiłyby 8 oraz −6 i byłyby wówczas równe licznikom. Nie jest to dowód, że można zawsze pominąć mianownik. Ma on wartość 1 tylko w tej szczególnej reprezentacji. W ocenie odpowiedzi sprawdzamy, czy uczestnik potrafi jawnie powiązać mianownik z długością danego wzorca. Nie pytamy o żaden rzeczywisty przelicznik aparatury.

Dodatkowa kontrola ze stacji 2: w·w = 8²+(−6)² = 64+36=100. Kwadraty długości składników αu i βv wynoszą α²(u·u)=16·4=64 oraz β²(v·v)=4·9=36. Ich suma to 100. Współczynniki 4 i −2 nie mają samodzielnie sumy kwadratów równej 100, ponieważ podane wzorce nie są jednostkowe. Z kolei dwa składniki są wzajemnie ortogonalne, dlatego nie pojawia się mieszany składnik ich iloczynu. Jest to dodatkowa kontrola, ale równa długość nie potwierdza równości dwóch wektorów. Na przykład fikcyjne (−8,6) ma taką samą długość do kwadratu jak w, a inną każdą składową. Nie zastępujemy więc odtworzenia konkretnych współrzędnych kontrolą jednej liczby. 

### Stacja 3. Zmiana skali bazy

Dla u=(1,1) oraz v=(1,−1), w=(5,1) mamy iloczyny w·u=6, w·v=4, kwadraty długości po 2. Współczynniki α=3 i β=2. Rekonstrukcja to (3,3)+(2,−2)=(5,1).

Dla U=(2,2)=2u oraz V=(3,−3)=3v otrzymamy w·U=12 oraz w·V=12. U·U=8, V·V=18. Współczynniki wynoszą Α=12/8=3/2, Β=12/18=2/3. Odtworzenie (3/2)(2,2)+(2/3)(3,−3) ponownie daje (3,3)+(2,−2)=(5,1). Zwiększenie długości wzorca wymaga zmniejszenia jego współczynnika tak, aby odpowiadający mu składnik pozostawał taki sam.

Jeżeli U zmienimy na −2u=(-2,−2), iloczyn w·U zmieni wartość z 12 na −12, kwadrat długości pozostanie 8. Współczynnik względem U wyniesie −3/2. Składnik (−3/2)(−2,−2) nadal jest (3,3), a składnik V się nie zmienił. 

Wszystkie trzy zestawy współczynników odtwarzają tę samą listę w. Różnice wynikają z wyboru skali i orientacji wzorców, nie ze zmiany w. Odpowiedź powinna jasno odróżniać współczynnik od składnika. Współczynnik jest liczbą związaną z określonym wzorcem; składnik jest iloczynem tej liczby i wzorca. Przy zmianie wielkości wzorca współczynnik może się zmienić, lecz składnik pozostać dokładnie taki sam. Bez informacji o bazie porównywanie samych etykiet współczynników mogłoby prowadzić do błędnego wniosku, że w uległ zmianie.

### Stacja 4. Niepełna baza w przestrzeni trójelementowej

u·u=v·v=2, u·v=0. w·u=9+3=12, w·v=9−3=6. Współczynniki α=6 oraz β=3. Odtworzona część p=6(1,1,0)+3(1,−1,0)=(9,3,0). Różnica r=w−p=(0,0,−4). Jej iloczyny skalarne z u oraz v wynoszą zero. Mimo to pozostałość nie jest wektorem zerowym. Zgodnie z definicją w=p+r=(9,3,−4).

Inny przykład: w'=(9,3,8). Jego współczynniki względem u i v są także 6 i 3, ale r'=(0,0,8). Można wybrać dowolną trzecią współrzędną. Odzysk dwóch współczynników pozwala odtworzyć pierwsze dwa wpisy źródłowej karty, ale nie trzeci. To wynik świadomie ograniczonej reprezentacji. Nie można zinterpretować trzeciej składowej jako nieważnej na podstawie samego faktu, że nie oddziałuje na obydwa iloczyny.

Przykładowy raport: „Wzorce u i v rozpinają tu zbiór wektorów o trzeciej współrzędnej zerowej. Część p ma dwa pierwsze wpisy równe pierwotnemu w, lecz składnik trzeci wymaga osobnego zapisu r”. W dowolnej innej podprzestrzeni znaczenie współrzędnych mogłoby być inne; nie uogólniamy tej szczególnej sytuacji do wszystkich rzutów.

Rozszerzenie dla prowadzącego: uczeń może zweryfikować, że dla w' część p nie zmienia się, ponieważ w'−w jest prostopadłe do u i v. Nie jest to dowód identyczności kart. To dowód, że przyjęta ograniczona reprezentacja nie odróżnia tego konkretnego rodzaju różnicy.

### Stacja 5. Dwa równania zamiast automatycznej formuły

u=(1,0), v=(1,1) mają iloczyn u·v=1, zatem nie są ortogonalne. Porównując współrzędne w=αu+βv otrzymujemy równania α+β=4 i β=2. Stąd α=2, β=2. Odtworzenie: (2,0)+(2,2)=(4,2).

Jeśli użyć bez sprawdzenia wzoru ortogonalnego, w·u=4 i u·u=1, co dałoby α*=4. w·v=6 i v·v=2, co dałoby β*=3. Rekonstrukcja z tymi nieprawidłowymi współczynnikami: (4,0)+(3,3)=(7,3), nie (4,2). Oba wyniki α*, β* można rozumieć jako współczynniki pojedynczych rzutów na każdy wzorzec oddzielnie. Ich dodanie nie jest jednak dokładnym rozkładem w nieortogonalnej bazie, ponieważ wzorce oddziałują na oba iloczyny skalarne.

W tej parze mamy dwa równania i dwa niewiadome, rozwiązanie jest jednoznaczne. Nieortogonalność nie oznacza, że rozkład jest zawsze niemożliwy. Oznacza, że szczególna uproszczona formuła nie została uzasadniona. Feedback dla ucznia: jeżeli zauważył różnicę pomiędzy (7,3) i (4,2), ale nie potrafi wyjaśnić jej pochodzenia, niech przepisze równanie z iloczynem skalarnym w·u=α(u·u)+β(v·u). Widać, że β pozostaje w pierwszym równaniu. 

Ta stacja celowo nie jest zadaniem o przybliżaniu rzeczywistych sygnałów. Dostarczona lista ma dwa symbole numeryczne i dwa wzorce, a pełne rozwiązanie odzyskujemy algebraicznie. Nie wprowadzamy optymalizacji ani metod programistycznych.

### Stacja 6. Nieznany współczynnik mimo pełnej bazy

Wszystkie trzy iloczyny u·v, u·t, v·t wynoszą zero. Kwadraty długości to 2, 2 i 4. Współczynniki α=5 oraz β=1 pozwalają odtworzyć część p=5(1,1,0)+(1,−1,0)=(6,4,0). Wektor pełny ma postać w=(6,4,2γ); γ pozostaje nieznane. Przykładowe możliwości γ=0 daje (6,4,0), γ=−2 daje (6,4,−4). Obie zgodne z zachowanymi dwoma współczynnikami. Wybór γ=0 bez dodatkowej podstawy jest arbitralnym uzupełnieniem, nie odzyskaniem danych.

Po uzyskaniu informacji w·t=12 dostajemy γ=12/(t·t)=12/4=3, czyli w=(6,4,6). Możemy sprawdzić, że w·t=(6,4,6)·(0,0,2)=12. W pozostałych dwóch kierunkach iloczyny to 10 i 2, więc odpowiednie współczynniki nadal 5 i 1. 

Raport: „Pełna baza została podana, lecz początkowo brakowało jednego współczynnika; możliwe były wszystkie wektory w postaci (6,4,2γ). Dodatkowy iloczyn skalarny wzorca t pozwolił odzyskać γ=3, a zatem pełny w=(6,4,6)”. Nie mylimy pełnego zestawu wzorców z pełnym zestawem informacji o odtwarzanej karcie: baza może być kompletna, a kod współczynników niekompletny. 
   
## ✅ Rubryka 12 punktów

Dla każdej stacji przyznaj 1 punkt za obliczenia i 1 za wyjaśnienie ich znaczenia. Uznaj matematycznie równoważne warianty. Nie określaj progu zaliczenia kwalifikacji ani kompetencji klinicznej.

| Stacja | 1 pkt – rachunek | 1 pkt – wyjaśnienie |
|---|---|---|
| 1 | poprawne iloczyny i długości | niezerowość oraz ortogonalność rozdzielone |
| 2 | poprawne współczynniki i rekonstrukcja | konieczność mianowników |
| 3 | trzy poprawne rozkłady | współczynnik zależy od wzorca, składnik zachowany |
| 4 | p, r i ich weryfikacja | dwie karty z takim samym odczytem |
| 5 | prawidłowe i błędne odtworzenie | dodatkowy składnik przy nieortogonalności |
| 6 | rodzina możliwych w i odzysk po informacji | brak współczynnika nie jest zerem |

W feedbacku wskazuj konkretną relację matematyczną zamiast oceny osoby. Jeżeli liczba współczynnika jest poprawna, ale nie zweryfikowano rekonstrukcji, poproś o dopisanie iloczynów współczynników i wzorców. Jeżeli pozostałość została uznana za zero mimo niezerowych współrzędnych, wróć do stacji 4. Jeśli uczestnik nie odróżnia niekompletnego opisu od niekompletnej bazy, porównaj stacje 4 i 6. Nie przenoś rozwiązania na rzeczywiste obrazy ani jakiekolwiek kliniczne procedury.

[Zadanie i źródła](zadanie-uczestnika.md). Podstawy: [MIT OCW, The Projection Formula](https://live.ocw.mit.edu/courses/res-18-011-algebra-i-student-notes-fall-2021/mit18_701f21_lect26.pdf); multimedia [Khan Academy](https://www.youtube.com/watch?v=7BFx8pt2aTQ), [MatesTodoLoCura](https://www.youtube.com/watch?v=SaovlxC1wiM), [NPTEL IISc](https://www.youtube.com/watch?v=joUxO822okk). Publiczne metadane sprawdzone; odtwarzanie i licencja niepotwierdzone.