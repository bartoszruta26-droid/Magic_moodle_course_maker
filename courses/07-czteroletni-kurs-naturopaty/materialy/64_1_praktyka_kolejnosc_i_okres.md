# 64.1. Praktyka formująca — kolejność, okres i różnica sparowana

> Materiał dodatkowy, nieoceniany, do samodzielnej pracy z tematem krytycznej oceny dowodów w aromaterapii, apiterapii i mykoterapii. Nie używamy żadnych substancji, produktów, organizmów, zapachów, bodźców, zdrowotnych wyników ani ludzi. Wszystkie rekordy opisują fikcyjne papierowe zestawy liter i symboli. Nie jest to zalecenie stosowania terapii, prowadzenia doświadczeń na ludziach lub zwierzętach, instrukcja badania, ocena skuteczności ani projekt rzeczywistego badania klinicznego. Zamiast prób wykonujemy wyłącznie odczyt przygotowanych tabel.

## 🎯 Dlaczego kolejność jest częścią dowodu?

W krytycznej lekturze doniesień o różnych rodzajach oddziaływań trzeba rozpoznawać, czy porównywane wyniki dotyczą różnych jednostek, czy tych samych jednostek w różnych warunkach i okresach. CONSORT w rozszerzeniu dotyczącym badań krzyżowych opisuje rozróżnienie między kolejnością warunków, okresem oraz możliwym utrzymywaniem się skutku wcześniejszej sytuacji [1]. Rozszerzenie dotyczące badań indywidualnych omawia między innymi zależność kolejnych obserwacji [2]. Materiały te są źródłami pojęć związanych z czytaniem raportu, nie instrukcją organizowania rzeczywistego eksperymentu w ramach tego kursu.

Tutaj przeprowadzimy wyłącznie ćwiczenie rachunkowe: w fikcyjnej redakcji jedna karta ma dwa już podane wyniki z modelowych sposobów przedstawienia znaków A i B. „Wynik” jest liczbą symboli w tabeli, nie wynikiem osiągniętym przez osobę. Kolejność AB lub BA określa, w której kolumnie dokumentu pojawia się A, a w której B. Na podstawie podanych kart odróżnimy:
- różnicę między warunkami A i B od zmiany między kolumnami okresu 1 i 2;
- wynik porównania w jednej karcie od dwóch niezależnych jednostek;
- średnią różnicę w dwóch sekwencjach od niejednoznaczności wynikającej z założeń o kolejności;
- kompletne pary od niekompletnych rekordów;
- opis liczb od twierdzenia o mechanizmie lub korzyści zdrowotnej.

![Autorska infografika: sekwencje AB i BA, kolumny okresów i różnice](64_1_praktyka_kolejnosc_i_okres.svg)

```mermaid
flowchart TD
A["Karta posiada własny identyfikator"] --> B["Pierwsza kolumna: A lub B"]
A --> C["Druga kolumna: B lub A"]
B --> D["Różnica okres 2 minus okres 1"]
C --> D
B --> E["Różnica B minus A"]
C --> E
D --> F["Opis kolejności"]
E --> F
```

Alternatywa: dla każdej karty sprawdzamy, czy A jest pierwsze, czy drugie. Różnica między drugą i pierwszą kolumną może mieć inny znak niż różnica B−A. Zapisujemy obydwa działania niezależnie i nie interpretujemy jednego automatycznie jako drugiego.

## Przykład rozwiązany — jedna różnica, dwa znaczenia

Kartę X opisano w kolejności AB: A=8 symboli w pierwszej kolumnie, B=12 symboli w drugiej. Karta Y ma sekwencję BA: B=12 w pierwszej, A=8 w drugiej.

| Karta | Okres 1 | Okres 2 | Różnica okres 2−1 | Różnica B−A |
|---|---|---|---:|---:|
| X, AB | A:8 | B:12 | +4 | +4 |
| Y, BA | B:12 | A:8 | −4 | +4 |

Różnica B−A jest +4 dla każdej karty. Różnica chronologiczna to +4 i −4. Średnia chronologiczna wynosi zero, średnia B−A równa cztery. Jeżeli autor bez opisu uwzględnił tylko zmianę od pierwszej do drugiej kolumny, pomylił średnią zmianę okresową z różnicą między etykietami. Nie wynika z tego, że A albo B „działa” na kogokolwiek. Liczby zostały wymyślone, nie określają mechanizmu i nie są wynikiem rzeczywistego doświadczenia.

