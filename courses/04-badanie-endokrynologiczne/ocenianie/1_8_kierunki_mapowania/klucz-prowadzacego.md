# 1.8. Klucz prowadzącego: wspólne pojęcia i kierunki mapowania

**Zakres:** fikcyjne słowniki papierowych redakcji. Prowadzący nie stosuje tych kart do kodów medycznych, realnej dokumentacji, interpretacji rozpoznań ani podejmowania decyzji klinicznych. Ocena dotyczy rozumienia definicji, kierunku relacji, zachowania pochodzenia i sposobu zgłoszenia braku wiedzy. Nie ocenia się zdolności wdrażania rozwiązań informatycznych. Formalne standardy HL7 i W3C stanowią kontekst teoretyczny, nie źródło fikcyjnych kodów.

## 🔑 A. Kierunek i sens (8 pkt)

**A1 (2 pkt).** G1 ma zakres {p}, H1 {p,q}, zatem źródło G1 jest właściwie węższe od celu H1. To, że obydwie etykiety brzmią „Odebrano”, nie uzasadnia równoważności. H1 obejmuje również q, którego G1 nie zawiera. G2 i H2 obejmują identyczny zbiór {r,s}; są równoważne w grze, chociaż ich nazwy różnią się. Dwa punkty za obie prawidłowe relacje oraz wyjaśnienie nazw, jeden za jedną poprawną z kierunkiem albo dwa poprawne wyniki bez uzasadnienia, zero za ocenę opartą jedynie na identyczności etykiety. Przy tej grze równoważność zakresów jest założona przez jawne definicje. W rzeczywistym języku ustalenie równoważności wymaga ustalenia kontekstu i semantyki, nie tylko porównania napisów.

**A2 (2 pkt).** G3 {q,r} ma zakres szerszy niż H3 {r}, czyli H3 nie obejmuje q. Sam zapis G3 nie uprawnia do przypisania węższej kategorii. G4 {s,t} i H4 {q,s} mają wspólną część {s}, ale G4 nie zawiera q, a H4 nie zawiera t. W prostym modelu są powiązane częściowo, nie równoważne, bez właściwego zawierania jednego pełnego zakresu w drugim. Narysowanie dwóch nachodzących okręgów z literą s w środku i oddzielnymi q,t w odpowiednich częściach jest dopuszczalną alternatywą tekstową lub graficzną. Dwa punkty za obie prawidłowe odpowiedzi wraz z kierunkiem i uzasadnieniem; jeden za jedną albo za intuicyjne pokrywanie bez wyjaśnienia, zero za przyjęcie, że częściowe pokrycie oznacza równoważność.

**A3 (2 pkt).** G5 {p} i H5 {t}: w przyjętym kontekście typu czynności ich zbiory są rozłączne, jawnie niepowiązane jako zamienniki. Identyczność etykiety „Oznaczono” nie zmienia definicji. G6 ma zakres {t}, lecz H6 nie ma podanej definicji. Nie można ustalić relacji. Pusta komórka nie jest dowodem rozłączności i nie oznacza, że H6 nie istnieje. Dwa punkty za rozróżnienie jawnego wyniku oceny od nieocenienia, jeden gdy poprawna jest jedna relacja, zero gdy brak danych potraktowano jako równoważność albo dowód braku relacji. Jeśli uczestnik zaznacza, że rozłączność zbiorów nie wyklucza każdego możliwego związku asocjacyjnego poza modelem, jest to dodatkowa poprawna ostrożność, nie błąd.

**A4 (2 pkt).** Odwrócone porównanie H1 → G1: źródło H1 jest szersze od celu G1. H3 → G3: źródło H3 jest węższe od celu G3. Wiedza o jednej stronie nie oznacza znajomości rekordu źródłowego: z H1={p,q} nie można ustalić, czy konkretna karta należała do p bez dodatkowego oznaczenia. Podobnie z G3={q,r} nie można automatycznie wybrać H3={r}. Dwa punkty za oba odwrotne opisy wraz z informacją o niejednoznaczności, jeden za prawidłowy opis zakresu bez ostrzeżenia, zero za twierdzenie o automatycznym odwzorowaniu jeden do jednego. Uczestnik może używać zwykłego języka zamiast formalnej nazwy relacji, pod warunkiem zachowania kierunku.

## 🔑 B. Kompresja (6 pkt)

**B1 (2 pkt).** P1={a} → Q1={a,b}, źródło węższe. P2={b} → Q1={a,b}, również źródło węższe. P3={c} → Q2={c}, zakres równoważny. Q1 zawiera 8+5=13 kart, Q2 ma 3. Suma zachowana: 16. Mapowanie całego słownika nie jest jeden do jednego, bo dwie różne etykiety P trafiają do jednej kategorii Q1. Dwa punkty za wszystkie mapowania, liczebności i wskazanie połączenia, jeden gdy poprawne są wartości, ale kierunek nie został nazwany, zero gdy Q1 uznano za równoważne osobno P1 i P2.

**B2 (2 pkt).** Z samej liczby 13 i etykiety Q1 nie da się ustalić podziału, np. 4 P1 i 9 P2 lub 10 P1 i 3 P2 dają tę samą liczbę. Mogłyby też wystąpić inne kombinacje nieujemne sumujące się do 13. Oryginalny podział 8/5 jest prawdą w naszym przypadku tylko dlatego, że zadanie zachowało niezależne źródło, a nie dlatego, że wynika z Q1. Nawet przy znajomości 8/5 nie można na podstawie samej zbiorczej liczby przypisać poszczególnych kart do dawnych kategorii. Dwa punkty za dwa poprawne kontrprzykłady oraz wyjaśnienie utraty szczegółu, jeden za jedną prawidłową kombinację, zero za wnioskowanie, że wystarczy podzielić 13 po równo.

