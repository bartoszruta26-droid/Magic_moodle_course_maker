# 21.1. 🧩 Praktyka formująca: podobieństwo nazwy w różnych kanałach i tożsamość obiektu

**Powiązanie z programem:** rok I, semestr II, moduł 21 „Farmakologia i farmakoterapia”, temat 21.1 „Rozpoznawanie ryzyka lekowego, edukacja i współpraca”. Cel dodatkowy: rozróżnienie podobieństwa wyglądu i podobieństwa brzmienia, odróżnienie obu od tożsamości przedmiotu, oraz zrozumienie, że zmiana kanału informacji może stworzyć nowe możliwości niejednoznaczności.

**Bezpieczeństwo:** wszystkie przykłady to całkowicie fikcyjny katalog ozdobnych zakładek do książek i ich umownych nazw. Nie ma produktów leczniczych, nazw leków, recept, dawek lub instrukcji przyjmowania, wydawania, przygotowywania czy dobierania leków. Nie wykonuje się żadnych działań na człowieku ani rzeczywistej oceny. To nieoceniane zadanie tekstowe; nie potrzeba nawet wypowiadać nazw na głos. Sposób zapisu i wymowy jest w każdej karcie podany przez narratora. W sprawach związanych z rzeczywistymi lekami właściwą informację zapewniają uprawnieni pracownicy ochrony zdrowia.

## 📖 Dlaczego dwie podobne nazwy nie muszą oznaczać tego samego?

WHO w dokumencie *Medication safety for look-alike, sound-alike medicines* (20 października 2023 r.) omawia problem błędów związanych z podobieństwem wizualnym i brzmieniowym w odniesieniu do leków. Są to dwa różne aspekty zagrożenia informacyjnego: podobieństwo zapisu lub opakowania może występować bez podobieństwa wymowy, a zbliżona wymowa bez identycznego wyglądu. Kontekst, kanał prezentacji oraz jednoznaczność oznaczeń mają znaczenie dla rozumienia informacji. W tej lekcji nie analizujemy rzeczywistych leków ani nie uczymy procedur bezpieczeństwa farmakoterapii. Uczymy się samego rozróżnienia pojęciowego na neutralnej papierowej kolekcji.

Wprowadzamy cztery pola:
- **G – grafika i zapis:** wygląd etykiety, tekst, typografia, umowny symbol; w zadaniu jest jawny.
- **B – brzmienie:** ustalona przez narratora tekstowa reprezentacja oznaczenia w kanale słuchowym. Nie przewidujemy wymowy na podstawie pisowni i nie testujemy percepcji uczestnika.
- **I – identyfikator:** umowny, jednoznaczny kod zakładki w naszym zamkniętym katalogu. Zmiana czcionki lub opisu nie zmienia kodu, chyba że narrator jawnie ustanowi nową wersję.
- **K – kontekst:** kanał informacji oraz to, które pola są w nim dostępne. Wnioski zależą od tej konwencji.

W codziennej komunikacji podobieństwo może być oceną subiektywną. Aby ćwiczenie było rozstrzygalne bez oceny słuchu czy wzroku człowieka, narrator przypisuje konkretne klasy zapisu i brzmienia. Jeśli dwa obiekty mają ten sam kod klasy G, uważa się je za nierozróżnialne dla uproszczonego kanału G. Jeśli mają ten sam kod klasy B, analogicznie dla kanału B. To nie model prawdziwego słuchania czy oglądania. Kody klas nie są identyfikatorami zakładek. 

| Kategoria | Co mówi w modelu? | Czego nie mówi? |
|---|---|---|
| G | które napisy i grafiki uproszczono do wspólnego oznaczenia | czy obiekty są identyczne |
| B | jakie opisy brzmienia zapisano jako równoważne | czy obiekty mają ten sam wygląd |
| I | do którego obiektu odnosi się pełna karta | czy opis skrócony jest dobrze czytelny |
| K | jakie pola są widoczne w danym przekazie | jaka informacja nie została przekazana |

