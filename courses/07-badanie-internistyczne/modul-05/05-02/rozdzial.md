# 5.2. Rodzaje dokumentacji medycznej

> **Zakres tej lekcji:** rozróżnianie funkcji dokumentów na fikcyjnym papierowym katalogu wystawy. Nie jest to instrukcja prowadzenia dokumentacji medycznej, wykaz wymaganych prawem dokumentów ani poradnik udostępniania, retencji lub usuwania danych. Nie zawiera danych, obrazów ani opisów osób i nie uprawnia do wykonywania żadnych czynności klinicznych. Przed wykorzystaniem w rzeczywistym nauczaniu wymagana recenzja specjalisty.

## 🎯 Cel poznawczy

Uczestnik odróżnia zapis dotyczący jednej jednostki opisu, zestawienie dotyczące zbioru i materiał wspomagający odczyt. Wskazuje, czego każdy z nich dowodzi na podstawie podanej fikcyjnej umowy katalogowej oraz czego nie można z niego ustalić. Rozumie, że obecność kopii lub tabeli nie pozwala zastąpić źródła i że identyczna treść tekstowa nie musi oznaczać identycznej funkcji.

W terminologii programu rozdział obejmuje dokumentację indywidualną, zbiorczą i pomocniczą. Są to hasła porządkujące temat, a nie powszechna definicja prawna ani wyczerpujący podział rzeczywistych dokumentów. Uczymy się ich koncepcyjnego odpowiednika: dokumentu pojedynczej jednostki, zestawienia grupy oraz pomocy nawigacyjnej. Zastosowanie takiego rozróżnienia poza kursem wymaga osobnego sprawdzenia kontekstu i aktualnych wymagań. Żaden identyfikator z lekcji nie odnosi się do człowieka.

## 1. Trzy funkcje, nie trzy wyglądy

W fikcyjnym archiwum muszli papierowych istnieją trzy rodzaje kart. Karta I opisuje jedną makietę, np. M07. Jej treść jest określona w zadaniu jako zapis danego katalogowego zdarzenia. Karta Z zestawia wiele makiet, np. wszystkie makiety z serii S. Karta P jest pomocą: instrukcją czytania legendy, szablonem, spisem odsyłaczy albo kopią roboczą. Może zawierać tekst podobny do I lub Z, ale nie musi być zapisem właściwego zdarzenia ani kompletnym zbiorem.

Karta I może mieć formę tabeli z wieloma wierszami, jeśli wszystkie dotyczą jednej makiety i różnych fragmentów jej opisu. Karta Z może wyglądać jak jeden krótki wiersz, gdy zestawia liczbę obiektów w kolekcji. Karta P bywa długa i opatrzona starannymi nagłówkami. Wygląd, objętość, kolor oprawy czy format nie są kryterium rozstrzygającym. Rozstrzygają cel, zakres odniesienia, rodzaj powiązania i pozycja materiału w fikcyjnej umowie archiwum.

| Typ | Pytanie odpowiadające funkcji | Granica wniosku |
|---|---|---|
| I – jednostkowy | Co zapisano o obiekcie M07? | Nie mówi automatycznie o innych obiektach. |
| Z – zbiorczy | Co zestawiono dla jawnie określonej grupy? | Wynik grupy nie jest zapisem dowolnej jednostki. |
| P – pomocniczy | Jak odczytać oznaczenia lub dotrzeć do wskazanych pozycji? | Pomoc nie staje się automatycznie dowodem zdarzenia. |
| X – nieustalony | Brakuje informacji o przeznaczeniu lub zakresie? | Wstrzymujemy kategoryczne przypisanie. |

Czwarty kod X nie stanowi rodzaju dokumentacji. Jest uczciwym wynikiem ćwiczenia, gdy dane nie wystarczają do przypisania I, Z lub P. To ważne szczególnie przy przenoszeniu odpisów między teczkami: sama lokalizacja odpisu w folderze nie ustala jego roli.