Zrób własną tabelę, w której warunki staną się nagłówkami kolumn, a kolejność zapiszesz w osobnej kolumnie. Wówczas obie karty mają A=8, B=12, ale ich sekwencje pozostają różne. Przywrócenie porządku AB na papierze ułatwia porównanie liczb, jednak nie jest zmianą czasu ani podstawą do pomijania historii.

## 🧩 Sześć stacji papierowych

W każdej stacji przygotuj tabelę o polach: identyfikator karty, sekwencja, wynik okresu pierwszego, wynik okresu drugiego, różnica okresów, różnica B−A. W przypadku brakujących wartości pozostaw brak. Dane są kompletną treścią zadań, niczego nie wykonujemy i nie mierzymy. Uzasadnienie jest równie ważne jak obliczenia.

### A — przestawienie kolumn

Cztery fikcyjne karty opisano następująco:

| Karta | Sekwencja | Pierwsza kolumna | Druga kolumna |
|---|---|---:|---:|
| A1 | AB | 5 | 7 |
| A2 | AB | 10 | 16 |
| A3 | BA | 12 | 8 |
| A4 | BA | 9 | 9 |

1. Uzupełnij kolumnę różnicy okres 2−1 i kolumnę B−A.
2. Oblicz średnią każdej różnicy dla wszystkich czterech kart. 
3. Wskaż kartę, dla której obydwie różnice są identyczne mimo sekwencji BA.
4. Napisz, dlaczego warto zachować sekwencję także wtedy, gdy podajemy już A i B w stałej kolejności. Zaproponuj odpowiedni podpis pod fikcyjną tabelą.

### B — różnica okresowa może przypominać różnicę etykiet

Dostajesz dwa niezależne, wymyślone zestawy kart P i Q. Zestaw P: P1 AB 4→8, P2 BA 4→8. Zestaw Q: Q1 AB 4→8, Q2 BA 8→4. Strzałka oznacza wyłącznie kolejność kolumn na kartce, nie działanie jakiejkolwiek procedury.

1. Oblicz dla każdego zestawu średnią zmiany okresowej i średnią B−A.
2. Zinterpretuj różnicę między P i Q, zachowując obie definicje.
3. Wyobraź sobie, że autor P zachował wyłącznie kartę P1. Wskaż, jakie porównanie pozostaje możliwe w opisie tej jednej karty oraz czego nie można powiedzieć o sekwencji BA.
4. Wyjaśnij różnicę między obserwowaną zgodnością liczbową a wnioskiem przyczynowym. Nie określaj, co rzeczywiście spowodowało zmianę.

### C — składnik okresowy w modelu arytmetycznym

Na kartce C widnieje jawna fikcyjna reguła redakcyjna: podstawowy wynik etykiety A ma 6 symboli, B 8. W drugiej kolumnie mechanicznie dodaje się 3 do każdego wyniku, gdyż tak zdefiniowano model katalogu. Zapisano jedną kartę AB i jedną BA. Reguła dotyczy tylko liczb na kartce i nie ma znaczenia biologicznego.

1. Wylicz wszystkie cztery liczby w obu kartach.
2. Oblicz różnice B−A i różnice okresowe.
3. Porównaj średnią B−A przy dwóch kartach z odczytem jednej karty AB. 
4. Zmień umownie dodatek okresowy na 5, przy zachowaniu pozostałych liczb. Wskaż, co się zmieni, a co pozostanie niezmienione. Nie wyprowadzaj reguły dotyczącej rzeczywistych badań; wyjaśnij, dlaczego wynik jest własnością jawnie zadanego modelu.

### D — poprzedni zapis i niejednoznaczność mechanizmu

Odczytujemy wyłącznie cztery liczby w dwóch kartach D: AB daje 6→13, BA daje 8→9. Nie znamy reguły powstawania zapisów. Autor pierwszy twierdzi, że w drugiej kolumnie działa wspólny dodatek 3 oraz osobny dodatkowy składnik 2 po A. Autor drugi twierdzi, że nie ma żadnego składnika związanego z poprzednią sytuacją, lecz dodatki okresowe zależą od bieżącej etykiety.

1. Zapisz wyniki według etykiety i okresu oraz oblicz dwie różnice B−A.
2. Spróbuj odtworzyć podane liczby przy obu proponowanych fikcyjnych regułach. Dla każdej oprzyj wyniki pierwszego okresu na zapisach A=6, B=8.
3. Wyjaśnij, dlaczego zgodna rekonstrukcja nie jest dowodem, że dana reguła działała.
4. Napisz, jak opisać taką tabelę bez arbitralnego przypisywania mechanizmu. Nie sugeruj projektowania doświadczenia, aby w rzeczywistych warunkach sprawdzić którąś regułę.

