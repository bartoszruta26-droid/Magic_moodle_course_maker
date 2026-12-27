# 7.11 · Dwie kopie i wiedza o wiedzy — klucz do samodzielnej pracy
Nie jest to arkusz oceniania ani dokument organizacyjny. Wszystkie wiersze są fikcyjnymi alternatywami logicznymi. Nie odnosimy wyniku do czyjejkolwiek wiedzy, postaw ani zachowania. W tabelach 1 i 0 oznaczają odpowiednio prawdę i fałsz w przyjętym modelu, nie ocenę osoby. Uczeń może użyć tak samo skutecznego sposobu rozpisania warunków.

## Rozwiązanie 1 — kierunek jest ważny
| Arkusz | A wie P | B wie P | E1 | A wie E1 | B wie E1 | E2 |
|---|---|---|---|---|---|---|
| k0 | 1 | 1 | 1 | 1 | 0 | 0 |
| k1 | 0 | 1 | 0 | 0 | 0 | 0 |
| k2 | 0 | 0 | 0 | 0 | 0 | 0 |
Etykieta A=m wyznacza grupę k0; q wyznacza k1,k2. B=n obejmuje k0,k1, zaś p tylko k2. Zatem A w k0 wie P oraz wie, że B wie P: wystarcza jeden wiersz k0, a tam B rzeczywiście ma całą grupę spełniającą P. B w k0 wie P, jednak nie wie, że A wie P, ponieważ w k1 A nie może wykluczyć k2. Kontrprzykład dla kierunku wiedzy B o wiedzy A to k1. Kontrprzykład ten nie oznacza, że w rzeczywistym wskazanym arkuszu A nie zna P: sam wiersz k0 ustala przeciwny fakt. Dwa różne zdania są więc rozstrzygane na dwóch poziomach. To ważne szczególnie wtedy, gdy skrótowo opisujemy rezultat „wiedzą oboje”, bo taki opis nie mówi niczego o kierunku wiedzy wyższego rzędu.

W rozwiązanym przykładzie kierunek wiedzy asymetrycznej jest odwrotny. E1 w obu wyróżnionych stanach jest prawdziwe, E2 nie. Uzasadnienie różni się, dlatego kopia samego wyniku E2 nie wystarczy do odtworzenia konkretnych grup widoczności. Przykładowy ścisły raport: w k0 zachodzi E1; A ma wiedzę o wiedzy B, lecz B nie ma wiedzy o wiedzy A. Nie zachodzi E2. Unikaj bardzo częstego błędu: nie trzeba dać przykładów sytuacji, gdzie P jest fałszywe w grupie B=k0,k1; P jest tam prawdziwe. Trzeba dać sytuację, gdzie fałszywe jest A wie P. Taki kontrprzykład dostarcza k1, mimo iż P samo jest w nim prawdziwe.

## Rozwiązanie 2 — poziom trzeci jest inną propozycją
| Arkusz | A wie P | B wie P | E1 | E2 | E3 |
|---|---|---|---|---|---|
| s0 | 1 | 1 | 1 | 1 | 0 |
| s1 | 1 | 1 | 1 | 0 | 0 |
| s2 | 0 | 1 | 0 | 0 | 0 |
| s3 | 0 | 0 | 0 | 0 | 0 |
Dla s0 grupa A to s0,s1, a B to s0. W s1 A ma tę samą grupę, natomiast B widzi s1,s2. Obie te grupy zawierają wyłącznie P prawdziwe, zatem E1 zachodzi zarówno w s0, jak i w s1. W s2 grupa A obejmuje s2,s3 i dlatego A nie wie P, nawet jeśli w s2 P zachodzi. E1 jest tam fałszywe; podobnie w s3. Drugi poziom w s0 jest prawdziwy, bo obie grupy widoczności zawierają tylko wiersze s0,s1 mające E1. W s1 drugi poziom zawodzi, bo w grupie B występuje s2, gdzie E1 jest fałszywe. Trzeci poziom w s0 zawodzi już ze względu na s1: w grupie A istnieje alternatywa bez E2.

