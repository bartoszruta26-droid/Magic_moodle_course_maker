# 3.9. Praktyka formująca — czas aktywnej pracy i całego zadania

> Samodzielne ćwiczenie uzupełniające temat oceny wydolności funkcjonalnej. Wszelkie dane dotyczą fikcyjnej filmowej planszy z papierowymi znacznikami przemieszczającymi się po osi. Nie opisują ruchu, wysiłku, parametrów lub zachowania człowieka. Nie należy przeprowadzać próby, naśladować tempa, mierzyć czasu rzeczywistej osoby ani stosować liczb w kontekście klinicznym. Słowo „wydajność” odnosi się tu do relacji arytmetycznej między skończonym zadaniem a czasem umownego modelu. Żadna wartość nie stanowi progu diagnostycznego ani zalecenia.

## 🎯 Czemu służy ćwiczenie?

W ramach tematu 3.9 istotne jest rozumienie, co znaczy wynik czynności wykonywanej w określonym kontekście. Klasyfikacja WHO ICF [1] uwzględnia znaczenie kontekstu i środowiska funkcjonowania; nie redukuje go do jednej wartości liczbowej. Tutaj korzystamy tylko z ogólnej umiejętności interpretowania zakresu wyniku. Nie używamy kodów ICF do oceny ludzi, ani nie próbujemy odtwarzać żadnej próby klinicznej. W fizyce rozdziela się drogę i czas, używając prędkości średniej jako ilorazu przebytej drogi i upływu czasu [2]. My posługujemy się wyłącznie ilustracją papierową, która pokazuje, jak wynik zmienia się zależnie od przyjętej definicji czasu oraz od informacji o przerwach.

Uczysz się rozdzielać:
- unitarną pracę modelu (np. liczba kratek przebyta przez symbol) i całkowity czas istnienia zadania;
- czas, gdy symbol porusza się, i czas bez ruchu, ale wciąż w granicach opisywanego zadania;
- lokalne tempo w odcinku i tempo zagregowane dla różnych odcinków;
- czas zakończenia i czas oczekiwania na dostępność symbolicznej bramki;
- znany wynik części oraz brak danych w pozostałej części opisu.

W kartach czas ma fikcyjne jednostki „takt”. Takt nie jest sekundą, a kratka nie jest metrem. Liczby są wybrane dla przejrzystej arytmetyki. Nie definiujemy, co jest typowe, wydajne lub niewydajne biologicznie, ani jaki powinien być czas rzeczywistego zadania.

![Autorska infografika: oś modelowego zadania, aktywność i pauza](3_9_praktyka_czas_calkowity_i_aktywny.svg)

```mermaid
flowchart TD
A["Zadanie: początek i koniec"] --> B["T całkowity"]
A --> C["T aktywny"]
A --> D["S: wykonana praca na kartce"]
D --> E["S / T całkowity"]
B --> E
D --> F["S / T aktywny"]
C --> F
```

Alternatywa tekstowa: czas całkowity obejmuje całą obserwowaną ramę zadania. Czas aktywny oznacza sumę odcinków, w których zapisano ruch symbolu. Wykonana praca modelowa jest wspólnym licznikiem. Wyniki obliczone z dwoma mianownikami opisują inne wielkości. Prawo użycia którejś z nich wynika z pytania, nie z tego, która wartość jest większa.

## Przykład rozwiązany: plansza ze strzałką

Strzałka na kartce pojawia się na początku taktu 0. Od 0 do 3 przesuwa się o 6 kratek. Od 3 do 5 jest nieruchoma; od 5 do 9 przesuwa się o kolejne 8 kratek. Wszystkie odcinki są opisane i rozłączne poza wspólnymi końcami. Zapis „od 0 do 3” oznacza przedział długości 3, nie cztery oddzielne zdarzenia ruchu. 

| Odcinek | Długość czasu | Droga na planszy | Stan |
|---|---:|---:|---|
| 0–3 | 3 | 6 | ruch |
| 3–5 | 2 | 0 | znana pauza |
| 5–9 | 4 | 8 | ruch |
| suma | 9 | 14 | cała rama |

Całkowite tempo zadania wynosi 14/9 około 1,56 kratki na takt. Tempo w aktywnych przedziałach wynosi 14/7 = 2. Udział aktywnego czasu to 7/9, a udział pauzy 2/9. Odcinki ruchu mają identyczne tempa: 6/3 i 8/4. Różnica pomiędzy dwiema średnimi nie wskazuje błędu rachunkowego. Wynika z różnicy zakresu obserwacji. Pomnożenie tempa aktywnego (2) przez udział aktywnego czasu (7/9) odtwarza tempo całkowite. To ważne sprawdzenie spójności.

Nie znamy powodu pauzy. Może być elementem reguł ilustracji lub niezależnym stanem bramki. Z samej osi nie odczytujemy zdolności jakiejkolwiek osoby. Jeśli porównamy tę oś z inną i zobaczymy mniej pauz, możemy opisać różnicę w planszach; nie mamy danych pozwalających wnioskować o zdrowiu.

