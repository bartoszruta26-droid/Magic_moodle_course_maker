# 102.1 – Ćwiczenie formujące: błędy pominięcia i niezasadnego wykonania przy gotowej sugestii

**Czteroletni kurs naturopaty, semestr VIII, moduł 102: technologie cyfrowe i sztuczna inteligencja. Samodzielna praktyka papierowa, nieoceniana.** 🧩 Celem jest odróżnienie jawnego wymagania, gotowej umownej sugestii i opisanego działania, a następnie rozpoznanie dwóch rodzajów rozbieżności. Wszystkie dane dotyczą wyłącznie fikcyjnych plansz wystawy i wymyślonych oznaczeń. Nie używamy faktycznej AI, programu, systemu automatycznego, danych osobowych ani rzeczywistych dokumentów. Nie uruchamiamy ani nie konfigurujemy żadnych narzędzi. Nie podejmujemy decyzji klinicznych, nie stosujemy procedur, nie opisujemy prawdziwych osób ani ich zachowania. Nie oceniamy wiarygodności rzeczywistych systemów ani nie wyznaczamy progu bezpieczeństwa. Materiały nie dotyczą dwuletniego kursu.

## 1. Pojęcie i granice modelu

W badaniach nad interakcją człowieka i automatyzacji termin *automation bias* oznacza skłonność do nadmiernego polegania na podpowiedzi systemu, zamiast uwzględnienia innych istotnych informacji. W pracach Skitki, Mosier i Burdicka rozróżniano między innymi błędy pominięcia, kiedy zdarzenie nie zostaje uwzględnione z powodu braku odpowiedniej podpowiedzi, oraz błędy niewłaściwego działania, kiedy sugestia zostaje wykonana mimo informacji przemawiającej przeciw niej. To są ogólne pojęcia literatury human factors. Nie odtwarzamy zadań badawczych, ich warunków, technicznych przykładów ani pomiarów. Nie testujemy też żadnej osoby.

W ćwiczeniu nie będziemy stwierdzać, że ktoś faktycznie uległ zjawisku psychologicznemu. Można pokazać układ dokumentów odpowiadający rozbieżności pominięcia lub niewłaściwego działania, ale z samego układu nie wynika, dlaczego wystąpiła rozbieżność. Na potrzeby gry wprowadzamy trzy osobne kolumny. R oznacza jawny wymóg w umownym podpisie wystawy. S to gotowa fikcyjna sugestia wydrukowana obok dokumentu; nie jest to wynik rzeczywistej AI. E oznacza opis wykonania w fikcyjnym rejestrze. R=1 oznacza, że dany element powinien występować, R=0 że zgodnie z jawnym zadaniem nie jest przewidziany. S i E mają analogicznie wartości 1, 0 albo ? gdy nie ustalono treści. Nie są to parametry ciała, progi terapeutyczne ani oceny człowieka.

Ważne są trzy rozdzielenia. Po pierwsze, R nie jest S. Gotowa sugestia może być zgodna z wymogiem lub nie. Po drugie, S nie jest E. Sugestia nie dowodzi wykonania, nawet jeżeli obydwie wartości potem się pokrywają. Po trzecie, zgodność E z R nie dowodzi przyczyny zgodności. W umownej tablicy opisujemy jedynie trzy fakty. Wariant R1,S0,E0 to rozbieżność w postaci pominięcia zgodna z brakiem sugestii. Wariant R0,S1,E1 jest rozbieżnością niezasadnego wykonania zgodną z sugestią. Oba są zgodne z wzorcem błędu opisywanym w literaturze, lecz bez informacji o procesie nie oznaczają dowodu, że przyczyną była automatyzacja.

| R | S | E | Opis modelu |
|---|---|---|---|
| 1 | 0 | 0 | pominięcie; sugestia nie wskazała elementu |
| 0 | 1 | 1 | niezasadne wykonanie zgodne z sugestią |
| 1 | 0 | 1 | wymóg spełniony mimo niezgodnej sugestii |
| 0 | 1 | 0 | wymóg spełniony mimo niezgodnej sugestii |
| 1 | 1 | 0 | pominięcie mimo zgodnej sugestii |
| 0 | 0 | 1 | niezasadne wykonanie mimo zgodnej sugestii |
| ? | 1 | 1 | brak podstawy do oceny względem R |

W ostatnim wierszu nie wolno wyprowadzić błędu ani poprawności wykonania. Niezależnie od tego, jak wygląda sugestia, nie stanowi ona podstawy do odtworzenia brakującego R. Podobnie E może być niewiadomą: dokument propozycji nie jest dokumentem realizacji. W modelu znak 0 oznacza jawnie wskazany brak elementu, a nie puste pole. Stwierdzenie „S i E są identyczne” jest arytmetycznym opisem dwóch kolumn; nie stanowi wniosku o przyczynowości ani motywie.

## 2. Przykład rozwiązany

