# 63.1 — Krytyczna ocena twierdzenia o równoważności: różnica, niepewność i obszar umowny

📚 **Formująca praktyka samodzielna bez oceny**, semestr V czteroletniego kursu naturopaty. Celem jest odróżnienie twierdzeń o różnicy od twierdzeń o równoważności w analizie dowodów. Wszystkie liczby odnoszą się do wymyślonych punktów papierowych katalogów wystawy. Nie są wynikami badań ludzi, preparatów, parametrów zdrowotnych, skuteczności lub bezpieczeństwa medycznego. Nie tworzymy schematu badań klinicznych ani zaleceń terapii, dawkowania, wyboru produktu czy interpretacji rzeczywistych wyników. Materiał do recenzji dydaktycznej; żadna z granic liczbowych nie ma znaczenia klinicznego.

## Nie wykazano różnicy nie znaczy wykazano równoważność

W ocenie twierdzeń naukowych trzeba rozróżnić brak dowodu na różnicę od dowodu wspierającego określone podobieństwo. Daniël Lakens w artykule metodologicznym z 2017 r. omawia równoważność i potrzebę określenia zakresu, który odpowiada zdefiniowanemu pytaniu badawczemu. Stanowisko American Statistical Association z 2016 r. przestrzega przed utożsamianiem pojedynczego wyniku istotności statystycznej z rozmiarem efektu albo jego znaczeniem. Te źródła służą nam jako wprowadzenie do krytycznego czytania twierdzeń. Nie uczymy wykonywania testów na danych medycznych. Nie ustalamy obszaru równoważności dla preparatu leczniczego i nie sugerujemy zastępowania produktów.

Rozważmy redaktora papierowego katalogu, który porównuje dwa sposoby przedstawienia tego samego zestawu fikcyjnych symboli: layout X i Y. Jego umowna różnica d jest wyrażana w punktach papierowych. Dodatnie d oznacza większą wartość X niż Y według dokładnie tej samej definicji punktu. Ujemne d oznacza sytuację odwrotną. Zero oznacza brak różnicy w rozpatrywanej wartości. Sam punkt d nie opisuje kompletnej informacji o niepewności oszacowania. Dlatego redaktor otrzymał na kartce odcinek [l,u], który nazwaliśmy „przedziałem do interpretacji”. Nie został on wyznaczony ze źródłowych obserwacji w tym ćwiczeniu. Jest umownym, gotowym odcinkiem, na który stosujemy dwa różne pytania logiczne.

Pierwsze pytanie brzmi: czy odcinek zawiera zero? Jeśli tak, nie można go opisać jako odcinka leżącego w całości po dodatniej albo ujemnej stronie zera. Jeśli nie, całe jego położenie jest po jednej stronie zera. Drugie pytanie brzmi: czy cały odcinek leży ściśle wewnątrz ustalonego wcześniej obszaru E? W tej zabawie E jest od −2 do +2 umownych punktów. Nie jest granicą kliniczną ani normą użytkową. Jeżeli l>−2 i u<2, odcinek jest w całości ściśle wewnątrz E. Jeśli odcinek dotyka granicy albo wychodzi poza nią, nie spełnia tej określonej reguły. Możliwe jest więc uzyskanie czterech kombinacji odpowiedzi, niezależnie od tego, czy odcinek zawiera zero.

W praktyce metody statystyczne wykorzystują przedziały ufności obliczane zgodnie z określonym modelem i poziomem ufności; formalne testy różnicy oraz równoważności mogą odnosić się do przedziałów o odmiennych poziomach. W szczególności nie należy bezwarunkowo traktować jednego przedziału 95% jako testu TOST na dowolnym poziomie. Nasze odcinki nie są rzeczywistymi przedziałami ufności i nie przypisujemy im poziomu ufności, mocy, prawdopodobieństwa ani istotności statystycznej. To ćwiczenie logiczne poprzedzające rozumienie formalnych metod. Nie interpretuje się tu zawartości odcinka jako rozkładu prawdopodobieństwa. Właściwe pytanie dotyczy relacji między dwoma zakresami. Wynik może pozostawać nierozstrzygnięty, nie trzeba na siłę wybrać między różnicą a równoważnością.

## 📝 Przykład rozwiązany P

Wszystkie odcinki przyjmujemy jako dane wejściowe w fikcyjnych punktach katalogu. Obszar E pozostaje od −2 do +2 z warunkiem ścisłego zawarcia.

| Karta | Punkt d | Odcinek [l,u] | Zawiera 0? | Ściśle wewnątrz E? |
|---|---:|---|---|---|
| A | 0 | [−1,1] | tak | tak |
| B | 0 | [−4,4] | tak | nie |
| C | 1 | [0,5;1,5] | nie | tak |
| D | 3 | [2,5;3,5] | nie | nie |

