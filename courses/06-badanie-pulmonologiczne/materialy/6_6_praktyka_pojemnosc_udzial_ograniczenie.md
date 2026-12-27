# 6.6 – Pracownia formująca: dostępna pojemność, zrealizowany udział i ograniczenie wspólne

📚 Kurs badania pulmonologicznego, moduł 6, temat 6.6. Materiał dodatkowy, nieoceniany, do samodzielnej pracy: 155 minut, w tym 115 minut ćwiczeń. Ćwiczymy rozumienie różnicy pomiędzy ilością całkowitą, dostępną pojemnością i udziałem poszczególnych części w fikcyjnym rozdziale druków. Jest to wyłącznie papierowy model katalogu wystawy. Nie jest modelem narządu, układu krążenia, zatorowości, obrazowania, fizjologicznych przepływów ani leczenia. Liczby nie są parametrami klinicznymi. Nie wykonujemy badań, nie używamy urządzeń, nie wyciągamy wniosków o osobach.

## Cel dydaktyczny

W temacie 6.6 pojawia się konieczność rozumienia, że lokalne ograniczenie i wynik całego układu to dwie różne wielkości. Ten warsztat nie omawia choroby, lecz przygotowuje do krytycznego czytania schematów: kiedy znana pojemność zbioru nie oznacza jego wykorzystania, kiedy zmniejszenie jednej części nie ma jednoznacznego wpływu na sumę, a kiedy udział względny może rosnąć mimo zmniejszenia ilości. Odróżniamy również osobne ograniczenia dwóch kategorii od ograniczenia wspólnego. To kompetencja w analizie relacji ilościowych, bez stosowania jej do interpretacji klinicznej.

Po zakończeniu uczestnik potrafi:
- rozróżnić dostępną pojemność, liczbę zgłoszeń i rzeczywistą liczbę przyjętych elementów;
- obliczyć udział części w sumie i wykorzystanie jej własnej pojemności, wskazując właściwy mianownik;
- odróżnić sumę pojemności rozłącznych od wspólnego ograniczenia całej kolekcji;
- opisać alternatywne rozwiązania z tym samym wynikiem sumarycznym, ale różnym rozkładem;
- wskazać informację potrzebną do jednoznacznego odtworzenia rozdziału przy brakujących danych;
- przedstawić warunki fikcyjnego modelu oddzielnie od zaobserwowanego stanu i wniosków.

## 🧩 Teoria: cztery warstwy papierowej pojemności

Wyobraź sobie katalog wystawy z dwiema osobnymi szufladami A i B. W zadaniach nie ma rzeczywistych przepływów: każda szuflada jest tylko wierszem tabeli, a każdy druk umownym znacznikiem. Symbol P jest liczbą miejsc określoną w regulaminie, Z oznacza liczbę zgłoszonych druków, R liczbę druków, które zapisano jako przyjęte. W najprostszym zadaniu R nie przekracza ani P, ani Z. Jeżeli szuflada posiada dziesięć miejsc i zgłoszono osiem druków, samo to nie dowodzi, że przyjęto osiem. Można je przyjąć wszystkie, ale rzeczywisty zapis musi to potwierdzić. Górna granica nie jest obserwacją.

Pojemności dwóch rozłącznych szuflad dają sumę, jeżeli każda może wykorzystać całą własną pojemność niezależnie od drugiej i nie istnieje jeszcze inne ograniczenie. Jednak w zadaniu może być wspólny limit C: maksymalna liczba wszystkich druków, które razem można ująć w katalogu. Jest to fikcyjna reguła wystawy. Jeżeli A ma osiem miejsc, B sześć, a wspólna pojemność wynosi dziesięć, razem da się przyjąć co najwyżej dziesięć druków, nawet gdy suma miejsc lokalnych jest czternaście. Ograniczenia lokalne nadal obowiązują: nie można przyjąć jedenastu w A, jeśli A posiada osiem miejsc. Warunek wspólny nie zastępuje indywidualnych.

