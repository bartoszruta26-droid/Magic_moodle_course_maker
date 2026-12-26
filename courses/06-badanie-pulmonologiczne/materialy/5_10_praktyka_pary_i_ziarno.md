# 5.10 • Warsztat formujący: łączenie kart, liczność i utrata informacji 🔗

**Pulmonologia, moduł 5 — integracja informacji.** Samodzielna praktyka logicznego zestawiania dokumentów, bez oceny. Wyłącznie fikcyjne papierowe karty zbiorów biblioteki, bez osób, wyników medycznych, badań, urządzeń i danych rzeczywistych. Ćwiczenie nie dotyczy rozpoznawania, leczenia, procedur ani interpretacji klinicznej. Uczy rozpoznawać, czy zestawienie tabel zachowuje tożsamość obiektów, czy tworzy wyłącznie ich kombinacje.

Przygotuj kartkę w kratkę, kredki i dwie listy wymyślonych kart. Nie uruchamiaj programu bazodanowego; wszystkie zestawienia wykonaj ręcznie na papierze. Celem jest odróżnienie liczby obiektów, liczby dokumentów źródłowych i liczby wierszy zestawienia. Po zakończeniu porównaj swoje rozwiązania z odrębnym kluczem, stosując rubrykę samooceny, nie punktację. Jeżeli w rozwiązaniu pojawi się rzeczywista dokumentacja, wróć do abstrakcyjnych identyfikatorów A, B, C.

## 1. Teoria — nie każda para jest nowym faktem

Rejestr katalogowy może mieć jeden wiersz na obiekt, drugi rejestr jeden wiersz na jego fotografię, a trzeci jeden wiersz na opis. Wspólne pole identyfikatora pozwala odnieść te źródła do tego samego obiektu. Nie oznacza jednak, że każdy opis dotyczy każdej fotografii. Jeżeli obiekt A ma dwie fotografie i trzy opisy, powstaje sześć możliwych par zdjęcie–opis przy luźnym łączeniu po identyfikatorze A. To nie sześć obiektów, nie sześć fotografii i nie sześć niezależnych opisów. Powstały wiersze pochodne, których liczebność zależy od reguły zestawienia.

Dokumentacja PostgreSQL opisuje takie operacje jako łączenie wierszy tabel na podstawie warunku. W naszym modelu papierowym nie projektujemy oprogramowania. Stosujemy tylko logiczną zasadę: wypisujemy wszystkie pary spełniające jawnie określony warunek. Przy zestawieniu wewnętrznym pomijamy obiekty bez pasującego elementu po drugiej stronie; przy modelu zachowującym lewą stronę zostawiamy także wiersz z brakiem dopasowania. Brak dopasowania nie jest równoznaczny z brakiem cechy danego obiektu. Może wynikać z niepełności listy, niedostępnego źródła lub niezgodnego identyfikatora.

Ważne jest ustalenie jednostki wiersza przed liczeniem sum. Jeżeli masa wymyślonego pudełka wynosi 5 jednostek i pudełko występuje w sześciu parach zdjęcie–opis, zsumowanie sześciu kopii tej samej wartości da 30, lecz nie jest to masa sześciu przedmiotów. Liczenie pochodnych wierszy nie jest samo w sobie błędem, jeśli naprawdę pytamy o liczbę par. Problem pojawia się, gdy raport podpisuje wynik jako liczbę obiektów albo ich właściwość, nie jako liczbę kombinacji.

| Jednostka | Przykład | Pytanie, na które odpowiada |
|---|---|---|
| Obiekt | A | Ile przedmiotów istnieje w katalogu? |
| Dokument zdjęcia | F1, F2 | Ile odrębnych fotografii zapisano? |
| Dokument opisu | O1, O2, O3 | Ile opisów pozycji katalogowej zapisano? |
| Para pochodna | F1–O1 | Ile kombinacji spełnia regułę połączenia? |
| Jawna relacja | O1 opisuje F1 | Które powiązanie faktycznie zapisano? |

![Od obiektu przez dokumenty do kombinacji i kontroli jednostki](5_10_praktyka_pary_i_ziarno.svg)

```mermaid
flowchart TD
 A["📦 Obiekt A"] --> B["2 fotografie"]
 A --> C["3 opisy"]
 B --> D["6 potencjalnych par"]
 C --> D
 D --> E{"Czy para potwierdzona osobno?"}
 E -->|Nie| F["Tylko kombinacja"]
 E -->|Tak| G["Zapisana relacja"]
 F --> H["📝 Raport: jawna jednostka"]
 G --> H
```

Alternatywa: obiekt A ma dwa zdjęcia i trzy opisy. Po połączeniu wyłącznie po identyfikatorze A powstaje sześć kombinacji, ale do nazwania każdej związkiem opis–zdjęcie trzeba jawnego dowodu tego związku. Raport powinien określać jednostkę zliczania.

## 2. Rozwiązany przykład