Karty A i B mają ten sam punkt d=0. Odcinek A znajduje się w całości w E, natomiast B rozciąga się poza obie granice. Z samego wspólnego punktu ani z tego, że w obu odcinkach jest zero, nie można zatem wnioskować o jednakowym stopniu wsparcia dla umownej równoważności. Karta C pokazuje odcinek cały po dodatniej stronie zera i zarazem cały wewnątrz E. Nie ma sprzeczności: pytanie o położenie względem zera i pytanie o zawarcie w obszarze są odmienne. Karta D nie zawiera zera i nie znajduje się w E. W tym modelu wszystkie pozycje D są większe niż +2, więc odcinek jest w całości poza E po jednej stronie. Gdy odcinek tylko częściowo wychodzi poza E, nie można automatycznie uznać, że każdy jego punkt jest poza E.

Zapisz przy każdej karcie obie odpowiedzi (Z oraz E), nie jedno słowo „istotne”. Jest to szczególnie ważne, gdy widzimy szeroki odcinek zawierający zero. Oznacza to brak wyraźnego rozstrzygnięcia tych dwóch pytań w danych wejściowych, a nie automatyczną zgodność obu layoutów. Każde zdanie powinno wskazywać, że odnosi się do umownych punktów papierowego modelu.

```mermaid
flowchart TD
 P["📄 Odcinek l–u i punkt d"] --> Z["Czy 0 należy do odcinka?"]
 P --> E["Czy odcinek mieści się ściśle w E?"]
 Z --> R["Dwie oddzielne odpowiedzi"]
 E --> R
 R --> L["Granice wnioskowania: zapisane E i model"]
```

Alternatywa tekstowa: odczytaj osobno dolny i górny koniec odcinka; odpowiedz, czy zawiera zero, następnie czy cały znajduje się we wcześniej określonym obszarze E. Nie zamieniaj tych dwóch pytań w jeden werdykt.

## 🔎 Stacje praktyczne A–F

Przygotuj kartkę z osią liczbową. Wszystkie wartości są wymyślonymi odcinkami. Nie obliczaj wyników z własnych danych ani nie stosuj liczb do oceny rzeczywistych produktów. Zapisz obie odpowiedzi oraz krótkie uzasadnienie odnoszące się wyłącznie do odcinka.

### A. Cztery nowe karty

Przy E od −2 do +2 rozpatrz I=[−1,5;0,5], J=[−3;0,5], K=[−1,5;−0,5], L=[−3;−2,5]. Zapisz dla każdego, czy 0 znajduje się w odcinku oraz czy l>−2 i u<2. Wypisz cztery kombinacje odpowiedzi Z/E. Wskaż kartę, która jest po ujemnej stronie zera, lecz zarazem wewnątrz E. Wskaż kartę, która całkowicie leży po ujemnej stronie poza E. Zredaguj krótkie zdania odrębnie dla I i J. Oba zawierają zero, ale czy oznacza to identyczną informację o E? Pokaż, który konkretny koniec J nie spełnia warunku. Nie zastępuj niepełnego zawarcia słowem „dowód niepodobieństwa”, jeżeli odcinek jednocześnie przechodzi przez E.

### B. Dotknięcie granicy

Ustal z góry tę samą ścisłą regułę E. Rozważ M=[−2;1], N=[−1;2], O=[−1,99;1,99], P=[−0,5;0,5]. Czy wszystkie cztery mają punkt zero? Czy wszystkie spełniają warunek zawarcia? Porównaj M i N, wskazując dokładnie niedozwoloną równość z granicą modelu. Następnie dla O i P oblicz odległość dolnego końca od −2 oraz górnego od +2. Zwróć uwagę, że różnica marginesów nie zmienia odpowiedzi Z/E w tych dwóch kartach. Nie nadaj jednak tym marginesom znaczenia prawdopodobieństwa. Jak zmieniłaby się odpowiedź dla M i N, gdybyśmy *jawnie* zmienili regułę na nieścisłe zawarcie? Zapisz ten drugi wynik jako zależny od innej umowy, nie poprawkę przyjętej wcześniej reguły.

### C. Inna szerokość E

Wykorzystaj odcinek C z przykładu: [0,5;1,5]. Porównaj zawarcie w trzech wcześniej zdefiniowanych umownych zakresach: E1 od −2 do +2, E2 od −1 do +1, E3 od −0,5 do +2. Zapisz, czy odcinek zawiera zero niezależnie od zakresu E. Następnie rozpatrz odcinek Q=[−0,8;0,8] dla tych samych trzech zakresów. Czy ustalenie różnych granic daje zawsze ten sam wynik? Wskaż, czy można zmienić E po zobaczeniu wyniku tylko po to, żeby uzyskać pożądany podpis, i nadal przedstawiać go jako pierwotnie zadeklarowany. Odpowiedź dotyczy przejrzystości fikcyjnego raportu, nie podejmowania decyzji klinicznych. Napisz, którą wersję E trzeba zachować obok każdego wyniku.

### D. Częściowe i całkowite położenie poza obszarem

