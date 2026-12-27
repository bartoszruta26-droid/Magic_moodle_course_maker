# 5.5 | Największa różnica w rundzie czy różnica największych wartości? 📊

**Samodzielna praktyka formująca bez oceniania**, dotycząca rozumienia uporządkowanych serii opisów w module 5.5. Wyłącznie fikcyjna galeria papierowych plansz, umowne liczby kart i indeksy rund. Nie stosujemy rzeczywistych badań obrazowych, obrazów medycznych, danych klinicznych, ustawień skanowania, produktów kontrastowych ani progów. Nie formułujemy rozpoznań, nie porównujemy pacjentów i nie podejmujemy działań terapeutycznych. Wszystkie obliczenia są matematyczne w zamkniętym katalogu plansz, bez odpowiedników fizjologicznych.
 
## 🎯 Dlaczego kolejność podsumowania ma znaczenie?

Obrazowanie dynamiczne obejmuje uporządkowane w czasie informacje; w literaturze obrazowania omawia się znaczenie wymiaru czasowego w serii (por. przegląd [Real-Time Magnetic Resonance Imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC8435094/)). Nie wynika z tego żaden protokół praktyczny. W tym ćwiczeniu nie obrazujemy niczego, tylko czytamy przypisane z góry liczby na kartach. Różne podsumowania tych samych liczb nie są zamienne. Jedna osoba może obliczyć największą wartość każdej kolumny, a potem je odjąć, druga odjąć dwie liczby w każdej wspólnej rundzie, a potem znaleźć największą różnicę. Wyniki mogą być różne bez jakiejkolwiek sprzeczności arytmetycznej. To zagadnienie z teorii funkcji, zależne od dziedziny oraz kolejności działań.
 
Po stacjach potrafisz:
- zapisać osobne maksimum dwóch serii razem z rundami, w których jest osiągnięte;
- odróżnić różnicę maksimów od maksimum różnic sparowanych;
- odczytać znaczenie odwróconego kierunku odejmowania i odrębnego pytania o największą bezwzględną różnicę;
- rozpoznać, kiedy wspólna dziedzina pozwala zestawiać pary, a kiedy brak jednego wpisu zmienia zakres;
- sprawdzić, czy proste ograniczenie matematyczne pozwala odrzucić niemożliwy wynik;
- sformułować podpis tabeli, który podaje zakres, kolejność i znaczenie obliczenia, zamiast podawać jedną „różnicę”.
 
## 🗃️ Umowny katalog dwóch plansz

Galeria posiada dwie papierowe plansze A i B. W kolejnych rundach archiwista przypisuje obu planszom liczbę kart z tekstem znajdujących się w danej chwili w katalogu. Są to małe nieujemne liczby całkowite. Zapis identyfikuje dokładną rundę. Nie ma informacji o zdarzeniach wewnątrz lub między rundami, chyba że podano je w zadaniu. Brak „?” oznacza brak zapisu, nie zero.
 
Dla wspólnego, niepustego, skończonego zbioru rund U definiujemy:
 
| Symbol | definicja | pytanie |
|---|---|---|
| MA | max A(t) dla t w U | największa zarejestrowana liczba A |
| MB | max B(t) dla t w U | największa zarejestrowana liczba B |
| C | MA−MB | różnica dwóch podsumowań |
| D(t) | A(t)−B(t) dla tej samej rundy t | różnica sparowana |
| P | max D(t) dla t w U | największa różnica A względem B |
| L | min D(t) | najmniejsza różnica A względem B |
| W | max abs(D(t)) | największa odległość liczb bez kierunku |
 
C wykorzystuje osobno wyznaczone maksima, osiągane niekoniecznie jednocześnie. P porównuje karty w tym samym momencie umownej rundy. W może wybrać rundę, w której A było mniejsze od B. Przykład: D=−4 znaczy, że A ma cztery karty mniej w tej rundzie; bezwzględna różnica jest cztery. Nie istnieje tu „wartość nieprawidłowa”; pytamy o konstrukcję tabeli. 
 
Dwie zależności kontrolne, gdy wszystkie wartości są znane w tym samym U:
- C ≤ P, bo w dowolnej rundzie tA osiągającej MA zachodzi B(tA) ≤ MB, a więc D(tA) ≥ MA−MB, zaś P ≥ D(tA).
- P ≤ MA−min(B), bo dla każdej rundy A(t) ≤ MA oraz B(t) ≥ min(B).
 
