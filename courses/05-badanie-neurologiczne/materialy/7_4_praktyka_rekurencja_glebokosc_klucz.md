# 7.4. Klucz samodzielny: hierarchia i osadzenie

Ćwiczenie formujące, bez oceniania, bez progu. Poniższe odpowiedzi dotyczą wyłącznie jawnych umów fikcyjnej kartoteki. Nie odnoszą się do kompetencji językowych ludzi, rzeczywistych wypowiedzi czy sposobu przetwarzania mowy. Możliwe są inne poprawne konstrukcje, jeśli spełniają wszystkie warunki. Gdy rozwiązanie zachowuje relacje, nie musi mieć identycznego układu graficznego jak wzorzec.

## 📝 A. Głębokość nie jest długością listy

| Karta | N | G | R | Poziomy i rodzice |
|---|---:|---:|---:|---|
| A1 | 4 | 0 | 4 | A, B, C, D mają poziom 0 |
| A2 | 4 | 1 | 1 | A ma poziom 0, B, C, D mają poziom 1 i rodzica A |
| A3 | 4 | 3 | 1 | A 0, B 1, C 2, D 3; A→B→C→D |
| A4 | 4 | 1 | 2 | A i C na poziomie 0; B u A i D u C na poziomie 1 |

A2 nie zawiera B jako rodzica C. Średniki wewnątrz A wskazują równorzędne człony B, C i D. A3 ma tyle samo nazw co A1, ale trzy kolejne zależności, dlatego G=3. Nie jest to różnica długości listy nazw; jest to różnica struktury.

Przykładowe rozwiązania N=5, G=1: A⟨B; C; D; E⟩ ma R=1, a A⟨B⟩; C; D; E ma R=4. Oba zawierają pięć jednostek, a maksymalny poziom wynosi 1. Dodając trzy niezależne człony F, H, J zgodnie z poleceniem, używamy świeżych nazw i nie duplikujemy jednostek w konstrukcji już je zawierającej. W pierwszym przypadku N rośnie z 5 do 8 i R z 1 do 4, G nie zmienia się. W drugim N z 5 do 8, R z 4 do 7, G bez zmiany. Jeżeli dopisujemy te same nazwy jako nowe jednostki, trzeba wyraźnie oznaczyć ich różne egzemplarze; najprościej użyć różnych nazw.

## B. Rozłożenie końcowych fragmentów
B1: N=2, G=1, R=1, relacja A–B skrajna P; po B nie występuje fragment a. B2: N=2, G=1, R=1, relacja A–B centralna C, ponieważ po B znajduje się a będące kontynuacją konstrukcji A. B3: trzy jednostki, G=2, R=1; A–B i B–C mają charakter skrajny. B4: trzy jednostki, G=2, R=1; b po C wskazuje osadzenie centralne wewnątrz B, a a po B wskazuje osadzenie centralne wewnątrz A. Typ położenia nie zmienia liczby rodziców ani poziomów. Dlatego nie należy dodawać dwóch do G tylko dlatego, że występują dwa małe znaczniki.

B5: A⟨B⟨C⟩b⟩, N=3, G=2, R=1. B znajduje się na prawym skraju A, C wewnątrz B centralnie. Jedna konstrukcja może łączyć dwa sposoby położenia członów na różnych poziomach. To nie jest konflikt, o ile reguła na to pozwala.

W naturalnym opisie „Katalog pokazuje kartę, która opisuje mapę” główny człon zawiera informację o katalogu i karcie, konstrukcja względna o mapie pojawia się po karcie, na końcu. W drugim przykładzie „Katalog, który pokazuje kartę, ma indeks” zdanie względne rozdziela wyrażenie nadrzędne „Katalog ma indeks”. Uczymy się zauważać położenie struktury zależnej, nie przypisywać tej ilustracji mocy pomiarowej. Nie jest to pełna analiza składniowa języka polskiego.

## C. Dwie różne umowy
V1 dopuszcza dowolną skończoną liczbę sąsiadujących jednostek, ale zgodnie z definicją żadna z nich nie zawiera kolejnej; G=0. V2 pozwala jawnie zastąpić Y kolejną konstrukcją tego samego dozwolonego typu. W jej definicji nie ma maksymalnej głębokości, choć każdy rzeczywisty druk w tym modelu ma skończoną długość. V3 zawiera trzy wyłącznie podane wzory, zakończone na G=2. Nie wolno ich rozwijać w głąb na podstawie innych, niepodanych reguł. W V2 i V3 karty o G=0, 1 i 2 mogą wyglądać tak samo. Z samej listy trzech wydruków nie da się ustalić, którą umowę przyjęto. Przykład odróżniający reguły: X⟨Y⟨Z⟨W⟩⟩⟩; jest zgodny z V2, ale nie jest jednym z dopuszczonych wzorów V3.

