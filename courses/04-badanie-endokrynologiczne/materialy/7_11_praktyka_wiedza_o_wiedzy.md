# 7.11 · Dwie kopie i wiedza o wiedzy
**Samodzielna praktyka formująca — bez oceny i bez importu.** Powiązanie z metadanymi kursu: M7.11, bezpieczeństwo, dokumentacja i przekaz. Ćwiczenie rozwija precyzję rozumowania o zakresie informacji; nie jest instrukcją przekazu medycznego.

## Cel, czas i granice
Po 45–60 minutach powinieneś umieć odróżnić prawdziwość zdania od jego znajomości przez dwa formalne podmioty; rozpoznać wiedzę wzajemną i wyższe poziomy wiedzy o wiedzy, a następnie wskazać, kiedy warunki papierowego modelu uzasadniają pojęcie wiedzy wspólnej. Nauczysz się podawać stan alternatywny, który podważa nieuzasadnione twierdzenie. Przygotuj kartkę do narysowania tabel, nie zbieraj żadnych informacji od uczestników. Wszystkie podmioty A, B i C są abstrakcyjnymi skrzynkami w fikcyjnej tablicy symboli. Nie są ludźmi, pracownikami ani urządzeniami. Nie ma badań, chorych, decyzji zdrowotnych, parametrów lub procedur, rzeczywistych danych ani instrukcji organizacji bezpieczeństwa. Nazwy skrzynek służą tylko oznaczeniu kolumn odmiennej dostępności informacji. Nie odgrywaj scenariusza z prawdziwymi odbiorcami.

### 📚 Krótkie wprowadzenie
W modelu przyjmujemy zdanie P, np. „w nadrzędnym katalogu występuje gwiazda”. Różne możliwe arkusze symboliczne zawierają P prawdziwe lub fałszywe. Dla każdej skrzynki każda sytuacja ma swoją etykietę widoczności. Z perspektywy A nie da się odróżnić sytuacji o tej samej etykiecie A; analogicznie dla B. To przyjęta definicja modelu, nie obserwacja działania człowieka i nie implementacja jakiegokolwiek systemu. W konkretnym arkuszu skrzynka A „wie P” wtedy i tylko wtedy, gdy P jest prawdziwe we wszystkich sytuacjach o tej samej etykiecie A. Podobnie definiujemy „B wie P”. Przyjęty idealizowany model ma trzy właściwości: rzeczywisty arkusz należy do odpowiedniej grupy, etykiety są jednoznaczne, a pełna tabela stanów i sposób grupowania stanowią wspólne założenie zadania. Nie zakładamy takich własności poza modelem.

Mówimy o wiedzy wzajemnej pierwszego poziomu E1, kiedy zarówno A, jak i B wiedzą P. Poziom E2 to sytuacja, kiedy A wie E1 i B wie E1. Poziom E3 oznacza analogicznie, że obie skrzynki wiedzą E2. Każdy z nich dotyczy innego zdania niż poprzedni. Dla każdego poziomu najpierw ustal wartość odpowiedniego zdania we wszystkich wierszach, dopiero potem rozważ grupę widoczności. Wyrażenie „A wie, że B wie P” nie oznacza jeszcze automatycznie „B wie, że A wie P”. Kierunek ma znaczenie. W modelu wiedza jest faktywna: jeśli A wie P, P jest prawdziwe. Przypuszczenie, deklaracja albo etykieta kopii nie są zamiennikami tej definicji. Wzajemna wiedza o jednym zdaniu nie jest pełną znajomością całego arkusza.

