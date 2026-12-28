# 5.5. Elektroniczna dokumentacja (EDM) – reprezentacja obrazu, tekstu i struktury

> Materiał do recenzji specjalisty. Wyłącznie fikcyjne katalogi papierowych eksponatów, zapis symboliczny, bez danych osób, dokumentacji medycznej, systemów EDM, procedur klinicznych lub instrukcji przetwarzania danych. Nie jest to poradnik wdrożenia systemu, oceny zgodności prawnej, podpisów elektronicznych ani przechowywania dokumentacji. Nie wykonujemy żadnych operacji na plikach.

## 🎯 Cel

Uczestnik odróżnia zapis powstały w postaci cyfrowej od cyfrowego odwzorowania wcześniejszej kartki. Rozpoznaje różnicę między warstwą obrazu, wyodrębnioną warstwą tekstową a informacją o logicznej strukturze odczytu. Umie wskazać, że wyszukiwalność nie jest tym samym co zgodność każdego znaku, a zgodność kilku znaków nie oznacza dostępności całego dokumentu. Ćwiczenie dotyczy jednego nieklinicznego aspektu cyfryzacji wymienionej w programie; nie zastępuje zajęć o rzeczywistych systemach.

## 1. Trzy reprezentacje, dwa pochodzenia

Dokument stworzony od początku za pomocą edytora lub innego cyfrowego środowiska można opisać jako *born digital*, czyli powstały w postaci cyfrowej. Inny dokument może stanowić odwzorowanie wcześniejszego źródła analogowego, np. kartki. W obu przypadkach końcowy plik bywa wizualnie bardzo podobny. Nie wolno jednak z samego wyglądu lub rozszerzenia pliku wywnioskować historii jego powstania. Terminologia ta nie przesądza o mocy prawnej, kompletności ani autentyczności cudzego dokumentu.

Wyobraźmy sobie kartkę z napisem „M I O” umieszczonym na dwóch poziomach. Cyfrowy obraz tej kartki może ukazywać wszystkie litery, ich położenie, odstępy, a nawet fakt, że fragmenty zapisano odmienną czcionką. Nie oznacza to jeszcze, że napisy są dostępne jako znaki w warstwie tekstowej. Optyczne rozpoznawanie znaków (OCR) pozwala uzyskać tekstową reprezentację obrazu, która może stanowić odrębną warstwę. W tej lekcji nie uruchamiamy OCR; wszystkie wyniki wpisano z góry w zestawieniu.

Library of Congress opisuje w dokumentacji technicznej Chronicling America znaczenie OCR dla wyszukiwania w zdigitalizowanych gazetach i zaznacza możliwość błędnego rozpoznania. W3C WAI w technice PDF7 zwraca uwagę zarówno na poprawność rozpoznanego tekstu, jak i na kolejność odczytu. Oba źródła odnoszą się do reprezentacji informacji, nie ustanawiają zasad dokumentacji medycznej w Polsce.

### 1.1. Warstwa obrazu, tekstu i struktury

| Pole | Co opisuje w fikcyjnej karcie? | Czego z samej informacji nie ustalamy? |
|---|---|---|
| O – obraz | Wizualne odwzorowanie znaków i układu | Czy tekst jest wyszukiwalny |
| T – tekst | Dodatkowy lub rodzimy zapis znaków | Czy wszystkie rozpoznane znaki są zgodne |
| S – struktura | Logiczna kolejność, przypisanie nagłówków i pól | Czy zachowano wszystkie cechy wyglądu |
| P – pochodzenie | Jawnie opisana historia reprezentacji | Uprawnienia i prawna moc dokumentu |

O, T, S i P nie są czterema obowiązkowymi polami w rzeczywistym pliku. To autorska mapa służąca odczytaniu danych jawnie podanych w zadaniu. Mogą być nieustalone, mogą współwystępować lub być opisane odmiennie dla jednego dokumentu. Każde pytanie wymaga wskazania konkretnej warstwy.

Przykład: szukając słowa w fikcyjnej warstwie T, można znaleźć ciąg znaków, który nie odpowiada widocznej literze w O. Nie dowodzi to zmiany obrazu. Jeżeli O zawiera dwa pola obok siebie, T może zawierać wszystkie litery w nieprawidłowej kolejności. Wtedy kompletność liter nie zapewnia zachowania sensu tabeli. S jest osobną informacją, której poprawności nie potwierdza samo istnienie tekstu.

### 1.2. Granice dostępu

Tekst maszynowy ułatwia wyszukiwanie i niektóre formy prezentacji alternatywnej, lecz nie gwarantuje prawidłowej dostępności całej reprezentacji. W3C WAI wskazuje, że oprócz tekstu ważna jest kolejność odczytu. W tej lekcji nie przeprowadzamy debaty o prawnych wymogach dostępności, nie testujemy technologii wspomagających. Sprawdzamy wyłącznie pewne właściwości gotowych fikcyjnych kart: czy podano znaki, czy odwzorowano układ i czy zdefiniowano przypisanie pól.

![Mapa O/T/S/P: obraz, tekst, struktura i pochodzenie](mapa.svg)

```mermaid
flowchart TD
 P["📄 P – historia źródła"] --> O["O – obraz układu"]
 P --> T["T – warstwa tekstowa"]
 T --> S["S – kolejność i relacja pól"]
 O --> G["Granica odczytu"]
 S --> G
```

Alternatywa: źródło może posiadać obraz, tekst lub oba. Informacja o logicznej strukturze jest odrębnym aspektem. Wnioski zależą od tego, jakie informacje jawnie udostępniono. Diagram nie przedstawia procesu skanowania lub wdrażania systemu.

## 2. Słownik

- **Dokument powstały cyfrowo:** dokument, dla którego historia zadania wskazuje cyfrowe źródło.
- **Odwzorowanie cyfrowe:** reprezentacja wcześniejszego źródła analogowego.
- **OCR:** ogólna nazwa automatycznego rozpoznawania znaków z obrazu.
- **Warstwa tekstowa:** zapis znaków, który może istnieć niezależnie od obrazu.
- **Kolejność odczytu:** określone powiązanie fragmentów w logiczną sekwencję.
- **Wierność:** zgodność względem zadanego aspektu, np. znaków lub układu.
- **Nieustalone:** informacja nieudostępniona w zadaniu, nie brak właściwości w rzeczywistości.

[Praktyka](praktyka.md) · [Klucz i samoocena](prowadzacy.md) · [Źródła](media.md) · [H5P](reprezentacje.h5p).
