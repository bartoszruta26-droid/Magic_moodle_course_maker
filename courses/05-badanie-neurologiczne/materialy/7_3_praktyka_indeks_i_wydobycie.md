# 7.3 | Indeks, wskazówka i wydobycie informacji 🗂️

**Ćwiczenie formujące i nieoceniane, moduł 7.3.** Całość oparta na fikcyjnej papierowej kartotece wystawy. Nie jest to badanie pamięci, trening pacjenta, procedura przesiewowa, obserwacja czyjegoś zachowania, test neuropsychologiczny, diagnoza ani wskazanie do leczenia. Wszystkie dane opisują dokumenty i wymyślone indeksy. Czytelnik może cały czas widzieć tabele i nie ma niczego zapamiętywać. Nie mierzymy czasu wykonania, nie prowadzimy prób z człowiekiem. Rozwiązanie mówi o zrozumieniu modelu informacji, a nie o sprawności pamięci uczestnika.

## 🎯 Dlaczego różne sposoby dostępu do informacji nie są tym samym?

W psychologii poznawczej wydobywanie (retrieval) oznacza odzyskiwanie informacji z pamięci. Rozpoznawanie (recognition) wiąże się z identyfikacją wcześniej napotkanej informacji przy ponownym kontakcie z nią; odtwarzanie (recall) dotyczy jej przywołania. W literaturze odróżnia się również przywołanie ze wskazówką i bez niej. Porównaj [OpenStax Psychologia, rozdział 8.1](https://openstax.org/books/psychologia-polska/pages/8-1-jak-dziala-pamiec) oraz [APA, associative memory](https://dictionary.apa.org/associative-memory). To pojęcia dotyczące rzeczywistej pamięci, lecz nie stosujemy ich jako kryteriów oceny ludzi. W naszym zadaniu uproszczona analogia papierowa pozwala rozdzielić: istnienie rekordu, jego osiągalność przez wskazówkę, rozstrzygnięcie między podanymi możliwościami i dostęp do żądanej treści. Kartoteka nie jest modelem biologicznego mechanizmu pamięci. W szczególności nie dowodzimy, że wspomnienie stanowi zapisaną bez zmian kartkę, ani że mózg wyszukuje ją dokładnie w opisany sposób.

Po wykonaniu stacji będziesz umieć:
- odróżniać kartę faktycznie znajdującą się według jawnego spisu od jej odnośnika w indeksie;
- rozpoznawać, czy zapytanie o nazwę z podanych kandydatów sprawdza to samo pole co żądanie treści;
- analizować zakres wskazówki i problem wielu odnośników związanych z tym samym słowem;
- zauważać, że różne indeksy mogą prowadzić do tego samego rekordu albo żądanej treści nie zawierać;
- rozróżniać brak wyniku, brak dostępu i nieznany stan przechowania;
- przedstawić porównanie dwóch wyników z jasną informacją o drodze dostępu, bez przypisywania właściwości psychologicznych osobie.

## 📚 Model wystawy „Papierowy most”

Każda karta obiektu ma identyfikator I, krótką nazwę N, etykiety tematyczne T i osobną treść D (opis katalogowy). Istnieje niezależny spis kart S. Indeks X jest po prostu listą powiązań słowo–ID. Czasem jest niekompletny; nie zawiera opisu D. W przypadku znanego ID można sprawdzić, czy spis S potwierdza jego istnienie, oraz czy treść jest dostępna do odczytu. Nie dopowiadaj treści D na podstawie samego słowa w indeksie. W każdej stacji obowiązuje jej własny jawny zestaw kart. Nie wykonujemy żadnych operacji na ludzkiej pamięci.

| Pole | Co zawiera | Czego nie gwarantuje |
|---|---|---|
| S | spis obiektów | zawartość treści, jeśli nie jest dostępna |
| I | identyfikator konkretnej karty | istnienie wszystkich jej pól |
| X | odnośniki, np. „morze” → P2, P3 | kompletność spisu lub identyczność opisu |
| N | nazwę obiektu | treść opisu D |
| D | żądany tekst w rekordzie | dostęp przez dowolną wskazówkę |

Trzy operacje modelu mają różny zakres informacji wejściowej. **A** to odczyt D przy znanym I i dostępnym rekordzie. **B** to wybranie pasującego ID na podstawie znanego słowa X. Wynikiem B może być jedno ID, lista kilku ID lub brak odnośnika. **C** to porównanie podanej nazwy lub ID z niezależnym spisem S. C odpowiada na pytanie o przynależność do jawnego zbioru, a niekoniecznie o treść rekordu D. Możemy łączyć B→A albo C→A, ale zachowujemy po drodze informacje o tym, czego dostarczyło pierwsze działanie. 

Indeks może zawierać odnośnik, który nie prowadzi do dostępnej treści. Może również nie zawierać odnośnika do karty obecnej w spisie. Zbiór kandydatów przy danym słowie nie jest zawsze jednoznaczny. Dodatkowa wskazówka może ograniczyć zbiór, jeśli indeks zawiera obie relacje, albo wprowadzić nieuzasadnione wykluczenie, jeśli indeks jest niekompletny. Gdy wiadomo, że indeks dla danego słowa jest niepełny, z braku odnośnika nie wynika, że karta nie ma takiej własności.

![Mapa czterech warstw kartoteki](./7_3_praktyka_indeks_i_wydobycie.svg)

```mermaid
flowchart TD
 X["X: słowo w indeksie"] --> B["B: kandydaci ID"]
 C["C: jawny spis S i podany ID"] --> I["Potwierdzony ID"]
 B --> I
 I --> A["A: odczyt D"]
 I --> U["Brak dostępnej treści"]
```

Alternatywa: słowo X kieruje do kandydatów B, natomiast porównanie C może potwierdzić ID w spisie S. Ani lista kandydatów, ani potwierdzenie ID nie są treścią D. Po wybraniu rekordu można otrzymać dostępny D albo informację o jego niedostępności. Diagram dotyczy wyłącznie dokumentów.

## 🔍 Przykład rozwiązany krok po kroku

Spis S obejmuje P1 „Dom”, P2 „Latarnia”, P3 „Most” i P4 „Park”. Dla P2 D brzmi „rysunek z trzema oknami”; dla P3 „rysunek z jednym przęsłem”; dla P4 D jest oznaczone jako niedostępne. P1 ma dostępny opis „rycina z dwoma kominami”. Indeks X1 zawiera: „morze”→P2,P3; „światło”→P2; „drzewa”→P4. Przyjmujemy, że X1 może być niepełny.

Zapytanie „morze” zwraca B={P2,P3}. Nie da się na tej podstawie wybrać konkretnej treści. Gdy dodatkowo znamy wskazówkę „światło” i rozpatrujemy wyłącznie zarejestrowane powiązania X1, przecięcie daje P2. Osobny A odczytuje „rysunek z trzema oknami”. Warto zapisać odrębnie, że pierwsza lista miała dwa odnośniki, druga jeden wynik w ramach X1, a treść pochodzi z rekordu, nie z pierwszej wskazówki.

Zapytanie C „czy P4 występuje w S?” ma odpowiedź tak. Próba odczytu A dla P4 zwraca brak dostępnej treści. Te komunikaty mogą współistnieć bez sprzeczności. Nie dowodzi to, że P4 przestał istnieć, a jedynie ogranicza dostęp w ramach modelu.

Przenieśmy P2 do indeksu X2, gdzie „światło” ma odnośniki P1 i P2. Spis i treści pozostały niezmienione. W zapytaniu B mamy teraz dwóch kandydatów, choć przedtem jeden. To zmiana struktury dostępu, nie dowód zmiany zawartości P2. Nie przypisujemy jej mechanizmu pamięci człowieka. 

## 🧩 Pięć niezależnych stacji

### 1. Wielu kandydatów i jedna treść
| ID | nazwa | D |
|---|---|---|
| G1 | Róża | akwarela w drewnianej oprawie |
| G2 | Cis | szkic na szarym papierze |
| G3 | Buk | akwarela na białym papierze |
| G4 | Trawa | tekst o zmierzchu |

X1: „zieleń”→G1,G2,G3; „akwarela”→G1,G3; „oprawa”→G1; „tekst”→G4. S obejmuje G1–G4. Przyjmujemy kompletność jedynie pokazanych odnośników jako listy wynikowej, nie jako opisu wszystkich cech obiektów.

A. Podaj B dla „zieleń”, „akwarela” oraz „oprawa”. Jeżeli redaktor pyta o ID wspólne dla wszystkich tych zapisanych wskazówek, wskaż wynik. Na końcu podaj D dla tego ID, odróżniając informację uzyskaną z indeksu od odczytanej z rekordu.
B. W nowym indeksie X2 „oprawa” prowadzi do G1 oraz G3, inne odnośniki są takie same. Porównaj listy wspólnych kandydatów. Czy zmiana indeksu dowodzi, że zmienił się opis G3? Wyjaśnij różnicę między dopisywaniem relacji a zmianą dokumentu.
C. Przy X1 redaktor otrzymał podaną nazwę „Buk” i potwierdził ją przez S. Porównaj to z operacją A dla G3. Jakiej informacji nie dostarcza wprost stwierdzenie, że nazwa występuje w katalogu?
D. Zaproponuj dwie różne dodatkowe wskazówki wpisane do X2, każdą tak zdefiniowaną, aby zawężała kandydatów do G1 lub G3. Powiedz, co stanowi hipotetyczne rozszerzenie indeksu, a co potwierdzony wynik na bazie starego X2.

### 2. Brak odnośnika nie oznacza braku dokumentu
Spis S obejmuje L1, L2, L3 i L4. D dla L1: „widok zatoki”, L2: „fragment mapy”; D dla L3: niedostępne; D dla L4: „rysunek szlaku”. X1: „mapa”→L2, „morze”→L1, „port”→L3. Indeks jawnie niepełny.

A. Zapisz wyniki czterech operacji: B dla „mapa”; C dla L4; A dla L4; A dla L3. Które operacje rozstrzygają istnienie w spisie, a które treść?
B. B dla „szlak” zwraca pustą listę. Czy wolno stwierdzić, że L4 jest nieobecny albo jego treść nie wspomina o szlaku? Przywołaj konkretne pola zadania pozwalające odróżnić te zdania.
C. Utwórz wersję X2, w której „szlak” prowadzi do L4. Spis i treści nie zmieniają się. Zapisz dwa zdania: co zmieniło się po aktualizacji X i co pozostało takie samo. Nie przypisuj hipotetycznej aktualizacji czasu ani jakości ludzkiego procesu poznawczego.
D. Wyobraź sobie katalog bez pola S, gdzie B dla „szlak” nadal jest puste. Opisz dwie historie zgodne z tym skąpym zapisem: w jednej L4 istnieje, w drugiej nie. Jakiej niezależnej informacji trzeba do rozróżnienia wersji? Nie utożsamiaj niepewności z zaprzeczeniem.

### 3. Podana nazwa a żądany opis
Wydawnictwo podaje spis S: Q1 „Kładka”, Q2 „Wieża”, Q3 „Młyn”, Q4 „Łąka”. D są dostępne dla Q1 i Q2, odpowiednio „rysunek z dwiema podporami” oraz „akwarela z otwartym oknem”; Q3 ma brak opisu w udostępnionym wyciągu, a Q4: „notatka o zielonej ścieżce”. Osobna lista propozycji zawiera nazwy: Kładka, Wiadukt, Młyn, Łąka, Kamienica.

A. Dla każdej nazwy określ, czy występuje w jawnym S. Dla potwierdzonych nazw podaj ID, a następnie status D. Zapisz status wyciągu dla Q3 bez dopisywania treści.
B. Redaktor zauważa, że Młyn znajduje się w katalogu i proponuje D „szkic śmigieł”. Co w tej wersji jest potwierdzone, a co jest nową hipotezą? Podaj dwie różne możliwe treści zgodne z brakiem udostępnionego D, lecz żadnej nie nazwij ustaloną.
C. Załóż, że Q2 pojawia się w drugiej liście propozycji, lecz pierwsza lista go nie zawierała. S i D nie zmieniają się. Czy większa liczba pozycji możliwych do potwierdzenia na drugiej liście rozstrzyga o zmianie kartoteki? Zapisz osobno zmianę listy wejściowej i stan spisu.
D. Wybierz dwie nazwy potwierdzone i jedną niepotwierdzoną. Podpisz tabelę w taki sposób, aby przyszły redaktor nie uznał liczby potwierdzonych nazw za liczbę odczytanych opisów. Wyjaśnij, dlaczego w zadaniu wszystkie listy pozostają stale dostępne i nie są próbą pamięci.

### 4. Wskazówka przeciążona i niedostępny rekord
S obejmuje H1,H2,H3,H4,H5. X: „warsztat”→H1,H2,H3,H4; „papier”→H1,H2; „czerwień”→H2,H3; „stempel”→H4; „noc”→H5. D: H1 „notatka o papierze”, H2 „brak dostępnej treści”, H3 „opis czerwonej plakietki”, H4 „opis znaku”, H5 „wiersz dotyczący nocy” (nie podajemy utworu, tylko wpis katalogowy).
 
A. Rozpisz B dla „warsztat” i „noc”. Następnie dla „warsztat” razem z „papier” oraz „czerwień” znajdź wspólne ID w jawnym X. Porównaj liczbę kandydatów bez odpowiedzi na pytanie o wydajność czyjejś pamięci.
B. Wybrany H2 ma brak D. Uzasadnij, dlaczego sukces zawężenia indeksu i brak odczytu treści mogą współistnieć. Jaką informację podaje S?
C. Redakcja otrzymuje aktualizację: H2 ma dostępny D „opis papierowej plakietki”. W X nic nie zmienia się. Porównaj status B i A przed zmianą i po niej. Czy liczba kandydatów wzrosła? Co konkretnie stało się możliwe?
D. Twórca planszy twierdzi, że każde dodatkowe słowo zawsze poprawi każdą odpowiedź. Skonstruuj kontrprzykład, używając „noc” jako dodatkowego słowa w zapytaniu dotyczącym H2. Omów, dlaczego rezultat odnosi się do jawnego indeksu i jego logiki, nie ogólnej jakości wskazówek w rzeczywistej pamięci.

### 5. Równe treści, różne drogi dostępu
Katalog S1 i S2 obejmuje te same ID T1,T2,T3. D dla T1: „szkic mola”; dla T2: „rysunek ogrodu”; dla T3: „mapa parku”. X1: „woda”→T1 i „park”→T2,T3. X2: „woda”→T1,T2 i „park”→T3. Listy C zawierają odpowiednio (T1,T3,T9) i (T1,T2,T3).
 
A. Porównaj B dla dwóch słów w X1 oraz X2. Wskaż przykłady, gdzie wynik jest bardziej jednoznaczny lub mniej jednoznaczny. Czy z samego odnośnika „woda”→T2 wynika, że treść D zawiera słowo „woda”?
B. Z obu list C wybierz ID potwierdzone przez wspólny spis. Podaj, ile nazw można zweryfikować i czy można odczytać wszystkie trzy treści w obu wersjach, jeśli niezależnie znamy wszystkie ID. Rozdziel zakres listy wejściowej od zakresu dostępnej zawartości.
C. Zmień tylko D dla T1 w nowej wersji na „szkic łodzi”, pozostaw S2 i X2 bez zmian. Jak zmienia się wynik A i czego nie widać w B lub C? To nowa wersja opisu w fikcyjnym modelu, a nie odniesienie do fałszywych lub prawdziwych wspomnień.
D. Przygotuj trzyzdaniową notatkę o użytych drogach dostępu: jakie były wskazówki, jakie rekordy zwrócił indeks i skąd pochodziła treść. Dodaj ograniczenie, że nie zmierzono żadnej funkcji poznawczej uczestnika. Wskaż, której wersji dokumentu dotyczą przytoczone słowa.

## 📝 Praca końcowa i dostępność
Przejdź do [osobnego klucza](./7_3_praktyka_indeks_i_wydobycie_klucz.md), a potem do [12 pytań](./7_3_praktyka_indeks_i_wydobycie_samosprawdzenie.md). W [storyboardzie](./7_3_praktyka_indeks_i_wydobycie_storyboard.md) jest specyfikacja czterech faz z autorską [animacją GIF](./7_3_praktyka_indeks_i_wydobycie_etapy.gif); brak lokalnego, potwierdzonego typu pakietu H5P, dlatego storyboard jest jawnie nieoperacyjny. Animacja ma dostępny tekstowy odpowiednik, bez potrzeby ruchu czy czasu odpowiedzi. 

## 🔗 Źródła i materiały
Metadane sprawdzono 27.12.2026.
- OpenStax, [Psychologia, 8.1 Jak działa pamięć](https://openstax.org/books/psychologia-polska/pages/8-1-jak-dziala-pamiec), PL, otwarty podręcznik; rozróżnienie wydobywania i rozpoznawania. Nie wykonujemy wymienionych tam demonstracji.
- APA Dictionary of Psychology, [Retrieval](https://dictionary.apa.org/retrieval), [Recognition memory](https://dictionary.apa.org/recognition-memory), [Associative memory](https://dictionary.apa.org/associative-memory), EN, definicje pojęć. 
- Aleš Stuchlík, [Jak se učíme a pamatujeme si](https://www.youtube.com/watch?v=cFafTpzcQuA), CZ, 29.09.2023, publiczny wykład Pátečníci Sisyfos przy PřF UK, część „Paměťové procesy” około 31:06; tło naukowe, nie badanie.
- Steve Most (UNSW Sydney), [Retrieval Cues & Memory](https://www.youtube.com/watch?v=II6vs9CeiBQ), EN, Australia, 24.09.2020; materiał wykładowcy o wskazówkach.
- Brooke Miller (UT Austin), kanał Course Hero, [Retrieving Memories](https://www.youtube.com/watch?v=oCBe2ynPPHI), EN, 15.03.2019; komercyjna platforma, pomocnicze objaśnienie pojęć, nie źródło rozstrzygające.
- MIT OpenCourseWare, [Cognitive Neuroscience of Remembering](https://ocw.mit.edu/courses/9-93-cognitive-neuroscience-of-remembering-creating-and-controlling-memory-january-iap-2002/), EN, 2002; akademicki kontekst rozróżnienia procesów pamięci. Nie kopiujemy ilustracji ani demonstracji.

Nie potwierdzono odtworzenia całych filmów ani licencji do ponownego rozpowszechniania. Pozostawiono linki, bez kopiowania. Nie znaleziono trafnych zweryfikowanych filmów RU/ZH/JA o tym konkretnym celu. Autorska grafika i animacja odnoszą się wyłącznie do jawnego katalogu dokumentów. Wymagana recenzja dydaktyczna przed wykorzystaniem w nauczaniu.
