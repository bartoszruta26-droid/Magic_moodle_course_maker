# 103.1. Zadanie oceniane — spis zasobów: identyfikator, historia lokalizacji i zakres zestawienia

**Kurs czteroletni, semestr VIII, moduł 103.** Zadanie stanowi odrębny materiał przygotowawczy do oceny umiejętności organizacji pracowni. Nie jest testem technicznym sprzętu, instrukcją obsługi, naprawy, wzorcowania, doboru aparatury ani decyzją o dopuszczeniu wyrobu do użycia. Wykorzystujemy wyłącznie fikcyjne kartoniki reprezentujące zasoby nieistniejącej „Pracowni P”. Nie używamy prawdziwych urządzeń, oznaczeń producentów, fotografii etykiet, numerów seryjnych, danych osób czy rzeczywistej dokumentacji. Nie kontaktujemy się z producentami, serwisami, instytucjami i nie modyfikujemy realnego rejestru. Żadna odpowiedź nie rozstrzyga o stanie technicznym urządzenia.

🎯 **Cele:** odróżnienie tożsamości typu od tożsamości egzemplarza; powiązanie wpisów w poprawnej osi czasu; rozdzielenie przekazania, potwierdzenia odbioru i zapisu lokalizacji; wskazanie znaczenia i granicy statusu ewidencyjnego; obliczenie pokrycia fikcyjnego spisu, bez tworzenia wniosku o przydatności sprzętu. Zadanie nie sprawdza poprzedniego zagadnienia o wzorcowaniu. Chodzi o identyfikację i jakość dokumentacji zasobów, osobno od jakichkolwiek decyzji technicznych.

### 1. Kontekst i zasady oddawania zadania