## 🧩 Sześć stacji papierowych

Przy każdej stacji przygotuj krótką tabelę odcinków z długością czasu, pracą w kratkach oraz informacją „ruch”, „znana pauza” albo „brak opisu”. Zapisz liczniki i mianowniki, zanim obliczysz ilorazy. Każde zadanie kończy się pytaniem, co rzeczywiście wynika z modelu. Nie licz na ciele, urządzeniu czy człowieku; wszystkie informacje są już podane, nie należy niczego mierzyć.

### Stacja A — dwa różne czasy na tej samej osi

Fikcyjna strzałka A1 pokonuje 8 kratek w taktach 0–4, zatrzymuje się w taktach 4–7, a następnie pokonuje 6 kratek w taktach 7–10. Druga plansza A2 pokazuje identyczny sumaryczny ruch w taktach 0–7, bez pauz. Żadna plansza nie opisuje przyczyny przerwy.

1. Oblicz całkowity czas, aktywny czas i sumę kratek dla obu.
2. Dla każdej planszy oblicz średnią dla obu rodzajów czasu i udział aktywnego czasu w całej ramie.
3. Porównaj wyniki. Czy jednakowe tempo aktywne gwarantuje jednakowe całkowite? 
4. Zapisz dwa zdania, które precyzyjnie rozróżnią obie plansze, bez nazywania którejś „zdrowszą” lub „wydolniejszą”. Wskaż jedną przyczynę, której nie jesteś w stanie ustalić na podstawie rysunku.

### Stacja B — dlaczego zwykła średnia odcinków zawodzi?

W planszy B pierwsza aktywna część trwa 2 takty i obejmuje 8 kratek. Druga trwa 6 taktów i obejmuje 12 kratek. Pauza pomiędzy nimi ma długość 2 taktów. Ktoś wyliczył średnią aktywną jako (4 + 2)/2 = 3. 

1. Odtwórz tempo każdego odcinka ruchu.
2. Oblicz prawidłowe tempo dla sumy odcinków aktywnych.
3. Oblicz tempo całego zadania. Porównaj wszystkie trzy liczby.
4. Przedstaw odcinki jako prostokąty o szerokości proporcjonalnej do czasu i wysokości wskazującej tempo. Jak pole prostokąta reprezentuje pokonane kratki? Wymyśl wariant dwóch odcinków o równych czasach, w którym średnia ich temp z równą wagą jest jednocześnie średnią połączonego okresu.

### Stacja C — nagroda za szybkie zakończenie czy wynik zadania?

Dwie papierowe strzałki C1, C2 kończą umowną pracę po przejściu 18 kratek. C1 ma 6 taktów aktywnej pracy, 2 takty znanej pauzy i 1 takt oczekiwania na otwarcie bramki przed rozpoczęciem ruchu. C2 ma 9 taktów aktywnej pracy i nie ma żadnych pauz. Obserwacja zaczyna się w obu przypadkach przed oczekiwaniem, a kończy z wykonaniem ostatniej kratki. Bramki są fikcyjną regułą ilustracji, nie urządzeniem wykorzystywanym przez człowieka.

1. Sporządź osobną tabelę czasów: aktywnego, pauzy, oczekiwania, całkowitego.
2. Oblicz tempo aktywne oraz tempo całej ramy.
3. Wyjaśnij, czemu jednakowy czas całego zadania nie oznacza jednakowego czasu ruchu.
4. Napisz, jak zmienią się wyniki, jeśli ktoś arbitrarnie rozpocznie opis C1 dopiero po otwarciu bramki. Czy poprawna jest bezpośrednia interpretacja różnicy, gdy zakresy czasowe zostały inaczej zdefiniowane?

### Stacja D — brak opisu między dwoma symbolami

W planszy D wskazano początek w takcie 0 i koniec w takcie 10. W taktach 0–3 znana jest droga 6 kratek, w taktach 3–6 brak zapisu drogi i ruchu, w taktach 6–10 znana droga 8 kratek. Nie ma całkowitego końcowego licznika drogi. Osoba przygotowująca tabelę chce wpisać zero w brakujące pole.

1. Oblicz sumę pracy w opisanych odcinkach i ich czas, nie przypisując kategorii do nieznanego odcinka.
2. Rozważ dwie możliwe hipotetyczne wersje: D1 z pauzą przez 3 takty, D2 z przejściem dodatkowych sześciu kratek przez 3 takty.
3. Oblicz tempa aktywne i całkowite dla obu wariantów. Dla samej dostępnej planszy napisz, które informacje pozostają nieustalone.
4. Zaproponuj graficzne oznaczenia odmiennych stanów: znanej pauzy i nieznanego odcinka. Wyjaśnij różnicę bez użycia jedynie koloru.

