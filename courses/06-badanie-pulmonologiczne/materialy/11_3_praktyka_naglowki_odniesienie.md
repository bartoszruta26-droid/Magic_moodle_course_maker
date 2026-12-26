# 🧩 11.3 — Praktyka formująca: dostępny przekaz tabelaryczny i jednoznaczne odniesienie

Samodzielny, nieoceniany materiał dodatkowy kursu badania pulmonologicznego, moduł 11.3 (komunikacja i dostępność). Cel: zachować znaczenie neutralnej informacji organizacyjnej przy zmianie sposobu prezentacji tabeli na tekst liniowy oraz rozpoznać, czy każdy komunikat nadal wskazuje właściwy przedmiot, cechę i kontekst. To nie jest opracowanie dotyczące rozpoznawania niepełnosprawności, pomiaru funkcji oddechowej, terapii ani wyboru urządzeń wspomagających. Nie badamy ludzi, nie gromadzimy danych osobowych i nie tworzymy rzeczywistych dokumentów opieki zdrowotnej. Wszystkie osoby, identyfikatory, miejsca, arkusze i liczby są fikcyjne. Wartości oznaczają wyłącznie stan dostępności materiałów w szkoleniowym archiwum papierowym.

Po wykonaniu zadań uczestnik potrafi:
- zidentyfikować tabelę, jej wiersze, kolumny oraz kontekst konkretnej komórki;
- przekształcić tabelę w czytelne zdania bez zmiany jej faktów;
- zachować odrębne znaczenie T, N, B oraz rozpoznać utratę nagłówka;
- porównać dwie postaci informacji według relacji, a nie podobieństwa wyglądu;
- wyjaśnić przyczynę niejednoznaczności bez oceniania czytelnika;
- stworzyć neutralną kartę korekty, w której brak potwierdzenia nie oznacza odmowy ani braku zdolności.

## 1. Teoria: co oznacza pojedyncza komórka?

Komunikat może mieć dwie postacie: zestawienie przestrzenne, w którym relacje danych wynikają z nagłówków, lub opis liniowy, w którym te same relacje trzeba jawnie nazwać. Nie każda osoba korzysta z dokumentu w identyczny sposób. Można czytać go wzrokiem, z powiększeniem, za pomocą czytnika ekranu, poprzez wybrany fragment tekstowy lub z pomocą drugiej osoby. Nie wnioskujemy o potrzebach człowieka z etykiety, diagnozy czy rodzaju korzystanego urządzenia; w tym ćwiczeniu nie występują realne osoby. Projektujemy informację, którą da się odczytać bez znajomości układu graficznego.

