# 50.1 – Zadanie oceniane: los dokumentu a cykl życia zasobu wspomagającego

**Kurs czteroletni, semestr IV, moduł 50: zaopatrzenie ortopedyczne i technologie wspomagające.** Materiał oceniania, projekt do recenzji dydaktycznej, nie zaimportowano do Moodle.

## Cel

Uczestnik odróżnia ciągłość tożsamości zasobu od kontynuacji sprawy, zamknięcia zgłoszenia i zmiany formy ewidencji. Rozróżnia pojęcia naprawy, odnowienia i recyklingu na poziomie organizacyjnym, czyta fikcyjną historię dokumentacyjną oraz wykazuje, dlaczego samo zamknięcie sprawy nie potwierdza dostępności czy przydatności zasobu. Rozpoznaje odrębne liczniki: zgłoszenia, unikatowe obiekty i części materiałowe. Wszystkie przykłady to papierowe zestawy szkoleniowe, bez informacji o użytkownikach, zdrowiu, rzeczywistych urządzeniach, wymiarach lub instrukcjach technicznych. Nie wykonujemy żadnej naprawy, doboru, badania, użycia ani oceny bezpieczeństwa rzeczywistego sprzętu; tylko analizę dokumentacji modelowej. Nie stanowi ona certyfikacji, kwalifikowania do świadczeń ani porady prawnej.

## 📚 Przygotowanie teoretyczne