```mermaid
flowchart TD
 I["I: pełne identyfikatory zakładek"] --> G["G: klasy grafiki i zapisu"]
 I --> B["B: klasy brzmienia"]
 G --> K["K: dostępny kanał"]
 B --> K
 K --> W["Wniosek tylko w granicach widocznych pól"]
```

Alternatywa: pełna metryka obiektu posiada identyfikator, opis graficzny i opis brzmienia; kanał może ujawniać jeden lub oba opisy. Umowne podobieństwo nie znaczy tożsamości. 

![Mapa G/B/I/K fikcyjnych zakładek](../assets/21_1_praktyka_mapa_zapis_brzmienie.svg)

## 🛠️ Rozwiązany przykład

W zakładkach „Krajobraz” narrator podaje nazwy A–D oraz gotowe klasy obu opisów. Nazwy i kształty nie mają żadnego związku z lekami.

| ID zakładki | Napis w katalogu pełnym | Klasa G | Klasa B |
|---|---|---|---|
| A | Most I | g1 | b1 |
| B | Most II | g1 | b2 |
| C | Las | g2 | b2 |
| D | Łąka | g3 | b3 |

Gdy oglądamy jedynie kanał G, nierozróżnialne według modelu są A i B, ponieważ g1 występuje w dwóch metrykach. Natomiast B i C są nierozróżnialne w kanale B z powodu b2. A i C różnią się w obu kanałach. Wniosek „A podobne do B w G, B podobne do C w B, więc A podobne do C w obu kanałach” jest błędny, ponieważ miesza rodzaj relacji. Związki są zapisane jawnie, a nie odgadywane przez ucznia. 

Jeśli przekażemy obie klasy jako parę (g1,b2), w tej zamkniętej tabeli odnosi się ona do B. Gdy przekażemy tylko g1, pozostają A i B. Gdyby pojawiła się piąta zakładka E z g1,b2, nawet obie klasy nie rozróżniałyby już B od E. W takiej sytuacji nie wolno utożsamiać pary opisów z unikalnym kodem obiektu. Nie jest to instrukcja identyfikowania produktów leczniczych; chodzi o prostą właściwość informacji: kanał może zachować wszystkie dane, część danych, albo dane, które po połączeniu nadal nie wskazują jednego obiektu.

## 📝 Praca samodzielna na pięciu papierowych stacjach

Nie wypowiadaj nazw na głos ani nie testuj czyjegokolwiek rozpoznawania symboli; klasy są już podane. Przepisuj kody dokładnie, zachowując rozróżnienie między kodem klasy a ID.

### A. Podobieństwo zależy od kanału

| ID | Napis pełny | G | B |
|---|---|---|---|
| P1 | Rzeka A | x1 | z1 |
| P2 | Rzeka B | x1 | z2 |
| P3 | Wzgórze A | x2 | z2 |
| P4 | Wzgórze B | x2 | z3 |
| P5 | Pole A | x3 | z1 |

Wyszukaj grupy nierozróżnialne w G, następnie w B. Przy każdym obiekcie wypisz, z którym innym obiektem może być utożsamiony przez błędny odczyt wyłącznie określonej klasy. Czy P1 i P3 są nierozróżnialne w którymś kanale? Uzasadnij, biorąc pod uwagę, że P1 i P2 dzielą klasę G, a P2 i P3 klasę B. Przygotuj tabelę trzech par: P1/P2, P2/P3, P1/P3, z osobnymi kolumnami „wspólny G” i „wspólny B”. Jaką informację tracimy, gdy połączymy te dwie kolumny w jedną rubrykę „podobne”? 

W rozszerzeniu odszukaj inną parę z tej tabeli, dla której zachodzi podobieństwo w B, ale nie G, i przygotuj jednoznaczny podpis. Nie zastępuj nieznanego wniosku przypuszczeniem, że zbliżona nazwa oznacza podobne pochodzenie obiektów.