### Stacja E — niejednoznaczna historia przy stałej sumie

W planszy E zapis końcowy mówi tylko: 24 kratki, całkowity czas 12 taktów, aktywny czas 8 taktów. Nie wiemy, jak podzielono czas aktywności, ile było przerw, ani ile kratek przemieszczano w każdej części. Ktoś rekonstruuje jednolitą prędkość 3 we wszystkich aktywnych taktach.

1. Oblicz obie znane średnie oraz udział czasu aktywnego.
2. Zaproponuj dwie różne osie, które spełniają wszystkie trzy podane liczby. Każda ma zawierać co najmniej dwa odcinki ruchu.
3. W jednej z osi wprowadź różne średnie lokalne. Wykaż arytmetycznie zgodność z zapisem końcowym.
4. Napisz podsumowanie odróżniające obliczenie średniej od rekonstrukcji przebiegu. Uzasadnij, dlaczego jednolita prędkość w odcinkach ruchu jest wyłącznie dodatkowym założeniem.

### Stacja F — porównanie dwóch opisów bez zamiany pytania

Model F1 przedstawia 30 kratek i 10 taktów ruchu, w ramach całego zadania 15 taktów. Model F2 przedstawia 36 kratek, 12 taktów ruchu i 18 taktów całego zadania. Wszystkie odcinki są kompletne; nie podano jednak ich kolejności. Autor pisze: „F2 jest szybszy niż F1, bo uzyskano 36 kratek”. Drugi autor uważa, że przebiegi są identyczne, ponieważ średnie okazują się równe.

1. Oblicz średnie dla całego okresu i dla aktywności, a także udział aktywnego czasu.
2. Porównaj wszystkie cztery liczby: drogę, czas całkowity, aktywny czas i czas bez ruchu.
3. Wyjaśnij, które wielkości są równe, które różne, oraz jakie dodatkowe informacje potrzebne byłyby do opisania kolejności przerw.
4. Zredaguj ograniczony wniosek do papierowego katalogu, z nazwami użytych wielkości i zakresem. Nie oceniaj osób i nie uznawaj żadnego wyniku za punkt odniesienia dla zdrowia.

## 🔄 Materiały

[Klucz i samoocena](3_9_praktyka_czas_calkowity_i_aktywny_klucz.md) • [12 pytań samosprawdzenia](3_9_praktyka_czas_calkowity_i_aktywny_samosprawdzenie.md) • [Animowana mapa H5P](../h5p/3_9_praktyka_czas_calkowity_i_aktywny.h5p).

Pakiet zawiera cztery punkty, cztery fazy odsłaniania oraz trzy pytania z feedbackiem. Własne obrazy i animacja bez dźwięku przedstawiają wyłącznie oś umownych stanów, bez osób. Alternatywa tekstowa: w przykładzie odczytaj zakres 0–9, okresy ruchu 0–3 i 5–9, znaną pauzę 3–5 oraz ilorazy 14/9 i 14/7. H5P zweryfikowany statycznie, nie zaimportowano go ani nie sprawdzano renderowania w Moodle.

## Źródła i materiały uzupełniające

1. [WHO: International Classification of Functioning, Disability and Health](https://www.who.int/Standards/Classifications/International-Classification-of-Functioning-Disability-and-Health) — ogólna rola kontekstu funkcjonowania, EN. Nie wykorzystujemy tutaj narzędzi oceny, kodów ani instrukcji WHO.
2. [OpenStax: Speed and Velocity](https://openstax.org/books/physics/pages/2-2-speed-and-velocity) — odrębne wielkości matematyczne, EN.

| Publiczny materiał | Autor, data i język | Pytanie do pojęć |
|---|---|---|
| [Obliczanie prędkości przy danej drodze i czasie](https://www.youtube.com/watch?v=UwgYiQCJH_8) | Pi-stacja, PL, ok. 2018; informacja o atrybucji w opisie, nie pobierano | Co jest licznikiem, co mianownikiem? |
| [Calculating the Speed of Real Objects](https://www.youtube.com/watch?v=YvVX5ijP29Y) | GCSE Physics, EN, ok. 2019; autor i region poza nazwą kanału niepotwierdzone | Czym różnią się obie wielkości? |
| [Microscopic characteristics of traffic](https://www.youtube.com/watch?v=s1KovbexGIY) | David Llopis Castelló, UPV, Hiszpania, 14.01.2021, EN | Czym różni się przedział czasu od odstępu przestrzennego? |

Metadane i opisy sprawdzono 26.12.2026, nie pełne odtworzenie i nie wszystkie licencje. Nie kopiujemy oryginalnych grafik, filmów, muzyki ani napisów. Materiały są uzupełnieniem pojęciowym, nie instrukcją wykonywania doświadczeń na osobach. Autorska grafika i ćwiczenia wymagają przeglądu merytorycznego przed wykorzystaniem szkoleniowym.