Pokaż na własnej kartce: z s0 nie da się jedną etykietą przejść do s3, zatem sama znajomość treści P obu skrzynek jest w s0 zgodna z tabelą. Łańcuch odpowiednich alternatyw potrzebny jest jednak do wyższych zagnieżdżeń. To kontrprzykład dla ogólnej tezy, że E2 implikuje C dla wszystkich tablic. Nie jest to dowód, że drugiego poziomu nigdy nie można użyć: inne tabele mogą mieć strukturę, która utrzymuje wszystkie poziomy. Nie narzucamy jednak stałego maksimum ani gwarancji niezależnie od założeń. Dobre wyjaśnienie wskazuje konkretnie, które zdanie jest prawdziwe na każdym poziomie i które jest fałszywe w podanym wierszu, bez mieszania różnej treści tych zdań.

## Rozwiązanie 3 — domknięcie względem obu skrzynek
| Arkusz | E1 | E2 | E3 | CW |
|---|---|---|---|---|
| u0 | 1 | 1 | 1 | 1 |
| u1 | 1 | 1 | 1 | 1 |
| u2 | 1 | 1 | 1 | 1 |
| u3 | 0 | 0 | 0 | 0 |
W porównaniu ze stacją 2 ostatni wiersz nie należy już do grupy A=b. Zbiór S złożony z u0,u1,u2 zawiera wyłącznie wiersze, gdzie P zachodzi. W u0 i u1 grupa A obejmuje u0,u1, zaś w u2 tylko u2. W u0 grupa B ogranicza się do u0; w u1 i u2 obejmuje u1,u2. Każda z tych grup pozostaje w S. Nie jest więc możliwy kontrprzykład kolejnego poziomu w żadnym wierszu S. W u3 P jest fałszywe, ale u3 leży poza wszystkimi tymi grupami; warunek wiedzy wspólnej dotyczy wyróżnionego stanu i zakresu dostępnych grup, a nie wszystkich arkuszy całego katalogu. Z u0 grupa B jest jednoelementowa, ale grupa A nie: A nie rozpoznaje jednoznacznego numeru arkusza. Z u1 B dopuszcza dwa arkusze, u1 i u2, zatem również nie rozpoznaje dokładnego numeru.

Dopuszczalny wniosek: w u0 wiedzą wspólnie P przy założeniu pełnej tablicy i podanych etykiet. Niedopuszczalny: obie skrzynki zawsze rozpoznają cały arkusz, gdyż wiedzą wspólnie P. Rozpoznanie całego arkusza jest mocniejszym roszczeniem niż znajomość konkretnej cechy wspólnej wszystkim możliwościom. Odróżniaj więc prawdziwość zdania o gwieździe od wiedzy o wyborze wiersza. Jeśli na kartce narysowałeś zbiór zawierający tylko u0, uzupełnij go o u1, ponieważ grupa A w u0 zawiera u1. Następnie dołącz u2 ze względu na grupę B w u1. Zbiór został znaleziony dzięki warunkom zadania, nie na podstawie umownej liczby już sprawdzonych poziomów.

## Rozwiązanie 4 — formalne warunki publiczności
W pierwszym modelu A=a zawiera tylko p0, B=d obejmuje p0,p1. E1 w p0 jest prawdziwe. W p1 A dopuszcza p2 ze zdaniem P fałszywym, zatem E1 nie zachodzi. B=d nie zawiera wyłącznie E1 prawdziwego, więc w p0 E2 i CW nie zachodzą. W drugim modelu S={h0,h1} jest domknięty dla obu kolumn: każda ma tę samą grupę W obejmującą całą tę parę. W obu wierszach P zachodzi, a zatem E1, E2 i wszystkie dalsze poziomy zachodzą. W h0 nie trzeba rozpoznawać, czy to h0, czy h1. W h2 P jest fałszywe; nie wpływa to na uzasadnienie CW w h0. Porównanie nie oznacza, że rzeczywisty typ nośnika wytwarza określoną wiedzę. Wszystko wynika z wyraźnie przyjętej struktury dostępności możliwości, a nie z ilości kopii lub ich nazwy.

W szczególności nie jest uzasadniony zakaz wszelkich potwierdzeń: w idealizowanym modelu z określonymi warunkami publiczności można mieć zarówno wiedzę indywidualną, jak i wspólną. Samo nazwanie arkusza publicznym bez zmiany jego grup widoczności nie zmienia rachunku. Rozwiązanie ma zatem opisywać różnicę w dwóch definicjach modelu, a nie proponować metody technicznej, organizacyjnej czy klinicznej. Wniosek nie dotyczy praktycznego doręczania ani kwalifikowania rzeczywistego komunikatu. Nie projektuj w dalszej pracy kanału, procedury czy potwierdzenia. Rozpatruj tylko zamknięte, fikcyjne tabele.

