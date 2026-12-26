# 1.6 • Warsztat formujący: wskazanie po innym przebiegu, pamięć stanu i dryf 📉

**Pulmonologia — podstawy rozumienia informacji o aparaturze.** Warsztat dotyczy rozumowania o liczbach i historii ich powstania. Otrzymasz wyłącznie wymyślone tabele kart z abstrakcyjnym argumentem X i zapisanym symbolem liczbowym Y. Nie są to pomiary organizmu, dane rzeczywistych urządzeń ani wartości fizjologiczne. Nie wykonujemy badań, nie uruchamiamy ani nie kalibrujemy aparatury, nie zmieniamy nastaw, nie ustalamy progów technicznych lub klinicznych. Nie podejmujemy diagnoz ani decyzji dotyczących leczenia. Wszystkie wartości wyrażono w umownych jednostkach papierowego modelu.

Celem jest odróżnienie zależności wskazania od aktualnego argumentu, od poprzedniego przebiegu oraz od kolejności czasowej. Uczestnik potrafi zestawić porównywalne pary z już podanych tabel, ujawnić brak pasującej pary, odróżnić rozbieżność między historiami od zwykłego rozrzutu powtórzeń, zapisać ograniczony wniosek bez domyślania się przyczyny. Pracuj ołówkiem i na papierze, bez aplikacji i eksperymentów. Wykonaj sześć stacji, a następnie porównaj z osobnym kluczem. Nie ma oceny punktowej.

## 1. Teoria — ten sam argument, różny zapis

W abstrakcyjnym modelu bez pamięci każdy konkretny argument X ma przypisane jedno Y. Jeżeli otrzymujesz identyczny argument ponownie, funkcja bez pamięci zwraca taką samą wartość. W modelu z historią Y może zależeć od tego, jaki przebieg poprzedzał obecny argument. Przykładowo papierowe karty mogą mieć dwa zapisy oznaczone R i M (umownie „rosnący” i „malejący” ciąg X). Symbol R lub M nie jest kierunkiem rzeczywistego ruchu pacjenta ani sprzętu. To wyłącznie metadana do wyboru właściwego wiersza w tabeli.

W nauce o pomiarach histereza opisuje między innymi zależność wskazania od historii lub kierunku dochodzenia do danego stanu. NIST w podręczniku charakterystyki procesu pomiarowego rozróżnia między innymi zależność wyników od kierunku, dryf i wpływ powtórzeń. VIM (JCGM) opisuje wskazanie jako informację dostarczoną przez przyrząd lub system pomiarowy. W niniejszym uproszczeniu nie stosujemy wzorów szacowania niepewności, procedur kalibracji ani limitów dopuszczających urządzenie do pracy. Zajmujemy się wyłącznie interpretacją istniejących fikcyjnych wpisów.

Rozbieżność przy tym samym X między wierszami R i M można policzyć, jeśli oba wpisy dotyczą zdefiniowanego wspólnego X, identycznej umownej karty źródłowej i wersji opisu. Różnica Y_M−Y_R ma znak; jej wartość bezwzględna nie ma znaku. Największa różnica w podanych parach nie jest automatycznie największą różnicą we wszystkich niewidocznych punktach. W szczególności brak wiersza M przy określonym X nie jest zerową różnicą. Nie można też przypisać rozbieżności konkretnej przyczynie fizycznej wyłącznie na podstawie tabeli. Mogą różnić się warunki, czas lub źródło zapisu.

| Zjawisko w papierowym modelu | Dane potrzebne do opisania | Czego nie rozstrzyga |
|---|---|---|
| Różnica między historiami | R i M przy tym samym X | Dlaczego powstała różnica |
| Rozrzut powtórzeń | Kilka Y przy jednym X i tej samej historii | Zakres innych historii |
| Przesunięcie między momentami | Porównywalne wpisy o różnych czasach | Czy przyczyną jest upływ czasu |
| Brak pary | Wpis tylko jednej historii | Różnica nie jest wyznaczona |

![Dwie historie papierowego modelu, para przy jednym argumencie i ograniczony wniosek](1_6_praktyka_historia_i_wskazanie.svg)

```mermaid
flowchart TD
 A["📄 Tabela R"] --> C["Wspólny argument X"]
 B["📄 Tabela M"] --> C
 C --> D{"Czy istnieją oba wpisy?"}
 D -->|Tak| E["Policz różnicę Y_M–Y_R"]
 D -->|Nie| F["Różnica nieustalona"]
 E --> G["Zapisz zakres i warunki"]
 F --> G
 G --> H["Nie przypisuj przyczyny bez danych"]
```

Alternatywa: dobiera się istniejące wiersze z dwóch historii przy wspólnym argumencie. Jeżeli oba istnieją i mają właściwy zakres odniesienia, można policzyć różnicę zapisów; brak pary pozostaje nierozstrzygnięty. Na końcu podaje się zakres obliczeń i nie utożsamia rozbieżności z określoną przyczyną.

## 2. Rozwiązany przykład

