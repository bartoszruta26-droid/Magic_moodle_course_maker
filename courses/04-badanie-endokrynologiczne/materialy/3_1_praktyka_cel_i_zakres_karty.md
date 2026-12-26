# 3.1 🛡️ Praktyka formująca: cel informacji a zakres widocznej karty

Materiał samodzielny, nieoceniany, do modułu 3, temat 3.1: przygotowanie do badania fizykalnego. Ćwiczenie dotyczy organizacyjnej ochrony informacji przed zajęciami. Wyłącznie fikcyjne papierowe karty szkoleniowe, bez danych osobowych, medycznych, procedur, badań i rozpoznawania stanu człowieka. Nie twórz rzeczywistych rejestrów, nie otwieraj istniejących kart pacjentów i nie stosuj poniższych modeli w placówkach. Nie jest to porada prawna ani instrukcja prowadzenia dokumentacji medycznej.

## 🎯 Cel

Uczestnik potrafi odróżnić informację potrzebną do konkretnego organizacyjnego zadania od całej zawartości dokumentu, określić zakres fikcyjnej karty dla kilku ról, rozpoznać kiedy wystarczy podsumowanie bez identyfikatorów, oraz odróżnić zmianę celu od zmiany formy przekazania. Uczy się, że możliwość obejrzenia całej karty nie jest równoznaczna z potrzebą poznania jej pełnej treści. Nie rozstrzyga, jakie rzeczywiste uprawnienia, obowiązki lub dane są konieczne w ochronie zdrowia.

## 📖 Teoria – mniej informacji, ale wystarczająco do zadanego celu

Zasada minimalizacji danych w RODO odnosi zakres przetwarzania danych osobowych do określonego celu. Europejska Rada Ochrony Danych w wytycznych 4/2019 o ochronie danych w fazie projektowania i domyślnej ochronie, zwłaszcza w części 3.5, wyjaśnia potrzebę ustalenia, czy cel może zostać osiągnięty przy mniejszej ilości informacji, informacjach mniej szczegółowych, danych zagregowanych lub bez danych osobowych. To zagadnienie jest szersze od samej minimalizacji liczby kolumn: istotna jest konieczność, kompletność informacji odpowiedniej dla zadania oraz zakres dostępu. Wytyczne i RODO nie są źródłem uniwersalnej instrukcji odnoszącej się do każdego pojedynczego przypadku klinicznego. W rzeczywistej organizacji działanie zależy od podstawy i celu przetwarzania, kontekstu, obowiązków oraz przydzielonych uprawnień. Papierowe ćwiczenie nie ustanawia ich.

Przyjmijmy, że na fikcyjnej karcie pomocy dydaktycznej znajdują się pola A, B, C i D. A oznacza numer zestawu papierowych figur, B numer sali umownej, C notatkę o rodzaju papieru, D znak kontroli kompletności. Jeśli rola R ma jedynie sprawdzić, czy zestaw dotarł do sali, potrzebuje A i B. Jeżeli rola S liczy kompletne zestawy, może potrzebować jedynie podsumowania liczbowego, a nie listy pól A–D. Inna rola może otrzymać A i C, jeśli ma dopasować rodzaj papieru według podanej umowy. Te trzy potrzeby mogą się różnić, nawet gdy wszystkie dotyczą jednej kartki.

| Symbol | Poziom | Co rozstrzygamy |
|---|---|---|
| C | cel | jakie zadanie ma zostać wykonane |
| R | rola | komu zadanie przypisano w umowie ćwiczenia |
| P | pola | które informacje są konieczne i wystarczające |
| W | widok | jaką część informacji rzeczywiście pokazuje karta |
| S | sprawdzenie | czy W wystarcza do C i nie zawiera zbędnych pól |