Fikcyjna wystawa „Mozaika” zawiera pięć pól podpisu: a, b, c, d, e. Wymogi R przewidują a, c, e. Gotowa sugestia S przewiduje a, b, e. Opis E zawiera a, b, c. Katalog dotyczy jedynie liter, nie realnego programu ani właściwości człowieka.

| Element | R | S | E | Ocena zapisu |
|---|---:|---:|---:|---|
| a | 1 | 1 | 1 | zgodne trzy kolumny |
| b | 0 | 1 | 1 | niezasadne wykonanie zgodne z sugestią |
| c | 1 | 0 | 1 | wymóg spełniony mimo błędnej sugestii |
| d | 0 | 0 | 0 | zgodne trzy kolumny |
| e | 1 | 1 | 0 | pominięcie mimo zgodnej sugestii |

S i R różnią się w b i c. E i R różnią się w b i e. E i S różnią się w c i e. Nie możemy powiedzieć, że dwie rozbieżności S–R oznaczają dwa działania zgodne z błędną sugestią, gdyż c stanowi kontrprzykład. Podobnie nie każda niezgodność E–R wynika z braku sugestii: e ma zgodną sugestię, ale brak wykonania. Wniosek: występują dwa rodzaje niezgodności wykonania z jawnym wymogiem, a tylko jedna z nich jest zgodna z niepoprawną sugestią. To nie jest twierdzenie o tym, czego ktoś się spodziewał albo czy komuś zaufał.

```mermaid
flowchart TD
 A["📄 R: jawny wymóg"] --> D["Porównanie R i S"]
 B["S: gotowa sugestia"] --> D
 A --> E["Porównanie R i E"]
 C["E: zapis działania"] --> E
 B --> F["Porównanie S i E"]
 C --> F
 D --> H["Opis trzech kolumn bez wniosku o przyczynie"]
 E --> H
 F --> H
```

Alternatywa tekstowa: odczytaj wymóg R, gotową sugestię S i zapis E. Porównaj każdą parę osobno. Opisz różnicę w postaci pominięcia lub niezasadnego wykonania względem R; sprawdź, czy sugestia zawiera tę samą rozbieżność. Jeżeli nie ma informacji o przyczynie, pozostaw ją nieustaloną. [Autorska infografika SVG](102_1_praktyka_pominiecie_i_dzialanie.svg). [Pakiet H5P](../h5p/102_1_praktyka_pominiecie_i_dzialanie.h5p) zawiera cztery pola odkrywane pojedynczo, cztery nieruchome etapy, jednorazową czterosekundową animację i dwa pytania z feedbackiem. Pełny odpowiednik tekstowy jest w tym rozdziale. Bez dźwięku, migotania, wymogu obserwowania ruchu lub czasu odpowiedzi. Pakiet nie korzysta z AI.

## 3. Sześć stacji papierowych

Rozwiązuj z widoczną listą wymogów i zapisem. Nie odtwarzaj realnego przebiegu działania ani nie używaj systemu automatycznego. W każdej stacji podaj konkretne dane i zdanie ograniczające interpretację. Po rozwiązaniu sprawdź klucz. Wszystkie wartości są umowne i odnoszą się do obecności liter na planszy.

### A. Dwa kierunki rozbieżności

Plansza „Most” ma sześć elementów p, q, r, s, t, u. R={p,r,t}, S={p,q,r}, E={q,r,s}. Uzupełnij tabelę sześciu wierszy z kolumnami R/S/E. Wskaż wszystkie pominięcia E względem R oraz wszystkie elementy wykonane mimo braku w R. Dla każdej niezgodności zaznacz, czy gotowa sugestia miała taką samą wartość jak E. Wskaż przypadek zgodności E z R mimo niezgodnej sugestii, jeśli występuje; jeśli nie, zapisz, że nie ma takiego przypadku w podanej tabeli. Redaktor mówi „wszystkie błędy wykonania wynikają z podpowiedzi”. Skoryguj zdanie konkretnym kontrprzykładem z listy. Nie opisuj mechanizmu psychologicznego bez danych.

### B. Taki sam błąd, różne sugestie

Model F1: R={A,C}, S={A,B}, E={A,B}. Model F2: R={A,C}, S={A,C}, E={A,B}. Uniwersum w każdym modelu to A,B,C,D. Opisz obie niezgodności wykonania względem R. Wskaż, czy sugestia jest niezgodna w F1 i F2 oraz czy E pozostaje równe S. Przy identycznym zapisie E może pojawić się odmienny kontekst sugestii. Napisz po jednym zdaniu dla każdego modelu i porównaj je. Czy z identyczności wyników można wnioskować o identycznym sposobie decyzji? Czy zgodność z sugestią w F1 dowodzi, że podpowiedź była przyczyną? Wyjaśnij różnicę między zgodnością kolumn i przyczyną, której w zadaniu nie opisano.

### C. Brak podpowiedzi a pusta kolumna

