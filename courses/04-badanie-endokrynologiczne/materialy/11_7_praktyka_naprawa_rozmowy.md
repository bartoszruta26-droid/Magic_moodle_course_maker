# 11.7 — Ćwiczenie formujące: naprawa przerwanej komunikacji zdalnej

**Nieoceniane, samodzielne zadanie papierowe** do tematu [Telemedycyna w endokrynologii](../11_7_telemedycyna_w_endokrynologii.md). Wszystkie wiadomości dotyczą wyłącznie wymyślonej organizacji zajęć o bibliotece papierowych kart. Nie zawierają informacji medycznych. Nie wykonujemy badań, nie oceniamy stanu zdrowia ani nie ćwiczymy decyzji terapeutycznych. Nie przesyłamy rzeczywistych wiadomości.

## 🎯 Zadanie i teoria

Zdalna wymiana informacji ma różne warstwy: techniczne przekazanie wiadomości, jej odczyt przez zamierzonego odbiorcę, rozpoznanie właściwego pytania oraz treściową odpowiedź. Utrata połączenia może przerwać którykolwiek z tych etapów. Wymiana asynchroniczna może z kolei dostarczyć wiadomości w kolejności różnej od kolejności ich napisania. Nie jest to dowód, że jedna forma komunikacji jest ogólnie lepsza od drugiej.

Organizacja rozmowy obejmuje także dostępność: napisy, jednoznaczne oznaczenia mówców, tekstowe odpowiedniki diagramów oraz możliwość kontynuacji wybranym kanałem. Samo wygenerowanie napisu nie dowodzi jego poprawności. W3C WAI zwraca uwagę na potrzebę właściwego przekazania zarówno treści wypowiedzi, jak i niezbędnych informacji o dźwięku lub osobie mówiącej. W tym ćwiczeniu nie oceniamy żadnej platformy ani nie projektujemy systemu telemedycznego; uczymy się odróżniać zdarzenia komunikacyjne na papierze.

AHRQ w materiałach dotyczących komunikacji rozróżnia sprawdzanie odbioru i rozumienia wiadomości. Wykorzystujemy tutaj wyłącznie ogólną zasadę komunikacyjną, w neutralnym zadaniu szkolnym. Odniesienie do identyfikatora wiadomości i jej odpowiedzi ma z kolei analogię w RFC 5322, dotyczącym poczty internetowej. Nie jest to zalecenie techniczne ani norma, którą automatycznie można przenieść na każdy kanał.

| Kod papierowy | Znaczenie | Czego nie dowodzi |
|---|---|---|
| D | Kartka dotarła do skrzynki | Że zamierzona osoba ją odczytała |
| O | Osoba potwierdziła zapoznanie się z konkretną kartą | Że przyjęła wszystkie interpretacje |
| R | Odpowiedź odnosi się do konkretnego pytania | Że jest poprawna lub wyczerpująca |
| Z | Własnymi słowami odtworzono ustaloną część organizacji | Że rozstrzygnięto inne nieporuszone sprawy |
| ? | Brak podstaw do ustalenia zdarzenia | Że zdarzenie nie zaszło |

Rozpoznawanie pytania jest odrębnym etapem. Odpowiedź „tak” bez znanego odniesienia może pasować do dwóch różnych pytań. Odpowiedź zawierająca odwołanie do Q2 nadal może błędnie rozumieć Q2. Ogólne potwierdzenie „widzę wiadomości” nie zastępuje odpowiedzi na pytanie. Nie dopisujemy brakującego związku na podstawie samego czasu.

![Cztery pola D, O, R i Z z przykładami zdarzeń oraz znak zapytania.](11_7_praktyka_naprawa_rozmowy.svg)

```mermaid
flowchart TD
 D[D: dostarczenie] --> O[O: potwierdzenie odbiorcy]
 O --> R[R: odpowiedź z odniesieniem]
 R --> Z[Z: wyjaśnienie własnymi słowami]
 R --> Q{Niejednoznaczność?}
 Q -->|tak| A[Uściślij pytanie i wersję]
 A --> R
 Q -->|brak danych| B[Zapisz nieustalenie]
```

Alternatywa: model rozróżnia dostarczenie, reakcję odbiorcy, odpowiedź na konkretne pytanie i sprawdzenie zrozumienia. Niejednoznaczność prowadzi do uściślenia; jeżeli braku nie da się rozstrzygnąć, zapis pozostaje otwarty. Strzałki pokazują możliwy przebieg naprawy, nie regułę, że każdy etap wystąpił w rzeczywistej rozmowie.

