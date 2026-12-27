# 3.4 — Odpowiedź zależna od historii: nachylenie, droga powrotu i stan końcowy

🧩 **Praktyka formująca, nieoceniana** do tematu porównywalności opisu i granic wnioskowania. Wszystkie ćwiczenia dotyczą wyłącznie wymyślonych kart wykresów z osiami X i Y. Nie przedstawiają rzeczywistych tkanek, badania palpacyjnego, przyłożenia siły, wartości nacisku, dolegliwości ani rozpoznania. Nie wykonujemy żadnych doświadczeń na sobie, innych osobach, fantomach ani rzeczywistych przedmiotach. Uczymy się czytać dane zapisane już na papierze, nie podejmować działań klinicznych. Materiał do recenzji dydaktycznej; nie jest instrukcją badania.

## Dlaczego jedna para liczb nie zawsze wystarcza?

W opisie zjawisk mechanicznych sprężystość, plastyczność i zależności nieliniowe są odrębnymi pojęciami. OpenStax w rozdziale 12.4 podręcznika fizyki przedstawia sytuacje, w których kształt krzywej nie jest prostą, a powrót do wcześniejszego stanu nie zawsze następuje w ten sam sposób. W mechanice można również spotkać krzywe zależne od historii zmian: na jednej drodze punkt dla danego argumentu ma inną wartość niż na drodze powrotnej. Zagadnienie histerezy występuje także w innych działach fizyki. Nasze zadanie bierze z tych obszarów tylko ogólną ideę wykresu zależnego od porządku, bez odtwarzania procedur eksperymentalnych czy właściwości biologicznych.

Wymyślmy tablicę z dwiema osiami bez jednostek fizycznych. X jest umowną pozycją w katalogu, a Y liczbą zapisaną na drugiej osi. Znak G oznacza, że rekord pochodzi z ciągu rosnących wartości X, znak P z ciągu malejących wartości X. Nie sugeruje to rzeczywistego kierunku ruchu ani żadnej czynności wobec ciała. Zmienna D służy wyłącznie do odróżnienia dwóch odmiennych dróg zapisania danych. W najprostszym modelu dla ustalonego X znalezienie Y wymaga odczytania wyłącznie X; jeśli obie drogi mają jednak inne wartości, X może nie wystarczyć i należy znać również D. To matematyczna informacja o tym, że jedna zmienna nie określa jednoznacznie wyniku w każdym kontekście.

Istotne jest odróżnienie czterech rzeczy. Pierwszą jest poziom Y w danym punkcie. Drugą nachylenie odcinka, czyli zmiana Y podzielona przez zmianę X, obliczona w jasno nazwanym przedziale. Trzecią jest różnica Y pomiędzy dwiema drogami przy tym samym X. Czwartą jest zgodność końcowego i początkowego zapisu. Te cztery opisy nie są zamienne. Można narysować krzywą nieliniową, która powraca dokładnie tą samą drogą. Można też narysować dwie różne drogi liniowe lub odcinkowo liniowe, które spotykają się w tych samych punktach początkowym i końcowym. Powrót do punktu początkowego nie dowodzi identyczności wszystkich stanów pośrednich. Odmienność dróg nie dowodzi automatycznie przyczyny ich odmienności.

Nie każda różnica w dwóch rekordach udowadnia zależność od historii. Jeśli nie wiemy, czy X ma tę samą definicję i skalę, czy dane odnoszą się do tego samego katalogu, czy zapis poprawiono albo czy brakowało informacji o drodze, porównanie wymaga ostrożności. W naszym modelu te metadane zapisujemy z góry; tylko w niektórych zadaniach celowo zostaną ukryte. Zależność od historii będzie w tych zadaniach właściwością fikcyjnej tablicy, a nie stwierdzeniem o materiale, organizmie czy aparaturze.

## 📝 Przykład rozwiązany Q

Cztery wartości X mają dwie listy Y. G i P są nazwami dróg, w tabeli obie przedstawiamy według tej samej kolejności kolumn, co nie zmienia informacji o kolejności pochodzenia rekordów.

| X | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| G | 0 | 2 | 5 | 7 |
| P | 0 | 1 | 3 | 7 |
| G−P | 0 | 1 | 2 | 0 |

Kolejność G to 0→1→2→3. Kolejność P to 3→2→1→0. Punkt końcowy G jest również początkowym punktem P, a punkt końcowy P wraca do początkowego G. Współrzędna X=2 w G ma Y=5, natomiast w P ma Y=3. Samo X nie identyfikuje zatem pojedynczej wartości Y. Różnica G−P w tej kolumnie jest 2. Nachylenia kolejnych odcinków G przy poruszaniu się po osi X w kierunku rosnącym wynoszą 2,3,2. Nachylenia P wyliczone według tej samej konwencji rosnącego X wynoszą 1,2,4. Gdy opisujemy faktyczną kolejność drogi P, oba przyrosty zmieniają znak; iloraz zachowuje wartość. Zmiana kierunku przejścia po odcinku nie jest tym samym co zmiana znaku jego nachylenia.

