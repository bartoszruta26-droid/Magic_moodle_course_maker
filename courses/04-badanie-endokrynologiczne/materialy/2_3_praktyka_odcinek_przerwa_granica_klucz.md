# 2.3 — Klucz samodzielny: odcinek, przerwa, granica

🔎 Otwórz po własnym rozwiązaniu. Jest to informacja zwrotna do fikcyjnego modelu wystawy, nie ocena, nie przypadek kliniczny. Dopuszczalne są inne rysunki i słowa, jeżeli zachowują te same relacje. W razie pomyłki wróć do odpowiedniego paska papieru i spróbuj ponownie.

## 1. Koperty

Prawidłowa kolejność to K1, K2, K3, K4. Granice mają wartości 0,2,6,9,12. W komórkach 0 i 1 jest J; 2,3,4,5 to G; 6,7,8 to J; 9,10,11 to G. Długości dwóch odcinków G wynoszą odpowiednio cztery i trzy; razem siedem jednostek, czyli 7/12 okna. J ma pięć jednostek. Każdy stan ma dwa odcinki, a przejścia są na granicach 2,6,9, zatem trzy. Początek okna nie jest dowodem przejścia ze stanu poprzedniego, bo poprzedniego stanu nie opisano.

Gdyby ktoś zapisał pierwszy przedział G jako komórki od 2 do 6 włącznie, przypisałby komórce 6 jednocześnie G i J. Reguła wykluczania stanów na jednym stojaku ujawnia błąd. Granica 6 zawiera informację o zakończeniu G i rozpoczęciu J, ale nie jest dodatkową komórką. Analogiczny problem wystąpi na granicy 9.

Alternatywa: J [0,2), G [2,9), J [9,12) daje dokładnie siedem G i pięć J, lecz tylko jeden ciąg G i dwa przejścia. Zestawienie sum nie pozwala określić liczby zmian. Poprawny krótki opis pierwszej historii może brzmieć: „Najpierw dwa kroki J, następnie cztery G, trzy J i trzy G. Kartki dotarły w innej kolejności”. Nie poprawiaj kolejności zapisów archiwum przez nadpisanie ich pierwotnych identyfikatorów; dołóż osobny uporządkowany widok.

## 2. Cztery uzupełnienia

| Komórka 3 | Komórka 6 | Długość G | Wystąpienia G | Przejścia | Najdłuższe G |
|---|---|---:|---:|---:|---:|
| G | G | 7 | 2 | 4 | 4 |
| G | J | 6 | 2 | 4 | 4 |
| J | G | 6 | 3 | 6 | 3 |
| J | J | 5 | 3 | 6 | 2 |

Pięć G jest potwierdzonych w samym zapisie, trzy odcinki znanych G widoczne na rysunku to [1,3), [4,5), [7,9). Uzupełnienie 3 jako G łączy pierwsze dwa; uzupełnienie 6 jako G wydłuża ostatni, nie łączy go z drugim, gdyż komórka 5 jest J. Właśnie dlatego nie wszystkie luki pełnią tę samą rolę. Wypełnienie każdego U literą G bez sprawdzenia sąsiadów nie opisuje poprawnie liczby ciągów.

Długość G mieści się w zbiorze {5,6,7}; wystąpienia w zbiorze {2,3}; przejścia wynoszą cztery lub sześć. Zestaw siedem G i trzy wystąpienia nie realizuje się. Pięć G oraz dwa wystąpienia też nie realizuje się. Różne statystyki marginalne nie mówią, które ich wartości mogą wystąpić równocześnie. Jeżeli w innym modelu U byłoby jawnie zdefiniowanym trzecim stanem, nie byłoby czterech uzupełnień; trzy widoczne odcinki G byłyby faktyczną liczbą G, a przejścia do i od U także należałyby do opisu trójstanowego. Nie wolno mieszać tych dwóch znaczeń symbolu w jednym wierszu.

## 3. Wspólna część

Potwierdzone G są w komórkach 0,1,3,4,7, więc pięć. O są w 1,2,3,5,7, również pięć. Potwierdzona wspólna część obejmuje 1,3,7, czyli trzy. Komórka 5 może do niej dołączyć, gdy nieznana wstążka przyjmie G. Komórka 8 nie może dołączyć, nawet jeżeli makieta przyjmie O, ponieważ wstążka jest potwierdzonym J. W całym modelu wspólna długość może być trzy albo cztery.

Ułamki wynoszą odpowiednio 3/9, 3/5 i 3/5. Ostatnie dwa są równe liczbowo tylko dlatego, że oba liczniki znanych stanów są przypadkiem takie same. Ich znaczenia są odmienne. Gdy uzupełnimy G w komórce 5, potwierdzona relacja zostanie zastąpiona nową pełniejszą relacją 4/6 względem wszystkich G; nie należy przypisywać tej proporcji staremu zapisowi.