Warto odróżnić dwa ułamki. Udział A w sumie przyjętych druków to RA podzielone przez RA+RB. Wykorzystanie A to RA podzielone przez PA. Pierwszy ułamek odpowiada na pytanie o strukturę kolekcji, drugi o wykorzystanie przypisanego miejsca. Mogą mieć różne wartości, nawet gdy licznik jest taki sam. Gdy suma przyjętych druków wynosi zero, udział w tej sumie jest nieokreślony, nie zero procent. Jeżeli szuflada ma zero miejsc, wykorzystania jej pojemności również nie obliczamy przez dzielenie przez zero. Zapisy „nie dotyczy” i „nieokreślone” wymagają podania przyczyny. 

Zmiana udziału nie musi wskazywać tego samego kierunku co zmiana liczby. A przyjmowała sześć druków, później pięć, natomiast B przyjmowała sześć, później dwa. Udział A wzrósł z połowy do pięciu siódmych, chociaż liczba A spadła. Jest to możliwe, ponieważ całkowita liczba zmniejszyła się silniej. Opis powinien zatem zawierać obie wielkości, aby nie sugerować poprawy czegoś, czego liczbowo nie odnotowano. Nie stosujemy tutaj słów „poprawa” i „pogorszenie” w znaczeniu medycznym ani oceny osoby.

Jeżeli z góry narzucono konkretną liczbę całkowitą przyjętych druków, czasem można wyznaczyć przedział możliwej liczby A, używając oddzielnych ograniczeń A i B. Gdy suma to osiem, A może przyjąć co najwyżej sześć, a B co najwyżej pięć, A musi wynosić przynajmniej trzy, ponieważ w przeciwnym razie B musiałaby przekroczyć własną granicę. Dopuszczalne liczby A od trzech do sześciu odpowiadają parom (3,5), (4,4), (5,3), (6,2). To zbiór możliwości, nie rozstrzygnięcie o faktycznym rozdziale. Jeżeli dopisano, że A przyjęła pięć, dopiero wtedy znamy parę (5,3). Metoda wnioskowania zawsze zależy od jawnych warunków modelu.

![Cztery warstwy: miejsca, zgłoszenia, przyjęcie i udział](../assets/6_6_praktyka_pojemnosc_udzial_ograniczenie.svg)

*Rysunek 1. Autorska infografika statyczna. Prostokąty oznaczają fikcyjne wiersze katalogu, nie anatomię.*

```mermaid
flowchart TD
P[Pojemność P] --> L[Granica lokalna]
Z[Zgłoszenia Z] --> L
L --> R[Rzeczywiście przyjęte R]
C[Ograniczenie wspólne C] --> R
R --> U[Dwa mianowniki: suma i pojemność]
```

Alternatywa tekstowa: pojemność i zgłoszenia ograniczają liczbę przyjętych elementów w swojej kategorii. Ograniczenie wspólne może dodatkowo ograniczać ich sumę. Dopiero rzeczywisty zapis przyjęcia pozwala obliczyć udział w sumie i wykorzystanie pojemności.

## Rozwiązany przykład

| Stan | P A | P B | Z A | Z B | R A | R B | C |
|---|---:|---:|---:|---:|---:|---:|---:|
| W1 | 8 | 6 | 7 | 5 | 6 | 4 | 10 |
| W2 | 4 | 6 | 7 | 5 | 4 | 5 | 10 |

W W1 lokalne granice wynikające z P i Z to siedem i pięć. Suma tych granic wynosi dwanaście, lecz wspólne C ogranicza ją do dziesięciu. Wpisy R wynoszą razem dziesięć i są zgodne z każdą granicą. Udział A w sumie to 6/10, wykorzystanie A to 6/8. B ma udział 4/10 i wykorzystanie 4/6. Udziały w sumie dodają się do jedności, natomiast wykorzystania lokalne nie muszą. 