## 📝 Przykład W — dwie koperty i jedno „tak”

Prowadząca P wysyła kartę Q1: „Czy zestaw A ma być w poniedziałkowym folderze?”. Po przerwie wysyła Q2: „Czy opis B ma być na osobnej kartce?”. W notatkach zapisano kolejno:

| Zdarzenie | Treść |
|---|---|
| E1 | Q1 pojawiła się w fikcyjnej skrzynce |
| E2 | Q2 pojawiła się w tej skrzynce |
| E3 | U potwierdza „widziałem Q1” |
| E4 | Przychodzi osobna karta U: „tak” |
| E5 | U dopisuje „odpowiedź do Q2: opis B osobno” |
| E6 | U wyjaśnia „na osobnej kartce opis B; nie ustaliliśmy jeszcze folderu A” |

E1 i E2 pozwalają zaznaczyć D dla obu pytań. E3 potwierdza O dla Q1, ale nie odpowiedź na Q1. E4 nie ma odniesienia: może być odpowiedzią na Q1 albo Q2. E5 przypisuje odpowiedź do Q2, a E6 zawiera odtworzenie wybranego ustalenia własnymi słowami. Zapis końcowy: Q2 wyjaśnione, Q1 otwarte. Nie wolno uznać dwóch pytań za zamknięte tylko dlatego, że są dwie technicznie dostarczone kartki.

Można sformułować neutralną naprawę: „Dziękuję za odpowiedź dotyczącą B. Pozostało osobne pytanie o folder A; czy wolisz wrócić do niego pisemnie?”. Nie trzeba domagać się ponownego opowiadania całej wcześniejszej rozmowy, jeśli brak dotyczy jednego określonego zdania. Nie interpretujemy ciszy jako odmowy czy zgody. Jeżeli odpowiedź nie nadejdzie, stan Q1 pozostaje otwarty.

## 🧩 Stacje do samodzielnej pracy

Przygotuj trzy kartki: zapis zdarzeń, odpowiedzi powiązane z pytaniami i notatka końcowa. Nad każdym ustaleniem umieść identyfikator pytania oraz wersję. W każdym zadaniu wskaż nie tylko rozwiązanie, lecz także przesłankę i granicę wniosku. Zapisuj fikcyjne odpowiedzi na papierze; nie nawiązuj kontaktów z innymi osobami.

### A. Kolejność powstania a kolejność dostarczenia

P tworzy Q3 o treści „Czy atlas X leży na półce 1?” i Q4 „Czy plansza Y leży na półce 2?”. U sporządza R3 z odwołaniem do Q3, ale umieszcza w nim odpowiedź „atlas X na półce 3”. R4 zawiera odwołanie do Q4 i informację „plansza Y na półce 2”. Kartki docierają w kolejności R4, R3. Osobny znacznik D(Q3), D(Q4) dotyczy dostarczenia obu pytań, a notatka U mówi „odczytałem je obie”. P odczytuje R4 i R3; jeszcze nie odpowiedział na nie.

A1. Sporządź tabelę Q3 i Q4 z polami D, O, R oraz treścią R. Zapisz kolejność dostarczenia oddzielnie od związku odpowiedzi z pytaniem. Wyjaśnij, dlaczego pierwsza dostarczona odpowiedź nie musi należeć do pierwszego pytania.
A2. Czy R3 jest poprawnie powiązana z Q3 mimo odmiennego numeru półki? Czy można uznać informację za automatycznie prawdziwą? Wskaż różnicę między adresatem pytania, związkiem odpowiedzi i jej treścią.
A3. Na trzeciej kartce R5 widnieje tylko „dobrze”, bez identyfikatora. Opisz dwie możliwe interpretacje i zaznacz, czego brakuje do wyboru jednej z nich. Nie zmieniaj istniejących R3 i R4.
A4. Dopisz fikcyjną wiadomość porządkującą: kto pyta o co, które odpowiedzi już otrzymał i które zdanie wymaga doprecyzowania. Zastosuj pytanie otwarte bez sugerowania odpowiedzi.
A5. Pomyśl o wariancie, w którym R3 jeszcze nie dotarła. Jak zmieniłby się wpis D, R i ? w zależności od tego, czy posiadasz dowód powstania kartki? Zapisz osobno brak w skrzynce i brak wiedzy o jej sporządzeniu.
A6. Przygotuj tekstową notatkę na jedną stronę dla czytelnika, który nie widział układu kartek na stole. Nie stosuj wyłącznie strzałek. Nie przypisuj pewności informacjom spoza kart.