Światowa Organizacja Zdrowia w [Introduction to medical equipment inventory management](https://www.who.int/publications/i/item/9789241501392) (2011) omawia znaczenie ewidencji wyposażenia jako składnika zarządzania technologią. W [Inventory and maintenance management information systems for medical devices](https://www.who.int/publications/i/item/9789240111257) uwzględnia m.in. powiązanie informacji historycznych z określonym egzemplarzem. W tej lekcji wykorzystujemy tylko metodę myślenia o tożsamości i relacjach w rejestrze. Dokumenty WHO nie stanowią instrukcji uprawniającej uczestnika do jakiejkolwiek oceny aparatury.

W systemie opisanym przez amerykańską FDA na stronie [UDI Basics](https://www.fda.gov/medical-devices/unique-device-identification-system-udi-system/udi-basics) identyfikator urządzenia DI dotyczy określonej wersji lub modelu i podmiotu etykietującego; składnik produkcyjny PI może odnosić się do określonych danych produkcyjnych, na przykład partii lub numeru seryjnego, jeśli występuje w danym przypadku. W ćwiczeniu nie tworzymy rzeczywistych kodów UDI, nie oceniamy zgodności z wymaganiami i nie rejestrujemy niczego w bazie publicznej. Stosujemy oznaczenia EDU-T, EDU-E i EDU-D, które są wymyślonymi polami typu, egzemplarza i dokumentu. Są jedynie analogią umożliwiającą zrozumienie, że identyfikator kategorii nie rozróżnia automatycznie pojedynczych zasobów.

Przygotuj cztery arkusze A–D oraz jedną kartę podsumowania. Możesz wykonać zadanie bez komputera. Każdy arkusz zawiera cztery pola: źródło i zakres, obliczenie lub klasyfikację, poprawiony zapis, niewiadomą. Pracuj wyłącznie na danych z poniższych tabel. Nie wymyślaj dodatkowych danych w miejscu pustego pola; gdy nie można ustalić informacji, opisz brak. Za każdą stację można otrzymać maksymalnie trzy punkty, razem 12. Quiz GIFT stanowi odrębne utrwalanie wiedzy; nie zmienia automatycznie ocen w Moodle.

```mermaid
flowchart TD
 A["Wiersz w spisie"] --> B["Sprawdz typ identyfikatora i jednostke"]
 B --> C["Powiaz z historia zdarzen"]
 C --> D["Rozdziel stan ewidencji od decyzji technicznej"]
 D --> E["Policz wskaznik na ustalonej populacji"]
 E --> F["Zapisz niewiadome bez dopuszczenia sprzetu"]
```

**Tekst alternatywny:** zacznij od wiersza w spisie i sprawdź typ identyfikatora oraz jednostkę, powiąż go z historią zdarzeń, oddziel stan ewidencji od decyzji technicznej, oblicz wskaźnik na ustalonej populacji, zapisz niewiadome bez potwierdzania dopuszczenia sprzętu. Diagram jest autorski, dotyczy danych i dokumentów.

### 2. Stanowisko A — typ, egzemplarz, dokument i liczba wierszy

W wydruku A1 zapisano pięć pozycji. Każda zawiera osobny numer wiersza, lokalny identyfikator egzemplarza E, typ T i identyfikator dokumentu D. Wspólny typ oznacza ten sam rodzaj zasobu w modelu. Lokalny E ma identyfikować pojedynczy papierowy zasób w granicach naszego rejestru. Dokument D jest samodzielnym zapisem, który może odnosić się do egzemplarza lub do szerszego typu — rozstrzygamy to wyłącznie na podstawie podanej treści.

| Wiersz | Typ | Egzemplarz | Dokument | Informacja |
|---|---|---|---|---|
| A11 | T1 | E101 | D1 | karta egzemplarza |
| A12 | T1 | E102 | D2 | karta egzemplarza |
| A13 | T2 | E103 | D3 | karta egzemplarza |
| A14 | T1 | E101 | D1 | kopia identycznej karty |
| A15 | T2 | brak | D4 | dokument dotyczący typu, bez identyfikatora egzemplarza |

Przygotuj trzy zestawienia liczebności. Pierwsze dotyczy wierszy i ma obejmować wszystkie pozycje wydruku. Drugie dotyczy poszczególnych potwierdzonych identyfikatorów E. Trzecie dotyczy liczby zapisanych typów, nie dokumentów. Wskaż jawnie, czy powielony wiersz A14 oznacza nowy zasób. Oddziel dokument D4 od ustalonej listy egzemplarzy; opisz, czy na jego podstawie można znaleźć numer egzemplarza. Powiedz też, ile odrębnych dokumentów D wskazano i dlaczego ta liczba nie jest automatycznie liczebnością zasobów.

**Praca własna:** sporządź dwa zdania do krótkiego raportu. Pierwsze ma przedstawić liczbę wierszy oraz liczbę znanych egzemplarzy; drugie wyjaśnić, co pozostało nierozstrzygnięte. Nie usuwaj A14 ze źródła, nawet jeżeli nie uwzględniasz go w zestawieniu odrębnych egzemplarzy. Wariant ćwiczeniowy przewiduje dodatkową kartę A16, która zawiera E101 i typ T2. Czy można scalić ją z A11 jedynie na podstawie numeru E101? Wskaż, jak odróżnić identyczną kopię od konfliktu pól, nie rozstrzygając, który zapis jest prawdziwy. Nie zakładaj też, że inny typ automatycznie dowodzi pojawienia się nowego egzemplarza.

### 3. Stanowisko B — historia lokalizacji i przyjęcia odpowiedzialności

Fikcyjny wydruk dotyczy wyłącznie egzemplarza E201. Przedstawiono cztery zdarzenia w kolejności ich odnotowania w źródle. Numery dni i godzin są umownymi polami w zadaniu, nie terminami obsługi serwisowej lub użycia aparatury. 

| Karta | Czas zdarzenia | Czas wpisu | Treść |
|---|---|---|---|
| B1 | dzień 1, 08:00 | dzień 1, 08:20 | w rejestrze lokalizacja L1 |
| B2 | dzień 2, 09:00 | dzień 2, 09:10 | zgłoszono plan przekazania do L2 |
| B3 | dzień 2, 12:00 | dzień 3, 10:00 | dokument odbioru przez L2 |
| B4 | dzień 3, 09:00 | dzień 3, 09:15 | koordynator zgłasza propozycję przeniesienia do L3, brak odbioru |

Odtwórz dwie kolejności: według czasu faktycznie opisanego zdarzenia oraz według czasu pojawienia się wpisu. Wskaż, dlaczego najnowsza pozycja w kolejności wpisów nie musi być najnowszym zdarzeniem. Jedną tabelę podpisz „informacja dostępna do dnia 3, godz. 09:30”, drugą „informacja dostępna do dnia 3, godz. 10:15”. W pierwszej uwzględnij tylko te informacje, których wpisy były już dostępne. W drugiej uwzględnij wszystkie. Na obu arkuszach osobno zapisz ostatnią potwierdzoną lokalizację wynikającą z dostępnego materiału i propozycję późniejszego przeniesienia.

Sprawdź różnicę między zdaniem „zgłoszono zamiar przekazania” a zdaniem „udokumentowano odbiór”. Nie wolno zamieniać jednego w drugie. Prowadzący doda wariant B5: „Kopia dokumentu odbioru z dnia 2, identyfikator egzemplarza nieczytelny”. Czy można przypisać go E201 wyłącznie dlatego, że oba dokumenty opisują L2? Uzasadnij odpowiedź. W ćwiczeniu nie rozstrzygamy fizycznego położenia urządzenia, tylko zakres dostępnego zapisu na określoną chwilę. 

**Praca własna:** przygotuj krótką notatkę przekazania sprawy między dwoma fikcyjnymi redaktorami. Musi ona zawierać identyfikator E201, datę graniczną dostępności dokumentów, ostatnią potwierdzoną informację, niepotwierdzoną propozycję oraz brak danych. W drugiej wersji zaznacz zmianę spowodowaną pojawieniem się B3. Nie poprawiaj pierwszej tabeli z mocą wsteczną w sposób zaciemniający jej początkowy zakres.

### 4. Stanowisko C — powiązanie dokumentu, status i granice oceny

W fikcyjnym rejestrze E301–E304 występuje odrębne pole statusu ewidencyjnego. Nie jest to ocena techniczna. Opisujemy wyłącznie relacje między kartami, a nie zawartość jakiegokolwiek prawdziwego raportu. Poniższe dokumenty oznaczono literami R1–R5.

| Egzemplarz | Wykaz ewidencyjny | Dostępne dokumenty |
|---|---|---|
| E301 | aktywny wpis | R1, jednoznacznie E301; kopia R1 |
| E302 | aktywny wpis | R2, identyfikator E302; status wersji nieustalony |
| E303 | wpis historyczny | R3 dotyczący E303, opisana archiwizacja rekordu |
| E304 | wpis niekompletny | R4 bez E; R5 oznaczony innym egzemplarzem E305 |

Sformułuj cztery krótkie notatki. Każda powinna podać, jaki dokument można jednoznacznie powiązać z właściwym identyfikatorem, czego dotyczy dostępny status i czego nie ustalono. W E301 nie licz kopii R1 jako drugiego dokumentu. W E302 rozdziel tożsamość przypisania od wersji dokumentu. W E303 odnotuj, że informacja o archiwizacji dotyczy rekordu, nie musi sama potwierdzać fizycznego usunięcia przedmiotu. W E304 nie przypisuj dokumentów bez powiązania albo z niezgodnym identyfikatorem.

Następnie popraw trzy błędne zdania fikcyjnego raportu: „Aktywny wpis E301 dowodzi sprawności aparatury”; „Skoro R2 dotyczy E302, jest na pewno aktualny”; „R5 przeniesiono do folderu E304, więc teraz dotyczy E304”. Twoja poprawka powinna być zrozumiała dla osoby nieuczestniczącej w audycie. Nie opisuj parametrów technicznych lub warunków użytkowania, nie wskazuj, czy można użyć zasobu. Odpowiedź ma dotyczyć wyłącznie jakości dokumentacji. 

**Praca własna:** wskaż dla E304 przykładowe pytanie organizacyjne do opiekuna modelu, np. o udokumentowane powiązanie dokumentu i egzemplarza. Nie twórz nowej treści R4 ani R5. Przy wątpliwości co do statusu technicznego w rzeczywistym środowisku wymagane jest rozstrzygnięcie przez współpracujący uprawniony zespół zgodnie z zasadami placówki, ale niniejsze zadanie nie bada ani nie uczy takiego rozstrzygnięcia.

### 5. Stanowisko D — pokrycie spisu na wspólnej populacji

W modelu D populację odniesienia stanowi osiem wcześniej wymienionych identyfikatorów papierowych E401–E408. W wydruku z dnia 1 jest sześć odrębnych kart E401–E406 oraz dwie kopie E402 i E404. Z sześciu odrębnych kart cztery mają opisane pole lokalizacji, jedna ma nieustaloną lokalizację, a jedna ma dwie sprzeczne lokalizacje. W dniu 2 do rejestru dodano E407, ale nie opisano jego lokalizacji. E408 pozostaje nieodnaleziony w rejestrze. Cała populacja odniesienia jest ta sama. 

Przygotuj tabelę liczebności dla dnia 1 i dnia 2. Dla każdego dnia podaj: liczbę wszystkich wierszy, liczbę odrębnych identyfikatorów E oraz liczbę identyfikatorów z jednoznacznie opisaną lokalizacją. Wskaż też, ilu identyfikatorów z populacji odniesienia brakuje. Oblicz dwa wskaźniki: pokrycie spisu wśród wszystkich ośmiu identyfikatorów oraz odsetek kart z jednoznaczną lokalizacją wśród odrębnych dostępnych kart. Dodatkowo podaj odsetek całej populacji z jednoznacznym polem lokalizacji. Nie zamieniaj „nie ma karty w wydruku” na „zasób nie istnieje”. Nie używaj liczby wierszy jako mianownika dla pytania o odrębne egzemplarze.

**Praca własna:** porównaj dwa dni, zapisując osobno, co poprawiło się w dostępności rejestru, a co pozostało bez zmiany. Jeżeli w dniu 2 obliczysz mniejszy odsetek jednoznacznych lokalizacji wśród dostępnych kart, nie nazywaj tego automatycznie pogorszeniem stanu zasobów. Sprawdź zmianę mianownika. W zakończeniu opisz populację odniesienia oraz dwa rodzaje niepewności (brak i sprzeczność). Wskaźniki odnoszą się do dokumentów, nie sprawności urządzeń, nie informują o bezpieczeństwie klinicznym i nie są wynikiem pomiarów technicznych.

### 6. Oddanie, utrwalanie i źródła

Oddaj cztery karty A–D oraz krótką notatkę zbiorczą, w której powiesz, jakie były trzy odmienne osie audytu: tożsamość, czas/weryfikacja dokumentu oraz zakres populacji. Wykorzystaj [interaktywną mapę H5P](../../h5p/103_1_ocena_ewidencja_tozsamosc.h5p): cztery pola do otwarcia, cztery ręcznie wybierane etapy, trzy pytania decyzyjne z objaśnieniami oraz dodatkowy GIF czterech faz bez zapętlenia. Alternatywa tekstowa: A — typ nie jest egzemplarzem; B — plan nie jest odbiorem, czas zdarzenia różni się od czasu wpisu; C — dokument jednoznacznie przypisany nie oznacza aktualnej wersji ani stanu technicznego; D — pokrycie zależy od jednostki i mianownika. Pakiet content-only wymaga bibliotek H5P; import i dostępność na platformie docelowej nie zostały sprawdzone. 

Materiały publiczne (metadane sprawdzono 26.12.2026), tylko odsyłacze; nie odtwarzano pełnych filmów i nie potwierdzono licencji, napisów ani dostępności regionalnej. Nie kopiujemy obrazu, dźwięku lub instrukcji technicznych; nie wykonujemy prezentowanych czynności.

- [How to Create an Equipment Inventory](https://www.youtube.com/watch?v=CC08y42U-KQ) — Immunization Academy, 26.07.2017, tytuł/opis EN, projekt międzynarodowy. Pytanie: dlaczego lista ewidencyjna wymaga rozróżnienia zasobu i dokumentu?
- [OMS/RMS Webinar – Introduction to OMS/RMS Services](https://www.youtube.com/watch?v=emtIC4cWN9k) — European Medicines Agency, UE, 13.07.2022, EN według opisu. Materiał dotyczy zarządzania słownikami i danymi, nie ewidencji sprzętu jako takiej; wykorzystaj rozróżnienie wersji i korekty.
- [Lesson 1/12 – Introduction to Medical Equipment Maintenance](https://www.youtube.com/watch?v=AR4F7F2CyJM) — School of Clinical Engineering, 13.02.2025, tytuł/opis EN, kraju twórcy nie potwierdzono. Ogranicz analizę do roli ewidencji i organizacji; nie ucz się czynności technicznych z video.

WHO: wersje wprowadzenia do spisu [FR](https://www.who.int/fr/publications/i/item/9789241501392), [ES](https://www.who.int/es/publications/i/item/9789241501392), [ZH](https://www.who.int/zh/publications/i/item/9789241501392). Dokumenty pomagają w nauce terminologii; nie ustanawiają uprawnień uczestnika. Wszystkie zadania można wykonać wyłącznie na powyższych tabelach. 
