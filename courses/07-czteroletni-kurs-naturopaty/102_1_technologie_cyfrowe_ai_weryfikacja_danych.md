# 102.1. Technologie cyfrowe i AI – sprawdzanie danych przenoszonych z dokumentów

**Moduł 102 · Rok IV, semestr VIII.** Lekcja praktyczna, 45 minut. Materiał do recenzji dydaktycznej; bez certyfikacji narzędzia, bez dostępu do danych osobowych i bez użycia systemu AI w opiece nad pacjentem.

## Cel kształcenia

Po lekcji uczestnik potrafi zweryfikować prostą tabelę przygotowaną przez narzędzie AI lub OCR, zachowując pochodzenie danych, powiązanie wierszy, jednostki i wartości brakujące. Potrafi oddzielić poprawne przepisanie dokumentu od interpretacji i decyzji medycznej.

## 1. Teoria: dokument, zapis i znaczenie

Technologie cyfrowe mogą pomóc w organizacji dokumentów, wyszukiwaniu informacji i tworzeniu materiałów edukacyjnych. Rozpoznawanie znaków (OCR) próbuje odczytać tekst z obrazu. Generatywna AI może sporządzić opis lub tabelę na podstawie wejścia. To odrębne zadania: zaprezentowanie czytelnej tabeli nie jest dowodem poprawnego odczytania każdego pola.

Źródło może zawierać puste komórki, powtarzające się nagłówki albo jednostki podane nad całą kolumną. Błąd przeniesienia może polegać nie tylko na przekręceniu cyfry, ale także na przypisaniu poprawnej liczby niewłaściwemu wierszowi. Brak danych nie jest wartością zero, a zmiana jednostki bez przeliczenia zmienia znaczenie liczby. WHO zwraca uwagę na możliwość przedstawiania przez modele generatywne nieprawdziwych lub niekompletnych informacji oraz nadmiernego zaufania użytkowników do takich wyników. NIST zaleca traktować wiarygodność, pochodzenie i kontrolę informacji jako istotne elementy oceny ryzyka AI.

Na potrzeby ćwiczenia każda komórka przechodzi cztery kroki:
1. **Identyfikacja:** znajdź właściwy dokument, wersję, wiersz i nagłówek.
2. **Porównanie:** sprawdź tekst i wartość z oryginałem, także gdy wyglądają wiarygodnie.
3. **Przekształcenie:** jeśli zmieniasz jednostkę, zapisz regułę oraz wynik. Nie uzupełniaj domysłami.
4. **Status:** potwierdzone, rozbieżne albo nieustalone. Wynik nieustalony wymaga wyjaśnienia przed wykorzystaniem w decyzji.

Materiały w tej lekcji są przygotowanymi fikcjami, nie pochodzą z narzędzia AI ani z gabinetu. Nie wpisuj dokumentów pacjentów do usług zewnętrznych. W rzeczywistej organizacji ocena dopuszczalności narzędzia, dostępu i ochrony danych należy do właściwych osób. Model nie otrzymuje kompetencji medycznych przez sam fakt wygenerowania tekstu.

## 2. Rozwiązany przykład: zapasy papieru i wody do zajęć

Źródło S1, wersja 1 (fikcyjna):

| Identyfikator zestawu | Kartki (szt.) | Woda do demonstracji z naczyniami (mL) |
|---|---:|---:|
| Z-A | 12 | 250 |
| Z-B | 8 | — |
| Z-C | 0 | 500 |

Znak „—” oznacza brak zapisu. Nie jest zerem. Woda nie jest przeznaczona do dawkowania lub spożycia w tym zadaniu.

Fikcyjna tabela wyjściowa:

| Zestaw | Kartki | Woda (L) |
|---|---:|---:|
| Z-A | 12 | 0,25 |
| Z-B | 8 | 0 |
| Z-C | 0 | 0,50 |

Odczyt:
- Z-A: 12 kartek poprawnie; 250 mL = 0,25 L. Reguła: dzielenie przez 1000.
- Z-B: 8 kartek poprawnie; źródło nie podaje ilości wody. Wstawienie 0 L jest błędem.
- Z-C: zero kartek jest prawdziwym zapisem; 500 mL = 0,50 L.

Poprawny raport zawiera wartości oryginalne, jednostkę, wersję źródła i status. W zestawie Z-B zapisujemy „brak danych”, a nie poprawiamy źródła bez uprawnienia. Nie oznaczamy całej tabeli jako sprawdzonej, dopóki nie opisano rozbieżności.