### B. Przerwa w rozmowie i naprawa wybranego fragmentu

Dwie wymyślone osoby rozmawiają o instrukcji ekspozycji. Karta B1: P wypowiada „plansze czerwone w gablocie A”. B2: U odpowiada „odnotowuję czerwone w A; co z niebieskimi?”. B3: P zaczyna odpowiedź, ale zapis urywa się po słowach „niebieskie...”. B4: platforma pokazuje wznowienie połączenia. B5: U mówi „słyszę cię teraz”. B6: P pisemnie przekazuje „niebieskie na stojaku B”. B7: U odpowiada „czerwone w A, niebieskie na stojaku B”.

B1. Wskaż, które zdanie było jasne przed przerwą, które pytanie powstało w tym momencie i co pozostało nieustalone w B3. Nie zgaduj brakującego końca wypowiedzi.
B2. Rozdziel techniczny stan połączenia B4 i potwierdzenie odbiorcy B5. Czy któreś z nich zawiera odpowiedź o niebieskich planszach? Uzasadnij.
B3. W jakim zakresie B6 naprawia brak? Czy wprowadza nową wersję czerwonych plansz? Przytocz identyfikatory, których sprawa dotyczy.
B4. Porównaj B2 i B7. Co zostało odtworzone w B7 własnymi słowami lub równoważną krótką treścią, a czego ta karta nadal nie rozstrzyga? Pomyśl np. o sposobie przytwierdzenia planszy, o którym nie było mowy.
B5. Alternatywny wariant B7 brzmi „wszystkie w A”. Przygotuj odpowiedź P, która koryguje własne wyjaśnienie bez przypisywania U braku uwagi. Podaj krótkie nowe sformułowanie i poproś o odtworzenie jedynie niejasnego fragmentu.
B6. Zaproponuj równorzędną wersję dla uczestnika, który preferuje tekst: dwie numerowane linie i pole „potwierdzenie”. Wyjaśnij, dlaczego nie wolno oznaczać ich jako przeczytanych automatycznie z faktu zapisania.

### C. Dwie wersje tego samego pytania

Organizatorka P przygotowuje rozmowę o katalogu fikcyjnych rysunków. Q5 v1: „Czy kartę R umieścić w szufladzie A?”. Następnie tworzy Q5 v2: „Czy kartę R umieścić w szufladzie B zamiast A?”. C1: skrzynka U zawiera obie wersje. C2: U odnotowuje, że odczytał v1. C3: U przesyła „tak” z odniesieniem wyłącznie do v1. C4: P widzi to potwierdzenie już po utworzeniu v2. C5: U otrzymuje dodatkowe objaśnienie, że nowa wersja zastępuje poprzednią. C6: U jeszcze nie odpowiada.

C1. Utwórz dwuwierszową tabelę statusu Q5 v1 i v2. Rozróżnij treść, dostarczenie, potwierdzenie odczytu i zakres odpowiedzi. Nie oznaczaj v2 jako zaakceptowanej.
C2. Czy odpowiedź „tak” do v1 jest automatycznie zgodą na v2, jeśli dotyczy tego samego obiektu R? Wyjaśnij różnicę między identyfikatorem obiektu a wersją pytania.
C3. Co można stwierdzić o odpowiedzi do v1 po C5? Zachowaj ją jako historyczną informację; nie używaj jej do rozstrzygania aktualnej wersji. Narysuj tabelę lub strzałki.
C4. Ułóż nowe neutralne pytanie P o v2 z jasnym wskazaniem, że dotyczy ono zastąpienia wersji. Nie proponuj zaznaczenia odpowiedzi w imieniu U.
C5. W innym wariancie Q5 v2 poprawia jedynie literówkę w podpisie, nie zmieniając szuflady. Jak odróżnić korektę zapisu od zmiany treści? Dlaczego sam numer wersji nie rozstrzyga rodzaju zmiany?
C6. Przygotuj zwięzłe podsumowanie końcowe: stan dawny, stan bieżący, brakująca decyzja i możliwa przyszła korekta. Nie rozstrzygaj na podstawie wyglądu znacznika dostarczenia.

