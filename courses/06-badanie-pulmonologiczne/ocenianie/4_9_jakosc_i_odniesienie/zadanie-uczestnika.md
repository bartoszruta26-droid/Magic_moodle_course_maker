# 4.9 — zadanie oceniane: kontrola jakości wyniku siły mięśni oddechowych 📋

**Powiązanie z lekcją:** [4.9. Ocena siły mięśni oddechowych](../../4_9_ocena_sily_miesni_oddechowych.md), szczególnie stacje II–IV dotyczące jakości, odniesienia i funkcji. Zadanie sprawdza poprawne stosowanie danych z przygotowanych raportów, a nie wykonywanie pomiaru na człowieku.

## 🎯 Cel i organizacja

Uczestnik potrafi odróżnić wartość pomiaru od jego technicznej akceptowalności, obliczyć rozstęp dla zdefiniowanego zbioru prób, porównać dwie liczby z odpowiednimi wartościami odniesienia oraz wskazać, gdy warunki porównania nie są spełnione. Potrafi również opisać sygnał wymagający pilnej pomocy bez opóźniania jej na rzecz kolejnego testu.

Czas pracy: 45 minut. Można korzystać z kalkulatora i notatek. Odpowiedzi podaj w formie krótkiego raportu z obliczeniami oraz uzasadnieniem. Wszystkie osoby, identyfikatory, raporty i reguły liczbowe są fikcyjne. Nie używamy wyposażenia klinicznego i nie przeprowadzamy manewrów oddechowych, wstrzymywania oddechu, badań ciśnień ani prób wysiłkowych. Nie kwalifikujemy do terapii i nie ustalamy rozpoznania. Wartości podane niżej ilustrują jedynie metodę analizy papierowych danych.

## 📚 Przygotowanie: rozpoznaj, co naprawdę mierzono

MIP jest oznaczeniem maksymalnego ciśnienia wdechowego mierzonego przy ustach, MEP dotyczy maksymalnego ciśnienia wydechowego, a SNIP jest ciśnieniem wdechowym oznaczanym w jamie nosowej w odrębnym rodzaju manewru. Wspólna jednostka ciśnienia nie czyni tych metod zamiennymi. Stanowisko ERS z 2019 r. podkreśla potrzebę uwzględnienia objętości płuc, sposobu rejestracji, jakości i kontekstu klinicznego. SNIP oraz MIP mogą dostarczać uzupełniających się informacji, ale nie są identycznym pomiarem. Nawet przy równych zapisanych wartościach nie należy uznawać jednego za powtórzenie drugiego.

W zadaniu występują trzy oddzielne aspekty kontroli:

- Akceptowalność: czy dana próba została zaakceptowana zgodnie z fikcyjną decyzją osoby prowadzącej zapis? Nie wyprowadzamy jej samodzielnie z samej liczby.
- Powtarzalność: czy wartości wybranych zaakceptowanych prób są bliskie sobie według jawnie opisanej reguły? Dobre podobieństwo nie dowodzi automatycznie prawidłowej techniki.
- Odniesienie: czy wiadomo, do jakiej metody, jednostki i równania odnosi się wartość należna lub dolna granica odniesienia? To nie jest to samo pytanie co jakość serii.

Jeżeli zapis zawiera osobną wartość szczytową oraz ustaloną wartość utrzymaną, nie mieszamy ich w jednym obliczeniu. Krótki pik i ustabilizowany odcinek mogą opisywać odmienne właściwości przebiegu. W ćwiczeniu nie rekonstruujemy wykresu z brakujących próbek ani nie dokonujemy oceny techniki na podstawie przypadkowego obrazu.

Warto odróżnić też względną zmianę względem wartości wcześniejszej od odsetka wartości należnej. Pierwszą liczymy jako różnicę w porównaniu z pierwszym wynikiem podzieloną przez pierwszy wynik. Drugą obliczamy dzieląc wynik przez przypisaną wartość należną. Gdy wartość odniesienia zmienia się między raportami, odsetek może się zmienić pomimo identycznego wyniku surowego. Żadna z tych liczb nie jest automatycznie procentową zmianą siły konkretnego mięśnia ani miarą zaawansowania choroby.

## 🧮 Przykład wprowadzający (niepunktowany)

W fikcyjnej karcie zapisano trzy zaakceptowane wielkości jednego parametru: 50, 52 i 54 jednostki. Czwarty zapis 90 oznaczono jako technicznie odrzucony. Reguła szkoleniowa mówi, że rozstęp względny liczymy dzieląc różnicę największej i najmniejszej wartości zaakceptowanej przez największą wartość zaakceptowaną i mnożąc przez 100%.

Rozstęp wynosi 54 − 50 = 4 jednostki. Rozstęp względny wynosi 4/54 × 100% ≈ 7,41%. Zapis 90 pozostaje w dokumentacji jako odrzucony i nie staje się wynikiem serii. Mimo że liczby można uporządkować i obliczyć rozstęp, nie wypowiadamy się o jakości rzeczywistego badania: informacje o akceptowalności są założeniem modelu. Nie wybieramy wartości do raportu klinicznego; dydaktyczny wynik serii zostanie zdefiniowany osobno w kolejnym zadaniu.

## 🗺️ Diagram analizy papierowej

```mermaid
flowchart TD
    A["Fikcyjne raporty pomiarowe"] --> B["Ustal metodę oraz parametr i jednostkę"]
    B --> C["Oddziel zaakceptowane próby od pozostałych"]
    C --> D{"Czy są dane do obliczenia rozstępu?"}
    D -->|Tak| E["Policz według jawnej reguły modelowej"]
    D -->|Nie| F["Oznacz brak potrzebnych danych"]
    E --> G["Sprawdź wartość odniesienia i warunki"]
    F --> H["Zapisz ograniczenia"]
    G --> H
    H --> I["Przekaż wnioski do właściwego specjalisty"]
```