Liczba pól nie jest sama w sobie celem. Jeżeli zmniejszymy zakres tak dalece, że odbiorca nie może wykonać zadania, zmniejszyliśmy zasób informacji, ale nie osiągnęliśmy właściwej minimalizacji dla danego modelu. Jeżeli pozostawiamy dodatkową kolumnę tylko dlatego, że może się kiedyś przydać, nie wyjaśniamy jej konieczności dla bieżącego zadania. Warto rozdzielać dwa pytania: czy określone pole jest potrzebne, a także czy pokazany widok umożliwia wykonanie zadania bez zbędnych danych. Sama zmiana koloru lub zakrycie części obrazu nie jest w rzeczywistym systemie dowodem ochrony danych; ćwiczymy wyłącznie jawne papierowe widoki i nie deklarujemy bezpieczeństwa oprogramowania.

W rzeczywistej ochronie danych pseudonimizacja i anonimizacja nie są równoważne. Zastąpienie bezpośredniego identyfikatora znakiem nie oznacza automatycznie, że można dowolnie udostępniać zapis. W zadaniach nie mamy żadnych danych rzeczywistych; używamy wyłącznie identyfikatorów przedmiotów papierowych. Nie przenosimy tego modelu na pacjentów ani dokumenty medyczne.

## 🗺️ Diagram i materiały

[Autorska infografika SVG](3_1_praktyka_cel_i_zakres_karty.svg) • [Interaktywny H5P](../h5p/3_1_praktyka_cel_i_zakres_karty.h5p) • [Klucz do ćwiczeń](3_1_praktyka_cel_i_zakres_karty_klucz.md) • [Samosprawdzenie GIFT – odczyt tekstowy, bez importu](3_1_praktyka_cel_i_zakres_karty_samosprawdzenie.gift).

```mermaid
flowchart TD
 C["Cel fikcyjny"] --> R["Rola organizacyjna"]
 R --> P["Pola konieczne"]
 P --> W["Widok papierowy"]
 W --> S{"Wystarcza do celu?"}
 S -->|Nie| P
 S -->|Tak| X["Czy pozostawiono pola zbędne?"]
 X -->|Tak| P
 X -->|Nie| Z["Widok adekwatny w umowie"]
```

Alternatywa: najpierw ustal zadanie i rolę; wybierz pola konieczne, przygotuj widok, sprawdź wystarczalność i brak nadmiaru. Nie twórz rzeczywistej karty. H5P ma cztery punkty mapy, cztery fazy/slajdy, jednorazową animację czterosekundową i dwa pytania z feedbackiem. Pełny tekst zastępuje ruch i grafikę. Nie jest to potwierdzenie renderu ani dostępów do prawdziwego systemu.

## ✍️ Przykład rozwiązany W: jedna karta, trzy role

Fikcyjna karta zestawów K zawiera: identyfikator zestawu Z17, salę B, rodzaj papieru P2, liczbę kartek 6, status kontroli T, oraz numer szablonu S3. Role w umowie ćwiczenia:

| Rola | Zadanie | Potrzebne pola |
|---|---|---|
| R1 | przypisać zestaw do sali | zestaw, sala |
| R2 | odtworzyć listę potrzebnych kartek wg rodzaju | rodzaj, liczba |
| R3 | policzyć zestawy z potwierdzoną kontrolą w całej talii | liczba zestawów ze statusem T |

R1 potrzebuje Z17 i B. Nie potrzebuje rodzaju papieru ani numeru szablonu. R2 potrzebuje P2 i 6, ale dla zadania nie musi znać nazwy sali. R3 nie potrzebuje pojedynczych identyfikatorów, ponieważ celem jest wyłącznie sumaryczny raport. W tym przykładzie cała talia obejmuje kartki Z17,T; Z18,N; Z19,T; Z20,B, przy czym T to potwierdzona kompletność, N potwierdzony brak kompletności, B brak informacji. Widok R3 może podać „T=2, N=1, B=1, razem=4” – statusu B nie zamieniamy na N. Jeśli R3 potrzebowałby tylko liczby T, pozostałe wartości nie są konieczne do wąskiego zadania; jeśli celem jest wyjaśnienie kompletności raportu, warto je jawnie uwzględnić. Zmiana pytania zmienia zakres.

