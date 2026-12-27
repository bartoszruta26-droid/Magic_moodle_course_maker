# 5.8 — Klucz i samoocena: rozrzut i średnia

Wszystkie odpowiedzi dotyczą wyłącznie statystycznego modelu papierowych kart. Nie są wynikami rzeczywistych badań, nie stanowią instrukcji pomiarowej, nie określają dokładności urządzenia, nie przedstawiają progów klinicznych. Jeżeli otrzymałeś równoważne ułamki lub przybliżenia, porównaj przede wszystkim definicje i tok obliczeń. Użycie odpowiedniego mianownika i jawnej umowy o niezależności jest ważniejsze niż liczba cyfr po przecinku.

## 1. Katalog A

Średnia całego katalogu to (1+3+5+7)/4=4. Odchylenia od średniej to −3, −1, +1, +3. Kwadraty 9,1,1,9. Ich suma dwadzieścia, średnia kwadratów pięć; σ=√5. Zauważ identyczną strukturę odchyleń jak w przykładzie F, choć inne liczby i średnia katalogu. 

| Poziom | Liczba | Opis |
|---|---:|---|
| Katalog | √5 ≈ 2,236 | SD pojedynczych wartości |
| Model n=4 | √5/2 ≈ 1,118 | SE średniej |
| Model n=9 | √5/3 ≈ 0,745 | SE średniej |

Wszystkie hipotetyczne próby pochodzą z tego samego katalogu. Wzrost liczebności nie zmienił ani jego wartości, ani prawdopodobieństwa przypisanego każdej karcie. Dlatego σ nie uległo zmianie. Rozrzut średnich jest natomiast definiowany na poziomie innej zmiennej: listy średnich z możliwych prób o zadanej liczebności. Jego zależność od n wymaga modelu, w którym każde losowanie jest niezależne i z tego samego rozkładu.

Narysuj dwa prostokąty. W pierwszym umieść „wartości w katalogu”. W drugim „średnie możliwych prób”. Nie stosuj wspólnego nagłówka „dokładność”, ponieważ nie informuje, co zostało opisane. Jeśli zapiszesz w jednym wierszu SD i SE, nazwij obie wielkości. Zwróć uwagę, że nie obliczamy błędu konkretnej średniej względem prawdziwej średniej w pojedynczej próbie. W modelu SE opisuje rozrzut średnich, a nie rzeczywistą różnicę w pojedynczym zdarzeniu.

## 2. Ta sama średnia

B ma średnią 4 i odchylenia −2, −2, +2, +2, których kwadraty równe są cztery. σB=2. C również ma średnią 4, ale odchylenia −4, −4, +4, +4, z kwadratami szesnaście. σC=4. 

| Katalog | Średnia | σ | n | SE |
|---|---:|---:|---:|---:|
| B | 4 | 2 | 4 | 1 |
| C | 4 | 4 | 4 | 2 |
| C | 4 | 4 | 16 | 1 |

Aby osiągnąć takie samo SE w modelu C jak w B przy n=4, potrzebujemy n=16, ponieważ 4/√16=1. Nie zmieniliśmy ani średniej, ani SD katalogu C; porównaliśmy różne modele liczebności prób. Jest to matematyczna zależność, nie zalecenie dotyczące liczby badań lub innych rzeczywistych czynności. Nie wyznaczamy progu pożądanej dokładności, tylko porównujemy trzy umownie zadane sytuacje.

Redaktor miał rację co do średnich, ale nie co do SE pierwszych dwóch wierszy. Równa średnia nie gwarantuje równego rozrzutu. Możesz dodatkowo porównać B z C przy tej samej wielkości n=9: obliczenia dadzą odpowiednio 2/3 oraz 4/3. Nadal zachowuje się różnica w rozrzucie średnich. Pomaga to zobaczyć, że rosnąca liczba losowań w obu modelach nie wyrównuje automatycznie ich SD ani SE, jeżeli oba n są takie same.

## 3. Próba i całość

Średnia P i Q wynosi 4. Odchylenia −2, 0, +2 mają sumę kwadratów 8. Dla próby P obliczamy s=√(8/2)=2. Oszacowanie SE wynosi 2/√3 ≈1,155. Dla całego katalogu Q σ=√(8/3), około 1,633. SE dla hipotetycznej średniej z trzech niezależnych losowań z Q wynosi √(8/3)/√3=√8/3≈0,943. 