Przykładowa alternatywa zachowująca liczby: wstążka bez zmian, makieta O w komórkach 0,2,5,6,7, Z w 1,3,4 i U w 8. Wspólne potwierdzone G/O to tylko 0 i 7. Dodatkowo możliwa jest komórka 5. Zmiana wspólnej części bez zmiany znanych sum dowodzi konieczności zachowania informacji o położeniu. Nawet przy dużej wspólnej części nie ustanowiono mechanizmu przyczynowego. Odpowiedź powinna odwoływać się do tego ograniczenia i nie zgadywać intencji organizatora.

## 4. Niepewne granice

| a / b | 7 | 8 | 9 |
|---|---:|---:|---:|
| 2 | 5 | 6 | 7 |
| 3 | 4 | 5 | 6 |
| 4 | 3 | 4 | 5 |

Rdzeń wszystkich przedziałów to [4,7), trzy komórki. Unia obejmuje [2,9), siedem komórek. Najkrótszy dopuszczalny przedział akurat równy jest rdzeniowi, bo skrajne a i b można zestawić niezależnie. Najdłuższy akurat równy jest unii z tej samej przyczyny. Po dopisaniu warunku długości pięć pozostały pary (2,7), (3,8), (4,9). Rdzeń pozostaje [4,7), unia [2,9), ale nie istnieje już dopuszczalny przedział mający długość trzy lub siedem. To konkretny kontrprzykład dla utożsamienia rdzenia z najkrótszym możliwym przedziałem i unii z najdłuższym.

Wybór środka (3,8) jest jednym z dopuszczalnych przykładów. Bez dodatkowej informacji wszystkie trzy położenia zachowują zgodność z zadaniem. Długość ustalona nie jest położeniem ustalonym. Opis powinien odróżniać „dokładnie pięć” od „na przykład od 3 do 8”. Nie przypisujemy prawdopodobieństwa każdej parze z faktu, że jest dopuszczalna.

## 5. Wersje i korekta

W1 ma G 3+3=6, J sześć, dwa odcinki G. W2 ma G 4+3=7, J pięć, nadal dwa odcinki G. Komórka 5 zmienia się z J na G. Wersja W2 mówi o tym samym oknie i tej samej wstążce; nie sumujemy wartości W1 i W2. W opisie poprawki należy wskazać przesunięcie granicy oraz skutki w obu kategoriach. To, że zmiana nie zwiększa liczby odcinków, nie sprawia, że jest bez znaczenia.

Inna poprawka względem W1: G [3,6) oraz [8,11), J w pozostałych miejscach. Długość pozostaje sześć, liczba odcinków dwa, lecz komórka 2 traci G, zaś 5 zyskuje G. G pozostaje w 3,4,8,9,10. Wspólna część starego i nowego G wynosi pięć, choć sumy obu wersji są takie same. Tworząc komunikat o korekcie, odróżniaj zmianę sumy od zmiany położenia. Narysowanie dwóch wstążek jedna pod drugą pomaga zobaczyć, która cecha była niezmiennikiem, a która uległa przesunięciu.

## Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

Przyznaj sobie 0, część albo pełną wartość w każdym zakresie, wyłącznie w celu wyboru dalszego ćwiczenia. Liczby nie stanowią progu ani oceny uczestnika.

- **2 pkt:** poprawna wspólna oś, półotwarte komórki, granica nie jest dodatkową jednostką. Gdy zliczono kreski zamiast komórek, przejdź ponownie przez pracownię 1.
- **2 pkt:** długość oddzielona od liczby wystąpień i przejść, wraz z przykładem różnych historii o tej samej sumie. 
- **2 pkt:** cztery dopuszczalne kombinacje luk i poprawne rozróżnienie stanu nieznanego od J; zakresy nieudawane jako wyniki pewne.
- **2 pkt:** wspólna część dwóch pasków, trzy właściwe mianowniki, brak twierdzenia przyczynowego.
- **2 pkt:** rdzeń i unia przedziałów przed oraz po dodaniu warunku; uzasadnienie, dlaczego długość nie wyznacza położenia.
- **2 pkt:** spójna korekta wersji, zachowana poprzednia treść oraz rzeczywista zmiana konkretnej komórki; jasne, czego nie ustalono.

Jeżeli nie umiesz wyjaśnić własnej liczby bez wskazania odpowiadających jej komórek i reguły, wynik potraktuj jako zaproszenie do ponownego narysowania. Nie używaj tych reguł gry jako rzeczywistych kryteriów medycznych. 