W W2 A zmniejszono pojemność z ośmiu do czterech. Lokalne granice wynoszą cztery i pięć, więc wspólna suma możliwa do przyjęcia ma górną granicę dziewięć, mimo niezmiennego C równego dziesięć. Wpisy R wynoszą razem dziewięć. Udział A jest równy 4/9, zaś wykorzystanie A 4/4. Zatem A ma wykorzystanie stuprocentowe, ale większe wykorzystanie własnej pojemności nie oznacza większej liczby przyjętych druków ani większego udziału w sumie. B przyjęła pięć zamiast czterech, a jej udział wzrósł. Całość zmniejszyła się o jeden. 

Warto także rozpoznać, że różnica jednego druku między sumami nie jest tym samym co zmiana liczby A o dwa. Pozostałe warunki modelu pozwoliły B przyjąć jeden druk więcej, co częściowo wyrównało zmianę sumy. Nie opisujemy tego jako automatycznego mechanizmu: w innym fikcyjnym stanie B mogłaby mieć za mało zgłoszeń albo wspólne ograniczenie mogłoby być inne. Wynik wynika z wpisanych danych.

## ✍️ Stacja 1. Trzy liczby, dwa ułamki (20 minut)

| Kategoria | P | Z | R |
|---|---:|---:|---:|
| K | 12 | 9 | 8 |
| L | 8 | 12 | 6 |

Wypisz osobno pojemność, zgłoszenia i przyjęcie dla każdej kategorii. Sprawdź zgodność każdego R z P i Z. Wyznacz sumę przyjętych oraz liczbę nieprzyjętych spośród zgłoszonych w obu kategoriach. Oblicz udział K w sumie R i wykorzystanie K. Powtórz dla L. Jeśli zależy ci na czytelności, zapisz ułamki zwykłe zamiast przybliżonych wartości procentowych.

Wykonaj następnie dwa zdania: jedno odpowiada na pytanie, jaki udział w kolekcji ma K; drugie odpowiada, jaka część miejsc K została wykorzystana. Nie zamieniaj mianowników. Porównaj swoje zdania z twierdzeniem „K przyjęła najwięcej, więc wypełniła większą część swoich miejsc niż L”. Czy wynika ono z tabeli? Podaj konkretną parę ułamków. W rozszerzeniu zmień tylko R kategorii L na siedem. Oblicz oba wskaźniki ponownie. Zaznacz, że zmiana wpisu L wpływa na udział K w całej kolekcji, chociaż własne wykorzystanie K nie zmienia się. Nie przeliczaj pojemności K, jeśli regulamin jej nie zmienił.

## Stacja 2. Granice lokalne i wspólne (25 minut)

| Karta | P A | P B | Z A | Z B | C |
|---|---:|---:|---:|---:|---:|
| X1 | 9 | 7 | 8 | 4 | 10 |
| X2 | 9 | 7 | 3 | 4 | 10 |
| X3 | 4 | 7 | 8 | 4 | 10 |
| X4 | 4 | 7 | 8 | 8 | 10 |

Dla każdej karty oblicz dwie lokalne granice i górną granicę sumy. Nie wpisuj obliczonej wartości jako faktycznego R. Wyjaśnij różnicę między X1 i X2: pojemności i C są identyczne, lecz zgłoszenia nie. Wyjaśnij również różnicę pomiędzy X3 i X4. Pokaż, że wspólny limit może pozostawać ten sam, podczas gdy możliwa suma zmienia się z powodu lokalnych warunków.

Dla X1 znajdź dwie różne pary przyjętych liczb, które osiągają górną granicę sumy. Następnie zaproponuj parę, która jest zgodna z każdą granicą, lecz jej nie osiąga. To ćwiczenie oddziela warunek wykonalności od reguły maksymalizacji. W naszych zadaniach nie ma zasady, że wystawa musi przyjąć jak najwięcej druków. Jeśli znajdziesz wykonalną parę o mniejszej sumie, nie nazywaj jej błędną tylko z powodu niewykorzystania wszystkich miejsc. Błędem jest dopiero sprzeczność z konkretnym warunkiem karty.