[W3C Web Accessibility Initiative, Tables Tutorial](https://www.w3.org/WAI/tutorials/tables/) wskazuje, że znaczenie komórek tabeli powinno być powiązane z odpowiednimi nagłówkami. Poradnik [Tables with Two Headers](https://www.w3.org/WAI/tutorials/tables/two-headers/) omawia przypadki, w których dla jednej wartości istotne są nagłówki wiersza i kolumny. Publiczny poradnik Ministerstwa Cyfryzacji [Tabele](https://www.gov.pl/web/dostepnosc-cyfrowa/tabele) zwraca uwagę na strukturalne oznaczenie nagłówków i czytelność prostszych zestawień. To wskazówki dostępności treści cyfrowej, a nie procedury medyczne, kryteria kliniczne lub interpretacja obowiązków prawnych danej placówki. W zadaniach nie tworzymy ani nie modyfikujemy oprogramowania. Ćwiczymy na papierze znaczenie zależności.

Ustalamy cztery pola robocze:

| Kod | Znaczenie | Pytanie |
|---|---|---|
| O | obiekt informacji | o której karcie lub materiale mówimy? |
| C | cecha | którego warunku dotyczy zapis? |
| W | wartość | jaka odpowiedź została odnotowana? |
| K | kontekst | w jakiej wersji lub określonym zakresie? |

Status T oznacza potwierdzono, N zaprzeczono, B brak informacji. T dotyczące jednej cechy nie przechodzi automatycznie na drugą. Wartość T bez nagłówków O i C nie wskazuje ani obiektu, ani właściwości, których dotyczy. B nie oznacza, że osoba czegoś nie potrafi lub odmawia; w modelu opisuje brak odpowiedniego zapisu. Brak danych, zachowana komórka i utracony nagłówek są trzema różnymi sytuacjami. K określa zakres, np. wersję katalogu. Zmiana układu tabeli nie musi zmieniać treści, jeśli każdy związek O–C–W–K zostaje zachowany. W identycznie wyglądającym dokumencie treść może być różna po zamianie dwóch nagłówków. Porównanie ma zatem odnosić się do znaczenia, nie do układu graficznego.

```mermaid
flowchart TD
 A["K: wersja i zakres"] --> B["O: obiekt"]
 B --> C["C: cecha"]
 C --> D["W: odnotowany status"]
 D --> E["Jasne zdanie z pełnym odniesieniem"]
 E --> F["Porównanie z właściwą tabelą źródłową"]
```

Alternatywa: najpierw ustal wersję zestawienia, następnie odczytaj obiekt oraz cechę, potem wartość i sformułuj zdanie zawierające wszystkie elementy. Porównaj z odpowiednią komórką źródłową, bez zmieniania danych. Nie jest to opis czynności klinicznej ani procedury testowania rzeczywistej osoby.

## 2. Rozwiązany przykład: dwie postacie tej samej informacji

Fikcyjna pracownia informacyjna przygotowuje zestaw materiałów do spotkania o organizacji zajęć. W wersji K1 zawarto trzy pozycje, z których każda ma dwie cechy. Nie chodzi o materiały medyczne.

| Materiał, K1 | Tekst prosty (P) | Opis liniowy (L) |
|---|---|---|
| A | T | B |
| B | N | T |
| C | T | N |

Poprawna alternatywa liniowa: „W katalogu K1, materiał A — tekst prosty potwierdzony, opis liniowy nieustalony. Materiał B — brak tekstu prostego według zapisu, opis liniowy potwierdzony. Materiał C — tekst prosty potwierdzony, brak opisu liniowego według zapisu”. Każde zdanie orientuje odbiorcę, którego obiektu i cechy dotyczy status. Nie wyciągamy wniosku, że materiał A jest dostępny dla każdej osoby, ponieważ opisano wyłącznie dwie cechy, a nie wszystkie warunki faktycznego dostępu.

W drugiej, wadliwej alternatywie widnieje: „A: T, B. B: N, T. C: T, N”. Osoba, która nie ma oryginalnego nagłówka kolumn P/L, nie może rzetelnie odczytać, czy pierwszy status dotyczy tekstu prostego czy opisu liniowego. Litery zachowano, lecz utracono ich odniesienie. Można odtworzyć sześć pozycji, a mimo to zero z nich ma w tej wersji w pełni jawnie opisaną cechę. Jeżeli obok opublikowano nagłówek „kolejno P i L” oraz wskazano K1 i takie same identyfikatory materiałów, wówczas powiązanie staje się możliwe do odtworzenia. Nie potrzebujemy wielokrotnego powtarzania długich informacji w każdym zdaniu, jeśli kontekst jest jawny i jednoznacznie zachowany. Prostota nie oznacza usuwania znaczenia.

Trzecia karta przedstawia transpozycję: wiersze to cecha P i L, kolumny to A, B i C. Odpowiednie wartości zapisano pod P jako T,N,T i pod L jako B,T,N. Układ jest odmienny od wersji pierwszej, ale każde powiązanie zachowane: np. O=B, C=L, W=T, K=K1. Nie trzeba uznawać zmiany układu za zmianę faktu. W tabeli istnieją trzy pola T, dwa N i jedno B; zachowanie tych liczności nie dowodzi jednak, że wszystkie wartości przypisano właściwym cechom i obiektom. Można zamienić statusy między komórkami, zachować te same sumy i zniekształcić informację.

Gdy w trakcie analogicznego papierowego ćwiczenia ktoś nie potrafi ustalić znaczenia pojedynczej litery, nie przypisujemy mu braku zdolności rozumienia. Powód może tkwić w uszkodzonym kontekście przekazu. Zamiast powtarzać niejasne znaki, najpierw odzyskujemy ich prawdziwe odniesienie z odpowiedniej wersji źródła. Nie uzupełniamy nagłówka domysłem i nie żądamy wyjaśnień dotyczących zdrowia osoby.

## 3. Ćwiczenia samodzielne

### Zadanie A — kompletne odniesienie

W wersji K2 dostępny jest papierowy katalog trzech ogłoszeń. Cecha F oznacza „wersja z pełnym tytułem”, cecha S — „samodzielny tekst alternatywny”.

| Ogłoszenie, K2 | F | S |
|---|---|---|
| D | T | N |
| E | B | T |
| F1 | N | B |

Zapisz sześć jednostkowych zdań, w każdym uwzględnij obiekt, cechę, wartość i wersję albo wprowadź jednoznacznie kontekst wspólny dla całego opisu. Liczba liter T, N i B nie mówi, które ogłoszenie i która cecha zostały opisane. Następnie zapisz osobno, co rzeczywiście potwierdzono o E i czego nie ustalono. Nie zastępuj B słowem „nie ma”, ponieważ w modelu to wartość nieustalona. Nie wnioskuj o faktycznych możliwościach odbiorcy.

### Zadanie B — powiązanie po transpozycji

W katalogu K3 są trzy materiały M, N1 i O1, oraz dwie cechy L i T1. Wiersz M zawiera T,N; N1 zawiera B,T; O1 zawiera N,B. Sporządź alternatywną tabelę, w której cechy stanowią wiersze, a materiały kolumny. Następnie sprawdź relację N1–T1 i O1–L. Wyjaśnij dlaczego poprawna transpozycja nie zmienia tych dwóch statusów. Jeśli po transpozycji nadal zliczasz dwa T, dwa N i dwa B, czy to wystarcza do potwierdzenia zgodności wszystkich sześciu relacji? Wskaż jeden dodatkowy test na papierze.

### Zadanie C — zachowane wartości, utracony nagłówek

Dwie wersje liniowe opisują te same dwie pozycje E1 i E2 katalogu K4. R1: „cechy w kolejności W1,W2; E1 T,N; E2 B,T”. R2: „E1 T,N; E2 B,T”. W obydwu zachowano identyfikatory obiektów, sekwencje liter oraz oznaczenie K4. W R2 nie podano cech.

Wypisz, które informacje zachowano w każdej wersji. Czy z R2 można potwierdzić, że E1 ma W1=T, czy trzeba najpierw sprawdzić nagłówek? Podaj dwie możliwe kolejności cech zgodne z samym zapisem R2 i pokaż, jak zmieniają przypisanie E1. Nie uznawaj żadnej kolejności w ciemno za prawdziwą. Zapisz krótki wniosek: wartości są zachowane jako ciąg, ale zakres konkretnej cechy pozostaje nieustalony.

### Zadanie D — wersja i kontekst

W K5 katalog informuje: „Materiał X — czytelny tytuł T, opis liniowy N”. W K6: „Materiał X — czytelny tytuł T, opis liniowy T”. K7 zawiera tylko zdanie „Materiał X — opis liniowy T”, ale nie podano, czy dotyczy wersji K5 lub K6, czy nowej sytuacji. Sporządź dwie notatki: co zmieniło się między K5 i K6, oraz co wiadomo w samym K7. Czy informacja K7 pozwala dowodzić statusu w K5? Dlaczego ważne jest zachowanie kontekstu nawet przy powtarzających się tytułach i identyfikatorach? Nie przypisuj braku wersji odbiorcy dokumentu; jest to brak źródłowego zapisu.

### Zadanie E — cztery niejasne komunikaty

Na kartkach P1–P4 podano:
- P1: „T”;
- P2: „Materiał B, T”;
- P3: „Materiał B, opis liniowy T”;
- P4: „K6, materiał B, opis liniowy T”.

Dla każdej kartki określ, które z pól O,C,W,K są dostępne, a które nieznane. Policz, ile pól opisano na każdej; nie interpretuj tej liczby jako miary umiejętności czytelnika. Czy P4 może być błędne mimo kompletu pól? Co należałoby porównać, aby ocenić rzetelność? Przepisz P3 w taki sposób, aby nie wymyślić numeru wersji. Jeżeli nie ma podstawy do dopisania K, jasno nazwij brak.

### Zadanie F — korekta komunikatu bez osądu

W fikcyjnym zespole ktoś stwierdza: „Odbiorca nie potrafił zrozumieć zapisów T,N, więc nie może skorzystać z materiału”. Wiemy tylko, że tekst alternatywny nie zawierał nazw kolumn, a odbiorca zapytał, czego dotyczą litery. Przygotuj krótką odpowiedź: oddziel potwierdzony fakt o treści przekazu, nieustaloną interpretację zdolności osoby i możliwą poprawę dokumentu. Następnie zapisz prostą alternatywę z pełnym kontekstem dla dwóch pierwszych wierszy tabeli K1. Nie zgaduj diagnozy, nie proś odbiorcy o ujawnienie prywatnych informacji i nie przypisuj mu odmowy. Gdy po korekcie nadal nie ma odpowiedzi, zanotuj brak danych o rezultacie komunikacji, a nie niepowodzenie konkretnej osoby.

[Klucz i rubryka samooceny](11_3_praktyka_naglowki_odniesienie_klucz.md) · [12 pytań samosprawdzenia](11_3_praktyka_naglowki_odniesienie_samosprawdzenie.md).

## 4. 🎬 Mapa interaktywna i alternatywa

[Pakiet H5P](../h5p/11_3_praktyka_naglowki_odniesienie.h5p) · [Autorska infografika statyczna SVG](11_3_praktyka_naglowki_odniesienie.svg).

Mapa zawiera cztery punkty do odkrywania, cztery nieruchome etapy, osadzoną animację GIF jednokrotnego przebiegu (4 sekundy) oraz dwa pytania z informacją zwrotną. Pokazuje, w jakim zakresie pojedyncza litera T nabiera znaczenia po dołączeniu O,C i K. Tekstowa alternatywa: odczytaj K1, materiał B, cecha L, status T; zapisz pełne zdanie i porównaj z przykładem. Wykonaj A i C na kartce, jeżeli animacja lub sterowanie nie jest dostępne. Nie zawiera danych, obrazów medycznych ani nagrań. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle i nie potwierdzono renderu, rzeczywistej obsługi klawiaturą czy dostępności w docelowej wersji. Wymaga zgodnych bibliotek.

## 5. Źródła i materiały pomocnicze

W3C WAI [Tables Tutorial](https://www.w3.org/WAI/tutorials/tables/), [Tables with Two Headers](https://www.w3.org/WAI/tutorials/tables/two-headers/), [Caption & Summary](https://www.w3.org/WAI/tutorials/tables/caption-summary/); polskie Ministerstwo Cyfryzacji [Tabele](https://www.gov.pl/web/dostepnosc-cyfrowa/tabele), [Jak zwiększyć dostępność cyfrową dokumentów tekstowych](https://www.gov.pl/web/dostepnosc-cyfrowa/jak-zwiekszyc-dostepnosc-cyfrowa-dokumentow-tekstowych). Materiały dotyczą projektowania informacji, nie reguł klinicznych i nie ustalają prawnego statusu konkretnej instytucji.

Multimedia, zweryfikowane publiczne opisy i adresy 26.12.2026:
1. W3C WAI, [Understandable Content](https://www.w3.org/WAI/perspective-videos/understandable/), EN, seria ok. 2019 r., data konkretnego wydania nieustalona; dostępny opis tekstowy i transkrypcja. Pytanie: czy samo rozpoznanie znaku oznacza zrozumienie relacji?
2. W3C WAI, [Clear Layout and Design](https://www.w3.org/WAI/perspective-videos/layout/), EN, data nieustalona; materiał z opisem tekstowym i alternatywną narracją. Rozpoznaj cel nagłówków.
3. USA, Web AccessibilityISU, [NavigatingTables Using a Screen Reader](https://www.youtube.com/watch?v=TURSPXFsnlY), EN, około 2025 r. Opis materiału dotyczy odczytywania tabel; nie wymagamy korzystania z czytnika.
4. [PDF Accessibility: Tables](https://www.youtube.com/watch?v=hWyjI0S4cxI), EN, około 2019 r., publiczny opis o powiązaniu nagłówków i komórek; autor i dokładna data nieustalone w dostępnym opisie. Tylko porównanie koncepcji, bez kopiowania nagrania.

Nie potwierdzono odtworzenia lub licencji do powielania materiałów, więc tylko linkujemy. PL źródła urzędowe i EN multimedia w tym wydaniu; nie wymyślamy odnośników w innych językach. Tekst i własny diagram stanowią samodzielną alternatywę. Praktyka nie mówi, jakie rozwiązanie dostępności jest odpowiednie dla konkretnej osoby; takie potrzeby należy poznawać indywidualnie, z poszanowaniem autonomii. Nie zmieniono istniejących lekcji ani oceniania.