Nienapotkanie czteropoziomowego druku nie jest stwierdzeniem zakazu. Milczenie obserwowanego korpusu na ten temat może wynikać z tego, które karty wybrano do zbioru. O regule wnioskujemy na podstawie jej jawnej definicji, a nie liczby dotychczas istniejących kart. Jeśli definicji brakuje, pozostawiamy dwie możliwości. Podobnie V1 może mieć wiele członów bez żadnego osadzenia. W tym modelu długość może być nieograniczona w obu definicjach, ale głębokość tylko w V2.

## D. Czego nie zachowuje tabela?
Poziomy: A=0, B=1, C=2, D=1, E=0. Rodzic C to B, nie A bezpośrednio. Prawidłowy zapis bez końcowych znaczników: A⟨B⟨C⟩; D⟩; E. Alternatywny zapis A⟨B⟨C⟩b; D⟩; E ma identyczną strukturę rodziców i kolejność jednostek, a różni się miejscem osadzenia C u B. Tabela nie pozwala ustalić, czy b występowało. Do dokładnego odtworzenia konwencji potrzebne jest pole „końcowy znacznik jednostki” albo jawny status kontynuacji rodzica. Jeżeli zapis może zawierać niezgodne znaczniki, powinniśmy zachować ich literalną wartość, nie tylko flagę „tak/nie”. Wówczas także niespójny oryginał da się odróżnić od hipotetycznej poprawki.

Z listą T2 zgodne są A; B; C; D; E i A⟨B⟨C⟨D⟨E⟩⟩⟩⟩. Każda ma N=5, pierwsza G=0, druga G=4. Listę nazw odczytano w tej samej kolejności, ale ich wzajemne zależności są inne. Minimalny zestaw pól w jawnym modelu poprawnych zapisów to identyfikator jednostki, rodzic, kolejność w grupie rodzeństwa lub głównej liście i informacja o kontynuacji rodzica. Poziom można wyprowadzić z tabeli rodziców, lecz jest użyteczną kontrolą. Nie dotyczy to dowolnych wadliwych zapisów, których brakujące nawiasy i spacje mogą wymagać osobnego zachowania oryginału.

## E. Niespójność i niewiadoma
E1: N=4, G=2, R=1; A zawiera B i D, B zawiera C. b oraz a są zgodnymi końcami. C jest osadzone centralnie u B; grupa B i D występuje wewnątrz A przed a, więc ma charakter centralny. W E2 relacje odczytane z nawiasów są takie same, lecz końcowe c zamiast b jest niezgodne z umową. Nie jest podstawą do wniosku, że C stało się rodzicem B. Można opisać przewidziane miejsce kontynuacji B i błąd jego sparowania, lecz nie wolno zapisać „B miał b” jako potwierdzonego zdarzenia. E3 ma tę samą strukturę, b poprawne, A kończy się nawiasem bez a. Zewnętrzna grupa wewnątrz A jest skrajna. E4 zachowuje czytelny fragment zawierający początek A, B wraz z wewnętrznym C i b, oraz początek kolejnego członu D; brakuje jednak zamknięcia A. Możemy zanotować strukturę fragmentu według otwartych nawiasów, ale nie uznać kompletności całego druku. Hipotetyczna poprawka: dopisz ostatnie ⟩, zachowując oryginał oraz adnotację „propozycja zgodna z regułą, niepotwierdzona”.

Przykład dwóch konstrukcji o N=4, G=2, R=1: A⟨B⟨C⟩b; D⟩ oraz A⟨B⟨C⟩; D⟩. Obie mają A jako główną, B i D u A oraz C u B. W pierwszej C jest centralna u B, grupa u A skrajna. Druga ma osadzenia skrajne. Zgodność modelu nie pozwala wnioskować o łatwości mówienia, czytania, zapamiętywania ani jakichkolwiek innych cechach osób.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)
- **2 pkt:** poprawna tabela N/G/R i uzasadnienie różnicy A1/A3.
- **2 pkt:** rozróżnienie P i C z lokalnym przypisaniem na dwóch poziomach B5.
- **2 pkt:** rozróżnienie V1, V2, V3 i poprawny kontrprzykład czwartego poziomu.
- **2 pkt:** dwa zapisy zgodne z tabelą D oraz rozpoznanie utraconego znacznika.
- **2 pkt:** rozdzielenie relacji hierarchii, błędnego końca i niekompletności w E2/E4.
- **2 pkt:** obie własne konstrukcje spełniają N/G/R i jawnie zapisano ograniczenie interpretacji.

Jeden punkt przy każdej pozycji oznacza częściowe uzasadnienie. Nie ma progu ani oceny. W razie pomyłki wróć do odpowiedniego wiersza definicji. Użyj poziomów przy liczeniu G, pola rodzic przy rozróżnianiu rodzeństwa, a znacznika kontynuacji przy rozróżnieniu P/C. Przy V2/V3 sprawdzaj regułę, nie długość listy przykładów. Przy E4 oddziel hipotetyczną naprawę od zachowania oryginału jako źródła. Nie organizuj rzeczywistych prób mowy ani testów pamięci; samoocena służy wyłącznie rozwiązaniu tych papierowych zadań.