## Rozwiązanie 5 — grupa wchodzi do definicji
W grupie A,B zbiór S={v0,v1} jest domknięty: A=a i B=b obejmują dokładnie v0,v1, gdzie P zachodzi. E1 oraz CW w v0 i v1 są prawdziwe. Po rozszerzeniu do A,B,C w v0 C=c widzi tylko v0, zatem wszystkie trzy skrzynki wiedzą P. W v1 C=d dopuszcza v2, gdzie P jest fałszywe, więc E1 dla nowej grupy jest fałszywe w v1. A i B w v0 widzą zarówno v0, jak i v1, a więc żadna z nich nie wie, że wszystkie trzy skrzynki wiedzą P. E2, a wraz z nim CW, w v0 nie zachodzą w rozszerzonej grupie. C natomiast nadal w v0 wie E1, bo jej grupa zawiera tylko v0. Prosty raport powinien jawnie nazwać obie grupy, tak aby słowo „wszyscy” nie zmieniało znaczenia w połowie argumentu.

Jeżeli uzyskałeś odmienne wyniki dla tego samego P, nie jest to sprzeczność: zmieniono zakres kwantyfikacji i sposób definiowania dalszych poziomów. Samo dodanie kolumny nie wpływa na indywidualną wiedzę P przez A i B. Istotna jest zależność między grupami kolejnych skrzynek. Nie jest to osąd o rzeczywistym zespole; to porównanie dwóch definicji wzajemnej wiedzy opartych na tym samym katalogu. Dodatkowy sprawdzian: wypisz wszystkie trzy indywidualne grupy w v0 i podkreśl, która z nich zawiera wiersz v1. Zobacz, że nawet indywidualna wiedza o całym v0 przez C nie wystarcza, aby wszystkie skrzynki wiedziały o wiedzy wszystkich.

## Rozwiązanie 6 — dwa równie dopuszczalne uzupełnienia
Grupa A=a obejmuje z0,z1,z2 w obu modelach. B=b obejmuje z0,z1, więc w z0 B wie P niezależnie od wartości P w z2. W modelu I P zachodzi w całym katalogu, dlatego cały katalog stanowi odpowiedni zbiór S i E1 oraz CW w z0 zachodzą. W modelu II A dopuszcza z2 z P fałszywym, zatem A nie wie P w z0, E1 nie zachodzi i nie może zachodzić CW. Wspólny bezwarunkowy rezultat: P jest prawdziwe w z0 i B wie P w z0. Różniący się wynik: wiedza P przez A, E1 i CW zależą od P w z2. Braku nie wolno wypełniać przez kopiowanie, ponieważ oba uzupełnienia zachowują wszystkie fakty podane w zadaniu. Jedyna różnica dotycząca prawdziwości P w konkretnej alternatywie wystarcza do zmiany silniejszego wniosku. Raport ograniczony do tego co wykazane w obu modelach jest merytorycznie pełniejszy niż raport, który arbitralnie wybiera jeden z nich.

## ✅ Samoocena bez punktów
Nazwij dla siebie sześć kompetencji: lokalna grupa; odrębne kierunki wiedzy; kolejny poziom; zbiór domknięty; jawny zakres grupy; warunkowy opis braku. Przy każdej zapisz „potrafię uzasadnić”, „potrzebuję jeszcze rozpiski” albo „nie umiem jeszcze odróżnić”. To nie jest skala stopni ani próg zaliczenia. Jeżeli odpowiedź była poprawna przypadkiem, poproś sam siebie o wskazanie wiersza uzasadniającego wynik. Jeżeli rozpoznałeś poziom E1, lecz nie E2, wróć do stacji 2 i rozpatrz poprzednią kolumnę we wszystkich wierszach. Jeśli zawiódł Cię zakres zbioru, użyj stacji 3 i 5 do samodzielnego wypisania całych grup. Porównaj własne rozwiązanie z kluczem bez zastępowania swojego rozumowania oceną. [Odrębne samosprawdzenie GIFT](7_11_praktyka_wiedza_o_wiedzy_samosprawdzenie.gift) ma dwanaście pytań i uzasadnienia; plik jest materiałem do samodzielnej nauki, nie bankiem oceniania ani automatycznym zaliczeniem.
