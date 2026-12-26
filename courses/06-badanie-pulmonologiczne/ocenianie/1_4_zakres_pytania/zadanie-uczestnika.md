# 1.4 — Zaliczenie: zakres pytania i pokrycie informacji

**Kurs „Badanie pulmonologiczne pacjenta”, moduł 1.4, materiał do recenzji dydaktycznej i klinicznej.** Uzupełniające zadanie oceniane związane z [rozdziałem 1.4](../../1_4_cele_zakres_i_zasady_badania_pulmonologicznego.md). Sprawdzamy umiejętność rozróżnienia celu, zakresu i granic informacji. Wszystkie rekordy są wymyślonymi kartami papierowymi. Nie zawierają wyników badań, parametrów fizjologicznych, danych osobowych, objawów ani sytuacji rzeczywistych pacjentów. Nie wybieramy badania, nie dokonujemy kwalifikacji, diagnozy ani oceny pilności, nie określamy leczenia i nie wykonujemy żadnych procedur.

## 🎯 Oczekiwane efekty

Po ukończeniu pracy słuchacz rozpoznaje różnicę między zakresem zadanego pytania, zakresem dostępnego opisu i zakresem potwierdzonej odpowiedzi. Umie przypisać abstrakcyjny fragment raportu do identyfikatora pytania oraz odróżnić kilka kopii jednego dokumentu od kilku niezależnie udokumentowanych odpowiedzi. Zapisuje niepewność bez domyślania się wyniku. Potrafi wyjaśnić, że kompletność dokumentacji w modelu nie jest potwierdzeniem trafności rozpoznania ani formalnego uprawnienia do wykonania badania.

**Czas orientacyjny:** 65–85 minut. Do wykonania wystarczą tekstowe tabele. Praca indywidualna, papierowa lub w prostym edytorze. Oddaj pięć kart A–E; każda po 4 pkt, razem 20. Nie wpisuj historii realnych osób. Bank pytań GIFT służy powtórzeniu, nie zwiększa automatycznie wyniku.

## 1. Cztery odrębne pola i przykład rozwiązany

Rozdział 1.4 dotyczy celów i zasad uzasadniania badania. W dodatku ocenianym interesuje nas jedynie logiczny aspekt dopasowania informacji do pytania. W standardzie dokumentacyjnym HL7 FHIR R5 dokumenty ServiceRequest i DiagnosticReport posiadają różne funkcje, a DiagnosticReport może wskazywać powiązanie z żądaniem i wynikami. Nie oznacza to, że każdy dokument musi odpowiadać na każde zadane pytanie. Nie implementujemy standardu i nie korzystamy z rzeczywistych zasobów FHIR. Inspirujemy się rozróżnieniem typów dokumentów do stworzenia prostej gry o dopasowaniu etykiet. Poniższe oznaczenia, reguły i dane nie są kodami medycznymi ani definicjami standardu.

| Symbol | Pole | Pytanie do gry |
|---|---|---|
| P | Pytanie | Jaki jest identyfikator i umownie potrzebny zakres? |
| R | Raport | Jakie składowe podano i do którego pytania je przypisano? |
| Z | Zakres | Czy składowe są zgodne z zakresem P i właściwą wersją? |
| W | Wniosek | Czy odpowiedź jest kompletna, częściowa, nieprzypisana albo brak danych? |

![Mapa P/R/Z/W – pytanie, raport, zakres i wniosek](mapa_zakresu.svg)

*Diagram 1. Oryginalny schemat dydaktyczny.* Alternatywa: najpierw ustal pytanie, potem odczytaj raport, sprawdź tożsamość przypisania i zakres, a następnie ogranicz opis statusu do rzeczywiście dostępnych danych.

**Mały przykład rozwiązany.** W grze pytanie P0 wymaga żetonów A i B. Raport R0 zawiera tylko A, a raport R1 zawiera C. Oba raporty są obecne, ale ten drugi nie spełnia zakresu P0. Jeżeli R0 jest powiązany z P0, można potwierdzić część wymaganego zbioru. Brak żetonu B oznacza niepełność odpowiedzi. Nie wiemy, czy po uzyskaniu B odpowiedź byłaby kompletna, dopóki nie zweryfikujemy przypisania i wersji. Żetony A, B i C nie reprezentują żadnych parametrów medycznych. Oznaczenie „częściowa” dotyczy wyłącznie ilości potrzebnych elementów papierowego modelu.

## 2. Zestaw danych fikcyjnych

Na potrzeby ćwiczenia sześć pytających kart P1–P6 dotyczy neutralnego szkolnego archiwum abstrakcyjnych modeli graficznych związanych z tematyką układu oddechowego. Nie ma właściwego ani niewłaściwego wyniku zdrowotnego.

| Pytanie | Wymagane etykiety | Wersja zakresu |
|---|---|---|
| P1 | A, B | V1 |
| P2 | A, C | V1 |
| P3 | B, C | V1 |
| P4 | A, B, D | V2 |
| P5 | C, D | V2 |
| P6 | A, D | V2 |

