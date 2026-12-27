# 2.3. Sztywność, obrzęki i ruchomość

[Spis kursu](../../course.md) · [Wzorce bólu](../../2_2_bol_zapalny_mechaniczny_i_neuropatyczny.md) · [Quiz H5P](ocena.h5p) · [Schemat do edycji w draw.io](ocena.drawio.xml) · [Mermaid](ocena.mmd)

![Najpierw oceń pilność. Jeśli badanie jest bezpieczne, opisz czas sztywności, miejsce obrzęku i ograniczenie ruchu.](ocena.svg)

## Warsztat w parach, 12 minut

**Cel:** rozdzielić trzy obserwacje, które osoba badana może opisać jednym zdaniem „rano nie mogę ruszać palcami”. Pracujcie na fikcyjnych kartach, bez prowokowania objawów.

### Runda 1. Wywiad, 4 minuty

Osoba prowadząca prosi o opis pierwszych czynności po przebudzeniu. Partner ujawnia po jednym fakcie w odpowiedzi na pytania.

| Pytanie | Odpowiedź partnera | Co zanotować |
|---|---|---|
| Kiedy udaje się pierwszy raz swobodnie domknąć dłoń? | Wstaję o 7.00, około 7.40 mogę już złapać kubek. Palce bolą aż do 10.00. | Około 40 minut do odzyskania chwytu. Dopytaj, czy w tej chwili ustępuje też sztywność. |
| Co zmieniło się w wyglądzie dłoni? | Od pięciu tygodni kostki u podstawy palca wskazującego i środkowego obu rąk są powiększone. | Lokalizacja i czas według relacji. Obrzęk wymaga potwierdzenia w badaniu. |
| Co dzieje się po dłuższym siedzeniu? | Znowu trudno zacząć pisać. Po kilku minutach jest łatwiej. | Sztywność po bezruchu i konkretne ograniczenie udziału w pracy. |

### Runda 2. Badanie i decyzja, 5 minut

Po uzyskaniu zgody zapowiedz oglądanie obu dłoni w tym samym ułożeniu. Porównaj zarysy stawów, barwę i ustawienie palców. W symulacji prowadzący podaje wynik delikatnej palpacji — miękkie pogrubienie okolicy wskazanych stawów. Opisz ruch czynny w wygodnym zakresie. Przy braku przeciwwskazań osoba przeszkolona może ostrożnie porównać ruch bierny z podparciem segmentu. Nie forsuj końcowego zakresu.

**Karta wyniku:** przy próbie domknięcia prawej dłoni ból zatrzymuje ruch. Biernie zakres jest nieco większy. Nie zmierzono kątów. Nie wpisuj wymyślonych stopni ani rozpoznania przykurczu. Wyjaśnij, dlaczego mniejszy zakres czynny może wynikać z bólu i ochronnego ograniczenia ruchu.

**Decyzja:** podejrzenie utrzymującego się zapalenia błony maziowej kilku małych stawów o nieznanej przyczynie wymaga pilnego skierowania do specjalisty przez osobę uprawnioną. Prawidłowe CRP ani ujemne RF nie uzasadniają zwłoki. Czas sztywności sam nie rozstrzyga o RZS.

### Runda 3. Zmiana sytuacji, 3 minuty

Nowa karta dotyczy innej osoby. Od kilku godzin jeden staw szybko puchnie, jest bardzo bolesny i gorący. Przerwij próby ruchowe. Zapewnij natychmiastową ocenę lekarską pod kątem zakażenia także bez gorączki. Przy ciężkim pogorszeniu stanu ogólnego z zaburzeniami świadomości wezwij 112 lub 999.

**Ocena:** po jednym punkcie za rozdzielenie czasu bólu i sztywności, lokalizację obrzęku, odróżnienie relacji od badania, opis ruchu i prawidłowe ustalenie pilności. Przeoczenie zagrożenia wymaga powtórzenia rundy. Na zakończenie rozwiąż quiz i uzasadnij decyzję jednym zdaniem.

```mermaid
flowchart TD
 A{"Nagły silny ból i obrzęk stawu?"} -->|Tak| B["Przerwij próby i zapewnij natychmiastową ocenę lekarską"]
 A -->|Nie| C{"Inne objawy alarmowe?"}
 C -->|Tak| D["Oceń pilność i wezwij odpowiednią pomoc"]
 C -->|Nie| E["Ustal czas sztywności"]
 E --> F["Zlokalizuj obrzęk"]
 F --> G["Opisz ruch i funkcję"]
 G --> H{"Podejrzenie utrwalonego zapalenia błony maziowej?"}
 H -->|Tak| I["Ocena specjalistyczna, sprawdź kryteria pilności"]
 H -->|Nie| J["Ustal dalszą ocenę i zasady kontroli"]
```

## Źródła i zadania do lektury

Sprawdzenie 27.12.2026. Wyłącznie odsyłacze do wydawców. Poza artykułem SANJO dla poniższych materiałów nie potwierdzono otwartej licencji na przedruk lub tłumaczenie. Nie włączono ich treści ani ilustracji do pakietu.

- [Pacjent.gov.pl, kwestionariusz RZS, PL, PDF](https://www.pacjent.gov.pl/sites/default/files/2019-09/kwestionariusz_rzs.pdf) – znajdź pytania o małe stawy i porównaj je z pierwszą rundą.
- [Johns Hopkins Arthritis Center, EN](https://www.hopkinsarthritis.org/ask-the-expert/ra-and-early-morning-stiffness/) – materiał uczelniany. Omów poranną sztywność. Starsza odpowiedź edukacyjna, do decyzji o skierowaniu użyj NICE.
- [American College of Rheumatology, EN](https://rheumatology.org/patients/rheumatoid-arthritis) – wybierz dwa objawy z opisu towarzystwa i przełóż je na otwarte pytania.
- [NICE NG100, 1.1.1, EN](https://www.nice.org.uk/guidance/ng100/chapter/recommendations) – sprawdź pilność skierowania w rundzie drugiej.
- [NHS, EN](https://www.nhs.uk/conditions/septic-arthritis/) i [SANJO, zalecenie 1, EN](https://jbji.copernicus.org/articles/8/29/2023/) – omów zmianę pilności. Artykuł SANJO ma odrębną [licencję CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Warunki użycia quizu

Pakiet treści wymaga zainstalowanej biblioteki H5P.TrueFalse 1.8 i jej zależności. U oznacza nieokreśloną licencję własnego materiału. Grafika i schematy są osobnymi pomocami. Sprawdzono ZIP, CRC i oba JSON-y. Przed wykorzystaniem do oceniania sprawdź w odtwarzaczu odpowiedź „Prawda” (0/1), komentarz, ponowienie i „Fałsz” (1/1). Test importu pozostaje do wykonania.