Rozważ trzy propozycje widoku dla R1: W1 ma wszystkie 6 pól, W2 tylko zestaw i sala, W3 jedynie salę. W2 spełnia umowę; W1 zawiera nadmiar, W3 jest niewystarczający. Nie przyznajemy W3 lepszej oceny tylko dlatego, że jest najkrótszy. Nie zakładamy też, że każdy odbiorca R1 w realnym życiu ma właściwe uprawnienia. To trzy warianty fikcyjnego papierowego widoku.

## 🔎 Sześć zadań samodzielnych

### A. Macierz celu i pól

Papierowa karta A zawiera siedem etykiet: numer zestawu, numer półki, liczba figur, rodzaj figury, kolor okładki, dzień wersji, kompletność. Rola B ma znać liczbę i rodzaj figur, aby przygotować papierowy opis zestawienia typów (bez przypisywania do poszczególnych zestawów). Rola C ma ustalić numer zestawu i półki. Rola D ma policzyć, ile kart posiada potwierdzoną kompletność. Zapisz dla każdej roli wymagane pola lub sumę agregatów. Wskaż po jednym zbędnym polu oraz uzasadnij, dlaczego jego pominięcie nie uniemożliwia zadania. Następnie zaproponuj cel, dla którego dzień wersji byłby istotny; nie dopisuj go automatycznie wszystkim rolom.

### B. Różne cele, jedna tabela

W talii sześciu kart oznaczenia Q1–Q6 mają statusy: T,T,N,T,B,N, a rodzaj papieru odpowiednio X,Y,X,X,Y,Y. Rola R ma znać jedynie liczbę wszystkich zestawów oraz liczbę potwierdzonych kontroli T. Rola S ma ustalić, ile papierów X i Y posiada T (nie potrzebuje identyfikatorów poszczególnych kart). Sporządź dwa widoki w formie tabel agregatów. Czy w drugim potrzebne są kolumny rodzaj papieru oraz status T? Czy pierwsza rola potrzebuje podziału na X i Y? Podaj, jak oznaczyć B w opisie całej talii, jeśli nowy cel wymaga pokazania kompletności informacji. Wyjaśnij różnicę między brakiem statusu i statusem braku kompletności.

### C. Widok za szeroki i zbyt wąski

Fikcyjna karta M zawiera numer arkusza, znak folderu, liczbę stron, oznaczenie wersji oraz opis papieru. Zadanie operatora kart jest jedno: ułożyć arkusze według znaku folderu i przy tym odróżnić arkusze o różnych numerach. W1 pokazuje pięć pól, W2 znak folderu i numer arkusza, W3 tylko znak folderu, W4 numer arkusza i liczbę stron. Dla każdej propozycji oznacz, czy jest wystarczająca i czy zawiera pola nadmiarowe względem celu. Wybierz adekwatny widok. Następnie zmień cel: trzeba odróżnić także wersje tego samego arkusza. Zastanów się, jak W2 musi się zmienić. Nie wykonuj rzeczywistej zmiany uprawnień; tworzysz model na papierze.

### D. Rola i cel w czasie

W fikcyjnym planie D1 rola A potwierdza przypisanie zestawu do sali, a rola B sporządza łączne podsumowanie kontroli. W D2 rola B otrzymuje w nowej umowie dodatkowy cel: potwierdzić liczbę kartek każdego rodzaju papieru w danej sali. Nie zmieniono zadania A. Sporządź tabelę dwóch etapów. Wskaż, co B powinno otrzymać w D1, a co w D2, jeśli wystarczają agregaty według sali i rodzaju. Czy zmiana celu B wymaga od razu identyfikatorów wszystkich zestawów? Przygotuj krótkie zdanie opisujące przyczynę zmiany widoku. Wskaż, którego celu nie zmieniono. Nie uznawaj nowej umowy za rzeczywiste uprawnienie do danych.

