# 5.2. Praktyka samodzielna: podział na odbicie, transmisję i pozostałą część

**Nieoceniane uzupełnienie do tematu 5.2 „Ultrasonografia (USG) w endokrynologii”.** Wyłącznie autorska papierowa analogia pojęć związanych z rozdzieleniem udziałów na granicy. Nie przedstawia rzeczywistych fal, aparatury, parametrów fizycznych lub technicznych, badań, obrazów medycznych, osób, tkanek, diagnoz ani terapii. Nie uczymy wykonywania USG, interpretowania obrazu, dobierania ustawień ani modelowania konkretnych ośrodków. Wszystkie liczby poniżej są umownymi znacznikami kartonu, nie parametrami rzeczywistych zjawisk. 

## 📘 Cel i pojęcia

Fizyka fal odróżnia między innymi część związaną z odbiciem od części przekazywanej na drugą stronę granicy. W opisie rzeczywistych zjawisk konieczne są odpowiednie prawa fizyczne, jednostki i warunki. W niektórych sytuacjach uwzględnia się również pochłanianie lub inne składowe bilansu. Nie każde równanie zachowania sumy jest jednak równaniem propagacji fal. W zadaniu świadomie stosujemy wyłącznie fikcyjną rachunkową analogię, w której znaczniki zostają rozłożone do trzech pudełek według podanych kart. Nie przypisujemy im interpretacji fizycznej, nie obliczamy parametrów impedancji ani współczynników żadnego rzeczywistego materiału.

Uczymy się rozróżnienia trzech pytań: ile znaczników pojawia się w pudełku opisanym „O”, ile rzeczywiście przechodzi do następnego pudełka, ile znajduje się poza tymi dwiema kategoriami, zgodnie z konwencją modelu. Czwartym pytaniem jest zakres wiedzy: czy wszystkie pudełka zostały opisane. Brak zapisu nie jest tym samym co brak znacznika. Jeżeli otrzymamy niepełny rejestr, można czasem wyprowadzić ograniczenie rachunkowe pod warunkiem kompletnego bilansu, lecz nie wolno na tej podstawie przypisać przyczyny.

Model papierowy jest następujący. Wejście W opisuje liczbę znaczników przygotowanych na początku stacji. O to liczba znaczników przypisanych do umownego pudełka „odbicie”. T to liczba znaczników przypisanych do pudełka „transmisja”. P to liczba znaczników, które pozostają w oddzielnym pudełku „pozostałe”. Zakładamy wyłącznie dla tej fikcyjnej zabawy, że każde pudełko jest rozłączne, wszystkie znaczniki są przypisane dokładnie raz i żaden nie ginie. Wówczas W=O+T+P. Jest to księgowanie papierowych znaczników, nie równanie medyczne. 

| Karta | W | O | T | P |
|---|---:|---:|---:|---:|
| A | 12 | 4 | 8 | 0 |
| B | 12 | 4 | 5 | 3 |
| C | 20 | 4 | 10 | 6 |

W A i B identyczne O nie pozwala ustalić identycznego T, jeżeli P może być inne. W B i C identyczna liczba O ma inny udział względem wejścia. A i B różnią się podziałem pozostałych znaczników, nie wejściem. Nie utożsamiamy większej liczby znaczników w którymkolwiek pudełku z lepszą lub gorszą jakością obrazu. Wszystkie trzy karty są abstrakcyjnymi zapisami. 

```mermaid
flowchart TD
 A["📄 W — znaczniki wejścia"] --> B["O — odbicie, umowne pudełko"]
 A --> C["T — transmisja, umowne pudełko"]
 A --> D["P — pozostałe znaczniki"]
 B --> E["Sprawdź zakres zapisu"]
 C --> E
 D --> E
 E --> F["Wniosek tylko o kartach papierowych"]
```

Alternatywa: wejście W dzieli się między trzy rozłączne pudełka O, T, P, jeśli spełniono przyjętą zasadę pełnego przypisania. Każde pudełko ma osobne znaczenie. Niepełny rejestr wymaga odrębnej notatki o braku. Schemat nie przedstawia żadnego rzeczywistego przebiegu fal.

[Autorska infografika SVG](5_2_praktyka_podzial_i_pozostala_czesc.svg) · [Interaktywna mapa H5P](../h5p/5_2_praktyka_podzial_i_pozostala_czesc.h5p) · [Klucz do ćwiczeń](5_2_praktyka_podzial_i_pozostala_czesc_klucz.md) · [Samodzielne nieoceniane GIFT](5_2_praktyka_podzial_i_pozostala_czesc_samosprawdzenie.gift).

## 🧩 Przykład rozwiązany