Tabela papierowa zawiera R: dla X=1,2,3 odpowiednio Y=2,4,6 oraz M: dla tych samych trzech X odpowiednio Y=2,5,6. Obliczamy Y_M−Y_R w kolejności X: 0,1,0. Największa bezwzględna różnica w tych trzech dostarczonych parach ma wartość 1 przy X=2. Wpisy na początku i końcu są zgodne, ale jeden wpis wewnątrz zakresu różni się. Nie wystarczy zatem porównać dwóch skrajnych punktów, by stwierdzić zgodność wszystkich wpisów. Jeżeli w archiwum zabraknie wiersza M dla X=2, dwie skrajne pary pozostaną zgodne, lecz nie można podać wielkości różnicy w środku. W tym modelu dane są dokładne z definicji zadania, nie zawierają losowych błędów; nie znaczy to, że każda rzeczywista tabela o podobnym kształcie ma taką samą własność. Zapis roboczy: „Dostarczone trzy pary, różnica M−R [0,1,0], największa bezwzględna różnica obserwowana 1 w umownym X=2. Brak danych spoza tych punktów. Nie ustalono przyczyny rozbieżności”. To sprawozdanie nie uprawnia do regulacji żadnego urządzenia.

## 3. Sześć stacji papierowych

### A. Różnica ze znakiem i bez znaku

Dwie papierowe serie mają to samo oznaczenie źródła K, wersję A i cztery wartości argumentu X. R: X=1 → Y=3; 2 → 6; 3 → 9; 4 → 12. M: X=1 → 4; 2 → 5; 3 → 11; 4 → 12. Obok każdej pary wpisz różnicę M−R oraz jej wartość bezwzględną. Wymień miejsce największej bezwzględnej różnicy i jej znak przed usunięciem znaku. Policz także średnią różnicę ze znakami, po czym wyjaśnij dlaczego średnia nie zastępuje listy czterech wyliczonych różnic. Wskaż jedną parę zgodną, jedną z dodatnią różnicą, jedną z ujemną. Przygotuj krótkie zdanie, które nie nazywa największej wartości lokalnej globalnym maksimum całej teoretycznej charakterystyki. Następnie wykreśl tylko wiersz M przy X=3 i określ, jak zmienia się status największej obserwowanej różnicy. Nie wstawiaj zera w miejsce brakującej pary. Zapisz, które punkty nadal mogą być porównane.

### B. Różne rozkłady X i brak pary

Wykaz R zawiera punkty (1,2), (2,4), (4,8), (5,10); wykaz M zawiera (1,3), (3,6), (4,9), (5,10). Wszystkie współrzędne są umowne. Przepisz lewą i prawą tabelę tak, aby zestawić je według rzeczywistego X, a nie według kolejności wierszy. Policz liczbę par istniejących, wskaż wiersze R bez odpowiednika i M bez odpowiednika. W trzech wspólnych punktach oblicz różnice. Jeśli ktoś zestawił drugi wiersz R z drugim wierszem M, wyjaśnij, dlaczego otrzymana liczba nie opisuje różnicy M−R w jednym X. Ułóż dwie notatki: jedna mówi o największej ukończonej różnicy, druga o pokryciu wspólnych punktów. Nie uzupełniaj brakujących wartości przez linię prostą, jeśli nie określono takiej reguły. W osobnym wariancie narysuj dwie możliwe wartości M przy X=2, które byłyby zgodne z dostępną listą, i wyjaśnij, dlaczego bez dodatkowego założenia obie są dopuszczalne.

### C. Powtórzenie jednej historii i zmiana historii

Dla papierowego argumentu X=2 zapisano cztery powtórzenia tej samej historii R: 6,6,7,5. Dla tej samej wersji karty przedstawiono cztery powtórzenia M: 7,8,7,6. Oblicz średnią i rozstęp dla każdej grupy oraz różnicę średnich M−R. Zaznacz, że rozstęp w każdej grupie i różnica między średnimi to dwie odmienne wielkości. Czy nakładanie się zakresów wartości R i M dowodzi, że grupy mają dokładnie taką samą charakterystykę? Czy średnia różnica sama dowodzi przyczyny zależnej od historii? Wymyśl prosty kontrprzykład dwóch grup o identycznych średnich, ale odmiennych rozstępach. Przedstaw w notatce liczebności powtórzeń i warunki porównania, nie nazywając tego obliczeniem niepewności urządzenia. Wskaż, której dodatkowej informacji o powtórzeniach nie możemy odtworzyć z samych średnich. Nie zaokrąglaj liczb bez podania reguły i nie przypisuj znaczenia klinicznego żadnej z nich.

### D. Historia i moment zapisu