### B. Para opisów nie zawsze wskazuje jeden przedmiot

Drugi narrator opisuje kolekcję pięciu zakładek, których obie klasy można odczytać z karty. Nie udostępnia pełnych nazw.

| ID | G | B |
|---|---|---|
| Q1 | g4 | b4 |
| Q2 | g4 | b5 |
| Q3 | g5 | b4 |
| Q4 | g4 | b5 |
| Q5 | g6 | b6 |

Na karcie widnieje zapis g4,b5, lecz pole I nie zostało przekazane. Wyszukaj wszystkie zgodne wpisy oraz wyjaśnij, dlaczego samo łączne wystąpienie obu klas nie wystarcza do ustalenia tożsamości. Porównaj sytuację z parą g4,b4 i g5,b4. Czy ten sam rodzaj przekazu może być jednoznaczny dla jednej pary, ale nie dla innej? Uzasadnij. W osobnej kolumnie zaproponuj neutralne oznaczenia „jednoznaczność w obrębie tego zamkniętego katalogu” oraz „więcej niż jeden zgodny wpis”. 

Następnie narrator rozszerza katalog o Q6 z g4,b4. Jak zmienia się poprzednia jednoznaczność tej pary? Wypisz co się zmieniło w zbiorze możliwości, a co pozostaje identyczne w Q1. Wyjaśnij, dlaczego wniosek o jednoznaczności jest ograniczony nie tylko do kanału, ale też do określonej wersji katalogu.

### C. Skrócona karta i obcięty kanał

Fikcyjna wystawa udostępnia pełne napisy: „Żuraw – rysunek”, „Żuraw – zdjęcie” i „Żuraw – drzeworyt”. Kanał skrócony G przedstawia tylko pierwsze słowo „Żuraw”, dlatego dla wszystkich trzech ma przypisaną jedną klasę g7. W narracji B1 zachowano pełne opisy, które mają odrębne klasy b7,b8,b9. Inna wersja B2 przekazuje tylko słowo „Żuraw”, z jedną klasą bx. Pełne identyfikatory to Z1, Z2, Z3.

| ID | Pełny napis | G skrócone | B1 | B2 |
|---|---|---|---|---|
| Z1 | Żuraw – rysunek | g7 | b7 | bx |
| Z2 | Żuraw – zdjęcie | g7 | b8 | bx |
| Z3 | Żuraw – drzeworyt | g7 | b9 | bx |

Zapisz, które identyfikatory odpowiadają parze g7,b8 w konwencji G/B1 oraz parze g7,bx w konwencji G/B2. Czy zmiana B1 na B2 zmieniła same obiekty, czy informację dostępną w kanale? Przygotuj dwie etykiety raportu wskazujące, w jakiej konwencji przeprowadzono odczyt. Wytłumacz, dlaczego sama informacja „odczytano Brzmienie oraz Grafikę” nie wystarcza bez znajomości zakresu obu kanałów. Co można powiedzieć o pełnym ID, jeśli w danej karcie zabrakło odpowiedniego pola? Nie uzupełniaj nieznanego identyfikatora na podstawie kolejności tabeli.

### D. Pomyłka w oznaczeniu i zmiana typografii

Fikcyjna wersja V1 etykiet na zakładkach T1 i T2 wygląda według narratora podobnie: obie należą do g8; ich opisy brzmienia b10 i b11 są odrębne. Wersja V2 zachowuje te same napisy, ale w pełnej grafice rozróżnia fragment napisu innym kształtem ramki. Narrator ustanawia g9 dla T1 i g10 dla T2, pozostawiając kody B oraz I identyczne. Jednocześnie czarno-biały skrót etykiety V2 nie zawiera ramek i pozostawia obie karty w klasie g8. 