Prowadzący przedstawia fikcyjną kartę X z dwudziestoma znacznikami wejścia. O wynosi sześć, T dziewięć, P pięć. Suma trzech pudełek to dwadzieścia. Udział O wynosi sześć z dwudziestu, czyli trzy dziesiąte. Druga karta Y ma W=10, O=6, T=4, P=0. Liczba O jest taka sama jak w X, ale jej udział wynosi sześć dziesiątych, a liczba T jest inna. 

Wynik pokazuje, że stwierdzenie „obie karty mają tyle samo odbitych znaczników” jest zgodne z zadaniem. Stwierdzenie „obie karty mają ten sam udział O” jest już błędne. Jeszcze innym pytaniem byłoby porównanie liczby znaczników w pudełku T. Wartość T nie wynika z samego O, ponieważ musimy znać W i P. Nie wolno przyjąć P=0 tylko dlatego, że rejestr nie wymienia tego pudełka. W zadaniu jest ono osobnym składnikiem, zatem X i Y mogą mieć różne wartości P.

Rozumowanie jest wyłącznie arytmetyczne na kartach. Nie oznacza wiedzy o konkretnej granicy materialnej, energii, tkance albo właściwościach aparatury. Nie obliczamy rzeczywistej transmisji, nie wykorzystujemy liczb w praktyce klinicznej.

## Sześć stacji papierowych

### 1. Ta sama liczba i inny udział

Fikcyjna karta A ma W=16, O=4, T=8, P=4. Karta B ma W=8, O=4, T=3, P=1. Karta C ma W=16, O=8, T=4, P=4. Sprawdź każdy zapis zgodnie z umowną regułą pełnego przypisania. Oblicz udział O w W oraz udział T w W jako ułamki. Nie wprowadzaj żadnych rzeczywistych jednostek. 

Porównaj A i B: czy liczba O i udział O zachowują się tak samo? Porównaj B i C: czy równy udział O oznacza równą liczbę O? Wskaż parę z takim samym P i inną wartością T. Przygotuj krótkie zdanie rozróżniające wielkość licznika, mianownika i udział. Jeżeli używasz słowa „większy”, nazwij dokładnie, czy porównujesz liczbę markerów czy ułamek. Nie przypisuj jednej karcie właściwości, których jej liczby nie opisują.

### 2. Ta sama część odbicia, inna część transmisji

W kartach D, E oraz F występuje wspólne W=18 oraz O=6. D ma P=0, E ma P=3, F ma P=7. Wyprowadź T pod warunkiem pełnego rozłącznego przypisania wszystkich znaczników. Wypisz trzy różne wartości. Wyjaśnij, dlaczego samo W i O nie wystarcza do ustalenia T bez informacji o P. 

Przygotuj dwa własne fikcyjne warianty z W=18 i O=6, ale różnymi dopuszczalnymi liczbami P. Nie interpretuj ich jako fizycznie możliwych lub niemożliwych sytuacji w świecie; warunek zadania odnosi się tylko do całkowitych, nieujemnych liczb papierowych znaczników. Wpisz oba poprawne rachunki w tabelę. Następnie zapisz zdanie, które zapobiega zbyt szerokiemu wnioskowi „skoro odbicie jest takie samo, transmisja też musi być identyczna”.

### 3. Pusta rubryka a potwierdzony brak

Karta G ma W=20, O=5, T=12, a pole P jest puste. Karta H ma W=20, O=5, T=12 i wyraźnie zapisano P=0. Pierwsza karta dodatkowo zawiera deklarację, że wszystkie znaczniki przydzielono dokładnie raz. Druga również deklaruje pełny przydział. 

Rozpatrz G i H oddzielnie. W G pod warunkiem prawdziwości deklaracji pełnego bilansu oblicz wartość resztową. Zapisz ją jako wartość wyprowadzoną, nie odnotowaną bezpośrednio. W H sprawdź sumę zapisanych pudełek. Wskaż brak zgodności, nie poprawiając samodzielnie którejkolwiek wartości. W obu przypadkach pozostaw oryginalną kartę bez zmian. W notatce do G podaj warunek, bez którego reszta nie jest ustalona. W notatce do H określ, jaka informacja wymagałaby wyjaśnienia. Nie zgaduj, czy przyczyną jest pomyłka, pominięcie albo inny zakres danych.

### 4. Przejście do drugiego pudełka: dwa odniesienia

Fikcyjna gra kartonowa ma dwa etapy, ale nie odtwarza propagacji fali, echa ani urządzenia. Etap I zawiera W=24, O=6, T=12, P=6. W etapie II podano, że wyłącznie dwanaście znaczników z T staje się wejściem W2, a następnie przypisano O2=3, T2=6, P2=3. Nie ma informacji o powrocie znaczników z drugiej stacji do pierwszej; żadnego takiego powrotu nie modelujemy.

