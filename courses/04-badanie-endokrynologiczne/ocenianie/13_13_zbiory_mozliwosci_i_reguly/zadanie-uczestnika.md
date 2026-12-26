# 13.13 — oceniane studium: zgodność ograniczeń, zbiory możliwości i kontrola wniosku

🧩 **Zadanie uczestnika | 145 minut | papierowy model rozumowania**

Powiązanie: [13.13. Zintegrowane studia przypadków](../../13_13_zintegrowane_studia_przypadkow.md), wyłącznie warstwa dydaktyczna pracowni C (porządkowanie danych i obliczenia) i D (uzasadnienie wniosku zespołu). Wszystkie dane, zależności i symbole są wymyślonymi zasadami gry w trzy pola. Nie odpowiadają diagnozom, objawom, układom hormonalnym, wynikom badań, osobom, procedurom ani terapiom. Nie posługujemy się prawdziwymi danymi medycznymi i nie uczymy, jak rozpoznawać lub leczyć choroby. Model logiczny nie jest metodą kwalifikacji pacjenta do postępowania. Praca dotyczy wyłącznie sprawdzalności argumentu.

## Cele i przygotowanie 📚

Uczestnik rozróżni dane o pojedynczym obiekcie, regułę modelu, ograniczenie, hipotezę i wniosek. Wyliczy możliwe stany z trzema niezależnie oznaczonymi polami, a po zastosowaniu umownych ograniczeń wskaże spójne stany, nierozstrzygnięte alternatywy oraz sprzeczność warunków. Nauczy się rozróżniać „nie potwierdzono” i „wykluczono w ramach przyjętego modelu” oraz wyjaśni, dlaczego zbiór jednoelementowy ma inne znaczenie niż zbiór pusty. Sprawdzi, czy obserwacje odnoszą się do tego samego identyfikatora oraz wersji reguł. Przygotuje neutralną korektę raportu, wskazując dokładnie, które przesłanki były dostępne i jakiej informacji nadal brak.

Czas: 15 minut wprowadzenia, 20 minut przykładu, 25 minut A, 25 minut B, 25 minut C, 20 minut D i 15 minut obrony. Przynajmniej 105 minut to praktyczna analiza kart, tabel oraz uzasadnienia. Można odpowiadać tekstem albo ustnie; wystarczy papierowy zestaw ośmiu symbolicznych kart. Nie ocenia się zdolności rozpoznawania kolorów, szybkości, znajomości terminologii medycznej czy doświadczeń zdrowotnych. Nie wykonuje się żadnych działań na osobach ani na próbkach.

## Teoria: stan, ograniczenie i przesłanka

W analizie złożonych materiałów warto oddzielać znane informacje od reguł, na podstawie których rozpatrujemy możliwości. W elementarnej logice stan modelu jest określony przypisaniem wartości do wszystkich zmiennych. W naszej grze trzy pola X, Y i Z mogą mieć wartości 0 lub 1. Powstaje osiem formalnych stanów: po dwa wybory dla każdego z trzech pól. Symbol U oznacza brak rozstrzygnięcia wartości jednego z pól w danym źródle, a nie trzeci stan rzeczywisty i nie wartość zero. W rachunku możliwości U dopuszcza zarówno 0, jak i 1, dopóki inne jawne ograniczenie nie wykluczy któregoś z wyborów.

Reguła R1 ma w naszej grze brzmienie: jeżeli X=1, to Y=1. Nie ustanawia odwrotności. Y=1 może współistnieć z X=0, co stanowi elementarny kontrprzykład dla odwracania implikacji. Reguła R2 mówi, że Y i Z nie mogą mieć w tym modelu jednocześnie wartości 1. Jest to **autorska i sztuczna zasada papierowej łamigłówki**, nie twierdzenie o biologii, gospodarce hormonalnej ani zależności przyczynowej. Nie interpretujemy X, Y i Z jako jakichkolwiek treści medycznych. Wybraliśmy te reguły jedynie dlatego, że można łatwo pokazać całą tabelę, sprawdzić każdą kartę i w prosty sposób wyjaśnić zakres uzasadnionych twierdzeń.