| Lista | Interpretacja | Rozrzut | SE średniej z trzech |
|---|---|---:|---:|
| P | próba z nieznanego katalogu | s=2 | oszacowanie 2/√3 |
| Q | cały katalog | σ=√(8/3) | teoretyczne √8/3 |

Różnica nie jest błędem arytmetycznym. Lista P jest trzema obserwacjami z nieznanego katalogu i wykorzystuje definicję odchylenia próby. Lista Q jest całą populacją modelu; przy równych wagach mamy dostęp do wszystkich jej wartości. W obu przypadkach znamy średnią listy, lecz nie mamy takiego samego dostępu do informacji o rozkładzie populacji. 

Przy ponownym czytaniu zadania podkreśl słowa „próba” i „cały katalog”. Jeżeli ktoś policzył oba odchylenia z mianownikiem trzy, nie rozróżnił definicji, choć poprawnie wyliczył sumę kwadratów. Jeżeli natomiast użył mianownika dwa dla Q, potraktował całą populację jak próbę. Oznaczenie źródła liczb jest zatem integralną częścią rachunku. Nie porównujemy otrzymanych wartości z żadnymi zewnętrznymi normami.

## 4. Kopia a niezależna karta

| Tabela | Liczba wierszy | Pochodzenie niezależnych danych |
|---|---:|---|
| D | 4 | cztery pierwotne wartości, niezależność nieustalona |
| D2 | 16 | cztery pierwotne wartości powielone po cztery razy |
| D3 | 16 | szesnaście niezależnych losowań zadanych w modelu |

Średnia D to (3+5+7+9)/4=6. W D2 suma wzrasta czterokrotnie, ale liczba wierszy także wzrasta czterokrotnie. Średnia pozostaje równa 6. Zmieniła się liczba zapisów w tabeli, nie liczba pierwotnych wartości. Nie wolno uznać, że powstało szesnaście niezależnych obserwacji tylko z powodu rozbudowania tabeli. D nie zawiera pewnej informacji o niezależności, więc także nie ustalamy SE D automatycznie.

Hipotetyczne SE przy σ=3 wynosi 3/2=1,5 dla czterech niezależnych losowań oraz 3/4=0,75 dla szesnastu. Drugi wynik dotyczy modelu D3. Nie jest uzasadniony dla D2, ponieważ powielony zapis nie jest nowym losowaniem. Pierwszy wynik ilustruje model czterech niezależnych losowań ze znanym σ=3; zadanie nie daje prawa przypisać go do D, jeżeli nie potwierdzono jej modelu i odchylenia katalogu. 

Gdyby ktoś spróbował obliczyć dla D2 odchylenie próbki, mianownik n−1 zmieniłby się w związku z liczbą zduplikowanych wpisów. Taki rachunek opisuje tabelę liczb potraktowanych formalnie jako próba, ale nie potwierdza niezależności. Nie trzeba obliczać tej wartości, by wskazać problem interpretacyjny. Uczyń tę różnicę widoczną: „obliczenie na szesnastu wierszach” nie równa się „obliczeniu dla szesnastu niezależnych obserwacji”.

## 5. Przesunięcie środka

Średnia E wynosi 4, średnia F wynosi 14. Dla obu katalogów odchylenia od odpowiedniej średniej to −2, 0, 0, +2. Kwadraty 4,0,0,4 mają sumę osiem; σ=√(8/4)=√2, około 1,414. Przy n=4 SE wynosi √2/2, około 0,707. Miary zmienności są identyczne, średnie nie.

Możliwa wersja E* powstaje przez dodanie siedmiu do każdej liczby E. Katalog E* to 9,11,11,13, jego średnia 11. Odchylenia −2,0,0,+2 potwierdzają niezmienność rozrzutu. Wspólne przesunięcie każdej wartości i średniej sprawia, że ich różnica pozostaje identyczna. To wyjaśnienie można zapisać słownie, bez algebraicznych symboli. 