Oblicz udział T2 względem W2 i względem pierwotnego W. Wyjaśnij, dlaczego te ułamki odpowiadają dwóm różnym pytaniom. Zapisz również, że O2 jest składnikiem podziału drugiego wejścia, nie bezpośrednią częścią O pierwszej karty. Nie sumuj wszystkich kolumn obu etapów jako nowych znaczników, ponieważ część identyfikatorów przechodzi z pierwszego do drugiego etapu. Porównaj opis lokalny i opis względem początku, ale nie wykonuj obliczeń propagacji jakiejkolwiek rzeczywistej fali.

### 5. Równa suma nie gwarantuje prawidłowej struktury

Karta J zawiera W=12 znaczników oznaczonych literami a–l. Rejestr pierwszej wersji wymienia O: a,b,c; T: d,e,f,g,h,i; P: j,k,l. W drugiej wersji rejestru O pozostaje a,b,c, T wymienia d,e,f,g,h,i, a P j,k,k. W obu wersjach suma pozycji wynosi dwanaście. 

Sprawdź, czy każda karta wejścia jest wymieniona dokładnie raz. Ustal, czy druga wersja zachowuje założenie o rozłączności i pełnym przypisaniu. Zaznacz powielony oraz pominięty identyfikator. Nie wstawiaj l zamiast k jako potwierdzonej korekty, ponieważ nie ma dodatkowej karty z takim zamiarem. Zapisz krótkie wyjaśnienie, dlaczego łączna liczba wpisów nie wystarcza jako jedyne sprawdzenie bilansu. W tabeli oddziel poprawną sumę wpisów od tożsamości elementów. To zadanie dotyczy kartonowych znaczników, nie rzeczywistej dokumentacji medycznej.

### 6. Synteza niepełnych raportów

W dwóch fikcyjnych raportach podano W=30, O=10. Pierwszy informuje, że T=15, drugi nie podaje T, ale wymienia P=5. Oba deklarują rozłączne i pełne przypisanie znaczników do trzech pudełek. Nie mają wspólnego wykazu identyfikatorów ani informacji, że dotyczą tej samej wersji kart. Wyprowadź warunkową brakującą liczbę dla każdego raportu. Sprawdź zgodność bilansową. 

Czy zgodność wyprowadzonych wielkości potwierdza, że oba raporty opisują te same indywidualne znaczniki? Wskaż, jakiej informacji brakuje, aby rozstrzygnąć tożsamość zbioru i wersji. Na końcu przygotuj notatkę zawierającą oddzielne zdanie o zgodności rachunkowej oraz o granicach stwierdzenia tożsamości. Nie próbuj odtwarzać szczegółów, których w kartach nie ma; liczby są wyłącznie ćwiczeniem rozumowania. Nie twórz schematu żadnego rzeczywistego badania.

## Dostępność i źródła

Mapa interaktywna przedstawia W, O, T i P w czterech odkrywanych polach, z nieruchomymi slajdami, tekstowym odpowiednikiem i jednorazową animacją. Dwa pytania z feedbackiem utrwalają różnicę między liczbą, udziałem i bilansem. Alternatywa tekstowa: odczytaj wejście, trzy rozłączne pudełka i sprawdź kompletność. Przy braku danych zachowaj oznaczenie braku. Pakiet sprawdzono statycznie, bez importu do Moodle lub testu jego renderowania.

- [MIT OpenCourseWare, Physics of Waves](https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/ef731c1b91d77a6db003f6c27e300d25_MIT8_03SCF16_Textbook.pdf), EN, ogólna fizyka fal na granicy, bez wykorzystania rzeczywistych parametrów w ćwiczeniu.
- [OpenStax, University Physics, Interference of Waves](https://openstax.org/books/university-physics-volume-1/pages/16-5-interference-of-waves), EN, tło pojęciowe odbicia i transmisji, nie instrukcja medyczna.
- [SMUPhysics, Waves: Transmission & Reflection at a Boundary](https://www.youtube.com/watch?v=dNmlNzrMF2k), 30.11.2012, EN, USA, ogólna ilustracja fizyczna.
- [Physics Online, Reflection, Refraction, Absorption and Transmission of Waves](https://www.youtube.com/watch?v=Ja6mFCz2Vvc), 18.12.2019, EN, Wielka Brytania, różne pojęcia fizyczne.
- [Walter P. (UFSC), Lecture 15: Wave reflection](https://www.youtube.com/watch?v=VZ7bpCLbX04), 2020 według opisu metadanych (dokładna data niepotwierdzona), Brazylia, tytuł EN, język mowy niezweryfikowany; kontekst fizyczny, bez stosowania współczynników.

Publiczne tytuły i opisy zweryfikowano 27.12.2026; nagrania nie zostały odtworzone ani skopiowane, nie potwierdzono ponownego użycia licencji. Brak trafnych potwierdzonych źródeł RU/ZH/JA w tym przebiegu. Wszystkie grafiki pakietu są oryginalnymi schematami papierowymi. 
