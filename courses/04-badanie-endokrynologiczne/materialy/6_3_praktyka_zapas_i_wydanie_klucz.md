# 6.3 | Klucz samodzielny: zapas i wydanie
📌 Otwórz po ukończeniu pracy. Nie jest to ocena, test praktyki medycznej ani algorytm decyzji o pacjencie. Dane dotyczą fikcyjnych kartek.
 
## Stacja 1
**A.** W A 15+2−9=8, w B 15+9−9=15, w C 15+13−9=19, w D 15+0−9=6. Każde wydanie jest możliwe, ponieważ po wytworzeniu nowych kart na stanie jest co najmniej dziewięć. Zmiany w stosunku do początku wynoszą −7, zero, +4 i −9. Wyliczenie różnicy ma interpretację pod warunkiem, że oba stany odnoszą się do tego samego magazynu. Zwróć uwagę, że zapas B pozostaje dodatni i równy stanowi początkowemu, choć wydanie i produkcja są dodatnie.
 
**B.** Żadnego z A–D nie da się wykluczyć na podstawie samych M0 i W. A oraz D stanowią kontrprzykłady dla tezy o równości W i P. Drukarnia D nie tworzy ani jednej nowej karty, ale wydaje dziewięć już posiadanych. W C wytwarza trzynaście i wydaje dziewięć. Niezależnie od tego, która historia wydaje się bardziej intuicyjna, każda spełnia założenia. Umiejętność budowania kontrprzykładu polega właśnie na zachowaniu obserwacji i zmianie ukrytej wielkości.
 
**C.** P=9. Jeżeli M0=15 i M1=15, w równaniu musi zachodzić P=W. Zapis „A2, wariant symulowany” odróżnia nowy wiersz od A. Nie jest to obserwacja magazynu ani korekta pomyłki. Dla redaktora ważne jest, że alternatywa zmienia tylko liczbę wytworzonych kart. W modelu bez odpadów pozostałe są określone.
 
**D.** Przykładowy podpis: „Wszystkie cztery wersje mają wydanie dziewięciu kart, lecz zmiana stanu zależy także od nowej produkcji. Nie znamy indywidualnych ID kart wydanych, więc nie możemy ustalić, ile z nich pochodzi z bieżącej produkcji”. W B na przykład możliwe jest wydanie dziewięciu starych lub dziewięciu nowych kart. Dopiero reguła wyboru i identyfikatory pozwalają rozróżnić te warianty. Sama kolejność wprowadzania i wydawania nie ustala kolejności zdejmowania kartek.
 
## Stacja 2
**A.** A: brak zapisanych nowych i wydanych kart. B: dwanaście przyjęć i dwanaście wydań, bilans netto zero. Jednakowy stan i jednakowa zmiana nie oznaczają jednakowego obrotu. To rozróżnienie nie zależy od tego, czy karty leżą w identycznych stosach. Gdy porównywane wielkości to P i W, obie różnią się między A i B, natomiast M0 i M1 nie różnią się. Zdanie „w B nic się nie działo” pomija rejestr przepływów.
 
**B.** P=W=0, P=W=5 i P=W=19 to trzy możliwości. Każdy wariant ma zapas końcowy 20, ponieważ wejście i wyjście się równoważą. Jednoznaczna jest tylko różnica P−W=0, a nie każda wielkość z osobna. W wersji z P=W=19 wydanie mieści się w dostępnym zapasie 39. Pytanie o liczbę obsłużonych kart ma zatem inne wymagania informacyjne niż pytanie o zmianę magazynu.
 
**C.** Według trzech pierwszych pól M1 powinno wynieść 20. Można je zmienić na 20, pozostawiając pozostałe pola, albo zmienić P na 6 przy pozostawieniu M1=24. Obie korekty dają poprawne równanie, ale są tylko hipotetycznymi wersjami. Nie ma możliwości wskazania rzeczywistej pomyłki na podstawie samego równania; nawet przy założeniu jednej literówki to pole nie jest zidentyfikowane. Warto zachować zapis pierwotny i oznaczyć, które wartości są niezależnie potwierdzone.
 
**D.** „Zapas końcowy jest równy początkowemu” jest prawdziwe dla A, B i C. „Nie wyprodukowano nowych kart” jest prawdziwe tylko dla A oraz niektórych uzupełnień C. Porównujemy ten sam obiekt, definicję kart i przedział. Nie łączymy na przykład wydania z dwóch rund ze stanem odnoszącym się do jednej rundy, ponieważ wówczas nawet poprawnie policzona różnica nie opisuje zamierzonego zakresu.
 
## Stacja 3
**A.** Po K magazyn ma 10+7−9=8, a stolik 1+9−5=5. Po L magazyn ma 8+2−6=4, stolik 5+6−7=4. Granica po K jest zarazem początkiem L, ale zapis zdarzeń pozostaje właściwy dla konkretnej rundy. Tabela:

| granica | magazyn | stolik |
|---|---:|---:|
| przed K | 10 | 1 |
| po K / przed L | 8 | 5 |
| po L | 4 | 4 |

**B.** System łącznie: 10+1+7+2−5−7=8, zgodnie z 4+4. W=9 i W=6 dotyczą tylko przepływu wewnętrznego, więc w tym właśnie równaniu nie należy ich odjąć. Gdyby granicą analizy był sam magazyn, odjęcie 15 byłoby konieczne. Granicę wybierasz przed dodawaniem liczb.
 