## 2. Powiązanie nie oznacza zastąpienia

Słownik Dublin Core rozróżnia relację części do całości (isPartOf), relację odsyłania (references) i pochodzenie treści od innego zasobu (source). W autorskim modelu na tablicy każda z tych relacji odpowiada innej strzałce. Zestawienie Z może powstać z kart I, lecz nie zawierać ich pełnych treści. Pomoc P może odsyłać do Z, nie będąc jego częścią. Kopia może zachowywać wszystkie widoczne słowa, ale jej funkcja pozostaje inna, kiedy jest jedynie egzemplarzem do nauki.

Rozróżnienie jest inspiracją z ogólnej teorii opisu zasobów. Publikacje NARA o funkcji kopii i materiałów referencyjnych dotyczą amerykańskich archiwów federalnych; nie są podstawą kwalifikowania jakichkolwiek dokumentów w Polsce. W zadaniu nie orzekamy, czy dokument stanowi oficjalny zapis, czy można go usunąć albo kto ma do niego dostęp. Wszystkie statusy są jawnie wymyślonymi elementami scenariusza.

![Mapa czterech funkcji kart: jednostka, zbiór, pomoc, nieustalone](mapa.svg)

```mermaid
flowchart TD
 A["Karta fikcyjna"] --> B{"Znany zakres i funkcja?"}
 B -->|"nie"| X["X – brak podstaw"]
 B -->|"tak"| C{"Deklarowana rola"}
 C --> I["I – zapis jednostki"]
 C --> Z["Z – zestawienie grupy"]
 C --> P["P – pomoc odczytu"]
 I -->|"źródło wybranych pól"| Z
 P -->|"odsyłacz, legenda"| I
 P -->|"odsyłacz, legenda"| Z
```

**Alternatywa tekstowa:** najpierw ustalamy, czy znamy zakres i funkcję. Jeżeli nie, pozostawiamy X. W przeciwnym razie określamy, czy karta zapisuje jednostkę, zestawia grupę czy wspomaga odczyt. Strzałki między nimi oznaczają jawnie podaną relację, a nie możliwość wzajemnego zastępowania.

## 3. Słownik

- **Jednostka opisu:** obiekt wyznaczający zakres pojedynczego zapisu.
- **Zbiór:** jawnie określony zestaw jednostek, nie dowolna suma liczb widocznych na kartach.
- **Zestawienie:** wynik wybranych operacji na informacjach dotyczących zbioru.
- **Pomoc nawigacyjna:** materiał wskazujący sposób odczytu lub położenie właściwego zasobu.
- **Źródło:** zasób, z którego zaczerpnięto informację; nie musi być bezpośrednio częścią zasobu pochodnego.
- **Zakres:** granica tego, do czego odnoszą się dane; trzeba ją ustalić przed zastosowaniem wniosku.
- **Kompletność względem zadania:** wystarczalność określonych pól do odpowiedzi na konkretne pytanie, nie obietnica obecności informacji o wszystkim.
- **Status roboczy:** umowne przeznaczenie egzemplarza do przygotowania, nie dowód ukończenia zdarzenia.

## 4. Jak korzystać z pakietu

Najpierw wykonaj [praktykę](praktyka.md), a następnie porównaj uzasadnienia z [kluczem](prowadzacy.md). Na koniec wykorzystaj [interaktywną mapę](typy_dokumentow.h5p) lub opisaną w kluczu wersję statyczną. Każde zadanie dotyczy wyłącznie predefiniowanych kart i papierowych obiektów. Nie zastępuj ich dokumentami z miejsca pracy, rzeczywistymi danymi ani formularzami medycznymi. Nie ma progu oceny kompetencji zawodowych.

[Źródła i multimedia](media.md) służą wyłącznie samodzielnemu pogłębieniu terminologii archiwalnej.