Jeśli P obliczone dla pełnych wspólnych rund jest niższe od C, trzeba sprawdzić definicję, zakres albo rachunek. Nie używamy tej zależności przy maksimach z różnych dziedzin. Jeżeli w jednej serii nie ma żadnego wspólnego pełnego wpisu, P nie jest zdefiniowane. Nie wolno też zamieniać nieznanej wartości na zero, aby dopasować tabelę do reguły.
 
![Autorska infografika: dwa maksima i różnica w rundzie](./5_5_praktyka_maksimum_pary_i_serii.svg)
 
```mermaid
flowchart TD
 A["Seria A na rundach U"] --> MA["MA: max A"]
 B["Seria B na rundach U"] --> MB["MB: max B"]
 MA --> C["C = MA − MB"]
 MB --> C
 A --> D["D(t): A(t) − B(t), ta sama runda"]
 B --> D
 D --> P["P: max D"]
 D --> W["W: max abs(D)"]
```
 
Alternatywa: dwa odrębne podsumowania A i B prowadzą do C. Na drugiej ścieżce odejmujemy liczby w każdej parze z tą samą rundą, a potem wyznaczamy maksimum różnic P lub maksimum bezwzględnych W. Schemat nie opisuje rzeczywistej metody obrazowania.
 
## 🔍 Przykład rozwiązany krok po kroku

| runda | A | B | D |
|---|---:|---:|---:|
| r1 | 3 | 2 | 1 |
| r2 | 9 | 8 | 1 |
| r3 | 7 | 2 | 5 |
| r4 | 5 | 6 | −1 |
 
MA=9 w r2, MB=8 w r2, więc C=1. Mimo że oba maksima wystąpiły razem, największa różnica P=5 występuje w r3. Tam A jest mniejsze niż jego własne maksimum, ale B jest znacznie niższe niż MB. L=−1 w r4. W=5 w r3. Zamieniając A z B, uzyskujemy różnice −1, −1, −5, +1. Nowe P=1, C=−1, natomiast W nadal wynosi 5. Widać, że maksymalna różnica ze znakiem jest kierunkowa, a bezwzględna nie.
 
Sprawdzenie ograniczeń: C=1 ≤ 5=P ≤ MA−min B=9−2=7. Oba ograniczenia są spełnione, choć P nie osiąga górnego. Właściwy podpis brzmi: „Na czterech wspólnych rundach C=1, P=5 w r3, W=5 w r3; liczby dotyczą papierowego katalogu A/B”. Nie pisz „A jest zawsze większe o pięć”, ponieważ r4 daje wynik odwrotny. 
   
Możesz również zachować MA i MB bez zmian, ale zmienić B w r3 z 2 na 7. Otrzymane D to 1,1,0,−1. P nowo wynosi 1, C nadal 1. Dwie wartości maksymalne serii nie zawierają całej historii par. Równość C=P w tym wariancie jest wynikiem konkretnego układu, nie ogólną regułą.  

## 🧩 Pięć niezależnych stacji

### 1. Dwa sposoby odczytu jednej wystawy
| runda | A | B |
|---|---:|---:|
| k1 | 4 | 2 |
| k2 | 10 | 9 |
| k3 | 8 | 1 |
| k4 | 6 | 7 |
| k5 | 2 | 8 |
 
A. Dopisz D wraz ze znakami, wyznacz MA, MB i rundy ich wystąpienia. Potem C, P, L i W z rundami. Podaj ograniczenia dla P i sprawdź, czy obliczona wartość mieści się między nimi.
B. Uzasadnij, dlaczego runda największego A nie jest rundą największego D. Jedno zdanie niech opisuje wartość A, drugie relację A do B, a trzecie zawiera wyjaśnienie, skąd różnica tych stwierdzeń.
C. Przepisz tabelę z nową kolejnością kolumn B i A, a następnie oblicz nowe D'=B−A, C', P', L', W'. Które wyniki po zmianie kierunku zmieniają znak, a które wymagają innego podsumowania? Nie myl −P ze zmienionym P.
D. Zmień tylko B w k3 z 1 na 8. Porównaj nową wartość C, P i W z poprzednimi. Zapisz, jaki skutek spowodowała zmiana konkretnej pary mimo niezmienionych maksimów kolumn. Podaj wszystkie rundy dające nowe P, jeśli jest ich kilka.
 
### 2. Ta sama para maksimów, różne historie
Zaproponowano dwa katalogi:
| runda | A_J | B_J | A_K | B_K |
|---|---:|---:|---:|---:|
| j1 | 8 | 5 | 8 | 1 |
| j2 | 6 | 3 | 6 | 5 |
| j3 | 4 | 1 | 4 | 3 |
 