Przy zwykłym E porównaj R=[1;3], S=[3;4], T=[−4;−1], U=[−4;4]. Odpowiedz nie tylko na dwa standardowe pytania, lecz opisz także, czy odcinek przecina E, leży w całości poza E, czy obejmuje cały E. Ustal, czy R i S są całe po jednej stronie zera oraz czy ich relacja z E jest jednakowa. Który przykład zawiera punkty spoza E po obu stronach? Wytłumacz, dlaczego zdanie „odcinek nie mieści się w E” nie jest tożsame ze zdaniem „odcinek nie zawiera żadnego punktu z E”. W raporcie podaj dokładne położenie, nie tylko skrótowy wynik.

### E. Odwrócenie porównania

Dla danych V=[0,5;1,5] zdefiniowanych jako X minus Y odwróć umownie porządek na Y minus X. Oblicz nowy odcinek, pamiętając o zamianie kolejności końców po zmianie znaków. Sprawdź obie odpowiedzi przy symetrycznym E od −2 do +2. Potem rozważ niesymetryczny obszar E3 od −0,5 do +2. Czy po odwróceniu kierunku porównania można użyć tej samej niesymetrycznej definicji E, jeśli chodzi nadal o dokładnie to samo pytanie w odwróconych współrzędnych? Napisz przekształcone granice E3. Sprawdź wynik dla nowego odcinka i nowego E3. Wyjaśnij różnicę między zmianą jednostronnego opisu i zmianą merytorycznego pytania. Nie interpretuj znaku różnicy jako lepszego albo gorszego produktu.

### F. Redakcja dwóch sloganów

Fikcyjny plakat A mówi „B nie różni się od zera, czyli udowodniono równoważność względem E”. Plakat B mówi „C nie zawiera zera, więc równoważność niemożliwa”. Odwołaj się do kart B i C z przykładu. Dla każdej przygotuj krótką korektę zawierającą odcinek, informację o zerze i relację z E oraz ograniczenie do papierowego modelu. Następnie odróżnij w zdaniu „nie rozstrzygnięto równoważności” od „wykazano, że odcinek leży całkowicie poza E”. Podaj po jednym konkretnym przykładzie z tabeli, a potem dopisz, dlaczego model nie umożliwia żadnego twierdzenia o skuteczności preparatów. Nie twórz reklam ani zaleceń. Celem jest precyzyjny, nieperswazyjny opis.

## 🎨 Wizualne materiały i literatura

[Autorski SVG](63_1_praktyka_roznica_i_rownowaznosc.svg) pokazuje cztery umowne odcinki i obszar E. [Pakiet H5P](../h5p/63_1_praktyka_roznica_i_rownowaznosc.h5p) zawiera mapę z punktami opisowymi, cztery fazy, pojedynczy czterosekundowy GIF i dwa pytania z feedbackiem. Pełny zamiennik bez animacji stanowi tabela P i jej opis. [Klucz](63_1_praktyka_roznica_i_rownowaznosc_klucz.md), [12 pytań samosprawdzenia](63_1_praktyka_roznica_i_rownowaznosc_samosprawdzenie.gift) stanowią odrębne zasoby, nieoceniane. H5P sprawdzany statycznie, nie zaimportowano do Moodle.

Źródła pierwotne: Daniël Lakens (2017), [Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses](https://doi.org/10.1177/1948550617697177), artykuł metodologiczny CC BY, bez reprodukowania figur; ASA (2016), [Statement on Statistical Significance and P-Values](https://www.amstat.org/asa/files/pdfs/P-ValueStatement.pdf), stanowisko dotyczące interpretacji wyników. Źródła służą wyłącznie pojęciom oceny dowodów.

Publiczne multimedia (sprawdzenie tytułu, autora i opisu 27.12.2026; nie odtworzono, nie potwierdzono licencji do powielania, same odsyłacze):
1. Anne Scheel, RIOT Science Club, [Equivalence testing for psychological research](https://www.youtube.com/watch?v=T9pzORPTXFU), 22.06.2020, opis EN, badaczka TU Eindhoven. Pytanie: dlaczego obszar równoważności powinien odpowiadać określonemu pytaniu?
2. Mirosław Szreder, Copernicus, [Różne oblicza istotności statystycznej](https://www.youtube.com/watch?v=QsJLCxHY794), 02.06.2021, PL. Pytanie: czego sam opis istotności nie pozwala rozstrzygnąć?
3. Richard Morey, opublikowany przez Zoltana Dienesa, [The fallacy of placing confidence in confidence intervals](https://www.youtube.com/watch?v=TvUSSaU8tVY), 23.05.2016, EN, University of Sussex. Pytanie: dlaczego należy ostrożnie przypisywać przedziałom interpretację probabilistyczną?

Nie potwierdzono odpowiednich odsyłaczy CZ/SK/RU/ZH/JA z wystarczającymi metadanymi. Nie dodajemy przypadkowych materiałów. Grafiki pakietu są oryginalnymi wykresami umownymi, bez kopiowania źródeł.