Wynik analizy zależy od czterech elementów: kompletnego uniwersum stanów, obowiązującej wersji reguł, znanych danych oraz ich identyfikatora. Jeżeli zbiór możliwości zawiera kilka stanów, nie wolno wybrać jednego tylko dlatego, że wydaje się bardziej intuicyjny. Jeżeli zbiór jest jednoelementowy, oznacza to jedno rozwiązanie **przy tych określonych założeniach**. Nie staje się ono potwierdzeniem zdarzenia poza modelem. Jeżeli zbiór jest pusty, to żadna karta nie spełnia jednocześnie wszystkich zapisanych ograniczeń. Nie wynika z tego, która informacja jest błędna ani że można usunąć dowolną wygodną przesłankę. Trzeba zachować informację o sprzeczności warunków, nie dopisywać przyczyny.

Istnieje także różnica między liczbą dopuszczalnych stanów i ich prawdopodobieństwem. Jeśli model nie zawiera rozkładu prawdopodobieństw, nie wolno uznać, że stan z dwóch możliwych ma szansę równą połowie tylko dlatego, że pozostały dwa. Liczebność zbioru to własność logiczna zestawienia. Rozkład wymaga odrębnych przesłanek, których w ćwiczeniu nie ma. Wnioski wyrażamy językiem „możliwe”, „wykluczone przez podaną regułę”, „jedyny zgodny wariant” lub „sprzeczność warunków”. Nie używamy ich jako miar pewności medycznej, ryzyka, trafności diagnostycznej czy skuteczności jakiejkolwiek interwencji.

## Przykład rozwiązany — mniejszy model dwóch pól

Model M zawiera dwa pola A i B, każde o wartości 0 albo 1. Uniwersum to 00, 01, 10, 11. Reguła „gdy A=1, wtedy B=1” wyklucza 10, pozostawiając 00, 01, 11. Jeżeli karta obserwacji wskazuje B=1 i A=U, pozostają 01 oraz 11. Nie można ustalić A=1 tylko na podstawie B=1. Jeżeli następnie odnotowano A=0 dla tego samego identyfikatora i tej samej wersji danych, pozostaje 01. Jeżeli jednak ta notatka była przypisana do innej karty, nie wolno łączyć obu danych. Identyczność liczby i etykiety nie zastępuje tożsamości przedmiotu.

Przyjęcie dodatkowej informacji A=1 i B=0 dla obiektu M daje stan 10, który łamie regułę. Otrzymujemy pusty zbiór zgodnych stanów. Możemy odnotować sprzeczność; nie mamy podstawy, aby uznać, że B na pewno musi zostać poprawione na 1. Mogła być nieprawidłowo przypisana reguła, karta obserwacji lub identyfikator. Przykład rozwija jedynie umiejętność formalnej analizy i nie reprezentuje rzeczywistych danych o zdrowiu.

![Cztery etapy analizy zgodności kart](../../assets/13_13_zbiory_mozliwosci_i_reguly.svg)

**Rysunek 1.** Autorski schemat papierowej łamigłówki. Alternatywa: rozpocznij od ośmiu stanów, zastosuj R1 i R2, sprawdź obserwację wraz z identyfikatorem i zapisz wynik jako niepusty zbiór możliwości albo sprzeczność. Nie wyprowadzaj prawdopodobieństwa ani wniosku medycznego.

## Stanowisko A — tabela wszystkich stanów

Dla trzech pól X, Y, Z obowiązują R1: X=1 pociąga Y=1, oraz R2: Y i Z nie mogą być jednocześnie 1. Kolejność zapisu stanu to XYZ. Nie wolno zmieniać reguł w czasie jednego wariantu zadania.

| Stan | Zgodny z R1? | Zgodny z R2? | Zgodny z obiema? |
|---|---|---|---|
| 000 | … | … | … |
| 001 | … | … | … |
| 010 | … | … | … |
| 011 | … | … | … |
| 100 | … | … | … |
| 101 | … | … | … |
| 110 | … | … | … |
| 111 | … | … | … |