Zacieniowany obszar między dwiema umownie liniowo połączonymi listami można opisać wyłącznie matematycznie. Jeśli odległość kolejnych pozycji X wynosi jeden, suma pól trzech trapezów o wysokościach będących różnicami G−P wynosi (0+1)/2+(1+2)/2+(2+0)/2=3. W tym modelu jest to pole diagramu w umownych jednostkach. Nie stanowi energii, pracy mechanicznej ani jakiegokolwiek wskaźnika klinicznego. Bez dodatkowych założeń o kształcie krzywej pomiędzy punktami nie znamy także dokładnego pola ciągłej krzywej, lecz pole przyjętej interpolacji liniowej. Można porównywać różnicę w punkcie, największą różnicę i całkowite pole opisanego obszaru, ale odpowiedź na każde pytanie jest osobna.

```mermaid
flowchart TD
 X["🗂️ Punkt X"] --> G["G: droga zapisu"]
 X --> P["P: droga powrotna"]
 G --> D["Różnica w tym samym X"]
 P --> D
 G --> K["Zgodność końców"]
 P --> K
 D --> R["Pole interpolowane, nie miara biologiczna"]
```

Alternatywa: najpierw ustal X i drogę G lub P, następnie odczytaj wartości Y z obu wierszy w tej samej kolumnie. Osobno porównaj końce, osobno różnice, a przy zadeklarowanym połączeniu liniowym pole fikcyjnego diagramu.

## 🔎 Stacje praktyczne A–F

Przygotuj kartkę i tabelę czterech kolumn. Nie wykonuj demonstracji fizycznych, nie zmieniaj żadnych rzeczywistych warunków ani nie zapisuj własnych obserwacji w miejsce danych. Dla każdej stacji podaj wartość lub zestaw wartości oraz ograniczenie wnioskowania. Możesz odpowiedzieć za pomocą zdań i tabel, bez rysowania wykresu.

### A. Nachylenie a różnica dróg

Arkusz R ma X=0,1,2,3, G=0,3,6,9 i P=0,2,4,9. Oblicz nachylenia kolejnych odcinków G i P według rosnącego X, a także różnicę G−P w każdej kolumnie. Wypisz pozycję największej różnicy. Sprawdź, czy obie drogi mają wspólny początek i koniec oraz czy G jest w tym zapisie liniowa. Oblicz umowne pole między odcinkami przy liniowym połączeniu punktów. Czy można nazwać G i P jedną funkcją Y(X) bez dodatkowej etykiety, jeżeli chcemy zachować obie listy? Zapisz krótki podpis „drogi zgodne na końcach, ale…” z własnym dokończeniem odnoszącym się do tabeli. Jeżeli obliczysz pole, nazwij jednostkę wyłącznie polem papierowego diagramu.

### B. Nieliniowość bez rozdzielenia dróg

Arkusz S ma X=0,1,2,3 oraz G=P=0,1,4,9. Oblicz nachylenia odcinków oraz różnicę obu dróg, największą różnicę i pole. Uzasadnij, czy wzorzec liniowo rośnie w całym zakresie. Porównaj S i R: które mają zmienne nachylenie co najmniej jednej drogi, a które różnicę pomiędzy drogami? Czy zmienność nachylenia dowodzi histerezy w naszym modelu? Czy zerowa różnica pomiędzy drogami oznacza liniowość? Narysuj tabelę dwóch osobnych cech, aby nie pomylić ich podczas opisu. Wskazówka: jedna cecha dotyczy zmian wzdłuż drogi, druga porównania dwóch dróg w tym samym X.

### C. Powrót niepełny

Arkusz T ma X=0,1,2,3, G=0,3,6,9 i P=1,2,4,9. Narysuj kolejność obu dróg jako listę czterech par (X,Y) w kolejności pochodzenia rekordów. Zapisz punkt rozpoczęcia G, punkt przejścia do P i punkt końcowy P. Czy koniec P zgadza się z początkiem G? Oblicz różnice G−P, w tym dla X=0. Zidentyfikuj pozycję, w której P przewyższa G. Czy określenie „zamknięta pętla” jest uzasadnione? Uzasadnij odpowiedź bez przypisywania przyczyn. Gdy ktoś zamknął wykres odcinkiem od końca P do początku G, czy ten odcinek jest udokumentowanym fragmentem drogi, czy dodatkową umową graficzną? Jak opisać go w legendzie, aby czytelnik nie pomylił obserwacji z uzupełnieniem?

### D. Różnica miejscowa a suma podpisanych pól

Arkusz U ma X=0,1,2,3, G=0,3,2,5, P=0,1,4,5. Oblicz G−P, największą wartość bezwzględną różnicy i sumę trapezów z zachowaniem znaku różnicy. W której części diagramu G jest wyżej, a w której P? Czy suma podpisanych pól może być zero mimo tego, że listy nie są identyczne? Jeśli zechcesz obliczyć rzeczywiste nieujemne pole pomiędzy umownie prostymi odcinkami tego papierowego diagramu, podziel środkowy odcinek w miejscu przecięcia i osobno policz dwa powstałe trójkąty. Podaj oba wyniki wraz z różnymi nazwami. Nie wyprowadzaj żadnych wniosków o energii lub obciążeniu.