W dodatkowym wierszu wyobraź sobie zmianę C w X4 z dziesięciu na jedenaście. Ustal, czy granica łączna zmienia się i dlaczego. Nie przypisuj efektu kategorii A lub B, jeżeli nie dano reguły rozdziału.

## Stacja 3. Ten sam wynik, różne rozdziały (25 minut)

Regulamin Y mówi, że A może przyjąć co najwyżej siedem, B co najwyżej sześć. Zapisano sumę dziewięć. Wypisz wszystkie możliwe pary liczb całkowitych nieujemnych. Zapisz wzór słowny: liczba w B uzupełnia liczbę w A do dziewięciu, ale nie może przekroczyć sześciu. Następnie ustal najmniejszy i największy możliwy udział A w sumie.

Na drugiej karcie dodano warunek „A przyjęła przynajmniej pięć”. Skreśl jedynie pary sprzeczne z tym warunkiem. Czy pozostała jedna para? Czy można przyjąć średnią możliwych wartości A jako wynik rzeczywisty? Uzasadnij odpowiedź. Na trzeciej karcie wpisano faktyczną liczbę B równą cztery. Znajdź wynik A i sprawdź warunki wszystkich trzech kart. Zaznacz, że dodatkowa informacja pozwala ustalić wynik tylko wtedy, gdy jest zgodna z pozostałymi warunkami.

Rozważ osobną kartę, w której suma to czternaście przy tych samych lokalnych granicach. Czy da się zbudować jakąkolwiek parę? Nie próbuj zaokrąglać wyniku do najbardziej prawdopodobnej wartości lub zmieniać regulaminu. Opisz sprzeczność i podaj, czego należałoby dowiedzieć się z archiwum, aby ją rozstrzygnąć. Wynik sprzeczny z ograniczeniami jest informacją o niespójności modelu, a nie podstawą do arbitralnej korekty oryginalnego zapisu.

## Stacja 4. Wzrost udziału przy spadku liczby (20 minut)

| Wersja | R A | R B | P A | P B |
|---|---:|---:|---:|---:|
| V1 | 9 | 6 | 12 | 10 |
| V2 | 8 | 2 | 10 | 8 |
| V3 | 4 | 1 | 5 | 3 |

Wyznacz sumy R, udziały A i wykorzystania A w tych trzech wersjach. Wskaż przedziały wersji, w których liczba A maleje, a jej udział rośnie lub pozostaje taki sam. Ustal, czy wykorzystanie rośnie, maleje czy pozostaje takie samo. W rozwiązaniu nie mieszaj udziału i wykorzystania. Na koniec opisz w jednym zdaniu, która wersja ma największą liczbę A, a w drugim, która ma największy udział A. Jeśli dwie wersje mają taki sam udział, napisz to jawnie.

Przygotuj podpis pod hipotetyczną infografiką, na której widnieją jedynie 60%, 80% i 80%. Wspomnij, że procenty oznaczają udział w różnych liczbach całkowitych. Dopisz te liczby do podpisu. Oceń twierdzenie „Wystawa zwiększyła liczbę druków A, bo udział wzrósł”. Zapisz kontrprzykład z tabeli. Dodatkowe pytanie: jak zmieniłby się udział B w każdej wersji? Czy wykorzystanie B jest po prostu dopełnieniem wykorzystania A do jedności? Wyjaśnij różnicę mianowników.

## Stacja 5. Brakujące dane i korekta wersji (25 minut)

| Wersja | P A | P B | Z A | Z B | R A | R B | Suma R | C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 | 6 | 8 | 5 | 7 | ? | ? | 8 | 10 |
| M2 | 6 | 8 | 5 | 7 | 4 | ? | 8 | 10 |
| M3 | 6 | 8 | 5 | 7 | 4 | 5 | 8 | 10 |