Wiedza wspólna C oznacza utrzymanie każdego kolejnego poziomu, nie tylko osiągnięcie ustalonej liczby. Można ją wykazać na skończonej tablicy bez wypisywania nieskończonego ciągu: jeżeli istnieje zbiór sytuacji S zawierający wskazany arkusz, w którym P zachodzi wszędzie i każda grupa widoczności obu skrzynek pozostaje w S, to każdy dalszy poziom również zachodzi w S. Uzasadnienie jest indukcyjne: skoro wszystkie wiersze S mają E1, to wszystkie grupy z S również mają E1, zatem E2, a dalej następne poziomy. Jeżeli zbiór S zawiera sytuacje, w których P jest fałszywe, nie można użyć tej racji. Można też kolejno wyznaczać zbiory E1, E2 i dalsze aż do ich ustalenia się w skończonej tabeli; wszystkie te zbiory są malejące, bo każdy wiersz należy do własnej grupy. To sposób sprawdzenia twierdzenia o podanej tabeli, a nie rzeczywista procedura komunikacyjna.

![Cztery odrębne warstwy: prawda, wiedza indywidualna, wiedza wzajemna i trwałość kolejnych poziomów.](7_11_praktyka_wiedza_o_wiedzy.svg)

```mermaid
flowchart TD
 P["📄 P w arkuszu"] --> A["A: całe pole widoczności"]
 P --> B["B: całe pole widoczności"]
 A --> E["E1: obie wiedzą P"]
 B --> E
 E --> F["E2: obie wiedzą E1"]
 F --> G["E3 i wyżej"]
 G --> H["♻️ Czy cały zbiór jest domknięty dla obu pól?"]
```

Alternatywa tekstowa: P dotyczy arkusza. Z dwóch grup widoczności ustala się E1, następnie z grup widoczności E2 itd. Sama prawdziwość P ani to, że obie skrzynki znają P, nie dowodzi wszystkich poziomów. [H5P: cztery widoki](../h5p/7_11_praktyka_wiedza_o_wiedzy.h5p) przedstawia tę samą koncepcję w czterech fazach, z opisami i pytaniami. Można pominąć animację i wykorzystać tabele oraz klucz. Pakiet sprawdzono statycznie, nie w środowisku Moodle.

## Rozwiązany przykład — dwie kopie
Wybieramy arkusz r0. Oto cały katalog możliwości, żadna sytuacja nie dotyczy realnego adresata.

| Arkusz | P | A | B |
|---|---|---|---|
| r0 | 1 | a | b |
| r1 | 1 | a | c |
| r2 | 0 | d | c |

W r0 grupa A zawiera r0,r1, więc A wie P. Grupa B zawiera wyłącznie r0, więc B wie P. E1 jest prawdziwe w r0. Jednak w r1 B dopuszcza r2, gdzie P jest fałszywe. E1 w r1 jest zatem fałszywe. A w r0 nie umie odróżnić r0 od r1, nie wie więc E1. B w r0 wie E1, ponieważ jej grupa jest jednoelementowa. E2 jest fałszywe. Z właściwych przesłanek wynika zatem ograniczone stwierdzenie „obie wiedzą P w r0, ale nie obie wiedzą o wzajemnej wiedzy”. Nie wolno zamienić drugiej części na ocenę wiarygodności podmiotu. Wystarczy podać konkretny arkusz r1, aby wykazać, dlaczego jeden kierunek wiedzy wyższego rzędu nie zachodzi. Nie podważamy tego, co skrzynki widzą, lecz silniejszy wniosek uzyskany z ich grup widoczności.

## 📝 Stacje papierowe
Przy każdym zadaniu narysuj osobno kolumny „fakt P”, „A wie P”, „B wie P”, „E1”, „A wie E1”, „B wie E1” i „E2”. Dodatni wpis oznacza, że wszystkie wiersze odpowiedniej grupy spełniają warunek; ujemny wpis wymaga jednego konkretnego kontrprzykładu. Nie wyciągaj wniosków z podobieństwa nazw. Zachowuj poprzednie wersje tabeli na kartce, ponieważ ćwiczymy porównywanie przy tych samych założeniach. Klucz czytaj dopiero po udzieleniu odpowiedzi.