**B3 (2 pkt).** Minimalna karta śladu zawiera identyfikator oryginalnej karty, kod i etykietę P, wersję P, kod Q, wersję Q, relację, kontekst użycia oraz podstawę i stan zatwierdzenia. Rozsądne dodatki to znacznik czasu mapowania i identyfikator reguły. Oryginalne identyfikatory źródłowe pozwalają znaleźć zachowany zakres konkretnej karty; nieodwracalna agregacja bez śladu nie pozwala go odtworzyć. Dwa punkty za pola i oba zakresy odtworzenia, jeden za ogólną propozycję zachowania oryginału bez pozostałych pól, zero za zapis samej nowej kategorii jako pełnego śladu. Nie oczekujemy schematu bazy danych ani kodu.

## 🔑 C. Wersje (6 pkt)

**C1 (2 pkt).**

| Źródło | Cel | Relacja kierunkowa |
|---|---|---|
| U7 v1 {x} | V3 v1 {x} | równoważne |
| U7 v1 {x} | V4 v1 {x,y} | źródło węższe |
| U7 v2 {x,y} | V3 v1 {x} | źródło szersze |
| U7 v2 {x,y} | V4 v1 {x,y} | równoważne |

Napis „Gotowe” nie zmienił się, ale zakres U7 zwiększył się w drugiej wersji. Dwa punkty za cztery poprawne relacje, jeden za trzy, zero jeśli wszystkie pary uznano za równoważne ze względu na kod lub napis.

**C2 (2 pkt).** N1: U7 v1, równoważne V3 v1. N2: U7 v2, równoważne V4 v1. N3: zachowana v1 pozwala porównać zakres do V3, choć brakuje czasu. Nie rozstrzyga to chronologii utworzenia. N4: znamy czas T2, ale w zadaniu nie potwierdzono faktycznie przypisanej wersji ani migracji dawnych kopii. Należy odnotować brak wiedzy, a nie zastąpić wersję aktualną. Dwa punkty za wszystkie cztery karty i wyjaśnienie, jeden za trzy lub bez wyjaśnienia, zero za przypisywanie wszystkich nagłówków „Gotowe” do jednego celu bez sprawdzenia wersji. Potwierdzenie wersji i potwierdzenie momentu to różne pola.

**C3 (2 pkt).** Przykładowa nota: „Skrót «Gotowe» nie rozróżnia U7 v1 i v2; w tej korekcie zachowujemy źródłową wersję każdej karty i relację do V v1, a N4 pozostaje nieocenione do wyjaśnienia przypisania”. Nota powinna ujawniać, który element nie jest znany i które poprzednie wersje pozostają w archiwum. Dwa punkty za konkretną korektę i status wyjątku, jeden gdy wskazano różnicę wersji, ale nie wyjątek N4, zero za ciche zastąpienie nieznanej wersji bieżącą.

## 🔑 D. Jawne uzgodnienie (4 pkt)

Przykładowa wiadomość robocza, nie do wysyłania: „Przygotowujemy wspólny słownik dla arkuszy redakcyjnych. Prosimy o definicje i wersje pojęć «Sprawdzone» oraz «Sprawdzone i odebrane», stosowany kontekst i wyjaśnienie, czy druga etykieta zawiera dodatkowy stan odbioru. Chcemy osobno ocenić relację od Waszego słownika do naszego i ustalić znaczenie pustej komórki; na razie nie przypisujemy jej kodu. Każde uzgodnienie opiszemy jako projekt, potwierdzone lub nieocenione”. Po jednym punkcie za określenie celu i definicji, kierunku oraz wersji, prawidłowe potraktowanie pustej komórki, osobne pola statusu i relacji. Uczestnik może wyrazić tę samą treść w tabeli lub krótkiej notatce zamiast listu.

## 📋 Podsumowanie rubryki

| Stanowisko | Maksimum | Umiejętność |
|---|---:|---|
| A | 8 | Kierunek, równoważność i brak wiedzy |
| B | 6 | Informacyjna kompresja i ślad |
| C | 6 | Wersja, zakres i niewiadoma |
| D | 4 | Uzgodnienie zakresu i statusu |
| Razem | 24 | Kompetencja semantyczna, nie kliniczna |

Przy każdej ocenie podaj jedną konkretną dobrze rozpoznaną relację i jedną wymagającą poprawy. W szczególności nie punktuj samych technicznych nazw relacji, jeśli strzałkę opisano w odwrotnym kierunku. Uczestnik może użyć schematu tekstowego, opisowego zbioru albo rysunku; ważne jest znaczenie. Nie wymagamy dostępu do interaktywnego pakietu ani jego odtwarzania. Jeżeli w odpowiedzi nie ma definicji, pozostawienie relacji jako nieocenionej może być właściwą decyzją, a nie brakiem odpowiedzi. Nie wymuszamy sztucznej kompletności słownika poprzez zgadywanie.

**Powiązanie GIFT:** pytania 1–3 o zakres i kierunek, 4–6 o nieocenienie i utratę szczegółu, 7–9 o liczebności/agregację i zachowanie śladu, 10–12 o wersje i status. Statyczna kontrola formatu została przeprowadzona; Moodle nie importowano ani nie uruchamiano oceniania. Wszystkie karty i liczby są fikcyjne.