Dla M1 oblicz lokalne granice i wypisz możliwe pary. Dla każdej pary sprawdź sumę, a następnie oblicz wykorzystanie A i udział A. Zapisz zakres możliwego udziału, nie jeden odgadnięty wynik. Dla M2 oblicz brakującą wartość B. Wyjaśnij, dlaczego M2 może rozstrzygnąć wcześniejszą niejednoznaczność. Dla M3 sprawdź wszystkie warunki, w tym podaną sumę. Wskaż, czy M3 jest zgodna z lokalnymi ograniczeniami i C, a jednocześnie czy jest zgodna z zapisanym polem sumy. Osobny konflikt nie musi unieważniać każdego pola.

Przygotuj tabelę rozbieżności: wpis, sprawdzony warunek, wynik sprawdzenia, status „wymaga wyjaśnienia”. W żadnym miejscu nie zastępuj nieznanego pola liczbą przypadkową. Na zakończenie przedstaw dwie możliwe poprawki M3, każdą wyraźnie oznaczoną jako hipotetyczna i niezatwierdzona. Pierwsza zachowuje deklarowaną sumę oraz R A, druga zachowuje oba wpisy R. Dopisz, czego należy dowiedzieć się z fikcyjnego archiwum, by wybrać właściwą. Nie traktuj wersji hipotetycznej jako potwierdzonego zdarzenia.

## Materiały i samosprawdzenie

[Odrębny klucz i rubryka samooceny](6_6_praktyka_pojemnosc_udzial_ograniczenie_klucz.md), [12 pytań GIFT z feedbackiem](6_6_praktyka_pojemnosc_udzial_ograniczenie.gift), [interaktywna pracownia H5P](../h5p/6_6_praktyka_cztery_warstwy_pojemnosci.h5p) — cztery pola, cztery fazy przewijania, opcjonalny niemy GIF i trzy pytania; tekstowa alternatywa w zadaniach oraz H5P. Nie ma progu zaliczenia. Pakiet sprawdzony statycznie, nie importowany do Moodle.

Źródła pojęciowe z zarządzania procesami, wyłącznie dla analogii papierowej: [OpenStax Managerial Accounting, 10.6 – Resources Are Constrained](https://openstax.org/books/principles-managerial-accounting/pages/10-6-evaluate-and-determine-how-to-make-decisions-when-resources-are-constrained), EN; [Universidad Continental, Procesos de Manufactura, 2025 – hoja calendario](https://repositorio.continental.edu.pe/bitstream/20.500.12394/8604/37/HC_ASUC01478_Procesos_de_Manufactura_2025.pdf), ES. Nie przenosimy metod przemysłowych na fizjologię czy leczenie.

Publiczne multimedia, wyłącznie linki, metadane sprawdzono 27.12.2026, nagrań nie odtwarzano, prawa ponownego użycia niepotwierdzone:
- [UPV – cuello de botella en la producción](https://www.upv.es/visor/media/7c6edf70-12cf-11e6-858c-8d4aff1d64c7/v), Universidad Politécnica de Valencia, Hiszpania, ES, data niepotwierdzona.
- [Capacity, Bottlenecks & Utilization Explained](https://www.youtube.com/watch?v=mVWyNLnImCo), Brent Bolton, Operations & Supply Chain Management University, EN, publikacja 23.06.2023, region niepotwierdzony.
- [Capacity Planning – DSC 2370](https://www.youtube.com/watch?v=fx7TMuOWg2Y), Charith Dhanesh, SL Academic Help, Sri Lanka, publikacja 11.05.2025, opis EN, język nagrania niepotwierdzony.
- [Teoría de las Restricciones en 5 minutos](https://www.dailymotion.com/video/x9nn0dq), Natalia Pérez, Marris Consulting, ES, ok. 2025; prezentacja słownictwa procesów. Region nagrania niepotwierdzony.
