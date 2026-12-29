# 4.5. Kolano — kiedy przerwać badanie?

[Spis](../../course.md) · [Badanie kolana w REMS](../../3_5_rems.md) · [Dokumentacja](../../3_6_dokumentacja.md) · [H5P](kolano.h5p) · [Edytowalna plansza draw.io](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

![Cztery kroki oceny gorącego kolana przy temperaturze 36,8°C](badanie.svg)

## Symulacja w parach • 12 minut

Uczestnik decyduje, czy można kontynuować rutynowe badanie. Partner podaje informacje etapami. Użyjcie wyłącznie fikcyjnych danych poniżej, bez wykonywania prób na drugiej osobie. Scenariusz dotyczy dorosłego ze stawem naturalnym. Zakażenie endoprotezy wymaga odrębnej ścieżki specjalistycznej.

**0–3 minuty.** „Zwykle boli mnie lewe kolano po schodach. Od wczoraj boli nawet pod kołdrą”. Zapytaj o uraz, tempo narastania, obciążanie, samopoczucie, niedawną infekcję, leczenie immunosupresyjne i zabiegi w okolicy stawu. Zanim poprosisz o wstanie, ustal, jak osoba poruszała się przed wizytą.

**3–6 minut.** Partner ujawnia brak urazu, znaczny obrzęk i ucieplenie, silny ból już przy zmianie pozycji, temperaturę 36,8°C oraz iniekcję dostawową przed tygodniem. Przerwij planowe badanie. Nie prowokuj bólu testem balotowania rzepki, przysiadem ani forsownym zgięciem. Zapewnij pilną ocenę szpitalną bez czekania na gorączkę. Przy splątaniu, gwałtownym pogorszeniu lub ciężkim stanie wezwij 112 lub 999, kontroluj reakcję i oddech. Nie zakładaj związku przyczynowego z iniekcją tylko na podstawie daty.

**6–9 minut.** Przekaż wynik w 30 sekund. Przykład „Od wczoraj silny spoczynkowy ból lewego kolana bez urazu. Nowy obrzęk i ucieplenie. Zmiana pozycji bardzo bolesna. Temperatura 36,8°C. Tydzień temu iniekcja dostawowa. Podejrzenie zakażenia, przerwano próby i zorganizowano pilną ocenę szpitalną”. Wskaż, których parametrów jeszcze nie znasz.

**9–12 minut.** Przejdź do późniejszego etapu diagnostyki szpitalnej w [pytaniu H5P](kolano.h5p). Po odpowiedzi porównaj uzasadnienie z zaleceniami SANJO. Podaj jedną informację, która zmienia hipotezę, lecz nie pozwala obniżyć pilności.

## Klucz prowadzącego

| Informacja | Interpretacja | Błąd do wychwycenia |
|---|---|---|
| Dawny ból po schodach | Wcześniejszy wzorzec obciążeniowy | Przypisanie nowego bólu spoczynkowego temu samemu mechanizmowi |
| Prawidłowa temperatura | Brak gorączki w chwili pomiaru | Wykluczenie zakażenia |
| Nagły gorący staw | Możliwe zakażenie, zapalenie kryształowe lub inne zapalenie | Rozpoznanie wyłącznie na podstawie wyglądu |
| Kryształy moczanu sodu | Przemawiają za dną, możliwe współistnienie zakażenia | Rezygnacja z diagnostyki mikrobiologicznej |

Podejrzenie septycznego zapalenia wymaga szybkiej oceny i pobrania płynu przez uprawniony zespół. Przy ograniczonej objętości SANJO ustala kolejność badań od identyfikacji bakterii przez liczbę leukocytów z odsetkiem neutrofilów po ocenę kryształów. W sepsie pobranie materiału nie może opóźniać pilnego leczenia. Uczestnicy nie wykonują punkcji.

**Ocena.** Po jednym punkcie za rozpoznanie zmiany wzorca, pytanie o zabiegi i leki, ocenę stanu ogólnego, zatrzymanie prób, pilne przekazanie oraz wyjaśnienie znaczenia kryształów. Próg ćwiczeniowy 5/6. Odroczenie pomocy z powodu braku gorączki lub obecności kryształów wymaga powtórzenia stacji niezależnie od sumy.

```mermaid
flowchart TD
 A["Nagły ból i obrzęk kolana"] --> B{"Ciężki stan lub zaburzenia świadomości?"}
 B -->|Tak| C["Wezwij 112 lub 999 i nadzoruj oddech"]
 B -->|Nie| D{"Uraz z deformacją lub utratą funkcji?"}
 D -->|Tak| E["Przerwij próby i zapewnij pilną pomoc urazową"]
 D -->|Nie| F{"Podejrzenie zakażenia stawu?"}
 F -->|Tak| G["Pilna ocena szpitalna także bez gorączki"]
 F -->|Niepewne| H["Odrocz próby i skonsultuj pilnie z lekarzem"]
 G --> I["Przekaż dynamikę, leki i zabiegi"]
 H --> I
 E --> I
```

## Materiały źródłowe i warunki wykorzystania

- [Zintegrowana Platforma Edukacyjna, s. 16, PL](https://zpe.gov.pl/pdf/PkHMzCXZg#page=16). Wskaż kierunki zginania i prostowania. Schemat rodzajów stawów jest uproszczeniem. Autor ilustracji Dariusz Adryan, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Przy adaptacji podaj twórcę, źródło, licencję i zmiany oraz zachowaj tę samą lub zgodną licencję. Nie rozszerzaj oznaczenia na cały PDF.
- [Stanford Medicine 25 — Knee Exam, EN](https://stanfordmedicine25.stanford.edu/the25/knee.html). Na demonstracji uczelnianej wybierz elementy rutynowego badania wysięku, które odroczysz w tym przypadku. Tylko odsyłacz, brak potwierdzonej otwartej licencji nagrania.
- [American College of Rheumatology — Rheum2Learn, Infectious Arthritis, EN](https://learn.rheumatology.org/course/info.php?id=256). Porównaj własne pytania z celami kursu towarzystwa. Zweryfikowano publiczny opis. Pełny dostęp może wymagać konta. Bez kopiowania treści.
- [Ravn i wsp., EBJIS — SANJO, 2023, EN](https://jbji.copernicus.org/articles/8/29/2023/). Odszukaj zalecenia dotyczące gorączki, punkcji i kryształów. Artykuł na [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Przy adaptacji zachowaj autorstwo, odnośnik, licencję i opis zmian.

## Kontrola H5P

Pakiet zawiera treść pytania bez bibliotek wykonawczych. Potrzebna jest [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false/blob/master/library.json) z zależnościami. W teście po imporcie wybór „Prawda” powinien dać 0/1 i komentarz o możliwym współistnieniu zakażenia. Po ponowieniu „Fałsz” powinien dać 1/1. Sprawdź również obsługę klawiaturą. Kontrola plików nie potwierdza działania na konkretnej platformie.