WHO i UNICEF w [Global report on assistive technology, 2022](https://www.who.int/health-topics/assistive-technology/9789240049178) ujmują technologie wspomagające w kontekście produktów, usług i ciągłości dostępu. Z perspektywy organizacji nie wystarczy samo przekazanie produktu; znaczenie ma również dostęp do wykwalifikowanego wsparcia i odpowiednich usług. [WHO Europe, 2 lipca 2026](https://www.who.int/europe/news/item/02-07-2026-who-releases-new-guidance-on-the-repair--refurbishment-and-recycling-of-assistive-technology) rozróżnia przywracanie funkcji uszkodzonego produktu, odnowienie używanego produktu w celu ponownego udostępnienia oraz odzysk materiałów z produktu wycofanego. Są to odrębne kategorie organizacyjne. Poniższe zadanie nie przedstawia metod realizacji któregokolwiek procesu. Potwierdzenie prawidłowego wykonania prac rzeczywistych pozostaje przy odpowiednich, kompetentnych podmiotach.

W modelu używamy papierowych zasobów identyfikowanych jako Z, dokumentów zgłoszeń jako S, a umownych pakietów materiału jako M. Nie ma żadnego rzeczywistego urządzenia. Model obejmuje trzy ścieżki R/O/C: R – powrót tego samego zasobu do poprzedniego przeznaczenia; O – odrębne udostępnienie używanego zasobu po odnowieniu; C – wycofanie zasobu i osobna ewidencja materiału. Kategoria U oznacza nieokreślony wynik. Szczególne znaczenie ma identyfikator zasobu, ponieważ dwa dokumenty S mogą odnosić się do jednego Z. Udokumentowane materiały M nie są same przez się nowymi zasobami Z. 

| Poziom | Co jest liczone? | Czego sam zapis nie przesądza? |
|---|---|---|
| Z – obiekt | unikatowa karta zasobu | liczby spraw ani ich rezultatu |
| S – sprawa | karta zdarzenia organizacyjnego | tożsamości odrębnego obiektu |
| M – materiał | odrębna papierowa jednostka modelu | liczby gotowych zasobów |
| P – potwierdzenie | określony status zapisanej sprawy | wszystkich innych stanów obiektu |

Obiekt może mieć historię zawierającą kilka kolejnych spraw. Jeżeli dokument S1 zamknięto, nie wynika stąd automatycznie, że zasób Z1 jest dostępny. Dodatkowo rodzaj rozstrzygnięcia nie jest rezultatem przeznaczenia przedmiotu dla konkretnej osoby. Przy analizie organizacyjnej rozdzielamy stan dokumentu od stanu obiektu i od danych o realnym wykorzystaniu. Żadna papierowa etykieta nie powinna zostać użyta do stwierdzenia technicznej sprawności urządzenia.

## Przykład rozwiązany

Fikcyjna biblioteka pomocy dydaktycznych ma trzy karty zasobów Z1, Z2, Z3. W rejestrze:
- S1 dotycząca Z1 została zamknięta z wpisem R, potwierdzającym powrót do poprzedniego przeznaczenia w modelu.
- S2 dotycząca Z1 została zamknięta później z wpisem U, bez informacji o rezultacie dla obiektu.
- S3 dotycząca Z2 zamknięto z wpisem O, a w osobnym polu brak informacji o wydaniu nowemu odbiorcy.
- S4 dotycząca Z3 zamknięto z wpisem C; od tej chwili Z3 jest wycofany w modelu, a do ewidencji wprowadzono M1 i M2.

Mamy cztery zamknięte sprawy, trzy unikatowe obiekty, dwa pakiety materiału. Nie mamy czterech zasobów gotowych do ponownego użycia. Z1 ma wcześniejszy status R, ale najnowsza sprawa dotycząca tego obiektu ma wynik U. Z2 ma zapis O, lecz nie potwierdzono ponownego wydania. Z3 jest wycofany na podstawie ustalonej reguły modelu; dwie jednostki materiału nie zwiększają liczby aktywnych obiektów. Prawidłowy raport rozdziela każdy licznik i przedstawia granice wiedzy. Nie zgłaszamy „zerowej dostępności” tam, gdzie brak pola dostępności. Nie mamy danych o rzeczywistym wykorzystaniu ani o zgodności z wymaganiami medycznymi.

[Autorski diagram](mapa_cyklu_zasobu.svg) przedstawia trzy możliwe losy papierowej karty Z wraz z osobną kartą potwierdzenia.

```mermaid
flowchart TD
 Z["Z: zasób modelowy"] --> S["S: zdarzenie ewidencyjne"]
 S --> R["R: kontynuacja przeznaczenia"]
 S --> O["O: osobny wpis odnowienia"]
 S --> C["C: wycofanie + M"]
 S --> U["U: wynik nieokreślony"]
 R --> P["P: oddzielne potwierdzenie statusu"]
 O --> P
 C --> P
 U --> P
```

Alternatywa: obiekt ma sprawę, która może mieć wynik R, O, C albo U; potwierdzenie dotyczące konkretnego statusu jest oddzielne. Materiał M nie jest automatycznie ponownie dostępnym obiektem.

## 📝 Instrukcja i stacje oceniane

Oddaj zapis rozwiązań sześciu stacji. W każdej wskaż wynik, ślad dokumentacyjny oraz jedno zdanie o ograniczeniu interpretacji. Wszystkie dane potrzebne do wykonania zadania są poniżej. Nie dodawaj prawdziwych danych, porad o sprzęcie, instrukcji technicznych ani wniosków o osobach. Możesz używać samych symboli i tekstu, nie trzeba odczytywać kolorów. Kryteria oceny podano w odrębnym kluczu. 

### A. Obiekty, sprawy i materiał

Modelowy rejestr zawiera następujące wpisy, uporządkowane w obrębie każdego obiektu według symbolu sprawy:

| Sprawa | Obiekt | Wynik | Potwierdzenie |
|---|---|---|---|
| S1 | Z1 | R | powrót modelowy |
| S2 | Z2 | O | odnowienie |
| S3 | Z3 | U | brak |
| S4 | Z1 | U | brak |
| S5 | Z4 | C | wycofanie; M1, M2 |
| S6 | Z5 | R | powrót modelowy |
| S7 | Z2 | O | odnowienie; wydanie niepodane |

Wszystkie sprawy oznaczono jako zamknięte administracyjnie. Sporządź listę pięciu obiektów z najnowszym wpisem wyniku; policz rodzaje wyników na poziomie siedmiu spraw i na poziomie pięciu obiektów. Wskaż, ile obiektów wycofano, a ile materiałów zapisano. Dlaczego dwie jednostki materiałowe M1 i M2 nie występują w liczniku obiektów? Nie utożsamiaj wyboru najnowszego wiersza z poznaniem wszystkich faktów. Dla Z1 zachowaj wcześniejsze R w historii. W raporcie nazwij, która informacja odnosi się do czynności dokumentacyjnej, a która do statusu obiektu w modelu.

### B. Odrębne potwierdzenia

Fikcyjny formularz T zawiera dwa pola: W – wypisano kartę udostępnienia, P – potwierdzono odbiór tej karty. Nie są to dane o korzystaniu z rzeczywistego sprzętu. Odczytano:
| Obiekt | W | P |
|---|---|---|
| Z1 | tak | brak danych |
| Z2 | tak | tak |
| Z3 | nie | nie |
| Z4 | brak danych | brak danych |
| Z5 | tak | nie |

Policz kartę potwierdzoną spośród wszystkich obiektów oraz spośród przypadków, w których P jest zapisane jako tak lub nie. Nie łącz wpisu „brak danych” z „nie”. Wypisz status każdego obiektu w języku opisowym: np. „wypisano kartę, odbiór nieokreślony”. Nie zgaduj, dlaczego ktoś nie odebrał karty ani czy zasób był w tym momencie potrzebny. Wyjaśnij różnicę między udokumentowaną wysyłką, odbiorem i opisem dostępności. Zaproponuj trzecią kolumnę tylko jako pole do ewidencji w modelu: status dostępności papierowej karty, bez danych osobowych. Czy jeśli to pole ustawiono na „tak”, oznacza to rzeczywisty udział w edukacji? Odpowiedz z uzasadnieniem.

### C. Niespójność w historii

W osobnym rejestrze Q zapisano, że Z8 został wycofany w chwili 3, z własnymi materiałami M3 i M4. Sprawa S8 ma wynik C. W chwili 4 wprowadzono sprawę S9 oznaczoną R z tym samym identyfikatorem Z8, lecz bez informacji o źródle zmiany. W chwili 5 wprowadzono nową kartę Z9 z informacją, że jej identyfikator jest odrębny. Nie ma wzmianki, że Z9 powstał z M3 czy M4.

Ustal, które twierdzenia można zapisać jako obserwacje, które są niespójne z regułą modelu, a które pozostają nieokreślone. Nie poprawiaj samodzielnie numeru Z8 ani nie przypisuj M3 i M4 do nowej karty. Zaproponuj opis problemu dla osoby prowadzącej rejestr fikcyjny, z trzema polami: niezgodność, potrzebne wyjaśnienie i zachowana historia. Jeżeli otrzymano pisemną korektę, że w S9 użyto błędnego identyfikatora i rzeczywiście chodziło o Z9, rozdziel historię oryginalnego zapisu od skorygowanej relacji. Oblicz liczbę odrębnych kart Z przed i po korekcie. Nie używaj tego modelu do decyzji o wycofywaniu rzeczywistych wyrobów czy technologiach.

### D. Materiały a obiekty

Archiwum dydaktyczne prowadzi kartę obiektu Z10, który wycofano w modelu; przekazano trzy jednostki M5, M6, M7 do osobnego koszyka. Drugi wycofany obiekt Z11 przekazuje jedną jednostkę M8. Osobny projekt Z12 utworzono z dwóch innych jednostek M9 i M10. Nie zakładamy, że wszystkie jednostki materiałowe są jednorodne. 

Policz obiekty wycofane, liczbę wydzielonych jednostek z wycofania, liczbę nowych kart Z oraz liczbę jednostek przypisanych wprost do ich utworzenia. Czy cztery odzyskane jednostki oznaczają cztery nowe obiekty? Czy można obliczyć współczynnik odzyskanej masy z podanych liczb? Uzasadnij nieobliczalność, bez wprowadzania danych o masie lub wymiarach. Zaproponuj dwa odrębne nagłówki podsumowania: jeden dla ewidencji zasobów, drugi dla ewidencji materiałów. Napisz, dlaczego licznik materiałów nie powinien być przeliczany automatycznie na dostępność produktu.

### E. Okres raportowania

W pierwszym okresie zapisano 4 zdarzenia R, 2 O, 1 C i 1 U. W drugim 1 R, 2 O, 2 C i 3 U. Zapis dotyczy zamkniętych administracyjnie spraw, nie unikatowych obiektów. Raport A stwierdza „w obu okresach zamknięto po osiem spraw”. Raport B stwierdza „oba okresy dały dokładnie taki sam rezultat dla zasobów”. Raport C opisuje rozkład wyników i podaje informację o U. 

Oblicz udział wyników R/O/C/U dla obu okresów oraz liczbę spraw o znanym wyniku. Oceń trzy raporty i wyjaśnij, dlaczego identyczna liczba zamkniętych spraw nie dowodzi identycznej struktury ich rozstrzygnięć. Wskaż też, że bez identyfikatorów Z nie można wyznaczyć liczby obiektów. Przy założeniu, że wszystkie R/O w danym okresie dotyczą jednego Z, liczba odrębnych obiektów R/O może być znacznie inna niż w przypadku, w którym każde zdarzenie dotyczy innego Z. Podaj obie skrajne możliwości liczby obiektów R/O w pierwszym i drugim okresie. Nie traktuj ich jako oszacowania rzeczywistej dostępności.

### F. Dane, interpretacja i cel

Zredaguj papierowy raport z rejestru A, przeznaczony dla fikcyjnego prowadzącego zajęcia. Raport musi zawierać co najmniej trzy oddzielne liczniki: zdarzenia, obiekty i materiał. Wskaż status Z1, Z2 i Z4 oraz ograniczenie przy interpretacji każdego z nich. Nie ujawniaj rzeczywistych danych osobowych. Zakończ raport zdaniem stwierdzającym, że model nie potwierdza sprawności ani przydatności rzeczywistego urządzenia. 

Następnie popraw cztery hasła: „zamknięte zawsze znaczy udostępnione”, „dwa pakiety materiału to dwa obiekty”, „wcześniejszy stan zawsze jest stanem bieżącym”, „brak pola odbioru to odmowa”. Przedstaw poprawione zdania z uzasadnieniem. Oceniamy umiejętność rozróżnienia kategorii i interpretowania danych w granicach ewidencji, nie kompetencje techniczne lub medyczne.

## H5P i źródła multimedia

[H5P: mapa cyklu zasobu](../../h5p/50_1_mapa_cyklu_zasobu.h5p) – cztery hotspoty R/O/C/U, cztery statyczne fazy i jednorazowa czterosekundowa animacja, dwa pytania formujące. Alternatywa tekstowa powyżej, brak potwierdzonego renderu Moodle.

- WHO, [Assistive technology: improving access through four steps](https://www.youtube.com/watch?v=e1TqInVnFFQ), 3.12.2019, EN, opis organizacji usług; liczby historyczne, nie używamy jako aktualnych.
- WHO, [Assistive technology and sensory functions (eyes and ears) free courses](https://www.youtube.com/watch?v=Kc8KH6LORxA), 16.01.2026, EN, opis zasobów szkoleniowych; nie wykonujemy przedstawianych czynności.
- WHO Europe, [Repair, refurbishment and recycling of assistive technology](https://www.who.int/europe/news/item/02-07-2026-who-releases-new-guidance-on-the-repair--refurbishment-and-recycling-of-assistive-technology), 2.07.2026, EN, komunikat instytucjonalny.
- [Gov.pl: wypożyczanie i przekazanie technologii wspomagających](https://www.gov.pl/web/gov/skorzystaj-z-wypozyczalni-technologii-wspomagajacych-dla-osob-z-niepelnosprawnoscia), PL, publiczna informacja organizacyjna; nie ustalamy kwalifikacji ani aktualnych uprawnień w tym zadaniu.

Sprawdzono publiczne opisy, nie oglądano nagrań. Licencje poszczególnych filmów i obrazów niepotwierdzone, tylko linki. Nie kopiowano treści ani chronionej muzyki. Własne grafiki są niezależnymi zasobami ćwiczenia. Materiał dydaktyczny do przeglądu przed formalnym zastosowaniem.