**C.** Przykład alternatywy: K ma P=4, W=6, L ma P=5, W=9. Ten przykład daje M po K równy 8, więc jeszcze nie spełnia wymogu innego stanu po K. Poprawiona alternatywa: K ma P=4, W=5, L ma P=5, W=10. Po K M=9, po L M=4. Suma P=9 i W=15 pozostaje niezmieniona, a w L dostępne jest 14 kart. Przy zachowaniu E=5 i E=7 stolik po K ma 1, po L 4. Każda runda jest dopuszczalna. Zatrzymanie się przy pierwszym przykładzie byłoby błędem nie rachunkowym, lecz niedoczytaniem warunku zadania; sprawdzenie konstrukcji jest częścią rozwiązania.
 
**D.** W obu przebiegach suma wydania wynosi 15, lecz pierwszy ma W=9 w K, drugi W=5. Pomiar stanu magazynu po K równy 8 wyklucza drugą skonstruowaną alternatywę przy obowiązujących założeniach. Nie dowodzi jednak wyłączności pierwszego rozkładu: wiele innych par P,W może dać zmianę −2 w K. Należy odróżnić odrzucenie konkretnego przykładu od pełnej identyfikacji historii.
 
## Stacja 4
**A.** W=18+4−12=10. E=3+10−5=8. Oba wyniki wymagają zgodnego połączenia rejestrów. W stanowi wypływ z magazynu i wpływ na stolik tylko dlatego, że to jawnie podano w zadaniu. Gdy granice są różne, ta sama litera nie upewnia nas co do tożsamości zdarzenia.
 
**B.** Oznacz dodatkowe dostawy przez A. E=3+10+A−5=8+A. Przy A=0 mamy E=8, a przy A=3 E=11. Wersja J2 mówi o innym kanale dostawy, ale nie wiadomo, czy go wykorzystano; zero jest hipotetycznym uzupełnieniem granicznym, a nie ustaleniem. Obie możliwości są zgodne z nowym opisem. Wniosek: danych nie wystarcza do ustalenia E.
 
**C.** Zapisz E jako nieustalone w J3. Wartość O0 oznacz jako pochodzącą z innego przedziału, nie nadpisuj jej zerem. Chociaż można mechanicznie wpisać tę liczbę do odejmowania, brak argumentu, że jest to stan początkowy J3. Błąd modelu polega tutaj na dopasowaniu znaczenia, a nie na działaniu arytmetycznym.
 
**D.** Proponowany formularz: identyfikator magazynu i stolika, identyfikator rundy lub jej granic, identyfikator partii kart/przekazania. Status potwierdzenia to „potwierdzone wspólne zdarzenie / rozbieżność / brak potwierdzenia”; osobno wpisz pola, których brakuje. Identyfikator nie stanowi dowodu, że dostawa dotarła, jeśli rejestr potwierdzenia mówi coś innego. Formularz służy wyłącznie papierowemu katalogowi.
 
## Stacja 5
**A.** X: P=4−8+6=2. Y: P=10−8+6=8. W=6 jest wspólne, P różne. Przyjęto niezmienną jednostkę kart, jeden magazyn, tę samą rundę, kompletne dane i brak innych wejść oraz wyjść. Równanie odtwarza P dopiero w tym modelu. Różne wartości P nie identyfikują powodu, dla którego drukarnia wytwarzała określoną liczbę. W X zapas spadł o cztery, a w Y wzrósł o dwa.
 
**B.** Równanie X po zmianie reguły daje P−R=2. Możliwości: P=2, R=0 albo P=5, R=3. W obu stan końcowy wynosi 4 i nie ma ujemnych stanów. Dodatkowe zdarzenie zmienia zbiór rozwiązań. Warto oznaczyć nową wersję modelu i nie traktować dwóch równań z innymi założeniami jako sprzecznych odpowiedzi na identyczne pytanie.
 
**C.** Nie. Potrzeba kompletnego spisu ID kart na początku, wszystkich przyjęć i wydań albo odpowiedniej reguły wyznaczającej kolejność wraz z niezależnym potwierdzeniem jej wykonania. Częściowy rejestr nowych ID nie pozwala wnioskować o każdym egzemplarzu. Wykaz ilości nie jest wykazem indywidualnych ścieżek obiektów.
 
**D.** „W tej rundzie X odnotowano W=6, a początek i koniec magazynu różnią się o cztery karty. Przy założeniu, że nie istnieje żaden inny dopływ lub odpływ, uzyskujemy P=2, natomiast przy osobnym odpływie R wynik nie jest już jednoznaczny. Model papierowy nie stanowi podstawy interpretacji rzeczywistych danych medycznych”. 
   
## ✅ Rubryka samooceny, nie punktacja
| obszar | mogę wyjaśnić samodzielnie | wracam do stacji |
|---|---|---|
| Stan kontra przepływ | nazywam granicę rundy i strzałkę | 1, 2 |
| Spójność | konstruuję kontrprzykład i alternatywne korekty | 1, 2 |
| Dwa rejestry | rozdzielam bilanse, sprawdzam zakres | 3, 4 |
| Niepełność | nie wpisuję domyślnego zera | 4, 5 |
| Zmiana modelu | opisuję dodatkowy przepływ i założenie | 5 |

Zapisz konkretną poprawkę do jednego zdania, nie oceniaj siebie jako osoby. Jeśli nadal mylisz stan z przepływem, narysuj strzałki osobno od pudełek. Źródła i metadane zob. [instrukcja](./6_3_praktyka_zapas_i_wydanie.md#-źródła-i-materiały-uzupełniające).
