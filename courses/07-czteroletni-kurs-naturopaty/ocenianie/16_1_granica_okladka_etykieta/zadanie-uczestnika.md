# 16.1 – Zadanie oceniane: granica, zagnieżdżenie i status udokumentowanej integralności

📚 Czteroletni kurs naturopaty, semestr II, temat 16.1. Zadanie teoretyczno-praktyczne z czytania informacji i rozpoznawania zakresu dokumentacji. Czas 145 minut, w tym 105 minut pracy na papierowych kartach. Materiał do recenzji dydaktycznej i statycznie przygotowany do przyszłego wykorzystania. Nie zawiera rzeczywistych danych, materiałów medycznych, sprzętu, instrukcji aseptyki, antyseptyki, sterylizacji, kontroli skuteczności, dezynfekcji ani zaleceń postępowania. Nie oceniamy żadnego produktu ani jego zdatności do użycia.

## Efekty kształcenia

Temat 16.1 obejmuje bezpieczne rozumienie różnicy pomiędzy procesem, zakresem udokumentowanej informacji i obiektem, którego informacja dotyczy. W profesjonalnym słownictwie CDC rozróżnia między innymi pojęcia dezynfekcji i sterylizacji. Nie uczymy się tutaj wykonywania tych procesów ani interpretowania wskaźników medycznych. Rozpatrujemy wyłącznie fikcyjne zagnieżdżone okładki dokumentów wystawy. Oceniana jest umiejętność czytania oznaczeń granic, identyfikowania warstw i zakresu wpisu, a nie umiejętność wykonywania procedur.

Po wykonaniu zadania uczestnik:
- rozróżnia identyfikator zbioru, identyfikator okładki zewnętrznej i wewnętrznej oraz identyfikator karty;
- określa, którego obiektu i której granicy dotyczy zapis o integralności;
- nie przenosi statusu z jednej warstwy na inną bez zapisanej podstawy;
- odróżnia dokumentację stanu, etykietę oraz informację historyczną od twierdzenia o aktualnym stanie;
- zachowuje rozróżnienie pomiędzy niezgodnością, brakiem danych i informacją potwierdzoną;
- przedstawia ograniczony do gotowych papierowych kart wniosek z porównania wersji.

## 🧩 Teoria: zagnieżdżone okładki i zakres zapisu

W rzeczywistych archiwach dokumenty mogą być organizowane w folderach, kopertach i większych opakowaniach ochronnych. Library of Congress i amerykańskie National Archives opisują tego typu struktury w swoich źródłach o archiwistyce. W zadaniu przywołujemy jedynie pojęcie zagnieżdżenia, a nie rzeczywiste techniki konserwatorskie. Nasza fikcyjna okładka jest symbolem w tabeli, a nie opisem produktu medycznego. Nie ma materiałów, które należy przygotować, skontrolować lub dopuścić do użycia.

Model składa się z zewnętrznego pudełka P, znajdującej się w nim wewnętrznej teczki T i karty K. Każdy element ma własny identyfikator. Zapis „P1 zawiera T1” nie mówi jeszcze, jakie karty ma T1. Jeżeli w dalszej części rejestru zapisano „T1 zawiera K1”, to można ustalić przypisanie karty do zewnętrznego pudełka. Zagnieżdżenie nie oznacza jednak, że każdy status przypisany P1 jest jednocześnie statusem T1 i K1. Istotna jest różnica między relacją zawierania a właściwością konkretnego obiektu.

Fikcyjna dokumentacja integralności ma trzy symbole: C oznacza, że w dokumencie zapisano kompletność określonej okładki w określonym wydaniu; N oznacza zapisaną niekompletność; U oznacza brak rozstrzygnięcia. Nie są to oznaczenia sterylności, nie odnoszą się do drobnoustrojów, skażenia lub bezpieczeństwa zdrowotnego. Symbol C dotyczy jakości papierowego opisu, a nie wartości biologicznej. W jednym wydaniu P może mieć C, T może mieć N, a K może być opisana osobno jako kompletna. Taka kombinacja jest dopuszczalna w naszej grze i nie stanowi sprzeczności: opisy dotyczą różnych granic. Nie należy jednak zastąpić wszystkich trzech pól symbolem C tylko dlatego, że znajduje się on na najbardziej zewnętrznej karcie.

Można też odróżniać etykietę od wpisu o stanie. Etykieta o treści „pełny komplet” może być nazwą typu zbioru, zaplanowanego składu lub historycznym nadrukiem. Dopiero dokument określający, czego dotyczy nazwa i w jakiej chwili została zweryfikowana, pozwala ustalić jej zakres. Nawet zgodność identyfikatora na etykiecie z identyfikatorem obiektu nie rozstrzyga, czy zawartość jest kompletna. Słowo występujące w nazwie nie jest samodzielnym dowodem spełnienia warunku.