A1. Uzupełnij tabelę znakami T/N. A2. Policz liczbę stanów spełniających R1, R2 oraz obie reguły. A3. Wyjaśnij, dlaczego przecięcie zbiorów stanów spełniających R1 i R2 jest inne niż suma ich liczebności. A4. Wskaż stan będący kontrprzykładem dla odwróconej reguły „Y=1 pociąga X=1”, a należący do zbioru zgodnego z R1/R2. A5. Wskaż stan, który spełnia R1, lecz nie R2, i stan, który spełnia R2, lecz nie R1. Każdy kontrprzykład uzasadnij odwołaniem do konkretnych trzech pól, bez wymyślania interpretacji biologicznej. Odpowiedź może składać się z tabeli i krótkich opisów.

## Stanowisko B — pięć kart niepełnej obserwacji

Obowiązuje ten sam model R1/R2. Każda karta dotyczy innego przedmiotu papierowej gry. U oznacza brak rozstrzygniętej obserwacji, więc dopuszcza obie wartości. Nie wolno przenosić informacji z karty T1 do T2.

| Karta | X | Y | Z |
|---|---|---|---|
| T1 | U | 1 | U |
| T2 | 1 | U | U |
| T3 | U | U | 1 |
| T4 | 1 | U | 1 |
| T5 | U | U | 0 |

B1. Wypisz zbiór stanów zgodnych z regułami oraz obserwacją dla każdej karty. B2. Wskaż, dla których kart pozostaje jeden wariant, kilka wariantów lub żaden. B3. Podaj przykład poprawnego opisu T4, w którym nie przypisujesz błędu żadnej pojedynczej informacji. B4. Zapisz dwa możliwe źródłowe stany dla T1, które prowadzą do tego samego zestawienia niepełnego. Czy na podstawie samych liczb możesz przypisać im prawdopodobieństwa? B5. Redaktor zastępuje każde U wartością zero przed przefiltrowaniem. Sprawdź, co taka zmiana uczyni z T2 i T1. Wyjaśnij, że wynik może stać się sztucznie pusty albo sztucznie jednoelementowy, chociaż pierwotna karta dopuściła odpowiednio inny wariant lub więcej możliwości.

## Stanowisko C — tożsamość obiektu i wersja reguł

W archiwum istnieją dwa obiekty P, Q oraz odrębne notatki od dwóch fikcyjnych zespołów. Wersja reguł V1 zawiera R1 i R2; V2 zawiera tylko R1. Nie wprowadzamy przyczyn zmiany wersji, jedynie ją rejestrujemy.

| Karta | Id obiektu | Wersja | Zapis |
|---|---|---|---|
| C1 | P | V1 | X=U, Y=1, Z=U |
| C2 | Q | V1 | X=1, Y=U, Z=U |
| C3 | P | V1 | X=0, Y=U, Z=U |
| C4 | P | V2 | X=U, Y=1, Z=1 |

C1. Oblicz możliwe stany P przy V1 na podstawie C1, a potem po dodaniu C3 do tego samego obiektu i tej samej wersji. C2. Wyjaśnij, czemu nie wolno zamiast C3 połączyć C1 i C2: należą do odrębnych obiektów. Pokaż, jakie pozorne rozstrzygnięcie powodowałaby taka błędna operacja. C3. Wypisz stany zgodne z C4 i V2. Czy C4 można uznać za sprzeczną z regułami V1? Takie porównanie wymaga jawnego kontrfaktycznego założenia, że zastosowalibyśmy V1 do obserwacji z V2. C4. Zaproponuj kartę metryki: identyfikator obiektu, autora modelowej notatki, wersję reguły, treść obserwacji, moment powstania i status powiązania. Nie dopisuj czasu lub autorstwa, których tabela nie określa. C5. W oddzielnym wierszu przedstaw skutki hipotetycznego sprawdzania C4 według V1, bez twierdzenia, że V1 rzeczywiście obowiązuje dla C4. Wyjaśnij, czym różni się zmiana reguły od zmiany obserwacji. Nie wyprowadzaj z tego wniosku o sytuacji klinicznej.