### E. Nierówne odległości na osi

Arkusz V zawiera X=0,1,3,4, G=0,2,6,8, P=0,1,4,8. Oblicz trzy nachylenia odcinków w każdym z wierszy z uwzględnieniem rzeczywistych odstępów na papierowej osi. Następnie zapisz różnice G−P i szerokości każdego przedziału. Oblicz pola trzech trapezów przy zadeklarowanej interpolacji liniowej. Porównaj wynik z wartością, którą otrzymano by przez błędne potraktowanie każdej kolejnej kolumny jako kroku długości jeden. Uzasadnij, dlaczego prawidłowe odejmowanie wartości Y nadal może prowadzić do błędnego pola, jeśli pominięto definicję osi poziomej. Nie używaj realnych jednostek fizycznych ani danych z pomiaru.

### F. Niepełna karta obserwacji

Otrzymujesz zapis W o X=0,1,2,3. G=0,2,5,7, a P=0,?,3,7. Nie ma informacji o P przy X=1. Redaktor wpisał automatycznie 1 jako „uzupełniony wynik”, po czym podał pole 3. Sprawdź, czy taki wynik może być zgodny z kompletnym zapisem; czy jest jedyną możliwością? Przyjmij wyłącznie do analizy wariant P=2 w brakującej kolumnie i oblicz drugi wynik pola. Zapisz obie możliwości oraz status nieznanej wartości. Następnie przygotuj trzy zdania do podpisu: jakie punkty są potwierdzone, jaki wariant przyjęto do obliczenia oraz czego nie można odtworzyć z niepełnej karty. Nie nazywaj wartości „błędem pomiaru”, gdy jedyny znany fakt to nieobecny wpis. Żaden wynik nie jest interpretacją rzeczywistego badania.

## 🎨 Wizualne materiały i literatura

[Autorski SVG](3_4_praktyka_historia_drogi.svg) przedstawia dwa wiersze Q oraz rozdzielenie różnicy i zgodności końców. [Pakiet H5P](../h5p/3_4_praktyka_historia_drogi.h5p) zawiera mapę z punktami opisowymi, cztery fazy, pojedynczy czterosekundowy GIF i dwa pytania z feedbackiem. Pełny zamiennik bez animacji stanowi tabela Q i jej opis. [Klucz](3_4_praktyka_historia_drogi_klucz.md) i [12 pytań samosprawdzenia](3_4_praktyka_historia_drogi_samosprawdzenie.gift) stanowią odrębne zasoby, bez oceny. H5P sprawdzany statycznie, nie zaimportowano do Moodle.

Źródła: [OpenStax University Physics, 12.4 Elasticity and Plasticity](https://openstax.org/books/university-physics-volume-1/pages/12-4-elasticity-and-plasticity), [wersja polska](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/12-4-sprezystosc-i-plastycznosc), [MIT OpenCourseWare, Elastic Response](https://ocw.mit.edu/courses/3-91-mechanical-behavior-of-plastics-spring-2007/f6536249600e453536e04776dbb876a1_01_elast.pdf). Wykorzystano ogólne pojęcia matematyczno-fizyczne, nie procedury eksperymentalne i nie zastosowania biologiczne.

Publiczne multimedia (sprawdzone metadane/opisy 27.12.2026; bez pełnego odtworzenia ani powielania):
1. [Introduction to Viscoelasticity: Hysteresis, Strain Rate & Temperature](https://www.youtube.com/watch?v=489338WpuLs), opis EN, opublikowany ok. sześć lat przed sprawdzeniem, dokładna data i autor niepotwierdzone. Pytanie: dlaczego droga powrotna może różnić się od drogi wcześniejszej?
2. NPTEL, prof. G. Rangarajan, IIT Madras, [Mod-01 Lec-23 Hysteresis and Magnetic Domains; Spin Waves and Magnons](https://www.youtube.com/watch?v=d8q6DzQ7CpU), 24.07.2013, EN, Indie; odsyłacz do innej dziedziny histerezy, nie medycyny. Pytanie: czym jest ogólna zależność od historii?
3. For the Allure of Physics / MIT OCW, Walter Lewin, [Lec 22: Hysteresis and Electromagnets](https://www.youtube.com/watch?v=4Wkf0gqqBYQ), 15.12.2014, EN, USA, niezależne ponowne zamieszczenie według opisu CC BY-NC-SA 3.0 US. Nie powielano zasobów. Pytanie: jakie są granice analogii pomiędzy różnymi dziedzinami?

Nie potwierdzono trafnych filmów w językach PL/CZ/SK/RU/ZH/JA z wystarczającymi metadanymi. Nie dodajemy losowych materiałów. Wszystkie grafiki pakietu są oryginalnymi diagramami papierowymi.