Wyjaśnij, w którym kanale zmniejszyła się nierozróżnialność i w którym nie. Czy zmiana wyglądu potwierdza zmianę tożsamości obiektu? Napisz dwa podpisy: dla pełnej grafiki V2 i dla skrótu V2. Czy jest uzasadnione twierdzenie „V2 rozwiązało każdą niejednoznaczność”? Wskaż konkretny kontrprzykład z czarno-białej wersji. Na końcu przygotuj jednozdaniowy opis dostępności: podanie samej cechy wizualnej nie informuje, czy cały przekaz w innym kanale zachowuje rozróżnienie. Pamiętaj, że model nie dotyczy testowania rzeczywistego wzroku lub słuchu.

### E. Klasy podobieństwa a liczba rzeczywistych zdarzeń

Na wystawie V3 trzy pary zakładek wskazano jako nierozróżnialne w co najmniej jednym uproszczonym kanale. Redaktor napisał: „To dowodzi, że dokładnie trzy osoby pomyliły trzy zakładki”. Tymczasem nie prowadzono obserwacji zachowania odwiedzających. W tabeli zapisano tylko relacje między ID i klasami przedstawienia.

Rozdziel informację o potencjalnym podobieństwie od informacji o rzeczywiście opisanych zdarzeniach. Przygotuj dwa neutralne zdania: jedno o relacjach w katalogu, drugie o braku danych dotyczących ich konsekwencji. Następnie zaproponuj mały przykład z trzema ID, w którym zbieżność w G występuje dla pierwszej i drugiej karty, a zbieżność w B dla drugiej i trzeciej, lecz pierwsza i trzecia mają różne G i B. Wyjaśnij, dlaczego nie wolno automatycznie wykonać z nich jednej grupy identyczności obiektów. Uczestnik nie musi przypisywać nikomu winy ani zdolności rozpoznawania. 

## 🎞️ Powtórzenie H5P

[Mapa G/B/I/K](../h5p/21_1_praktyka_mapa_zapis_brzmienie.h5p): cztery pola odkrywane, cztery slajdy, opcjonalna jednorazowa czterosekundowa animacja, trzy pytania i informacje zwrotne. Pełna wersja tekstowa i SVG dostępne bez odtwarzania; nie testowano renderowania w Moodle.

[Klucz](21_1_praktyka_zapis_brzmienie_tozsamosc_klucz.md) i [samotest](21_1_praktyka_zapis_brzmienie_tozsamosc_samotest.md).

## 📚 Źródła i multimedia

- WHO, [Medication safety for look-alike, sound-alike medicines](https://www.who.int/publications/i/item/9789240058897), 20.10.2023, EN; tylko ogólne pojęcia podobieństwa wizualnego i brzmieniowego. Nie korzystamy z konkretnych przykładów leków ani procedur.
- WHO, [Medication Without Harm](https://www.who.int/initiatives/medication-without-harm), EN, kampania bezpieczeństwa.

Publiczne materiały, tylko zweryfikowane metadane; nie kopiujemy, nie potwierdzono licencji na reprodukcję i odtwarzania:
- WHO, [Medication Safety for Look-Alike, Sound-Alike Medicines – webinar](https://www.who.int/news-room/events/detail/2023/10/20/default-calendar/medication-safety-webinar--medication-safety-for-look-alike--sound-alike-medicines), EN, 20.10.2023, wydarzenie edukacyjne. 
- WHO, [Medication Without Harm (with voice over)](https://www.youtube.com/watch?v=DkwKdl7cC68), EN według tytułu/opisu, 2022 według indeksu, materiał kampanii.
- WHO Myanmar, [Medication without harm](https://www.who.int/myanmar/multimedia/item/medication-without-harm), 2022, strona regionalna z filmem; język dźwięku niepotwierdzony. Może być regionalną wersją tego samego przekazu, nie niezależnym źródłem dowodów. Materiały nie są instrukcjami do zastosowania w tym ćwiczeniu.