### E. Wspólna etykieta nie wystarcza

W fikcyjnym modelu każdy arkusz posiada lokalny numer w obrębie folderu. Folder X ma arkusze 1 i 2, folder Y też 1 i 2. Celem jest odróżnienie czterech arkuszy, ale nie poznanie rodzaju papieru ani sali. Wybierz pola konieczne do jednoznacznego oznaczenia arkusza. Zapisz cztery identyfikatory złożone. Wyjaśnij, dlaczego sam numer nie wystarczy, choć jest krótszy. Następnie zdefiniuj inne zadanie, w którym wystarcza sam łączny wynik cztery bez któregokolwiek identyfikatora. Opisz różnicę między tymi dwoma celami. Nie traktuj identyfikatorów przedmiotów jako przykładów rzeczywistej pseudonimizacji osób.

### F. Własny model i kontrola zmiany

Przygotuj trzy kartonowe zestawy ze znakami, umownymi polami i rolami R1–R3. Każda karta ma zawierać minimum pięć neutralnych pól o przedmiotach. Zdefiniuj dla każdej roli inny, jednoznaczny cel, z co najmniej jedną rolą potrzebującą jedynie agregatu. Zbuduj trzy widoki. Dla każdego wykonaj dwa testy: czy może rozwiązać swój cel oraz czy każde pokazane pole jest do tego celu konieczne. Poproś partnera, aby przyjął rolę w tym fikcyjnym modelu i odczytał jedną proponowaną kartę. Jeśli brakuje mu informacji, ustal, które pole uzupełnić; jeśli widzi nadmiar, wskaż niepotrzebny element. Zapisz zmianę w jednej kontrolowanej rewizji, pozostawiając pierwotny szkic jako przykład. Nie udostępniaj rzeczywistych danych i nie wyciągaj wniosków o kompetencjach partnera.

## 📚 Źródła i materiały multimedialne

- [EROD, Guidelines 4/2019 on Article 25 Data Protection by Design and by Default, pkt 3.5](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_201904_dataprotection_by_design_and_by_default_v2.0_en.pdf), EN, v2.0 2020, oficjalne wytyczne o minimalizacji.
- [EROD, Podstawowe informacje dotyczące ochrony danych](https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_pl), PL, przewodnik, data podstrony niepotwierdzona.
- [EDPS, Data Protection ExPLAINed #2 – Data Minimisation and Purpose Limitation](https://www.youtube.com/watch?v=6gteQEZ-IZY), EN, 08.05.2024, instytucjonalny film.
- [Wojciech Wiewiórowski, Privacy by design in theory and in the real world](https://www.youtube.com/watch?v=elzi_-rtd6I), EDPS, EN, 26.06.2017, nagranie wystąpienia z Wiednia; historyczny kontekst koncepcji, nie aktualna porada.
- [DfE Sector Comms, What is Data Protection?](https://www.youtube.com/watch?v=2v6o6ArBi3s), EN, 06.10.2025, film o edukacji i odpowiedzialności w brytyjskim systemie, nie podstawa prawna dla Polski.
- [UODO – Konferencje i webinaria](https://sdt.uodo.gov.pl/pl/531/3654), PL, opis wydarzeń o ochronie danych, nie odrębne wiążące przepisy; data nagrania niepotwierdzona, materiał informacyjny.

Publiczne adresy i metadane zweryfikowano 26.12.2026; nie odtwarzano nagrań, nie potwierdzono indywidualnych licencji i nie kopiowano treści. Brak potwierdzonych odpowiednich filmów CZ/SK/RU/ZH/JA oznacza pominięcie. Grafika jest autorska. Materiał wymaga recenzji dydaktycznej; nie jest poradą prawną ani potwierdzeniem rzeczywistych uprawnień.
