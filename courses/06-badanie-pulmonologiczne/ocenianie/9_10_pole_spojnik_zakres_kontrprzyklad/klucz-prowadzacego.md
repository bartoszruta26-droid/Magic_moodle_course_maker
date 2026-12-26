# 9.10 | 🔑 Klucz i rubryka: prosty język bez utraty warunków

Klucz dotyczy wyłącznie papierowych kart fikcyjnej wystawy, nie farmakoterapii, informacji o zdrowiu czy postępowania z rzeczywistymi osobami. Ocena jest oceną zadania dydaktycznego, a nie uprawnień klinicznych.

## A. Zbiory i kontrprzykłady

I = {A1,A5,A8}, trzy karty. L = {A1,A2,A3,A5,A6,A7,A8}, siedem. J = {A2,A3,A6,A7}, cztery. A4 nie należy do żadnego z tych zbiorów, ponieważ nie ma żadnego oznaczenia. A1 należy do I i L, ale nie do J: oba pola nie są dokładnie jednym polem. A2, A3 należą do L i J, ale nie do I.

Jednoznaczne „brakuje co najmniej jednego” określa {A2,A3,A4,A6,A7}; „brakuje i numeru, i podpisu” określa {A4}. Potoczne „brak obu naraz” może być odczytane w dwóch znaczeniach, więc wymaga doprecyzowania. Wyrażenie „co najmniej jedno” rozpatruje alternatywę nierozłączną. Usunięcie słowa „dokładnie” może włączyć A1,A5,A8, mimo że wcześniej były wyłączone. Dla przykładu A1 ma oba oznaczenia, dlatego spełnia L, nie J.

Proste zdania: „I: kartka ma numer oraz podpis. L: kartka ma numer, podpis albo obydwa. J: kartka ma tylko numer albo tylko podpis”. Zdania powinny odróżniać warunki bez konieczności pamiętania symboli logicznych.

## B. Twierdzenia o katalogu

S1 jest fałszywe; A3 nie ma numeru. Zaprzeczenie: istnieje co najmniej jedna kartka bez numeru. S2 jest prawdziwe; A2 nie ma podpisu. Zaprzeczenie: każda ma podpis. S3 jest fałszywe; A4 nie ma żadnego z oznaczeń. Zaprzeczenie: istnieje co najmniej jedna bez obu oznaczeń w znaczeniu braku i numeru, i podpisu. S4 jest fałszywe; A1 ma oba. Zaprzeczenie: istnieje co najmniej jedna kartka z numerem i podpisem. S5 jest prawdziwe; A4 to przykład. Zaprzeczenie: każda kartka ma co najmniej jedno oznaczenie.

W katalogu B kartka A2 ma tylko numer, A3 tylko podpis. Każda ma co najmniej jedno oznaczenie, ale nie wszystkie mają numer ani nie wszystkie mają podpis. Te dwa warunki ogólne są silniejsze niż warunek alternatywny nakładany oddzielnie na każdą kartę. Komunikat może brzmieć: „Każda kartka w tym zbiorze ma przynajmniej jeden z dwóch elementów: numer lub podpis. Nie oznacza to, że każda ma oba”.

## C. Dwie różne reguły

R1: opis jest wymagany, dodatkowo przynajmniej jedna z cech K/Z. R2: wystarcza zakładka, albo obie cechy O i K. R1 = {C1,C2,C3}, R2 = {C1,C2,C3,C5,C7}. R2 rozszerza zbiór o C5 oraz C7. Obie mają zakładkę, ale brak opisu; nie spełniają wspólnego warunku R1. Proponowany tekst R1: „Każda kartka spełniająca tę regułę ma opis. Oprócz opisu musi mieć co najmniej jedną z dwóch cech: okładkę albo zakładkę”. C5 nie spełnia pierwszego zdania, więc nie należy do R1.

R3 = {C1,C2,C3,C4,C5}. Wszystkie C1–C4 mają opis, ponadto C5 ma K i Z. C4 należy do R3, nie do R1 i R2; C7 należy do R2, nie R3. To wystarcza do wykazania braku równoważności. Uczeń może zapisać tabelę wszystkich trzech wartości dla każdego wiersza zamiast zbiorów, o ile identyfikatory są zachowane.

R1 i R2 różnią się zasięgiem spójnika. Nawiasy w zapisie symbolicznym pomagają go zobaczyć, ale zrozumiały tekst może korzystać ze zdań z podmiotem oraz listy. Nie wolno wymienić obu alternatywnych cech przed podaniem warunku wspólnego w sposób sugerujący, że jedna z nich zastępuje O. W zadaniu wszystkie decyzje dotyczą jedynie umownego zbioru kartek.

## D. Nieznane pole

T = prawdziwe przy każdym uzupełnieniu, N = fałszywe przy każdym uzupełnieniu, ? = nierozstrzygnięte.

| Karta | I (oba) | L (co najmniej jedno) | B (brak obu) |
|---|---|---|---|
| D1 | ? | T | N |
| D2 | N | ? | ? |
| D3 | ? | T | N |
| D4 | N | ? | ? |
| D5 | ? | ? | ? |
| D6 | N | N | T |