A. Wyznacz MA, MB, C, P i W osobno w J i K, sprawdź sumy i zbiory rund. Czy maksima A i B są równe między wersjami? Czy ich rozmieszczenie jest równe?
B. Obie kolumny B zawierają identyczny zestaw liczb w innym porządku. Jak wpływa to na różnice D? Czy sam zestaw MA, MB, min B i sum kolumn rozstrzyga o wartości P? Uzasadnij kontrprzykładem.
C. Utwórz trzeci wariant, który nadal używa tych samych liczb A i B, lecz w innej kolejności B. Wybierz na przykład B=[3,1,5], a potem policz C/P/L/W. Pokaż, przy których rundach pojawiają się remisy, jeśli występują.
D. Wyjaśnij różnicę między uporządkowanym katalogiem i nieuporządkowanym zestawem wartości. Napisz podpis do dwóch histogramów obejmujących B, które wyglądają jednakowo, ale nie opisują rund powiązanych z A.

### 3. Wspólna dziedzina: brak pary nie jest zerem
| runda | A | B |
|---|---:|---:|
| l1 | 4 | 3 |
| l2 | 12 | ? |
| l3 | 7 | 2 |
| l4 | 3 | 9 |
| l5 | ? | 8 |
 
A. Wymień wspólne pełne rundy U. Wyznacz MA i MB **w tym U**, C, P/L/W. Osobno wyznacz maksima na każdej indywidualnie dostępnej serii. Nazwij różnicę tych dwóch indywidualnych maksimów i nie używaj jej do sprawdzenia nierówności obowiązującej dla wspólnego U.
B. Podaj dwa hipotetyczne uzupełnienia: l2 B=12 i l5 A=8, albo l2 B=1 i l5 A=1. W obu wylicz D we wszystkich rundach i pełne P. Wyjaśnij, dlaczego wynik P dla trzech pełnych par nie jest rozstrzygnięciem dla całej pięciorundowej serii.
C. Czy z podanych danych i konwencji nieujemnych liczb całkowitych można wyznaczyć skończone górne ograniczenie dla P pełnej serii, jeśli nie znamy A(l5)? Jeżeli twierdzisz, że nie, zbuduj przykład z bardzo dużą liczbą, który przekroczy wybrany wynik z wcześniejszego podpunktu. Nie jest to prognoza wartości, tylko logiczny kontrprzykład.
D. Napisz komentarz dla redaktora raportu: która runda nie ma B, która nie ma A, co obejmuje P i co stwierdzono o indywidualnych maksimach znanych zapisów. Zaznacz różnicę między wartością nieznaną a wartością największą spośród zaobserwowanych kart.

### 4. Przesunięcie numeracji i jawne mapowanie
Dwa arkusze mają liczniki. Arkusz X:
| identyfikator | A |
|---|---:|
| 01 | 2 |
| 02 | 9 |
| 03 | 5 |
 
Arkusz Y:
| identyfikator | B |
|---|---:|
| 11 | 8 |
| 12 | 2 |
| 13 | 4 |

W pierwszej wersji nie podano powiązania między identyfikatorami. W wariancie R1 umowna mapa mówi 01↔11, 02↔12, 03↔13. W wariancie R2 mówi 01↔12, 02↔11, 03↔13. Są to odmienne fikcyjne propozycje, nie rzeczywiste korejestracje obrazów.
 
A. Wskaż, co można obliczyć indywidualnie przed otrzymaniem mapy, a czego nie można obliczyć jako różnicy wspólnej rundy. Nie łącz numerów na podstawie kolejności wierszy bez informacji o ich tożsamości.
B. Wyznacz P, L, W dla obu wariantów po właściwym połączeniu. W obu przypadkach odnotuj te same MA i MB.
C. Wybierz rundę największej różnicy dla R1 i R2, podpisz każdą parę przez dwa oryginalne identyfikatory. Czy można powiedzieć, że w obu wariantach „02 jest dwukrotnie większe od B”? Uzasadnij bez opierania się na brzmieniu numerów.
D. Ułóż notatkę kontrolną dla sposobu łączenia: identyfikator wersji mapy, źródłowy numer obu zapisów, status potwierdzenia. Gdy nie wiadomo, która z map jest prawdziwa w tym fikcyjnym modelu, jak przechowasz oba wyniki P, zachowując ich status warunkowy?
 