W modelu raport można powiązać z pytaniem wyłącznie wtedy, kiedy wskazuje tę samą tożsamość pytania i zgodną wersję zakresu. Nie wolno domyślnie przypisywać raportu na podstawie podobnego tytułu lub liczby żetonów. W przypadku zgodnego przypisania uznaje się tylko wymagane etykiety, natomiast dodatkowe etykiety nie zwiększają liczby pokrytych pól. Raport bez przypisania pozostaje otwarty. Każda etykieta liczy się w obrębie danego pytania tylko raz. Własności te są regułami gry, nie sposobem interpretowania badań pulmonologicznych.

## 3. 📝 Zadanie A — przypisanie raportu do pytania (4 pkt)

Uzupełnij ostatnią kolumnę. Przyjmij, że wszystkie zapisane etykiety są dostępne do odczytu. Nie ustalaj żadnego związku między nimi a objawami czy prawdziwymi badaniami.

| Raport | Odwołanie do pytania | Wersja | Etykiety obecne | Status pokrycia zakresu |
|---|---|---|---|---|
| R1 | P1 | V1 | A, B | … |
| R2 | P2 | V1 | A, B | … |
| R3 | P3 | V1 | B, C, D | … |
| R4 | P4 | V1 | A, B, D | … |
| R5 | P5 | V2 | D | … |
| R6 | brak | V2 | A, D | … |

Wskaż, które raporty mają zgodne przypisanie. Powiedz, jak należy opisać R4, chociaż zawiera trzy oczekiwane symbole, oraz R6, chociaż zawiera oba symbole potrzebne P6. Rozróżnij pełne pokrycie, częściowe pokrycie, niezgodną wersję i nieustalone przypisanie. Nie używaj określenia „ujemny” wobec braku zakresu. Oblicz liczbę pytań w pełni pokrytych spośród wszystkich sześciu i liczbę raportów, które można w ogóle porównywać w tym modelu.

## 4. Zadanie B — pola i całe odpowiedzi (4 pkt)

Zespół sporządził dwie tabele zbiorcze. Wszystkie etykiety błędnie przypisanych raportów pominięto w obliczeniu pokrycia. Uczestnik ma samodzielnie obliczyć różnicę między liczbą pokrytych wymaganych pól a liczbą kompletnych odpowiedzi.

| Pytanie | Wymagane | Potwierdzone V1 | Potwierdzone V2 |
|---|---|---|---|
| P1 | A,B | A,B | A,B |
| P2 | A,C | A | A,C |
| P3 | B,C | B,C | B,C |
| P4 | A,B,D | brak | A,B |
| P5 | C,D | D | D |
| P6 | A,D | brak | A,D |

Najpierw oblicz liczbę pól wymaganych w całym zestawie, pamiętając, że P4 wymaga trzech, a inne po dwa. Następnie dla każdej wersji oblicz liczbę pokrytych pól oraz liczbę kompletnych odpowiedzi. Podaj oba udziały z właściwymi mianownikami. Czy pojawienie się dwóch potwierdzonych etykiet w P4 wystarczy do uznania kompletu? Co pozostaje niepokryte w P5? Dlaczego pokrycie pytania w modelu nie jest dowodem trafnej odpowiedzi klinicznej?

## 5. Zadanie C — kopie, źródła i rozłączność (4 pkt)

Archiwum szkolne zawiera kilka kopii raportów. Sześć rekordów eksportowych ma stałe identyfikatory źródłowe. Kopia R1a nie jest niezależnym źródłem od R1, a dodatkowy plik PDF zawierający te same treści również nie jest samodzielną odpowiedzią. W grze porównujemy wyłącznie identyfikatory raportów i pytania.

| Eksport | Źródłowy raport | Powiązane pytanie | Etykiety |
|---|---|---|---|
| E1 | R1 | P1 | A,B |
| E2 | R1 | P1 | A,B |
| E3 | R2 | P2 | A |
| E4 | R7 | P2 | C |
| E5 | R7 | P2 | C |
| E6 | R8 | P3 | B |

Oblicz liczbę kopii/eksportów, odrębnych raportów i różnych powiązanych pytań. Wymień, które raporty w modelu mogą razem pokryć P2, przy założeniu zgodności ich wersji i jawnego przypisania podanego przez prowadzącego. Czy liczba sześciu plików oznacza sześć gotowych odpowiedzi? Wyjaśnij dlaczego składowej B nie wolno przenosić z P3 do P2. Jeżeli zgodność wersji R2 i R7 nie została potwierdzona, zapisz, jak zmienia się możliwy wniosek. Nie dokonuj wnioskowania o osobie, tylko o dokumentach.

## 6. Zadanie D — identyczny odsetek, inny zbiór (4 pkt)

