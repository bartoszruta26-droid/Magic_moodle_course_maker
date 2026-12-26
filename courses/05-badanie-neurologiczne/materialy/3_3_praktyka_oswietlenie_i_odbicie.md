# 3.3 – Wzrok: oświetlenie, odbicie i model jasności

👁️ **Ćwiczenie formujące z modułu 3, bez oceniania formalnego.** Materiał wyłącznie do nauki rozumowania o informacji wzrokowej, nie do badania nerwu wzrokowego, oceny pola widzenia, ostrości, kontrastu, diagnostyki, rozpoznania ani wyznaczania progów zdrowotnych. Nie obserwujemy reakcji uczniów na bodźce, nie stosujemy prób wzrokowych, nie zmieniamy oświetlenia pomieszczenia, nie używamy urządzeń ani obrazów medycznych. Wszystkie dane to abstrakcyjne liczby na kartach fikcyjnych płaskich powierzchni. Można wykonać zadanie bez patrzenia na ilustrację, wyłącznie z opisu tekstowego.

## Teoria: trzy różne własności

Z punktu widzenia nauki o percepcji rozróżnia się światło docierające do obserwatora, własności odbijające powierzchni oraz wrażenie jasności. Ten sam obiekt może być przedstawiony w innych warunkach oświetlenia, a zbliżony sygnał świetlny może pochodzić z powierzchni o różnych własnościach. Edward H. Adelson w rozdziale [Lightness Perception and Lightness Illusions](https://persci.mit.edu/gaz/publications/gazzan.dir/gazzan.htm) omawia, jak kontekst powierzchni i oświetlenia wpływa na interpretowanie informacji wzrokowej. Nie jest to dowód, że określony sposób postrzegania wynika z konkretnego rozpoznania neurologicznego. Uczymy się rozumieć ograniczenie pojedynczego sygnału, nie oceniać wzroku człowieka.

W naszym modelu każdej fikcyjnej karcie przypisujemy trzy symbole: E – umowny współczynnik oświetlenia; R – umowny współczynnik odbicia; S – wynik mnożenia E×R. Liczby są bezjednostkowe i nie oznaczają luminancji, natężenia światła, czułości narządu ani fizycznej wartości współczynnika odbicia. Są tylko wygodnymi liczbami w modelu algebraicznym. Rzeczywista optyka i percepcja zależą od wielu czynników, takich jak geometria, charakterystyka światła, własności materiału oraz kontekst przestrzenny. Tożsamość E×R=S jest regułą zadania, nie kompletnym prawem fizycznym ani opisem działania nerwu wzrokowego.

| Pojęcie | Rola w modelu | Czego nie oznacza |
|---|---|---|
| E | czynnik zewnętrzny | ustawienia klinicznego badania |
| R | cecha powierzchni w modelu | przydatności urządzenia lub właściwości biologicznej |
| S | wynik mnożenia | wrażenia jasności lub odpowiedzi osoby |
| J | opis wrażenia, gdy osobno go zapisano | automatycznego wyniku z S |

W naszym arkuszu J pozostaje nieznane, ponieważ nie ma żadnych obserwatorów. Oglądanie ilustracji nie jest częścią zadania. Jeżeli w literaturze opisano wpływ kontekstu na wrażenie, można przywołać go jako pojęcie ogólne, nie jako instrukcję przeprowadzania próby. Rozdzielamy status informacji wejściowej, obliczonej i nieodnotowanego doświadczenia.

## Przykład rozwiązany: ten sam iloczyn

| Karta | E | R | S |
|---|---:|---:|---:|
| A1 | 2 | 3 | 6 |
| A2 | 3 | 2 | 6 |
| A3 | 6 | 1 | 6 |

Wszystkie trzy karty mają identyczne S, ale różnią się E i R. Dwukrotne zwiększenie jednego czynnika i zmniejszenie drugiego o połowę może pozostawić ten sam wynik, co pokazuje niejednoznaczność odczytu. Jeżeli dla A1 zmienimy jedynie E z 2 do 4, a R pozostanie 3, S wzrośnie z 6 do 12. Jeżeli zamiast tego zmienimy R z 3 do 6, a E pozostanie 2, również uzyskamy 12. Ten sam wzrost S ma dwie różne podane przyczyny w modelu. Bez wiedzy o E lub R nie można ich rozstrzygnąć na podstawie samego S.

Równie ważne jest rozróżnienie między zmianą względną i bezwzględną. Obiekt A1 o S6 i obiekt A4 o S12 różnią się o 6 punktów, ale opis „dwa razy większy S” nie daje informacji, czy dwukrotnie zmienił się E, R czy kombinacja. Wartość J nie jest podana nawet wtedy, gdy znamy wszystkie trzy liczby. Nie mierzono reakcji człowieka ani jego postrzegania. 

[Autorska infografika SVG](3_3_praktyka_oswietlenie_i_odbicie.svg) i [jednorazowa czterosekundowa animacja GIF](3_3_praktyka_oswietlenie_i_odbicie.gif) przedstawiają trzy iloczyny i ograniczenie wnioskowania. Nie są złudzeniem optycznym ani testem wzroku; wyłącznie tekstowe karty arytmetyczne.

```mermaid
flowchart LR
 E["E: czynnik zewnętrzny"] --> S["S: E × R"]
 R["R: cecha fikcyjnej powierzchni"] --> S
 A["E2 × R3"] --> B["S6"]
 C["E3 × R2"] --> B
 S --> U["Brak bezpośredniej informacji o J"]
```
Alternatywa: dwa różne zestawy czynników 2×3 i 3×2 mają wynik sześć. Informacja o wyniku nie pozwala ustalić jednego czynnika bez dodatkowych danych, a wrażenie J nie zostało zapisane.

## 📝 Sześć stacji papierowych

Wykonaj zadania na kartce, bez urządzeń, bodźców i ćwiczenia wzroku. W każdym zadaniu oddaj wynik obliczenia oraz krótką informację, czego z niego nie można wywnioskować. 

### A. Od dwóch czynników do rezultatu

| Karta | E | R | S |
|---|---:|---:|---:|
| B1 | 2 | 4 | ? |
| B2 | 4 | 2 | ? |
| B3 | 1 | 8 | ? |
| B4 | 2 | 3 | ? |
| B5 | ? | 2 | 10 |
| B6 | ? | ? | 12 |

Uzupełnij cztery wyniki i E dla B5. Podaj dwie dopuszczalne kombinacje czynników dla B6. Wskaż wszystkie karty z takim samym S, lecz różnymi czynnikami. Następnie zapisz, czy identyczność S na B1 i B3 oznacza identyczność fikcyjnej powierzchni. W modelu nie wprowadzono identyfikatora obiektu, dlatego nie wiadomo nawet, czy obie karty dotyczą tej samej rzeczy. Przygotuj zdanie ograniczające interpretację oraz jedno o statusie J.

### B. Różne tło, ten sam element

Na karcie C pierwsza para pól główne/tło ma zapis G=6, T=2. Druga para ma G=6, T=4, trzecia ma G=6, T=8. Zdefiniujmy tylko dla papierowego modelu różnicę kierunkową Δ=G−T oraz stosunek Q=G/T. Oblicz obie wielkości dla każdej pary. Zapisz, w której parze G jest mniejsze od T. Nie nazywaj tych wyników miarą klinicznego kontrastu ani progiem percepcji. Wielkość G pozostaje identyczna, zmieniają się relacje do T. 

W wariancie C4 G nadal wynosi 6, ale pole T jest nieznane. Czy możesz obliczyć Δ albo Q? W wariancie C5 T=0, lecz G=6. Oblicz Δ i uzasadnij, dlaczego Q nie jest wówczas zdefiniowany. Nie zastępuj nieznanej wartości zera i nie podstawiaj umownej stałej. Zapisz oddzielnie „brak danych” oraz „wyrażenie niezdefiniowane”. Oba przypadki różnią się podstawą, choć żaden nie daje tu liczbowego Q.

### C. Zmiana wspólna dla dwóch pól

Model D1 ma G=6 oraz T=3. W D2 obie wartości pomnożono przez 2. W D3 do obu wartości dodano 3. Zapisz wynik G i T dla trzech zestawów, różnicę G−T i stosunek G/T. Który wariant zachowuje stosunek, a który zachowuje różnicę? Czy średnia obu pól pozostaje stała? 

Następnie skonstruuj na kartce inne G,T niż 6 i 3 o różnicy 3, ale odmiennym stosunku. Następnie zapisz inne G,T o stosunku 2, ale różnicy innej niż 3. Oba przykłady muszą zawierać dodatnie liczby, aby stosunek był określony. Nie interpretuj tych liczb w odniesieniu do klinicznego pomiaru kontrastu ani nie proponuj wykorzystywania ich do badania człowieka. Odpowiedź dotyczy matematycznej własności dwóch różnych miar.

### D. Porządek danych i porządek cechy

Kartka D1 zawiera zapis dwóch umownych powierzchni X i Y. Dla X: E=2, R=4, S=8. Dla Y: E=1, R=6, S=6. Która ma większy S, a która ma większą wartość R? Zapisz oba porządki, nie utożsamiając ich. Następnie w karcie D2 czynnik E obu powierzchni wynosi 3, a cechy R zachowano: dla X R=4, dla Y R=6. Wyznacz S w obu polach. Czy porządek S odwrócił się? Czy zmienił się porządek R?

W karcie D3 zapisano tylko S=8 dla X i S=6 dla Y. Podaj dwie pary kombinacji E/R dających te wyniki: jedną, w której R(X) jest większe od R(Y), drugą, w której jest odwrotnie. Do rozwiązania wystarczą niewielkie dodatnie liczby całkowite. To kontrprzykłady do zdania, że porządek iloczynów zawsze ujawnia porządek cech powierzchni. W modelu D2, przy takim samym dodatnim E, można porównać R przez porównanie S; bez tego warunku nie można stosować tej reguły. Nadal nie wiadomo nic o J. Wszystko odbywa się w tabeli, nie polecamy porównywania rzeczywistej percepcji uczniów.

### E. Dodatkowa informacja i dwa wyjaśnienia

Zapis Q1: S=12, E i R niepodane. W rekordzie Q2 dodatkowo zapisano E=3. W innym rekordzie Q3 zapisano R=2. Wylicz R dla Q2 i E dla Q3. Czy można połączyć Q2 i Q3, przypisując jednemu obiektowi E3 i R2? Jeśli oba rekordy dotyczą tego samego stanu i mają ten sam S12, takie połączenie byłoby niespójne z regułą iloczynu. Jeżeli dotyczą różnych stanów, sprzeczność nie musi zachodzić. 

Posługuj się jedynie danymi z zadania. Nie zakładaj tożsamości obiektu bez informacji, nie wybieraj automatycznie, które pole jest błędne. W fikcyjnym formularzu zaproponuj osobne pola: obiekt, stan, E, R, S oraz oznaczenie niepewności. Nie ma potrzeby danych osoby ani badań wzroku. Wyjaśnij, dlaczego dodanie informacji o jednym czynniku pozwala rozwiązać równanie, ale jednoczesne dodanie dwóch niespójnych danych wymaga sprawdzenia ich zakresu.

### F. Przeniesienie wiedzy i korekta języka

W materiale dydaktycznym pojawiły się zdania: „Wzrost S tej samej karty zawsze oznacza wzrost R”, „Stała różnica G−T oznacza stały stosunek G/T”, „Większe S zawsze ujawnia większe R w porównaniu powierzchni”, „Wartość S sama mówi, jakie wrażenie J ma konkretna osoba”. Popraw każde z nich, używając jednego kontrprzykładu z poprzednich stacji. W ostatnim przypadku nie potrzebujesz liczbowego przykładu ludzkiej reakcji, bo żadnej nie badano; wystarczy odróżnienie własności modelu od niepodanego doświadczenia. 

Napisz krótkie podsumowanie dwu- lub trzyzdaniowe: co można ustalić z S, co wymaga danych o E lub R, co pozostaje nieznane o J. Skorzystaj z [osobnego klucza](3_3_praktyka_oswietlenie_i_odbicie_klucz.md) i [12 pytań samosprawdzenia](3_3_praktyka_oswietlenie_i_odbicie_samosprawdzenie.gift), nie jest to bank egzaminacyjny.

## 🎞️ H5P – NIEOPERACYJNA SPECYFIKACJA

W obecnym drzewie kursu nie potwierdzono zgodnego bogatego pakietu H5P. Nie tworzono pliku .h5p. Autorski SVG i rzeczywisty samodzielny GIF są dostępne jako zasoby statyczne, nie jako uruchomiona prezentacja. Scenariusz pięciu działań po przyszłym zweryfikowaniu bibliotek:

| Faza | Działanie | Feedback / tekstowy odpowiednik |
|---|---|---|
| 1 | Odkryj E i R | 2×3=6, bez wartości J |
| 2 | Odkryj drugi iloczyn | 3×2=6, inna para czynników |
| 3 | Wybierz, co zmieniło się w D2 i D3 | mnożenie zachowuje stosunek, dodawanie różnicę |
| 4 | Porównaj D1 i D2 | porządek S może się odwrócić przy stałych R |
| 5 | Uzupełnij zdanie końcowe | sam S nie rozstrzyga R ani J |

W przyszłym prawdziwym interaktywnym materiale potrzebne będą dostępna nawigacja klawiaturą, alternatywa bez animacji, brak ograniczeń czasowych, tekstowa informacja zwrotna i prawidłowe oznaczenie kolejności. GIF ma jeden przebieg bez pętli; nie zawiera bodźców diagnostycznych ani muzyki, wyłącznie stopniowo odkrywane napisy. Użycie SVG i treści tabeli nie wymaga odtwarzania GIF. Nie potwierdzono runtime ani importu Moodle.

## Źródła i materiały ilustracyjne

- E.H. Adelson, [Lightness Perception and Lightness Illusions](https://persci.mit.edu/gaz/publications/gazzan.dir/gazzan.htm), MIT Press 2000, EN, podstawowe pojęcia percepcji.
- MIT OpenCourseWare, [Lightness Perception, Color Perception](https://ocw.mit.edu/courses/9-35-perception-spring-2024/resources/mit9_35s24_lec12_1080p_mp4/), kurs 9.35, 2024, EN, wykład. 
- MIT, [Introduction, the visual system](https://www.youtube.com/watch?v=g1ka1MXpo3s), 2013, EN, wykład ogólny.
- Edward H. Adelson, [Checker Shadow Illusion](https://persci.mit.edu/gallery/checkershadow/), 1995, EN, demonstracja jako odsyłacz; bez odtwarzania lub badania reakcji.
- MIT, [Vision I](https://ocw.mit.edu/courses/9-00sc-introduction-to-psychology-fall-2011/pages/vision-i/), 2011, EN, strona materiałów kursowych.

Sprawdzono publiczne opisy, bez obejrzenia nagrań. Licencje poszczególnych zasobów niepotwierdzone dla planowanego użycia, dlatego nie kopiujemy grafiki, audio ani filmu. Nie potwierdzono dopasowanych materiałów PL/CZ/SK/RU/ZH; nie wymyślamy odsyłaczy. Autorskie grafiki przedstawiają wyłącznie liczby na kartkach. Materiał do recenzji dydaktycznej; nie jest narzędziem badania wzroku.
