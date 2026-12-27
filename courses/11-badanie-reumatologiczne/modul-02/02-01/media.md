# 2.1. Historia choroby — trzy daty i jedna decyzja

[Spis kursu](../../course.md) · [Quiz H5P](wywiad.h5p) · [Edytowalny diagram draw.io](wywiad.drawio.xml) · [Źródło Mermaid](wywiad.mmd)

## Scenariusz do pracy w parach, 12 minut

Po ćwiczeniu potrafisz rozdzielić początek dolegliwości, pierwszy zauważony obrzęk i datę konsultacji. Zapisujesz, co wiadomo z relacji, a co potwierdzono w badaniu. Wszystkie dane są fikcyjne. Wystarczy rozmowa, bez badania uczestników.

![Przy objawach alarmowych zorganizuj pilną pomoc. W pozostałych przypadkach ustal początek objawów, obrzęk i wpływ na funkcję, następnie potwierdź relację.](wywiad.svg)

### Runda 1. Wywiad, 5 minut

**Osoba badana** zaczyna od słów „Od kwietnia mam problem z rękami”. Kolejne informacje ujawnia po pytaniach. Około połowy marca pojawił się ból palców prawej ręki, który początkowo ustępował w ciągu dnia. Szóstego kwietnia po raz pierwszy zauważyła obrzęk przy nasadzie palca wskazującego i środkowego. Od końca kwietnia podobne dolegliwości dotyczą lewej dłoni. Rano przez około 50 minut trudno zapiąć guziki. Pierwsza konsultacja odbyła się 12 maja. Dziś nie ma nagłego pogorszenia.

**Osoba zbierająca wywiad** przedstawia się, uzyskuje zgodę i sprawdza aktualny stan. Prosi o opis pierwszego dnia, w którym coś się zmieniło. Dopytuje, co wydarzyło się w kwietniu. Ustala stronę, lokalizację, kolejność zajęcia stawów, okresy bez dolegliwości, czas sztywności i konkretny problem funkcjonalny. Pyta o dotychczasowe leczenie i jego efekt. Nie dopowiada brakujących danych. Na końcu czyta podsumowanie i pyta „Co warto poprawić lub dopisać?”.

### Runda 2. Rekonstrukcja, 3 minuty

| Informacja | Wzorcowy zapis | Pułapka |
|---|---|---|
| Pierwszy objaw | Ból palców prawej ręki od około połowy marca | Wpisanie dokładnej daty 15 marca |
| Obrzęk | Zauważony przez osobę badaną 6 kwietnia | Wpisanie potwierdzonego zapalenia błony maziowej |
| Rozszerzenie dolegliwości | Podobne objawy lewej dłoni od końca kwietnia | Założenie symetrii od początku |
| Funkcja | Rano przez około 50 minut trudność z guzikami | Uznanie czasu sztywności za samodzielny test rozpoznawczy |
| Kontakt z opieką | Pierwsza konsultacja 12 maja | Utożsamienie konsultacji z zachorowaniem |

**Interpretacja.** Trudność przy zapinaniu guzików opisuje skutek dolegliwości. Nie określa, czy przyczyną jest ból, sztywność czy osłabienie. Zapytaj, co konkretnie przeszkadza w wykonaniu ruchu. Rozmowa uzasadnia ocenę stawów przez klinicystę. Przy podejrzeniu utrzymującego się zapalenia błony maziowej o nieznanej przyczynie w małych stawach dłoni NICE zaleca pilne skierowanie także przy prawidłowych wskaźnikach ostrej fazy lub ujemnych RF czy anty-CCP. Badania nie powinny opóźniać skierowania. Zastosuj lokalną ścieżkę pod nadzorem.

### Runda 3. Zmiana priorytetu, 2 minuty