Katalog obiektów zawiera P i Q. P ma fotografie F1,F2 i opisy O1,O2. Q ma fotografię F3, ale na dostępnej liście nie ma jego opisu. Gdy zestawimy fotografie z opisami wyłącznie według obiektu, dostajemy P/F1/O1, P/F1/O2, P/F2/O1, P/F2/O2. Wewnętrzny wynik ma cztery wiersze, obejmuje jeden obiekt, dwie fotografie i dwa opisy. Nie jest pełną reprezentacją katalogu P,Q. Jeżeli zachowamy zdjęcia z lewej strony mimo braku dopasowania, dodamy Q/F3/„brak wpisu opisu”, co daje pięć wierszy i dwie pozycje katalogowe.

Teraz przyjmijmy, że osobny wykaz powiązań potwierdza tylko F1–O1 i F2–O2. Wtedy liczba jawnych relacji wynosi dwa, nie cztery. F1–O2 i F2–O1 pozostają potencjalnymi kombinacjami zgodnymi z nazwą obiektu, nie potwierdzonymi relacjami. Raport „dwa obiekty, trzy fotografie, dwa opisy; cztery kombinacje dla P, dwie udokumentowane relacje, brak pasującego opisu Q na wskazanej liście” nie zawyża ani liczby obiektów, ani dowodów. Nie wyjaśnia, dlaczego Q nie ma wpisu; tego nie sposób ustalić na podstawie samego zestawienia.

## 3. Sześć stacji papierowych 🧩

### A. Wszystkie kombinacje przy wspólnym identyfikatorze

Zbiór fotografii: A–F1, A–F2, B–F3. Zbiór opisów: A–O1, A–O2, A–O3, B–O4, B–O5. Na osobnej kartce wypisz pełny zestaw par fotografia–opis o wspólnym identyfikatorze obiektu. Następnie podaj oddzielnie liczby obiektów, fotografii, opisów, par dla A oraz par dla B. Wstaw znak zapytania przy każdym pytaniu o konkretny związek między danym zdjęciem a opisem, jeśli nie ma dodatkowego wykazu. Przedstaw również sposób sprawdzenia wyniku bez wypisywania wszystkich par: pomnóż liczby elementów w obrębie każdego obiektu, a potem dodaj wyniki dla rozłącznych grup A,B. Wyjaśnij dlaczego mnożenie 3×5 bez podziału na obiekty daje inny rezultat. Policz, ile par w takim pełnym iloczynie łączyłoby elementy różnych obiektów. Na końcu napisz dwa odmienne tytuły tabeli: jeden dla rzeczywistych identyfikatorów źródłowych, drugi dla kombinacji dokumentów. Ustal, czy z faktu powstania par wynika, że fotografie zostały wykonane na potrzeby konkretnych opisów.

### B. Karta bez dopasowania

Lista obiektów ma C,D,E,F. Lista notatek obejmuje C–N1, C–N2, E–N3 oraz G–N4. Przygotuj najpierw tabelę dopasowań, w której występują tylko identyfikatory obecne po obu stronach. Następnie przygotuj wariant zachowujący wszystkie cztery karty obiektów. W brakujących polach wpisz „brak dopasowania w tej liście”, nie „brak notatki w świecie”. Policz wiersze i różne obiekty dla obu wariantów. G nie należy do katalogu C–F: zapisz go na osobnej liście nieprzypisanych dokumentów zamiast automatycznie dodawać jako nowy obiekt. Wyjaśnij, dlaczego liczba nieprzypisanych dokumentów nie jest tym samym co liczba obiektów bez dokumentu. Następnie określ, jaki licznik i mianownik zastosujesz w pytaniu „dla ilu spośród czterech znanych obiektów istnieje dopasowana notatka w tej liście?”. Narysuj tabelę kontrolną, która zachowa wszystkie obiekty oraz zaznaczy nieprzypisane dokumenty bez sugerowania, że rozstrzygnięto ich pochodzenie.

### C. Suma własności powielonej w parach

Trzy papierowe pudełka mają następujące wartości abstrakcyjnej jednostki W: P=5, Q=7, R=7. P ma dwie etykiety, Q trzy, R jedną. Zestawienie etykiet z pudełkami powtarza W w każdym wierszu przypisanym do danego pudełka. Wypisz wiersze zestawienia, wskaż w nich wartość W i policz sumę po wszystkich sześciu wierszach. Następnie policz poprawną sumę W liczoną raz na każde pudełko. Porównaj te liczby i wyjaśnij, co oznacza różnica. Czy poprawka polegająca na sumowaniu wyłącznie różnych wartości liczbowych W rozwiąże problem? Q i R mają jednakową wartość, lecz stanowią różne pudełka. Zapisz sposób liczenia, w którym jednostką pozostaje identyfikator obiektu, nie sama wartość ani liczba etykiet. Przedstaw przykład pytania, dla którego suma powielonych wartości po etykietach mogłaby być zdefiniowana poprawnie, ale tylko jako odrębny wskaźnik ważony liczbą etykiet. Nie nadawaj fikcyjnej jednostce znaczenia biomedycznego.