### E — kompletność par a kompletność wszystkich rekordów

Cztery wiersze archiwum przedstawiają:

| Karta | Sekwencja | Okres 1 | Okres 2 |
|---|---|---:|---:|
| E1 | AB | 6 | 9 |
| E2 | BA | 12 | 8 |
| E3 | AB | 15 | brak |
| E4 | BA | 4 | 4 |

1. Wskaż, które karty umożliwiają obliczenie B−A.
2. Dla kompletnych par oblicz średnią B−A. Odróżnij liczbę kart dostępnych od liczby par w obliczeniu. 
3. Oblicz osobno średnie wszystkich znanych A i wszystkich znanych B, bez dopisywania brakującej liczby. Porównaj różnicę tych średnich z poprzednim wynikiem.
4. Wyjaśnij, dlaczego bezpośrednio nie można traktować tych dwóch działań jako równoważnych. Sformułuj notatkę o ograniczeniu, nie zgadując brakującego zapisu.

### F — porównanie dwóch repertuarów

Katalog F1 opisuje AB: 9→15 oraz BA: 16→10. Katalog F2 opisuje AB: 9→15 oraz BA: 13→13. Autor notatki twierdzi, że ponieważ pierwsze karty są identyczne, oba zestawy dowodzą tej samej różnicy między etykietami. Druga notatka porównuje same sumy wszystkich czterech liczb.

1. Dla każdego katalogu oblicz różnice B−A oraz chronologiczne dla obu kart i ich średnie.
2. Oblicz sumy wszystkich wyników, porównaj je oraz wskaż, czy równa suma jest równoznaczna z równą różnicą B−A.
3. Przygotuj tabelę zawierającą wyniki sekwencji oddzielnie. Pokaż, który fragment notatki wynika z danych, a który wykracza poza to, co zapisano.
4. Zredaguj ograniczony wniosek: czytamy fikcyjne tabele, nie osądzamy żadnej rzeczywistej terapii, nie przypisujemy kierunku działania substancji ani korzyści zdrowotnej.

## 🔄 Materiały

[Klucz i samoocena](64_1_praktyka_kolejnosc_i_okres_klucz.md) • [12 pytań samosprawdzenia](64_1_praktyka_kolejnosc_i_okres_samosprawdzenie.md) • [Animowana mapa H5P](../h5p/64_1_praktyka_kolejnosc_i_okres.h5p).

Pakiet ma cztery punkty, cztery fazy odsłaniania oraz trzy pytania z feedbackiem. Własne obrazy i GIF bez dźwięku przedstawiają tabele AB i BA. Alternatywa tekstowa jest w przykładzie X i Y. H5P sprawdzono statycznie, bez importu ani testu renderowania Moodle.

## Źródła i materiały uzupełniające

1. [Dwan i wsp., CONSORT 2010 extension to randomised crossover trials, BMJ 2019](https://www.bmj.com/content/366/bmj.l4378) — terminologia sekwencji, okresu i granic interpretacji; EN.
2. [Vohra i wsp., CONSORT extension for reporting N-of-1 trials, Explanation and elaboration, BMJ 2015](https://www.bmj.com/content/350/bmj.h1793) — pojęcia okresu i zależności następujących po sobie obserwacji; EN. Nie wykorzystujemy opisanych tam rzeczywistych prób.

| Publiczny film | Autor, data, język | Pytanie do pojęć |
|---|---|---|
| [Crossover Design & Repeated measures Design](https://www.youtube.com/watch?v=-Nr4judAygc) | The Roslin Institute, Helen Brown, UK, 17.02.2016, EN; nie odtwarzamy przykładów biologicznych | Czym różnią się jednostki i kolejne obserwacje? |
| [Statistical Inference for Paired Samples](https://www.youtube.com/watch?v=g3JhvFKnHQk) | Janux / University of Oklahoma, Kash Barker, USA, 03.02.2017, EN | Czym jest para rekordów? |
| [Matched or Paired Samples T-Test](https://www.youtube.com/watch?v=JiQR0lHLe74) | The Organic Chemistry Tutor, 15.11.2019, EN, region niepotwierdzony | Jaki jest sens różnicy sparowanej? Nie wykonujemy testu statystycznego w tym materiale. |

Metadane i opisy sprawdzono 27.12.2026, nie pełne odtworzenie i nie licencje. Linki mają funkcję wyłącznie pojęciową. Nie kopiujemy grafik, filmów, muzyki ani napisów. Wszystkie własne rysunki i tabele są fikcyjne. Wymagany przegląd merytoryczny przed wykorzystaniem szkoleniowym.