W papierowym archiwum znajdują się wpisy dla X=2: t1 R=4, t2 M=6, t3 R=5, t4 M=7. Druga kopia zestawienia usuwa czasy i przedstawia tylko dwie wartości R oraz dwie M. Oblicz średnie i różnicę średnich. Zauważ jednak, że R i M nie występują w tych samych chwilach. Napisz dwie możliwe historie powstania liczb: jedna uwzględnia odmienną regułę odpowiedzi R i M oraz inną zmianę między pierwszym i drugim cyklem; druga zakłada jedną regułę bez odmiennych historii, ale zmiany w czasie. Obie powinny dokładnie odtwarzać podane cztery wartości. Nie rozstrzygaj przyczyny na podstawie czterech zapisów. Zapisz dwie informacje, które znikają w kopii bez czasów. Przygotuj opis rozbieżności, w którym nie nazywasz jej potwierdzonym dryfem, histerezą ani błędem urządzenia. Określ, co naprawdę zostało policzone i jakie pozostają alternatywne wyjaśnienia.

### E. Zgodne końce i niezależna zmiana wewnątrz

Rozpatrz trzy wymyślone karty papierowe:
P: R=[0,2,4,6], M=[0,2,4,6];
Q: R=[0,2,4,6], M=[0,4,5,6];
S: R=[0,2,4,6], M=[1,3,5,7].
Wszystkie listy odnoszą się do X=0,1,2,3. Oblicz dla każdego przypadku listę M−R i wskaż największą bezwzględną różnicę obserwowaną. Porównaj stan punktów skrajnych i środkowych. Wyjaśnij, dlaczego zgodne końce Q nie dowodzą zgodności wewnątrz. Z kolei S ma jednakowe przesunięcie w każdym punkcie, ale czy to wystarcza do ustalenia konkretnego mechanizmu powstania przesunięcia? Zapisz możliwą historię zmiany konwencji zapisu, która dałaby taki sam wzorzec jak S, bez twierdzenia, że rzeczywiście wystąpiła. Ułóż tabelę porównawczą jedynie dla trzech dostarczonych kart. Nie uogólniaj wartości maksymalnej z list na całą charakterystykę między punktami, ani na sprzęt w pracowni.

### F. Raport z brakującymi parami i zmienioną wersją

Archiwista przygotował szereg R w wersji A przy X=1,2,3,4 z wartościami 2,4,6,8. Szereg M w wersji A ma wpisy X=1 → 3; 3 → 7; 4 → 8. Dodatkowo istnieje odrębna karta M w wersji B z jedynym wpisem X=2 → 5. Wstępny raport przedstawia różnice 1,1,1,0 bez podania wersji i opisuje cztery pary zgodne. Wypisz tabelę wspólnych punktów w wersji A, wskaż brakujący X, policz trzy różnice i napisz, co dokładnie jest błędne w raporcie. Następnie wyjaśnij, dlaczego wpis B może być istotnym dokumentem pomocniczym, ale nie powinien automatycznie wypełniać braku w A. Zaproponuj osobny zapis dla B, który nie usuwa dokumentu i nie tworzy fałszywej zgodności wersji. Na końcu napisz raport w czterech polach: źródło/wersja, zakres wspólny, liczby, ograniczenie przyczyny i zakresu. Pamiętaj, że raport nie stanowi oceny przydatności jakiejkolwiek rzeczywistej aparatury.

## 4. Źródła i materiały audiowizualne

- JCGM/BIPM, [VIM 4.1: indication](https://jcgm.bipm.org/vim/en/4.1.html), międzynarodowy, EN.
- NIST, [Quantifying uncertainties from a gauge study](https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm), USA, EN; wyłącznie rozróżnienie pojęć, nie procedury ani obliczanie niepewności rzeczywistego sprzętu.
- NPTEL, Prof. G. Rangarajan, IIT Madras, [Hysteresis and Magnetic Domains](https://www.youtube.com/watch?v=d8q6DzQ7CpU), 24.07.2013, Indie/EN.
- Simon Laurette, E-Learning Physique, [Power Conversion — Hysteresis Loop](https://www.youtube.com/watch?v=OFjn6BH9hs4), 18.12.2017, Francja, FR/tytuł EN.
- UNSW Physics, Matt Rendell, [Magnetic Hysteresis](https://www.youtube.com/watch?v=YiKFPyfC1HY), 19.05.2020, Australia/EN. Materiał kontekstowy fizyki, nie realizujemy eksperymentu.

Metadane sprawdzono 26.12.2026; nie potwierdzono pełnego odtworzenia ani praw do ponownego rozpowszechniania. Nie pobierano i nie kopiowano filmów. Autorskie grafiki papierowe nie przedstawiają magnetycznych ani klinicznych urządzeń. Odcinki łączące narysowane punkty służą wyłącznie czytelności dwóch serii; nie stanowią dowodu o wartościach pomiędzy nimi.

🎞️ [Interaktywny H5P](../h5p/1_6_praktyka_historia_i_wskazanie.h5p) — cztery hotspoty, cztery fazy, własna animacja i trzy pytania z feedbackiem. Alternatywa tekstowa dostępna w przykładzie, tabeli, diagramie i kluczu. Pakiet sprawdzony statycznie, bez importu do Moodle i bez potwierdzenia runtime.