### D. Równoległe kanały i podpis mówcy

P przedstawia na papierowym diagramie dwie karty. U odczytuje tekst, V słucha fikcyjnej transmisji. D1: plansza pokazuje „Karta M — folder C”. D2: zapis mowy P odpowiada temu zdaniu. D3: automatyczny napis pokazuje „Karta M — folder G”. D4: V pyta „czy G?”. D5: U przesyła „czy C?” z identyfikatorem D1. D6: P uściśla pisemnie, że chodzi o C. D7: V potwierdza „rozumiem C”, a U jeszcze nie odpisuje.

D1. Rozrysuj dwa kanały i trzy przedstawienia tej samej wypowiedzi w D1–D3. Wskaż rozbieżność bez rozstrzygania, który uczestnik zawinił. Nie licz napisów jako oddzielnego autora decyzji.
D2. Wyjaśnij, dlaczego rozbieżne pytania V i U są uzasadnione ich dostępnymi przedstawieniami. Co w tych kartach dowodzi, że pytają o ten sam folder?
D3. Czy D6 oznacza, że oba odbiorcy zrozumieli poprawkę? Porównaj zdarzenia D6 i D7, zachowując osobę i zakres potwierdzenia. Zapisz, które pole pozostaje nieustalone.
D4. Dopisz wersję planszy dostępną bez dźwięku: identyfikator, mówca, treść, wskazanie poprawki. Opisz, jak można zachować informację z kanału tekstowego bez wymagania widzenia samego wykresu.
D5. Załóż, że U później odtworzy treść „C dla M, ale nie znam folderu N”. Czy należy oznaczyć N jako ustalony? Ułóż krótką odpowiedź, która nie rozszerza zakresu ustalenia.
D6. Porównaj dwie notatki: „wszyscy wiedzą” i „V potwierdził rozumienie D6; U jeszcze nie potwierdził”. Wyjaśnij, dlaczego druga zachowuje użyteczne informacje i umożliwia wznowienie kontaktu bez odtwarzania całej historii.

## 📌 Materiały

[Klucz i samoocena](11_7_praktyka_naprawa_rozmowy_klucz.md) · [12 pytań GIFT](11_7_praktyka_naprawa_rozmowy_samosprawdzenie.gift) · [Infografika H5P](../h5p/11_7_praktyka_naprawa_rozmowy.h5p).

Pakiet zawiera cztery punkty informacyjne, cztery stopniowo odsłaniane plansze, autorską animację GIF w czterech klatkach po 1,8 sekundy bez pętli i trzy pytania z feedbackiem. Wariant tekstowy: tabela kodów, przykład W i klucz. Statyczna walidacja pakietu nie stanowi potwierdzenia importu i renderu Moodle.

Źródła zweryfikowane 27.12.2026: [AHRQ Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html), EN, ogólne rozróżnienie odbioru i rozumienia; [RFC5322 §3.6.4](https://datatracker.ietf.org/doc/html/rfc5322), IETF 2008 EN, identyfikacja wiadomości i odpowiedzi; [W3C WAI Captions/Subtitles](https://www.w3.org/WAI/media/av/captions/), EN, dokładność i odpowiedniki informacji dźwiękowej. Nie przenosimy klinicznych fragmentów źródeł do ćwiczenia.

Publiczne multimedia, wyłącznie linki, metadane (bez odtworzenia i potwierdzenia licencji reprodukcji):
- PL, Małgorzata Wywrot, 2026, [Edukacja pacjenta i sprawdzenie zrozumienia zaleceń](https://www.youtube.com/watch?v=k9dFOtBapfY), ogólny aspekt języka i sprawdzania zrozumienia; nie jest zadaniem klinicznym.
- USA, EN/ES, University of Rochester Medical Center, ok. 2023, [TeamSTEPPS: Applying CUS and Teach Back](https://www.youtube.com/watch?v=M-w9wFEuPFc), metadane przykładu komunikacji międzyjęzykowej; użycie tylko jako źródło dodatkowe, bez odtwarzania scenariusza medycznego.
- Międzynarodowe, EN, W3C WAI, ok. 2016, [Web Accessibility Perspectives: Video Captions](https://www.youtube.com/watch?v=iWO5N3n1DXU), znaczenie napisów. Alternatywa tekstowa dostępna na [stronie WAI](https://www.w3.org/WAI/perspective-videos/captions/).