### 5. Co dokładnie znaczy granica?
Rozważ dwie kompletne serie:
| runda | A | B |
|---|---:|---:|
| p1 | 5 | 1 |
| p2 | 8 | 7 |
| p3 | 2 | 3 |
| p4 | 4 | 9 |
 
A. Oblicz C i P, górne ograniczenie P oraz L/W. Sprawdź każdy znak. Uzasadnij, że C może być ujemne, choć P jest dodatnie. Czy W pochodzi z tej samej rundy co P?
B. Zmodyfikuj B tylko w p2 na 1. Zapisz nowy P oraz górne ograniczenie. Czy tym razem P osiąga górną granicę? Wyjaśnij, jaka własność dwóch kolumn współwystępuje w tej rundzie.
C. Zmień A i B przez dodanie tego samego stałego +3 we wszystkich rundach. Pokaż, które z MA, MB, C, P, L, W pozostają niezmienione, a które rosną. Następnie rozważ osobne dodanie +3 tylko do A w p2, zaczynając od oryginalnej tabeli, i porównaj skutek. Nie przedstawiaj tych papierowych zmian jako korekty rzeczywistych pomiarów.
D. Ułóż przykład, w którym wszystkie D są ujemne, lecz P i W mają różne wartości bezwzględne. Podaj małą tabelę trzech par i podpis, który rozróżnia „największy wynik ze znakiem” od „największa odległość”. Dopisz, dlatego raport bez wskazania definicji nie daje jednoznacznego odczytu.

## 📝 Praca końcowa i dostępność
Porównaj z [oddzielnym kluczem](./5_5_praktyka_maksimum_pary_i_serii_klucz.md), rozwiąż [12 pytań](./5_5_praktyka_maksimum_pary_i_serii_samosprawdzenie.md). W [H5P](../h5p/5_5_praktyka_maksimum_pary_i_serii.h5p) cztery hotspoty odsłaniają rundy przykładu, fazy pokazują powstanie D i maksymalne pole. Tekst i tabela są pełnym odpowiednikiem obrazów. Pakiet sprawdzono statycznie; nie zaimportowano do Moodle i nie testowano jego renderu.

## 🔗 Źródła i materiały
Metadane sprawdzono 27.12.2026. 
- [Real-Time Magnetic Resonance Imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC8435094/), EN, publikacja przeglądowa, 2020; tło pojęcia wymiaru czasowego. Żadnych metod, danych, parametrów i wskazań z pracy nie wykorzystano w ćwiczeniu.
- OpenStax, [Algebra and Trigonometry: Key concepts](https://openstax.org/books/algebra-and-trigonometry/pages/3-key-concepts), EN, otwarty podręcznik; jawna dziedzina i działania na funkcjach.
- Zintegrowana Platforma Edukacyjna, [Czytanie wykresu funkcji](https://zpe.gov.pl/a/przeczytaj/DGnYWzu3E), PL, publiczny materiał o wartościach największych i argumentach.
- ZPE, [Najmniejsza/największa wartość funkcji – aplet](https://zpe.gov.pl/a/aplet/DpxuK7py4), PL, interaktywne wyjaśnienie; data wydania niepotwierdzona.
- MIT OpenCourseWare, [Lecture 19, Discrete-Time Sampling](https://www.youtube.com/watch?v=mmkOAMOw73U), EN, wiosna 2011, wykład na temat uporządkowanych próbek matematycznych; nie wykorzystujemy częstotliwości ani konfiguracji urządzenia.
- NPTEL-NOC IITM, [Introduction to Multirate DSP, Part 2](https://www.youtube.com/watch?v=XVMTpDK3UTk), EN, Indie, 06.05.2019, tło różnic między serią a jej reprezentacją dyskretną.
- Brian McLogan, [Operations with functions](https://www.youtube.com/watch?v=WZTqq4K8dCA), EN, 08.02.2012, pomocniczy wykład o działaniach i dziedzinie; prywatny kanał edukacyjny, nie źródło rozstrzygające.

Nie stwierdzono licencji konkretnych filmów do ponownego rozpowszechniania, metadane nie są pełnym odtworzeniem. Nie kopiowano materiałów. Brak trafnych potwierdzonych filmów CZ/SK/RU/ZH/JA o dokładnym celu; pozostawiono zweryfikowane odnośniki. Własne grafiki i animacja dotyczą wyłącznie fikcyjnych liczności papierowych. Wymagana recenzja dydaktyczna.