Wersja rejestru ma znaczenie. Wydanie V1 może zawierać informację C dla P1, a wydanie V2 odnotować zmianę na N dla P1. Wtedy nie przepisujemy C z wcześniejszego rejestru jako potwierdzonego aktualnego wpisu. Jeśli V2 w ogóle nie zawiera pola opisującego T1, wcześniejsze C dla T1 może nadal być informacją historyczną, ale nie jest automatycznie nowym udokumentowanym wpisem. Podczas porównania rozdzielamy „ostatni znany zapis” i „zapis w aktualnej wersji”. To narzędzie uczciwej dokumentacji, nie instrukcja postępowania z rzeczywistym przedmiotem.

| Pole | Co opisuje | Czego nie rozstrzyga |
|---|---|---|
| P | Przypisanie i odrębny status pudełka | Statusu każdej teczki i karty |
| T | Przypisanie i odrębny status teczki | Statusu wszystkich elementów bez listy |
| K | Identyfikator i status karty | Stanu innych kart |
| E | Tekst etykiety, jej zakres i wersja | Aktualnej kompletności bez potwierdzenia |

Jeżeli rejestr obejmuje tylko P i T, nie możemy podać liczby potwierdzonych kart K. Możliwe jest natomiast policzenie liczby pudełek z potwierdzonymi wpisami. Dwa różne mianowniki mogą prowadzić do różnych ułamków: liczba kompletnych wpisów pudełek spośród wszystkich pudełek nie jest liczbą kompletnych wpisów kart spośród wszystkich kart. Zagnieżdżenie pomaga odczytać identyfikatory, ale nie upoważnia do zmiany jednostki analizy bez dodatkowej informacji.

![Cztery warstwy archiwum: pudełko, teczka, karta i etykieta](../../assets/16_1_granica_okladka_etykieta.svg)

*Rysunek 1. Autorska infografika statyczna; prostokąty są papierowym schematem zagnieżdżenia, nie opakowaniem wyrobu medycznego.*

```mermaid
flowchart TD
P[Pudełko P, odrębny wpis] --> T[Teczka T, odrębny wpis]
T --> K[Karta K, odrębny wpis]
E[Etykieta E: zakres i wersja] --> D[Ustal, do którego obiektu się odnosi]
P --> D
T --> D
K --> D
D --> G[Nie dziedzicz statusu bez dokumentacji]
```

Alternatywa tekstowa: pudełko może zawierać teczkę, ta może zawierać kartę. Każdy obiekt ma osobny identyfikator i wpis. Etykieta może dotyczyć określonej warstwy i wydania. Nie przypisujemy stanu jednej warstwy wszystkim pozostałym.

## Rozwiązany przykład

| P | Status P | T | Status T | K | Status K | Etykieta E |
|---|---|---|---|---|---|---|
| P1 | C | T1 | N | K1 | U | „P1 pełny komplet”, wyd. V1 |
| P1 | C | T2 | C | K2 | C | „P1 pełny komplet”, wyd. V1 |
| P2 | U | T3 | C | K3 | N | „T3”, wyd. V2 |

W pierwszych dwóch wierszach powtarza się P1, ponieważ zawiera dwie osobne teczki. To nadal jedno pudełko, ale dwa przypisania teczek. W całej tabeli są dwa pudełka, trzy teczki i trzy karty. P1 ma C, P2 U. Dwie teczki mają C, jedna N. Jedna karta ma C, jedna N i jedna U. Udział potwierdzonych wpisów C wśród pudełek wynosi 1/2, wśród teczek 2/3, a kart 1/3. Nie jest to wynik jakości medycznej; chodzi o statusy fikcyjnych wpisów.

Etykieta „P1 pełny komplet” występuje dwa razy, ale nie stanowi dodatkowego niezależnego wpisu C dla T1, T2 lub kart. Treść etykiety może opisywać zgrupowanie, a nie każdą kartę. W T1 zapisano N i karta K1 ma U. Nie ma podstawy do nadpisania tych danych. W P2 nie ma rozstrzygnięcia, choć T3 ma C. Nie przenosimy C w górę ani w dół zagnieżdżonej struktury. K3 ma N i ten wpis również nie musi zmieniać statusów P2 i T3, ponieważ każdy opis dotyczy własnego obiektu.

Poprawny komentarz: „P1 ma udokumentowaną kompletność wpisu dotyczącego pudełka. W jego obrębie T1 ma udokumentowaną niekompletność, a T2 udokumentowaną kompletność. Status K1 pozostaje nieznany”. To zdanie zachowuje wszystkie poziomy i nie ocenia rzeczywistych przedmiotów.