### D. Identyfikator obiektu i identyfikator wersji

Archiwum ma obiekt H z dwiema wersjami: v1 i v2. Fotografie F10,F11 odnoszą się do H/v1; F12 do H/v2. Opis O10 dotyczy H/v1, O11 i O12 dotyczą H/v2. Zestaw dokumenty najpierw według samego H. Policz kombinacje oraz zaznacz te, w których wersje są odmienne. Następnie zestaw według pary (obiekt, wersja) i ponownie policz wiersze. W obu tabelach oddziel jawne dopasowanie wersji od faktycznego związku konkretnej fotografii z opisem. Jak zmieniłby się status fotografii F12, jeśli jej wersję oznaczono jako nieustaloną, zamiast v2? Nie przypisuj jej jednocześnie do obu wersji jako faktu. Przygotuj etykietę „możliwe, nierozstrzygnięte dopasowanie”, która zachowa jej informację bez usunięcia dokumentu i bez fałszywego potwierdzenia relacji. Zapisz, dlaczego identyfikator H nie jest sam w sobie kluczem do wersji.

### E. Oddzielny spis powiązań

Dla obiektu J są trzy zdjęcia A1,A2,A3 i trzy opisy D1,D2,D3. Osobny spis relacji zawiera A1–D1, A1–D2, A3–D3. Wypisz wszystkie dziewięć kombinacji po identyfikatorze J, potem podkreśl wyłącznie trzy zapisane relacje. Policz liczbę różnych zdjęć i opisów występujących w spisie relacji. Czy A2 może istnieć, mimo że nie ma jawnego związku z żadnym opisem? Czy z tego spisu da się potwierdzić, że A2 nigdy nie było opisywane? Wyjaśnij, dlaczego brak relacji w niekompletnym wykazie pozostaje niewiadomą. Na końcu porównaj dwa warianty: (a) spis jest kompletny i poprawny dla wersji v5, (b) jest tylko przekazanym fragmentem. Zapisz oddzielnie stwierdzenie o relacjach udokumentowanych oraz stwierdzenie o potencjalnych kombinacjach. Nie przypisuj opisowi nowego związku tylko dlatego, że pasuje identyfikator przedmiotu.

### F. Raport o trzech liczebnościach

Katalog X zawiera cztery obiekty: K,L,M,N. K ma dwie fotografie i dwa opisy, L jedną fotografię i trzy opisy, M jedną fotografię bez dostępnego opisu, N nie ma dostępnej fotografii, ale ma dwa opisy. Wszystkie dokumenty są odrębnymi kartami oznaczonymi identyfikatorami. Zbuduj schemat połączeń i policz liczbę źródłowych obiektów, fotografii, opisów oraz kombinacji wewnętrznych fotografia–opis. Zastanów się, jaką część katalogu pokrywa wewnętrzny wynik. Potem przyjmij dodatkową listę jawnych relacji: dla K potwierdzono dwa z czterech powiązań, dla L jedno z trzech. Ułóż końcową notatkę, która oddzieli liczbę zaznaczonych relacji od liczby potencjalnych kombinacji. Wskaż ograniczenia związane z M i N, nie interpretując braku dokumentu jako braku samego obiektu. W notatce nazwij trzy różne jednostki zliczania i wskaż, w którym przypadku obiekty bez dopasowania są zachowane. Dodaj jedno zdanie o tym, czego nie ustalono.

## 4. Źródła i multimedia

- [PostgreSQL 18: Joins Between Tables](https://www.postgresql.org/docs/18/tutorial-join.html), dokumentacja projektu międzynarodowego, EN: formalny model par dopasowanych, w tym zachowania wierszy bez dopasowania. Użyto koncepcji, nie instrukcji programowania.
- Ignacio Despujol Zabala, Universitat Politècnica de València, [SQL Bases de datos relacionales](https://www.youtube.com/watch?v=1i0DJm3Dr_Y), 13.01.2022, Hiszpania, ES.
- Ten sam autor i uczelnia, [SQL. Table relationships in relational databases](https://www.youtube.com/watch?v=8Jrow2d3_bI), 13.01.2022, Hiszpania, ES; temat relacje jeden-do-wielu i wiele-do-wielu.
- [Szkolenie SQL — Łączenie tabel JOIN](https://www.youtube.com/watch?v=3OQlF16UFzY), 2024 według metadanych, PL, autor i region kanału niepotwierdzone. Materiał dodatkowy, nie źródło kliniczne.

Publiczne tytuły i opisy sprawdzono 26.12.2026, bez potwierdzenia pełnego odtworzenia ani praw do ponownego rozpowszechniania. Nie pobierano filmów i nie kopiowano grafik.

🎞️ [Interaktywny H5P](../h5p/5_10_praktyka_pary_i_ziarno.h5p) — cztery hotspoty, cztery fazy, własna animacja i trzy pytania z feedbackiem. Alternatywa tekstowa dostępna w przykładzie, diagramie i kluczu. Pakiet sprawdzony statycznie, bez importu do Moodle i bez potwierdzenia runtime.