Prowadzący otrzymał dwie wersje raportu zbiorczego po zmianie zakresu. W tabeli P oznacza komplet potwierdzonego zakresu w grze, N – brak kompletu. Pytanie P4 zostało uzupełnione w nowej wersji, ale inne może utracić wcześniejsze potwierdzenie.

| Pytanie | V3 | V4 |
|---|---|---|
| P1 | P | P |
| P2 | P | N |
| P3 | N | N |
| P4 | N | P |
| P5 | P | P |
| P6 | N | N |

Wyznacz zbiory kompletnych odpowiedzi dla obu wersji, część wspólną, utracony status i uzyskany status. Podaj liczbę zmienionych przypadków. Czy identyczny odsetek pozwala powiedzieć, że każdy fragment jest w tym samym stanie? Jeżeli przyczyna utraty potwierdzenia nie jest podana, jak ją opiszesz bez wymyślania brakującej informacji? Nie przypisuj wniosku dotyczącego pogorszenia lub poprawy zdrowia.

## 7. Zadanie E — neutralne przekazanie pytania (4 pkt)

Zespół chce zapisać „sześć raportów oznacza kompletną ocenę wszystkich sześciu pytań”. Wykorzystaj dane z A i popraw nagłówek. W komunikacie rozdziel: liczbę obecnych raportów, liczbę raportów ze zgodnym przypisaniem i liczbę pytań, których wymagany zakres został pokryty w pełni. Wskaż dwa odrębne rodzaje otwartych problemów (niezgodność wersji oraz brak przypisania), sformułuj dwa neutralne pytania do prowadzącego. Nie zlecaj żadnego badania i nie twórz prawdziwego raportu klinicznego. Zapisz, dlaczego żadne z obliczeń nie rozstrzyga stanu zdrowia lub uprawnień osoby.

```mermaid
flowchart TD
 P["📋 P: pytanie i wymagany zakres"] --> R["📄 R: odczyt etykiet raportu"]
 R --> Z{"Z: zgodny ID i wersja?"}
 Z -->|Tak| W["Porównaj wyłącznie wymagane pola"]
 Z -->|Nie| L["Odnotuj lukę bez domyślania"]
 W --> K["Wniosek o modelu, nie o stanie zdrowia"]
 L --> K
```

Alternatywa: ustal pytanie i wymagane pola; odczytaj etykiety raportu. Przy niezgodności tożsamości albo wersji nie zestawiaj danych. Przy zgodności porównaj wyłącznie wymagane elementy i sformułuj ograniczony wniosek. Nie przechodź do oceny klinicznej.

## 8. 🎞️ Powtórzenie i publiczne źródła

[Interaktywna mapa P/R/Z/W](mapa_zakresu.h5p) przewiduje cztery odkrywane punkty, cztery ręcznie przełączane fazy, oryginalną jednorazową animację czterech etapów i trzy pytania decyzyjne z indywidualnym feedbackiem. Uczestnik może skorzystać wyłącznie ze statycznego diagramu lub jego opisu i z tabel. Nie ma ograniczenia czasowego związanego z animacją. Obsługa klawiaturą zależy od docelowego odtwarzacza. Sprawdzono strukturę pliku, nie import Moodle ani działanie H5P na żywo.

Źródła do dalszej nauki: [HL7 FHIR R5 ServiceRequest](https://hl7.org/fhir/R5/servicerequest.html), [HL7 FHIR R5 DiagnosticReport](https://www.hl7.org/fhir/R5/diagnosticreport.html), EN; [AHRQ TeamSTEPPS Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html), EN. Wyłącznie koncepcje komunikacji i odróżnienia funkcji dokumentów, bez odtwarzania przykładów klinicznych lub przekazywania realnych danych.

| Multimedia | Autor, data, język | Pytanie krytyczne |
|---|---|---|
| [A General Introduction to FHIR](https://www.youtube.com/watch?v=Px3564G-vw4) | Health Level Seven, 2018 (rok z opisu wyszukiwarki), EN | Dlaczego różne zasoby mają odrębne funkcje? |
| [FHIR – 5 Minute Intro](https://www.youtube.com/watch?v=x7cUViknpCg) | Health Level Seven International, data dzienna nieustalona (2024), EN | Czy możliwość wymiany dokumentów dowodzi pokrycia wszystkich pytań? |
| [TeamSTEPPS: Check Back (Long-Term Care)](https://www.youtube.com/watch?v=dt3j_LXB76M) | AHRQ Patient Safety, 29.04.2015, EN | Zwróć uwagę wyłącznie na różnicę między przekazem a potwierdzeniem zrozumienia; nie odtwarzaj czynności pokazanych w nagraniu |

Zweryfikowano publiczne opisy i adresy 26.12.2026; nagrań nie odtwarzano. Nie potwierdzono licencji kopiowania konkretnych mediów. Stosujemy tylko odsyłacze; dostęp może zależeć od platformy. Własne diagramy i animacja są oryginalne. Nie importujemy żadnych prawdziwych danych ani oprogramowania. Pakiet wymaga recenzji przed użyciem w kursie.