## Stanowisko D — korekta argumentu

Fikcyjny redaktor napisał: „Jeżeli Y=1, to X=1, bo R1 potwierdza odwrotność. T4 oznacza, że X na pewno zapisano błędnie. T1 ma stan 010 z prawdopodobieństwem 50% i stan 110 z prawdopodobieństwem 50%. Po połączeniu C1 i C2 ustalono stan P=110”. Przygotuj tabelę korekty z czterech tez: pierwotny zapis, przyjęta przesłanka, błąd, poprawione zdanie, pozostałe ograniczenie. Uzasadnij każde zdanie przy odwołaniu do konkretnych kart i wersji reguły. Nie usuwaj pierwszego dokumentu; nadaj korekcie nowy identyfikator. Nie wprowadzaj rzeczywistych przykładów medycznych na potrzeby obrony.

```mermaid
flowchart TD
 A["Uniwersum ośmiu kart"] --> B["Reguły i ich wersja"]
 B --> C["Obserwacja tego samego obiektu"]
 C --> D["Zbiór zgodnych wariantów"]
 D --> E["Korekta i ograniczenie wniosku"]
```

Alternatywa: zdefiniuj uniwersum, ustal reguły, przypisz obserwację do odpowiedniego obiektu i wersji, wyznacz zbiór zgodnych wariantów, następnie zapisz ograniczenia. Przygotuj tekstowe streszczenie dla czytelnika, który nie widzi schematu. Zaznacz, że są to formalne zależności gry, nie model kliniczny.

## Materiały multimedialne i źródłowe 🌍

Sprawdzono publiczne metadane 26.12.2026. Nagrania nie zostały odtworzone, pobrane, skopiowane ani osadzone. Licencje ponownego użycia niepotwierdzone poza wymienionymi deklaracjami; nie reprodukujemy żadnych materiałów.

- MIT OpenCourseWare, Silvina Hanono, [Worked Examples: Truth Tables](https://www.youtube.com/watch?v=VHVsCE9XmQk), EN, 12.07.2019, zadania logiczne, deklarowana CC BY-NC-SA; tylko link.
- MIT OpenCourseWare, Albert R. Meyer, [Truth Tables](https://www.youtube.com/watch?v=_3WDzxt5p8c), EN, 12.09.2016, matematyczna logika, deklarowana CC BY-NC-SA; tylko link.
- Khan Academy, Sal Khan, [Prawdopodobieństwo sumy zdarzeń](https://pl.khanacademy.org/math/precalculus/x9e81a4f98389efdf%3Aprob-comb/x9e81a4f98389efdf%3Aaddition-rule-prob-precalc/v/addition-rule-for-probability), PL, data i język audio nieustalone, deklarowana CC BY-NC-SA. W zadaniu ćwiczymy jedynie zbiory; nie przypisujemy prawdopodobieństw bez rozkładu.
- Česká televize, [Dáme to! Množinové operace, číselné obory a zlomky](https://edu.ceskatelevize.cz/video/9268-dame-to-mnozinove-operace-ciselne-obory-a-zlomky), CZ, data nieustalona, działania na zbiorach.
- Česká televize, Marek Valášek w cyklu Škola doma, [Logické úlohy II](https://edu.ceskatelevize.cz/video/6055-skola-doma-9-tr-logicke-ulohy-ii), CZ, data nieustalona, ćwiczenia logiczne.
- AHRQ, [Implement Teamwork and Communication](https://www.ahrq.gov/hai/cusp/modules/implement/index.html), EN, strona przeglądnięta przez instytucję w lipcu 2018; ogólne tło przejrzystej komunikacji, nie przenosimy żadnych instrukcji klinicznych.

Nie kopiujemy grafik, animacji ani muzyki. W razie braku dostępu do materiału zadanie pozostaje kompletne bez zewnętrznych linków. Oddaj arkusze A–C, metrykę wersji, korektę D i opis tekstowy diagramu.