### 1. Dwie zgodne kopie, różne kierunki
| Arkusz | P | A | B |
|---|---|---|---|
| k0 | 1 | m | n |
| k1 | 1 | q | n |
| k2 | 0 | q | p |
Wskazany arkusz to k0. Wypisz grupy dla każdej skrzynki w każdym wierszu. Ustal E1 i E2 we wszystkich wierszach. Osobno zaznacz zdania „A wie, że B wie P” i „B wie, że A wie P” w k0. Zapisz konkretny kontrprzykład dla kierunku, który nie zachodzi. Porównaj z przykładem rozwiązanym: czy zamiana strony mającej pewniejszą informację zmienia prawdziwość E1 albo E2? Nie wystarczy narysować strzałkę, nazwij dokładnie warunek rozstrzygający. Na końcu sformułuj zwięzłe zdanie, które nie przypisuje obu stronom wiedzy wyższego rzędu bez oparcia w tabeli.

### 2. Drugi poziom i dopiero trzeci kontrprzykład
| Arkusz | P | A | B |
|---|---|---|---|
| s0 | 1 | a | j |
| s1 | 1 | a | k |
| s2 | 1 | b | k |
| s3 | 0 | b | m |
W s0 obie skrzynki mają pewną informację o P. Uzupełnij kolumny E1, E2, E3 dla każdego arkusza. Przy każdym nowym poziomie korzystaj z całej poprzedniej kolumny, nie tylko z s0. Który pierwszy poziom zawodzi w s0, chociaż wcześniejszy zachodzi? Wskaż po kolei sytuację wykluczającą go. Dopisz, dlaczego dodanie P prawdziwego w s2 nie gwarantuje prawdziwości P w każdej grupie dostępnej z s2. Czy można z faktu E2 wnioskować C w każdej skończonej tabeli? Użyj podanego modelu do udzielenia odpowiedzi, zamiast polemizować o działaniu rzeczywistych skrzynek.

### 3. Wspólny zbiór zamiast pojedynczej pewności
| Arkusz | P | A | B |
|---|---|---|---|
| u0 | 1 | a | j |
| u1 | 1 | a | k |
| u2 | 1 | b | k |
| u3 | 0 | c | m |
Porównaj z tabelą stacji 2. Zmieniła się tylko etykieta A w u3. Ustal E1, E2, E3 oraz wskaż zbiór S potwierdzający każdy poziom w u0. Zaznacz różnicę między tym zbiorem a jednoelementową grupą B w u0. Wyjaśnij dlaczego obecność P fałszywego w całej tabeli nie musi podważać C w u0. Czy w u0 skrzynka A zna dokładny numer arkusza? Czy w u1 B zna numer arkusza? Odpowiedz oddzielnie o znajomości konkretnego zdania i o rozpoznaniu stanu. Przygotuj dwa krótkie opisy: pierwszy z prawdziwym wnioskiem o C, drugi opisujący nadmiernie mocny wniosek o identyfikacji każdego wiersza, który następnie odrzuć.

### 4. Tablica wszystkich a prywatne paski
W modelu prywatnym wybierz p0:
| Arkusz | P | A | B |
|---|---|---|---|
| p0 | 1 | a | d |
| p1 | 1 | b | d |
| p2 | 0 | b | e |
W modelu publicznym wybierz h0: 
| Arkusz | P | A | B |
|---|---|---|---|
| h0 | 1 | W | W |
| h1 | 1 | W | W |
| h2 | 0 | N | N |
Symbole W i N to w drugim modelu jawnie wspólnie znane grupy obu skrzynek, nie nazwy kanałów ani rzeczywisty sposób dostarczenia. Porównaj E1, E2 i C w p0 oraz h0. Oba arkusze mają P prawdziwe i obie skrzynki wiedzą P. Wyjaśnij, dlaczego drugi model pozwala jednak na silniejszy wniosek. Następnie zapisz, dlaczego wydrukowanie słowa „publiczny” na pierwszej tabeli bez zmiany jej założeń nie tworzyłoby C. Nie projektuj żadnego sposobu nadawania informacji; oceniaj wyłącznie podane dwie statyczne tabele.