## 3. Warsztat: sprawdzenie powiązań wierszy

Źródło S2, wersja 2, fikcyjna lista materiałów warsztatowych:

| Kod | Liczba kart (szt.) | Czas przygotowania (min) |
|---|---:|---:|
| K-17 | 5 | 12 |
| K-21 | 9 | 6 |
| K-28 | 0 | — |
| K-33 | — | 10 |

W fikcyjnym wyniku zapisano:

| Kod | Liczba kart | Czas przygotowania (min) |
|---|---:|---:|
| K-17 | 9 | 12 |
| K-21 | 5 | 6 |
| K-28 | 0 | 0 |
| K-33 | — | 10 |

Zadania:
1. Sprawdź osiem pól liczbowych lub brakujących, używając kodu wiersza, a nie pozycji na liście.
2. Oznacz potwierdzony brak danych jako „brak danych”, odrębnie od wartości 0.
3. Policz odsetek poprawnie przeniesionych pól, przyjmując, że poprawny brak jest poprawnie reprezentowanym polem.
4. Sporządź poprawioną tabelę z odnośnikiem do wersji S2. Wyjaśnij, dlaczego poprawny odsetek nie daje uprawnienia do automatycznego zatwierdzenia pozostałych pól.
5. Zaproponuj dwa zabezpieczenia dla kolejnego odczytu: np. jawny klucz wiersza, weryfikację jednostki, ręczne sprawdzenie braków. Oceń, czy korekta została potwierdzona przez człowieka.

## 4. Rozwiązanie i uzasadnienie

K-17 i K-21 mają zamienione liczby kart (9 zamiast 5 oraz 5 zamiast 9). Ich czasy są zgodne. K-28: prawdziwe zero kart zostało zachowane, lecz brak czasu zastąpiono zerem. K-33: brak liczby kart i czas 10 przeniesiono poprawnie.

Z ośmiu pól trzy są rozbieżne, a pięć jest poprawnie reprezentowanych: 5/8 = 62,5%. Nie oznacza to 62,5% pewności każdego pojedynczego pola ani skuteczności systemu w innych dokumentach. To wynik wyłącznie małej fikcyjnej próbki. Korekta trzech pól nie potwierdza jeszcze wersji w rzeczywistym systemie; w ćwiczeniu sprawdzamy tylko odczyt na papierze.

| Kod | Karty (szt.) | Czas (min) | Źródło |
|---|---:|---:|---|
| K-17 | 5 | 12 | S2 v2, K-17 |
| K-21 | 9 | 6 | S2 v2, K-21 |
| K-28 | 0 | brak danych | S2 v2, K-28 |
| K-33 | brak danych | 10 | S2 v2, K-33 |

Wzorcowe zabezpieczenia: przypisuj wiersze po identyfikatorze, zachowuj jawne jednostki i odrębny status pustych pól, a rozbieżności poddaj niezależnej kontroli. Jeżeli źródła nie można odczytać, nie deklaruj zatwierdzenia. Przy pracy na rzeczywistych dokumentach nie kopiuj ich do niezatwierdzonego narzędzia.

## 5. Samoocena

- Czy potrafię odtworzyć źródłowy wiersz każdej liczby?
- Czy rozpoznaję zamianę wierszy, mimo poprawnej sumy kolumny?
- Czy odróżniam nieznaną wartość od zera?
- Czy potrafię wyjaśnić ograniczenia wyniku 5/8?
- Czy wiem, że poprawne przepisanie nie jest diagnozą lub oceną kliniczną?

**Uwaga:** gdy narzędzie generuje poradę medyczną, sam odczyt źródła lub poprawność tabeli nie wystarcza do potwierdzenia bezpieczeństwa takiej porady. Wymaga ona odrębnej merytorycznej oceny odpowiednio wykwalifikowanego zespołu.

## Źródła

- WHO, [Ethics and governance of artificial intelligence for health: Guidance on large multi-modal models](https://www.who.int/publications/i/item/9789240084759), oraz [omówienie ryzyka i nadzoru](https://www.who.int/news/item/18-01-2024-who-releases-ai-ethics-and-governance-guidance-for-large-multi-modal-models).
- NIST, [Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile](https://doi.org/10.6028/NIST.AI.600-1), 2024, kwestie jakości i wiarygodności informacji, nadzoru i pochodzenia danych.

**Status:** niezależny szkic dydaktyczny, nie zaimportowano do Moodle; przed publikacją wymaga recenzji i sprawdzenia dostępności.