W raporcie nie warto pisać ogólnie „E i F są zgodne”. Zgodność dotyczy SD i modelowego SE przy wspólnym n, nie średnich. Nie oceniamy też, która średnia jest lepsza. Wszystkie wartości papierowe są dowolne. Zapis „średnie różnią się o dziesięć” stanowi poprawny rachunek, lecz nie dowodzi żadnej przyczyny rzeczywistej. Zapis „SD i SE są równe” mówi coś innego: odchylenia od odpowiednich średnich są takie same, a model liczebności jest jednakowy. Jeżeli odbiorca potrzebuje znać oba poziomy, umieszczamy je osobno.

## 6. Raport z brakującym założeniem

G jawnie deklaruje średnią 10 i s=4 z szesnastu wierszy. Przy dodatkowym założeniu niezależności i jednakowego rozkładu można byłoby użyć oszacowania 4/√16=1. Jeżeli wiersze są kopiami, sam nagłówek szesnastu wierszy nie uzasadnia takiego wzoru. Nie wybieramy domyślnie jednej wersji. Nawet przy znajomości s wyliczonego z niejednorodnej tabeli nie wiemy, czy zastosowany model jest właściwy.

H deklaruje średnią 10, s=4 i cztery niezależne losowania. W przyjętym modelu jednakowego rozkładu oszacowanie SE wynosi 4/√4=2. Jeżeli raport H nie potwierdza jednakowości rozkładu, podaj także ten warunek; niezależność sama nie jest pełnym opisem wszystkich założeń. Dla J z jedną wartością znamy wartość oraz średnią listy, lecz wzór s z mianownikiem n−1 nie jest określony dla n=1. Nie oznacza to, że populacja ma zerową zmienność. Nie można z niej oszacować w ten sposób SE. 

Przykładowy raport: „G zawiera s=4 i szesnaście wierszy; oszacowanie SE=1 zależy od potwierdzenia niezależnych losowań i wspólnego rozkładu. H pozwala warunkowo oszacować SE=2 w odpowiednim modelu, mimo tej samej średniej i s. J zawiera tylko pojedynczą wartość; w zwykłej definicji próbki s i wynikające z niej oszacowanie SE nie są określone”. Nie używaj słowa „dokładność” bez wskazania konkretnej wielkości.

## Rubryka samodzielności

| Obszar | Potrafię sam | Jeszcze ćwiczę |
|---|---|---|
| SD i SE | Nazywam oba poziomy | Wróć do stacji 1 |
| Ta sama średnia | Rozpoznaję różne rozrzuty | Stacja 2 |
| Definicje | Odróżniam s i σ | Stacja 3 |
| Niezależność | Nie liczę kopii jako nowych obserwacji | Stacja 4 |
| Przesunięcie | Oddzielam średnią od zmienności | Stacja 5 |
| Brak | Formułuję warunkowy raport | Stacja 6 |

Nie ma zaliczenia punktowego. Wybierz na początek obszar do samodzielnej poprawy. W ramach transferu narysuj kartę z trzema wymyślonymi liczbami; zapisz, czy reprezentuje całą listę lub próbę oraz jakiej dodatkowej informacji potrzebowałbyś, żeby opisywać rozrzut średniej. Nie wykonuj rzeczywistych pomiarów.

### Dodatkowe rozróżnienie bez obliczania nowych parametrów

Rozważmy sytuację, w której dwie kartki mają taką samą średnią, lecz nie wiemy nic o sposobie powstania list. Pierwsza może być pełnym katalogiem, druga jedynie próbą; obie mogą również być przedrukami tej samej wcześniejszej tabeli. Sama równość średnich nie rozstrzyga żadnej z tych możliwości. Jeżeli w opisie występuje SD, należy najpierw ustalić, czy opisuje wartości w całej zdefiniowanej populacji, czy w próbie. Jeżeli występuje SE, trzeba ustalić, jaki model powtarzanych prób przyjęto. Dopiero wtedy odczytujemy znaczenie liczby. 

Spróbuj przeformułować własną odpowiedź ze stacji 6 dla odbiorcy nieznającego skrótów: zamiast napisać „SE jest małe”, napisz „w tym modelu średnie z hipotetycznych niezależnych prób mają taki rozrzut”. Nie trzeba przy tym oceniać pojedynczych wartości ani ich pochodzenia poza informacją o modelu. Równie ważne jest zachowanie odrębnego stwierdzenia o rozrzucie samych wartości.
