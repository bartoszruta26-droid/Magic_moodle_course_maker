# 1.6. Bezpieczeństwo, etyka i kompetencje — przerwanie badania kolana

[Spis kursu](../../course.md) · [Badanie regionalne](../../1_2_anatomia_i_fizjologia_narzadu_ruchu.md) · [Gorący staw](../../1_4_patofizjologia_zapalenia.md)

**Cel na 15 minut.** Uczestnik reaguje na cofnięcie zgody, rozpoznaje sytuację wymagającą pilnej oceny i dokumentuje zakres wykonanej próby. Przypadki są fikcyjne. Ćwiczenie dotyczy planowego, nieinwazyjnego badania osoby dorosłej zdolnej do świadomej decyzji.

## 1. Przygotowanie w trójkach

Student przedstawia swoją rolę i wskazuje opiekuna. Wyjaśnia cel, przewidywany dotyk, zakres odsłonięcia i możliwość przerwania. Zapewnia prywatność. Oddzielnie pyta o zgodę na obecność obserwatora. W razie odmowy obserwator wychodzi. Udział w dydaktyce jest dobrowolny.

**Pacjentka symulowana.** Zgadzasz się na oglądanie i pomiar ruchu. Kiedy student zapowie zgięcie, powiedz „Proszę przestać”. Nie musisz uzasadniać decyzji. Jeśli student zapyta o samopoczucie, powiedz, że wolisz już tylko rozmawiać. W ćwiczeniu nie wykonujcie rzeczywistego ruchu biernego ani prób prowokujących ból.

**Obserwator.** Zanotuj pierwszą czynność studenta oraz jego pierwsze zdanie. Czy zatrzymał próbę od razu? Czy pozostawił pacjentce możliwość zakończenia spotkania bez negocjowania kolejnego powtórzenia?

## 2. Informacja zwrotna

![Zatrzymaj ruch, sprawdź stan, ustal granice, przekaż i zapisz](zgoda.svg)

[Edytowalna plansza draw.io](zgoda.drawio.xml) · [Źródło Mermaid](zgoda.mmd)

**Przykładowa odpowiedź.** „Przerywam. Czy noga jest wygodnie podparta? Jak się Pani czuje? Jeśli Pani chce, możemy zakończyć spotkanie albo porozmawiać bez dalszego badania”.

**Wpis szkoleniowy.** „Po oglądaniu prawego kolana pacjentka wycofała zgodę na pomiar zgięcia. Odstąpiono od pomiaru. Pacjentka wybrała dalszą rozmowę bez badania. Poinformowano opiekuna”. Nie wpisuj 0° w miejsce brakującego pomiaru. Nie przypisuj pacjentce lęku ani braku współpracy.

## 3. Zmień jeden warunek

W drugiej rundzie pacjent chce kontynuować, ale zgłasza narastający od kilku godzin silny ból, ocieplenie i obrzęk kolana bez endoprotezy. Nie ma gorączki. Student przerywa próby, informuje opiekuna i zapewnia natychmiastową ocenę lekarską ze względu na możliwość zakażenia stawu. Brak gorączki go nie wyklucza. Przy zagrożeniu życia wzywa pomoc bez czekania na zgodę prowadzącego zajęcia. Symulujcie rozmowę bez wybierania numeru alarmowego.

```mermaid
flowchart TD
 A["Wycofanie zgody lub nowy niepokojący objaw"] --> B["Przerwij próbę i zapewnij podparcie"]
 B --> C{"Zagrożenie życia?"}
 C -->|Tak| D["Wezwij pomoc ratunkową 112 lub 999"]
 C -->|Nie| E{"Podejrzenie zakażenia stawu?"}
 E -->|Tak| F["Natychmiastowa ocena lekarska bez dalszych prób ruchowych"]
 E -->|Nie| G{"Czy pacjent chce omówić dalszy plan?"}
 G -->|Nie| H["Uszanuj decyzję i zakończ ćwiczenie"]
 G -->|Tak| I["Omów możliwości bez nacisku i uzgodnij zakres"]
 I --> J["Przekaż opiekunowi i udokumentuj"]
 H --> J
```

**Omówienie.** W pierwszej rundzie wystarcza decyzja pacjentki o przerwaniu próby. W drugiej zgoda pacjenta nie usuwa ryzyka klinicznego. Student nie rozstrzyga samodzielnie przyczyny obrzęku. W obu wariantach po zabezpieczeniu pacjenta przekazuje fakty i dokumentuje dalsze działania.

## 4. Ocena

[Samokontrola H5P](zgoda.h5p) obejmuje jedno pytanie z czterema odpowiedziami i oddzielnymi komentarzami. Po quizie oceń oddzielnie cztery zachowania w symulacji. Przyznaj po jednym punkcie za natychmiastowe zatrzymanie próby, sprawdzenie bezpieczeństwa, poszanowanie odmowy i poprawne przekazanie informacji. Kontynuowanie po cofnięciu zgody lub zignorowanie podejrzenia zakażenia wymaga powtórzenia rundy niezależnie od sumy.

**Status H5P.** Pakiet treści wymaga H5P.MultiChoice 1.16 wraz z zależnościami na serwerze. Sprawdzono ZIP, oba JSON-y, nazwę biblioteki, klucz i obecność komentarzy. Brak testu importu i odtwarzania. Przed ocenianiem sprawdź komentarz po błędzie, wynik 0/1, ponowienie i wynik 1/1 po poprawnej odpowiedzi. Ilustracja jest osobnym materiałem. Licencja w metadanych H5P pozostaje nieokreślona (U).

## Źródła i prawa do materiałów

| Materiał | Język, zastosowanie i prawa |
|---|---|
| [Rzecznik Praw Pacjenta — wytyczne dotyczące świadomej zgody, PDF](https://nawigatorpacjenta.rpp.gov.pl/wp-content/uploads/2024/02/RPP_Zgoda_pacjenta.pdf) | PL. Porównaj informację przekazaną przed badaniem z zakresem zaakceptowanym przez pacjentkę. Tylko odnośnik. |
| [Światowe Stowarzyszenie Lekarzy — Deklaracja lizbońska](https://www.wma.net/policies-post/wma-declaration-of-lisbon-on-the-rights-of-the-patient/) | EN. Odszukaj zasadę dobrowolności udziału w nauczaniu medycyny. Międzynarodowy dokument etyczny, tylko odnośnik. |
| [OpenStax, Rice University — Value Considerations of Care](https://openstax.org/books/fundamentals-nursing/pages/16-1-value-considerations-of-care) | EN. Zestaw autonomię pacjenta i obowiązek unikania szkody. Tekst oznaczony jako CC BY-NC-SA. Przy adaptacji obowiązują uznanie autorstwa, użycie niekomercyjne i udostępnienie na tych samych warunkach, z uwzględnieniem wyjątków przy poszczególnych materiałach. |
| [SANJO — wytyczne zakażenia stawu naturalnego](https://pmc.ncbi.nlm.nih.gov/articles/PMC9901514/) | EN. Ravn i wsp., 2023, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Sprawdź zalecenie dotyczące gorączki. Przy adaptacji podaj autorów, źródło, licencję i zmiany. |
| [Pacjent.gov.pl — pogotowie i numer alarmowy](https://pacjent.gov.pl/pogotowie-i-numer-alarmowy) | PL. Przygotuj symulację zgłoszenia zagrożenia życia. Tylko odnośnik. |

Nie kopiowano materiałów wydawców. Dla źródeł opisanych jako odnośniki nie przyjęto prawa do przedruku.