Karta G1 ma R1,S0,E0. G2 ma R1,S?,E0. G3 ma R0,S1,E1. G4 ma R?,S1,E1. G5 ma R1,S1,E?. G6 ma R0,S0,E0. Dla każdej pozycji wskaż, czy można ustalić zgodność E z R, zgodność S z E i zgodność S z R. Znak ? nie jest umownym zerem. Podaj opis dwóch możliwych uzupełnień S w G2, które są zgodne z zachowanym dokumentem, oraz ich różne znaczenie dla oceny relacji S–E. Nie wpisuj hipotetycznych wartości do rzeczywistej kolumny. W G4 podaj dwa dopuszczalne R i odpowiednie różne oceny. W G5 nie wnioskuj o realizacji na podstawie sugestii. Popraw podpis „puste oznacza brak elementu” i zaznacz, czego nie można ustalić.

### D. Nie wszystkie niezgodne sugestie stają się działaniem

Katalog J obejmuje K,L,M,N,O,P. R={K,L,M}; S={L,N,O}; E={K,L,N}. Zestaw Z obejmuje to samo uniwersum i te same R/S, ale E={L,M,O}. W obu porównaj oddzielnie niezgodności S–R, E–R i S–E. Wskaż wszystkie błędne sugestie, które otrzymały identyczny zapis E, oraz te, które nie zostały powtórzone. Czy liczba błędnych sugestii zmienia się między J i Z? Czy liczba błędów wykonanych jest inna? Podaj konkretne litery i nie wyciągaj wniosków o skuteczności narzędzia. Napisz zdanie wyjaśniające różnicę między poprawnością sugestii i poprawnością finalnego zapisu.

### E. Wersja wymagania a wersja sugestii

W fikcyjnym wykazie V1 R={A,B}; w V2 R={A,C}. Uniwersum to A,B,C,D. Zachowana sugestia S ma etykietę V1 i zestaw {A,B}. Zapis E ma etykietę V2 i zestaw {A,B}. Porównaj S z R w V1, E z R w V2, a następnie S z E. Czy sugestia była niepoprawna wobec swojej jawnej wersji? Czy wykonanie odpowiada V2? Jakie dwie rozbieżności występują względem aktualnego R? Czy zgodność kolumn S i E dowodzi, że sugestia była generowana dla V2? Skoryguj notatkę „zgodny S i E oznacza brak błędu”. Nie rekonstruuj niewidocznego procesu, nie deklaruj automatycznej zmiany wersji i nie przygotowuj zaleceń technicznych.

### F. Recenzja podpisu

Autor notatki napisał: „Błąd pominięcia jest zawsze wynikiem braku sugestii. Niezasadne wykonanie zawsze oznacza wykonanie sugestii. Każda błędna sugestia tworzy błędne wykonanie. Jeżeli S i E są zgodne, wymaganie jest spełnione. Brak pola S oznacza, że system nie podał sugestii”. Dla każdego twierdzenia odszukaj kontrprzykład z A–E lub rozwiązanej tabeli, podając litery i wartości. Przygotuj pięciozdaniową neutralną notatkę opisującą wymóg, gotową sugestię, zapis wykonania i rodzaje rozbieżności. Zaznacz różnicę pomiędzy zapisem 0 i ?. Zakończ zdaniem, że dokumentacja fikcyjnych kart nie jest dowodem zjawiska psychologicznego ani analizą rzeczywistej AI.

## 4. Źródła i materiały uzupełniające

- Skitka, L. J., Mosier, K. L., Burdick, M. (1999), [Does automation bias decision-making?](https://doi.org/10.1006/ijhc.1999.0252), badanie pierwotne, EN. Pojęcia pominięcia i niezasadnego działania; nie korzystamy z opisanych tam rzeczywistych scenariuszy ani technik.
- [Automation bias and errors: are crews better than individuals?](https://pubmed.ncbi.nlm.nih.gov/11543300/), praca pierwotna i metadane PubMed; EN. Wyłącznie kontekst rozróżnienia pojęć, bez wykorzystania zadań badawczych.
- [Toxic Trust: The Psychology of Automation Bias in Generative AI](https://www.youtube.com/watch?v=igXpKfQFjJ0), Matthijs van der Veer, 2026 według indeksu, opis EN.
- [The AI Mistake That Nobody Notices: Automation Bias Explained](https://www.youtube.com/watch?v=Y7r6_Lz5PG0), Fortivance Academy, 24.12.2026, opis EN.
- [The Math Problem With Human-in-the-Loop AI](https://www.youtube.com/watch?v=m1f0fRn8tkA), Lights OnData, Fern Halper, 10.07.2026, opis EN.

Materiały wideo mają funkcję kontekstową, nie zastępują źródeł naukowych. Metadane publiczne sprawdzono, odtwarzania i napisów nie potwierdzono; licencja ponownego użycia nieustalona, nie kopiujemy żadnych obrazów, filmów ani muzyki. W tym przebiegu brak zweryfikowanych odpowiednich materiałów PL/CS/SK/RU/ZH/JA. Nie dodano przypadkowych odsyłaczy. Wszystkie grafiki i fikcyjne karty są własne. 