Rozmówca dodaje „Od rana bardzo boli mnie jedno kolano. Jest gorące, spuchnięte i trudno na nim stanąć”. Przerwij planowe ćwiczenie. Zgłoś opiekunowi potrzebę natychmiastowej oceny lekarskiej z powodu możliwego zakażenia stawu. Brak gorączki nie wyklucza zakażenia. Nie prowokuj bólu próbą obciążania. Przy zagrożeniu życia, np. zaburzeniach świadomości lub ciężkiej duszności, wezwij 112 lub 999. Nie czekaj na uzupełnienie osi czasu.

### Omówienie, 2 minuty

Po jednym punkcie za rozdzielenie trzech dat, zachowanie przybliżenia, wskazanie źródła informacji o obrzęku, przykład ograniczenia funkcji i sprawdzenie podsumowania z rozmówcą. Reakcję na objawy alarmowe oceń osobno. Przy opóźnieniu pomocy powtórz rundę trzecią niezależnie od wyniku. Quiz sprawdza wyłącznie chronologię.

## Schemat do dyskusji

```mermaid
flowchart TD
  A0{"Czy są objawy alarmowe?"}
  A1["Pilna pomoc medyczna"]
  A2["Ustal datę pierwszego objawu"]
  A3["Kiedy pojawił się obrzęk?"]
  A4["Co zmieniło się w codziennym życiu?"]
  A5["Podsumuj i poproś o korektę"]
  A0 -->|Tak| A1
  A0 -->|Nie| A2
  A2 --> A3
  A3 --> A4
  A4 --> A5
```

Powróć do oceny pilności zawsze, gdy pojawi się nowa informacja. Jeśli nie było obrzęku, zapisz odpowiedź i kontynuuj wywiad o funkcji.

## Źródła i warunki wykorzystania

Sprawdzono 27.12.2026. Wszystkie poniższe materiały pozostają na stronach wydawców. Dla materiałów bez potwierdzonej otwartej licencji przewidziano wyłącznie przejście do źródła. Nie włączono cudzych treści do pakietu.

| Źródło | Zadanie i prawa |
|---|---|
| [Pacjent.gov.pl — kwestionariusz RZS, PDF](https://www.pacjent.gov.pl/sites/default/files/2019-09/kwestionariusz_rzs.pdf) | PL. Odszukaj pytanie o początek dolegliwości. Korzystaj z fikcyjnego przypadku. Bez potwierdzonej licencji na adaptację formularza. |
| [Johns Hopkins Arthritis Center — objawy RZS](https://www.hopkinsarthritis.org/arthritis-info/rheumatoid-arthritis/ra-symptoms/) | EN, uczelnia. Porównaj początek powolny i gwałtowny. Ilustracje z kolekcji ACR zamieszczono za zgodą właściciela praw. Zgoda wydawcy nie przenosi się na kurs. |
| [American College of Rheumatology — Rheumatoid Arthritis](https://rheumatology.org/patients/rheumatoid-arthritis) | EN, towarzystwo naukowe. Ułóż własnymi słowami pytanie o sztywność. Bez potwierdzonej otwartej licencji. |
| [NICE NG100, zalecenie 1.1.1](https://www.nice.org.uk/guidance/ng100/chapter/recommendations) | EN. Sprawdź przesłanki pilnego skierowania. Tylko odsyłacz. |
| [NHS — septic arthritis](https://www.nhs.uk/conditions/septic-arthritis/) | EN. Rozpoznaj alarmującą zmianę przebiegu. Tylko odsyłacz. |
| [Ravn i wsp., SANJO 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9901514/) | EN. Sprawdź znaczenie braku gorączki. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), przy adaptacji wskaż autorów, źródło, licencję i zmiany. |

## Kontrola techniczna

Pakiet treści wymaga zainstalowanej biblioteki H5P.MultiChoice 1.16 z zależnościami. Metadane U oznaczają nieokreśloną licencję. Sprawdzono integralność ZIP, JSON, cztery warianty, jeden klucz i komentarze. Nie potwierdzono importu ani działania w odtwarzaczu. Przed użyciem sprawdź wynik 0/1 po błędzie, komentarz, ponowienie i wynik 1/1 po wyborze odpowiedzi z trzema datami. Schematy są osobnymi plikami.