### 5. Zmiana grupy objętej zdaniem
| Arkusz | P | A | B | C |
|---|---|---|---|---|
| v0 | 1 | a | b | c |
| v1 | 1 | a | b | d |
| v2 | 0 | e | f | d |
Początkowo grupa formalnych skrzynek obejmuje wyłącznie A i B. Potem na tej samej tabeli definiujemy grupę A,B,C. Ustal dla obu zakresów E1, E2 i wiedzę wspólną w v0. Podaj zbiór uzasadniający pozytywny wniosek dla węższej grupy. Wyjaśnij dlaczego dołączenie nowej kolumny zmienia znaczenie „wszyscy wiedzą”, mimo że stan P i pola A,B są niezmienione. W szerszej grupie ustal, w której sytuacji C nie wie P, i które inne skrzynki nie wiedzą, że wszyscy wiedzą P. Nie mieszaj nazwy skrzynki C z oznaczeniem wiedzy wspólnej: w tym zadaniu zapisuj wiedzę wspólną jako CW.

### 6. Niepełna mapa możliwych stanów
Oto fragment tabeli:
| Arkusz | P | A | B |
|---|---|---|---|
| z0 | 1 | a | b |
| z1 | 1 | a | b |
| z2 | ? | a | d |
Nie wiadomo, czy P zachodzi w z2, lecz pozostałe wpisy są kompletne. Ustal osobno model I, w którym P w z2 ma wartość 1, oraz model II, w którym ma wartość 0. Wyznacz E1 i wiedzę wspólną w z0 w obu modelach. W żadnym z nich nie zmienia się liczba arkuszy ani etykiety. Przygotuj warunkowy opis w trzech zdaniach, odróżniający to, co wynika w każdym uzupełnieniu, od tego, co pozostaje nierozstrzygnięte. Dlaczego nie wolno wypełniać znaku zapytania przez kopiowanie sąsiedniego wiersza? Podaj konkretną cechę brakującej informacji, która rozstrzyga różnicę między dwoma modelami.

## Źródła i materiały publiczne
Zakotwiczenie definicji: Robert J. Aumann, [Agreeing to Disagree](https://www.haverford.edu/sites/default/files/Aumann1976.pdf), Annals of Statistics 4(6), 1976, s.1236–1239. Używamy tylko pojęcia podziałów informacyjnych, bez zastosowań probabilistycznych twierdzenia o zgodzie. [Stanford Encyclopedia of Philosophy, Common Knowledge](https://plato.stanford.edu/archives/sum2026/entries/common-knowledge/), wydanie lato 2026, rozwija poziomy wiedzy i definicję formalną. Samodzielne tabele są autorskimi pomocami, nie zaczerpnięto przykładów z tych tekstów.

Materiały multimedialne, publiczne metadane sprawdzone 27.12.2026 (nie odtworzono, nie potwierdzono indywidualnej licencji; jedynie odsyłacze):
- [Lecture 25: Common Knowledge](https://ocw.mit.edu/courses/14-12-economic-applications-of-game-theory-fall-2025/resources/mit14_12f25_lec25_1080p_mp4/), Ian Ball, MIT, USA, EN, kurs jesień 2025; najbardziej bezpośrednio odnosi się do formalnych poziomów.
- [Common Knowledge: What it is and why we can’t live without it](https://www.youtube.com/watch?v=90V6Kjw1RzQ), Mike Wilby, Anglia Ruskin University, UK, EN, około 2021; kontekst filozoficzny, nie instrukcja.
- [MOOC TEORIA JUEGOS. Interdependencia estratégica](https://www.youtube.com/watch?v=EcuqKXkHR50), Universidad Rey Juan Carlos, Hiszpania, ES, 29.05.2017; szerszy kontekst zależności, nie wykład definicji wiedzy wspólnej.
- [What Happens When We All Know?](https://www.worldsciencefestival.com/videos/what-happens-when-we-all-know/), Brian Greene i Steven Pinker, World Science Festival, USA, EN, około 2025; popularnonaukowe tło, nie podstawa dowodu.
Żadnych multimediów zewnętrznych nie kopiowano. Własny SVG i animacja w H5P mają pełny opis tekstowy powyżej i w kluczu. Źródła naturalnego języka nie zmieniają formalnego, nierzeczywistego charakteru tablic. 