Alternatywa tekstowa: najpierw ustal rodzaj parametru i jednostkę, następnie wydziel zaakceptowane próby. Oblicz rozstęp wyłącznie wtedy, gdy wszystkie konieczne dane są dostępne. Zweryfikuj odniesienie i porównywalność, opisz ograniczenia oraz przekaż informację specjaliście. Model nie jest algorytmem kwalifikacji klinicznej ani reakcją na sytuację alarmową.

## 📝 Stacje oceniane

### A. Akceptowalność i rozstęp (3 pkt)

W karcie EDU-A zapisano pięć hipotetycznych wartości bezwzględnych MIP, wszystkie w tej samej fikcyjnej jednostce ciśnienia.

| Próba | Wartość | Status według karty |
|---|---:|---|
| A1 | 68 | zaakceptowana |
| A2 | 96 | technicznie odrzucona |
| A3 | 74 | zaakceptowana |
| A4 | 70 | zaakceptowana |
| A5 | 100 | nieoceniona |

Na potrzeby zadania przyjmujemy, że wynik liczbowy serii to największa zaakceptowana wartość, a rozstęp względny to różnica największej i najmniejszej zaakceptowanej wartości podzielona przez największą. Reguła umowna mówi, że rozstęp ma być mniejszy niż 9%. To próg dydaktyczny, nie medyczny.

1. Wskaż dokładny zestaw, z którego wykonasz obliczenia i wyjaśnij status pozostałych prób.
2. Oblicz rozstęp bezwzględny, rozstęp względny do dwóch miejsc po przecinku i wynik modelowy serii.
3. Oceń spełnienie reguły 9%. Wyjaśnij, dlaczego samo spełnienie reguły modelowej nie daje podstaw do rozpoznania stanu mięśni oddechowych.

### B. Zmiana odsetka bez zmiany pomiaru (3 pkt)

W dwóch fikcyjnych raportach zachowano ten sam rodzaj parametru i identyczny wynik surowy. Dokumenty wskazują różne równania odniesienia.

| Pole | Raport EDU-B1 | Raport EDU-B2 |
|---|---:|---:|
| Wynik surowy, jednostka modelowa | 72 | 72 |
| Wartość należna w odpowiednim modelu | 90 | 100 |
| Dolna granica odniesienia | 65 | 68 |
| Identyfikator równania | R1 | R2 |

1. Oblicz odsetek wartości należnej w obu raportach.
2. Podaj różnicę odsetków w punktach procentowych oraz zmianę surowego wyniku między raportami.
3. Sprawdź położenie wyniku wobec obu podanych granic i oceń zdanie „mięśnie osłabły o osiem procent”. Wskaż, jaką informację trzeba zachować obok odsetków.

### C. Nieporównywalne parametry i niepełny zapis (3 pkt)

| Pole | EDU-C1 | EDU-C2 | EDU-C3 |
|---|---|---|---|
| Metoda | MIP | MIP | SNIP |
| Parametr | wartość utrzymana | wartość szczytowa | nie podano rodzaju raportowanej wartości |
| Jednostka modelowa | j.u. | j.u. | j.u. |
| Wynik bezwzględny | 65 | 79 | 79 |
| Status jakości | zaakceptowane | zaakceptowane | brak informacji |

1. Czy różnica 14 jednostek między C1 i C2 dowodzi poprawy pomiędzy badaniami? Uzasadnij.
2. Czy identyczna liczba w C2 i C3 oznacza tożsamość dwóch pomiarów? Uzasadnij.
3. Przygotuj krótkie przekazanie do specjalisty, w którym nazwiesz każdą wartość, ograniczenie jakości C3 i przyczynę braku wiarygodnego porównania trendu.

Nie dopisuj brakującej techniki, uśrednienia, objętości początkowej ani rozpoznania medycznego.

### D. Pierwszeństwo bezpieczeństwa (3 pkt)

W scenariuszu papierowym EDU-D osoba zgłasza nagłą, bardzo nasilającą się duszność oraz nową dezorientację. Z wcześniejszej karty wynika, że zespół planował uzupełnienie jednego pomiaru. Kolega proponuje wykonanie go przed uruchomieniem właściwej pomocy.

1. Zakwalifikuj sytuację jako alarmową lub rutynową.
2. Napisz, jaka bezpieczna reakcja ma pierwszeństwo i którego numeru można użyć w Polsce przy nagłym zagrożeniu.
3. Ułóż zdanie dokumentacyjne, rozróżniając zgłoszone objawy od ustalonej przyczyny. Wyjaśnij, dlaczego dokończenie manewru nie ma pierwszeństwa. Nie proponuj procedur ani samodzielnych zmian leczenia.

## Ocena

Zadanie praktyczno-teoretyczne ma łącznie 12 punktów. Próg dydaktyczny wynosi 10/12 oraz 3/3 w stacji D. Oceniane są obliczenia, poprawne odróżnianie metod i warunków oraz bezpieczna komunikacja. Bank GIFT stanowi odrębny sprawdzian wiedzy, nie zastępuje indywidualnego uzasadnienia tych czterech odpowiedzi. Wynik nie stanowi potwierdzenia uprawnień klinicznych.

Po wykonaniu zadania sprawdź, czy w każdej odpowiedzi podałeś jednostkę, zakres raportu, warunki i ograniczenia, nie zamieniając braku zapisu w wynik ujemny.