## Zadanie 1. Identyfikatory a warstwy (20 minut)

| P | Status P | T | Status T | K | Status K |
|---|---|---|---|---|---|
| A | C | A1 | C | a | U |
| A | C | A1 | C | b | N |
| A | C | A2 | U | c | C |
| B | N | B1 | C | d | C |
| B | N | B1 | C | e | U |

Ustal liczbę różnych pudełek, różnych teczek i różnych kart. Następnie wypisz osobno wszystkie identyfikatory, dla których zapisano C, N lub U na każdym poziomie. Policz odsetek wpisów C przy trzech odmiennych jednostkach analizy. Nie licz A1 podwójnie tylko dlatego, że zawiera dwie karty. Nie twórz również wspólnego miernika przez zsumowanie wszystkich wierszy różnych poziomów bez zdefiniowania pytania.

Napisz opis pudełka A: jego status, przypisane teczki i statusy kart w tych teczkach. Nie zmieniaj wpisu b na C ze względu na C A i A1. Dla B wyjaśnij, dlaczego N pudełka i C teczki mogą wystąpić równocześnie. W tym modelu brak kompletności jednej okładki nie oznacza automatycznie niekompletności innej. Wypisz oba fakty, nie ustalaj dodatkowej zależności.

## Zadanie 2. Etykieta a wpis (20 minut)

| Obiekt | Etykieta | Zakres etykiety | Wpis o stanie |
|---|---|---|---|
| P3 | „Komplet A” | nazwa zbioru | U dla P3 |
| T4 | „Pełna teczka” | tytuł typu teczki | N dla T4 |
| K7 | „K7” | identyfikator | C dla K7 |
| K8 | „K7 – kopia etykiety” | kopia nadruku | U dla K8 |

Dla każdego wiersza wypisz, czy treść etykiety jest nazwą typu, identyfikatorem czy kopią nadruku. Oddziel status wpisu. Zaznacz, gdzie etykieta sugeruje słownie pełność, lecz dokument nie potwierdza pełności. Nie przypisuj tytułowi etykiety roli zweryfikowanego dowodu. W przypadku K8 określ, czy istnieje podstawa do przypisania mu statusu C z karty K7. 

Przygotuj dla każdego elementu nową propozycję podpisu, która zawiera nazwę, jej zakres i udokumentowany status. Nie zmieniaj oryginalnej treści etykiet, jedynie dopisz opis. Prowadzący proponuje skreślić słowa „kopia etykiety”, ponieważ K8 wygląda podobnie do K7. Wyjaśnij, dlaczego zgubilibyśmy informację o pochodzeniu nadruku. W modelu nazwa kopii nie jest kopią faktycznego stanu obiektu.

## Zadanie 3. Zmiana wydania i ostatni znany wpis (20 minut)

| Element | V1 | V2 | V3 |
|---|---|---|---|
| P4 | C | N | brak pola |
| T5 | C | brak pola | U |
| K9 | U | C | N |

Dla każdego elementu i każdego wydania opisz, czy status został zapisany. Dla V3 wypisz w osobnych kolumnach: aktualny wpis w V3, ostatni znany wcześniejszy wpis, jego wersję. Rozróżnij aktywny wpis U i całkowity brak pola. W przypadku P4 nie wpisuj C w V3, skoro V2 zawiera N, ale też nie nazywaj N „nowym potwierdzeniem w V3”. W T5 status U jest jawny w V3, a w V2 brak pola nie oznaczał N.

Dodatkowo rozważ kopię V3, która automatycznie uzupełniła wszystkie brakujące pola z V1, bez oznaczenia pochodzenia. Wypisz konkretną niezgodność, która powstałaby w opisie P4. Przygotuj poprawiony podpis pozwalający odbiorcy ustalić, które dane są aktualnymi zapisami, a które starszymi informacjami. Nie zmieniaj znaczenia źródłowego dokumentu.

## Zadanie 4. Zakres całej kolekcji i brakujące wpisy (20 minut)

Rejestr podaje trzy pudełka. W P5 znajdują się dwie teczki T6 i T7, w P6 jedna teczka T8, w P7 nie ma listy teczek. Własne statusy pudełek: P5 C, P6 C, P7 U. Statusy T6 C, T7 U, T8 N. T6 ma dwie karty o statusach C i U. T7 ma jedną kartę C. T8 ma jedną kartę N. Liczba kart w P7 jest nieznana.

Oblicz udział potwierdzonych C wśród trzech pudełek i wśród trzech znanych teczek. Dla czterech znanych kart oblicz udział C. Wyjaśnij, dlaczego żadnego z tych ułamków nie można przedstawić jako kompletny udział C wśród wszystkich teczek lub kart całej kolekcji. Wymień, co wiadomo o P7 i jakiej informacji potrzebuje opis liczebności. Nie wpisuj, że P7 zawiera zero kart, jeżeli brak listy.