D5 z uzupełnieniem T,T spełnia L; z N,N nie spełnia L. D1 zawsze spełnia L, ponieważ numer już ma T. Zawsze nie spełnia B z tego samego powodu. I zależy od podpisu. Po V2 z podpisem N: I=N,L=T,B=N. W V1 zapisywaliśmy brak wiedzy o podpisie; w V2 mamy potwierdzony brak. Nie ma podstaw do dopisywania N do pierwotnego widoku.

Przypomnienie o metodzie: nierozstrzygnięcie twierdzenia nie oznacza, że twierdzenie nie ma wartości w pełnym modelu, tylko że nie znamy warunku potrzebnego do wyboru. W D1 wniosek L można uzasadnić niezależnie od brakującego pola. W D2 nie, bo znany numer N nie wystarcza do rozstrzygnięcia alternatywy. To pokazuje, dlaczego samo zliczenie pytajników nie rozstrzyga niepełnego komunikatu.

## E. Redakcja

Trzy błędy: „nie wszystkie” zmieniono na „żadna” (B); usunięto wspólny warunek opisu (C); utożsamiono nieznaną własność z potwierdzonym brakiem (D). Przykładowa poprawka:

„Co najmniej jedna karta nie ma podpisu. Do Q należą wyłącznie kartki, które mają opis i przynajmniej jedną cechę: okładkę lub zakładkę. Gdy nie sprawdzono opisu kartki, oznacz to jako nieznane”.

Pytania kontrolne: czy zdanie o podpisach wyklucza istnienie kart z podpisem? Nie. Czy sama zakładka pozwala uznać kartkę bez opisu za spełniającą regułę Q? Nie, bo opis jest wspólnym warunkiem. Co oznacza pytajnik przy opisie? Nie wiadomo, czy własność występuje; nie jest to potwierdzenie braku. W kontroli przypadków: kartka z podpisem nie przeczy pierwotnemu „nie wszystkie”, przeczy błędnemu „żadna”; kartka bez opisu z zakładką nie spełnia R1, lecz spełnia źle skróconą regułę. Kartka z nieznanym opisem nie pozwala potwierdzić braku opisu. Żadna z tych odpowiedzi nie jest decyzją dotyczącą rzeczywistej osoby.

Końcowy zapis powinien wskazywać, że wersja uproszczona nie zmieniła ilościowych określeń ani wspólnego warunku. Jeżeli nie znamy intencji autora dotyczącej „lub”, jawnie określamy znaczenie przyjęte w ćwiczeniu i nie nazywamy tego uniwersalną definicją języka. Czytelny tekst nie musi zawierać symboli matematycznych; musi jednak zachowywać wszystkie rozpatrywane relacje.

## 🎨 Interaktywny materiał

[Rzeczywista treść H5P](../../h5p/9_10_cztery_warstwy_znaczenia.h5p) oparta na lokalnym zweryfikowanym wzorcu kursu zawiera cztery hotspoty, cztery fazy nawigacji, opcjonalny jednokrotny GIF oraz trzy pytania z feedbackiem. Dostępny odpowiednik tekstowy:

1. Pole: numer i podpis są odrębnymi własnościami.
2. Spójnik: oba, co najmniej jedno i dokładnie jedno oznaczają inne zbiory.
3. Zakres: wspólny warunek obowiązuje każdą gałąź, a „nie każda” nie oznacza „żadna”.
4. Kontrprzykład: pojedyncza kartka może wykazać brak równoważności; nieznane pozostaje nieznane.

Każde pytanie można rozwiązać tekstowo, bez grafiki ani odtwarzania animacji. Autorski [SVG](../../assets/9_10_pole_spojnik_zakres_kontrprzyklad.svg) ma tekstową alternatywę. Pakiet sprawdzono statycznie, nie importowano do Moodle i nie testowano jego renderu. Odrębny [bank GIFT](../../question-bank/9_10.gift) zawiera dwanaście pytań z feedbackiem, również sprawdzonych statycznie.

## Rubryka (12 pkt)

- **2 pkt:** poprawne zbiory I/L/J, negacje i kontrprzykłady A.
- **2 pkt:** poprawne twierdzenia S1–S5, ich zaprzeczenia oraz zakres katalogu B.
- **2 pkt:** pełne zbiory R1–R3, analiza wspólnego warunku i przykłady.
- **2 pkt:** kompletna tabela D, uzupełnienia, rozróżnienie V1/V2.
- **2 pkt:** właściwe korekty tekstu E i nowe pytania sprawdzające.
- **2 pkt:** poprawna argumentacja, zachowanie źródłowego znaczenia, jawne granice wniosków.

W każdej części dwa punkty za poprawne rozwiązanie i uzasadnienie, jeden za rozwiązanie częściowe, zero za brak podstaw do przyznania punktu w zadaniu. Nie ustanawiamy progu egzaminu zawodowego. Wyniki dotyczą fikcyjnej kompetencji redakcyjnej, nie wiedzy o stosowaniu leków. Podstawa pojęciowa: [OpenStax, Constructing Truth Tables](https://openstax.org/books/contemporary-mathematics/pages/2-3-constructing-truth-tables), [OpenStax, Statements and Quantifiers](https://openstax.org/books/contemporary-mathematics/pages/2-1-statements-and-quantifiers); metadane czterech mediów znajdują się w zadaniu uczestnika.