Następnie w fikcyjnej korekcie ujawniono, że P7 zawiera jedną teczkę T9 z jedną kartą K10. Oba nowe wpisy mają U. Zaktualizuj mianowniki dla teczek i kart, a potem sprawdź udziały C. Nie zmieniaj licznika, jeśli nie pojawił się nowy wpis C. Uzasadnij, że zmiana udziału może wynikać z rozszerzenia dokumentacji, a nie zmiany stanu poszczególnych obiektów.

## Zadanie 5. Recenzja konfliktu między dokumentami (25 minut)

| Rejestr | P | T | K | Wpis |
|---|---|---|---|---|
| R1 | P8 | T10 | K11 | T10 C |
| R2 | P8 | T10 | K11 | K11 N |
| R3 | P8 | T11 | K11 | K11 C |
| R4 | P8 | T10 | K12 | T10 C |

Przyjmij, że wszystkie cztery wpisy mają ten sam numer wydania. W pierwszej kolejności wskaż, które wpisy dotyczą różnych elementów i nie muszą sobie przeczyć. Porównaj R1 z R2. Następnie sprawdź R2 i R3: jaki element znajduje się w obu wpisach pod różnymi przypisaniami i z odmiennymi statusami? Ustal, czy konflikt dotyczy statusu, przypisania czy obu. Nie rozstrzygaj, który dokument jest prawdziwy. Zwróć uwagę, że R1 i R4 powtarzają C tej samej teczki w odniesieniu do różnych kart: nie oznacza to dwóch teczek C.

Zredaguj krótką notatkę o konflikcie, zawierającą identyfikator K11, obie wartości statusu, oba przypisania i informację o braku rozstrzygnięcia. Następnie przygotuj warunkowe opisy dwóch wariantów: jeśli R2 jest poprawny, jaki jest status i przypisanie K11; jeśli R3 jest poprawny, jakie są wartości. W obu wariantach nie zmieniaj pola T10 C na podstawie statusu karty, ponieważ dotyczy innego elementu. Zakończ zdaniem wyznaczającym granice wniosku: wszystkie etykiety są fikcyjnymi zapisami i nie odnoszą się do medycznego statusu lub bezpieczeństwa.

## Materiały, zasady oddania i źródła

📝 Oddaj pięć tabel lub równoważne opisy tekstowe, rachunki ułamków oraz notatkę o konflikcie. Nie trzeba wykonywać rysunków ręcznych; można opisać relacje słowami. Oceniane są wyłącznie uzasadnienia na podstawie danych. [Odrębny klucz prowadzącego](klucz-prowadzacego.md), [12 pytań GIFT](../../question-bank/16_1.gift), [H5P: cztery warstwy archiwum](../../h5p/16_1_cztery_warstwy_okladki.h5p) — cztery pola, cztery fazy przewijania, opcjonalna krótka niema animacja, trzy pytania z feedbackiem oraz tekstowy odpowiednik. Pakiet sprawdzony statycznie; import i render Moodle niezweryfikowane.

Źródła pojęciowe: [CDC Glossary — Infection Control](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/glossary.html), EN, wyłącznie rozróżnienie terminów medycznych, nie procedury; [Library of Congress, Preservation Object Housing](https://guides.loc.gov/preservation-object-housing), EN; [National Archives, Paper-Based Records](https://www.archives.gov/preservation/holdings-maintenance/paper), EN, oraz [Archiwa Państwowe, Konserwacja archiwaliów](https://archiwa.gov.pl/poznaj/zabezpieczanie-archiwaliow/konserwacja-archiwaliow/), PL; dostęp 27.12.2026. Zagnieżdżone karty są autorskim modelem, nie normą konserwatorską lub medyczną.

Materiały publiczne (tylko linki; metadane zweryfikowane 27.12.2026; nagrań nie odtwarzano, prawa ponownego użycia niepotwierdzone):
- [Preserving Family Records – Part 2](https://www.youtube.com/watch?v=BpYEf8hE4VY), Provincial Archives of Alberta, Kanada, EN, 26.06.2020; typy teczek i okładek archiwalnych.
- [10 consejos de conservación preventiva de documentos](https://www.youtube.com/watch?v=XS8BCeb3sJk), Archivo Nacional de Costa Rica, Kostaryka, ES, ok. 2019; materiały archiwalne.
- [Tareas de conservación en el archivo histórico provincial de Alicante](https://www.youtube.com/watch?v=JqayksG37Sk), archiwum Alicante, Hiszpania, ES, ok. 2024, autor kanału niepotwierdzony.
