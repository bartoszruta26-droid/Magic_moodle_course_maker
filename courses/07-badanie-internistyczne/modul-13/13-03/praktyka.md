# 13.3. Praktyka — odczyt zakresu wyszukiwania

Wyłącznie fikcyjne papierowe karty, bez danych osób ani kliniki. [Wprowadzenie i rozwiązany przykład](rozdzial.md); [klucz po pierwszej próbie](prowadzacy.md).

## 4. Pracownia — sześć stacji papierowych 🧩

We wszystkich zadaniach oceniasz wyłącznie jawne karty. Nie ma wyszukiwarki, rzeczywistych dokumentów ani ludzi. Zawsze zapisuj nazwę reguły i kompletny zbiór identyfikatorów, a po rozwiązaniu dodaj jedno zdanie o ograniczeniu. Jeśli dwie reguły zwracają tyle samo kart, porównuj identyfikatory, a nie samą liczebność.

### Stacja 1. Wspólna liczba, różne karty

Drzewo: obiekt → model, tablica. Pole T obejmuje tylko dokładne pojedyncze słowo obiekt; H obejmuje wyłącznie przypisane hasło obiekt, W także jego potomków.

| ID | Tytuł | Hasło |
|---|---|---|
| B1 | obiekt zielony | opis |
| B2 | obiekt duży | obiekt |
| B3 | makieta | model |
| B4 | tablica | tablica |
| B5 | obiekt mały | opis |

Zapisz T, H i W. Następnie porównaj T i W: które karty się powtarzają, które są tylko w T, a które tylko w W? Sprawdź, czy listy T i W mają ten sam rozmiar. Wyjaśnij na podstawie identyfikatorów, dlaczego ewentualna równość liczebności nie wystarcza do uznania obu wyników za jednakowe. Zapisz krótki wniosek o B3: dlaczego karta pojawia się w W, choć w jej tytule nie ma słowa obiekt? Następnie opisz B1. Nie oceniaj, czy nadane hasło jest trafne, bo gra go nie pozwala zmieniać. Przygotuj kontrprzykład dla zdania „każda karta z dokładnym słowem jest kartą z dokładnym hasłem”.

### Stacja 2. Potomek i sąsiad

Drzewo fikcyjnych haseł: obiekt → model, tablica; model → miniatura; opis → podpis. Żadna inna relacja nie istnieje w zadaniu.

| ID | Tytuł | Hasło |
|---|---|---|
| C1 | model | miniatura |
| C2 | podpis | model |
| C3 | miniatura | obiekt |
| C4 | model | podpis |
| C5 | tablica | tablica |

Oblicz H(model) i W(model), następnie H(obiekt) i W(obiekt). Wskaż kartę, która jest w W(obiekt), lecz nie znajduje się w W(model). Wskaż też kartę z hasłem miniatura, mimo że w tytule występuje model. Pomyśl o C4: czy wspólny wyraz z C1 oznacza, że C4 znajdzie się w W(model)? Wskaż granicę: w naszym drzewie korelacja treści nie jest określona, a słowo w tytule nie tworzy relacji nadrzędności. Wyjaśnij różnicę między potomkiem a sąsiadem w hierarchii, używając dokładnych nazw węzłów, nie metafory pokrewieństwa.

### Stacja 3. Brak przypisania

| ID | Tytuł | Hasło |
|---|---|---|
| D1 | tablica | tablica |
| D2 | tablica | brak przypisania |
| D3 | plansza | tablica |
| D4 | plansza | brak przypisania |

Użyj T(tablica) i H(tablica); w tej stacji hasło tablica nie ma potomków. Zapisz zbiór wspólny, różnicę T bez H, różnicę H bez T i sumę zbiorów. Porównaj D2 i D3. Wyjaśnij, dlaczego braku przypisania nie wolno utożsamiać z informacją, że tekst nie porusza zagadnienia. Zaproponuj dwie możliwe dodatkowe karty informacyjne, które pomogłyby później odczytać zakres D4: jedną o statusie przypisania i jedną dotyczącą jawnej treści. Nie wypełniaj tych kart za autora zadania. Wskaż, której danej nadal nie znamy nawet po uzyskaniu liczby wyników. Odpowiedź nie powinna polegać na zwiększaniu liczebności dla niej samej.

### Stacja 4. Ta sama etykieta w nowym drzewie

Wersja słownictwa K1: obiekt → model, tablica; model → miniatura. Wersja K2: obiekt → model, tablica; tablica → miniatura. Przypisania rekordów pozostają identyczne.

| ID | Tytuł | Hasło |
|---|---|---|
| E1 | mały | miniatura |
| E2 | opis | model |
| E3 | model | tablica |
| E4 | widok | obiekt |

Porównaj W(model) i W(tablica) w obu wersjach drzewa. Czy H(model) zmienia się jedynie dlatego, że zmieniło się położenie miniatury w hierarchii? Zapisz cztery konkretne zbiory i wyjaśnij przyczynę różnicy E1. Sprawdź też W(obiekt). Czy przesunięcie miniatury wewnątrz tego samego szerokiego zakresu wpływa na zbiór jego potomków? Uzasadnij odpowiedź. Zbuduj notatkę, która odróżnia zmianę relacji między hasłami od zmiany tytułów lub przypisania. Nie interpretuj tej różnicy jako dowodu, że jakakolwiek treść została zmieniona. Nie porównuj rzeczywistych wersji MeSH.

### Stacja 5. Jeden rekord w kilku listach

Drzewo: obiekt → model, tablica. Zestaw F wygląda następująco.

| ID | Tytuł | Hasło |
|---|---|---|
| F1 | obiekt model | model |
| F2 | obiekt | opis |
| F3 | model | obiekt |
| F4 | widok | tablica |
| F5 | model | model |
| F6 | widok | brak przypisania |

Wyznacz T(obiekt), T(model), H(model) i W(obiekt). Następnie przygotuj wynik A = T(obiekt) lub H(model) oraz wynik B = T(model) lub W(obiekt). Dla każdego wyniku podaj nazwy reguł i identyfikatory. Czy można obliczyć liczbę różnych kart, dodając długości list bez sprawdzenia części wspólnej? Wykaż to dla A. Porównaj A i B: czy B zawiera każdą kartę z A? Wskaż konkretny kontrprzykład, jeśli nie. Zastanów się, jak przy niezmienionych danych uzyskać wspólny zbiór A i B, zapisując odrębne warunki bez dodawania nowej kategorii. Nie nazywaj większego wyniku lepszym.

### Stacja 6. Notatka z dwóch reguł

Zestaw G i dwa jawne cele: C1 chce znaleźć wystąpienia słowa obiekt w tytule; C2 chce obejmować wszystkie jawnie przypisane hasła z gałęzi obiekt. W drzewie obiekt → model, tablica; model → miniatura.

| ID | Tytuł | Hasło |
|---|---|---|
| G1 | obiekt | opis |
| G2 | obiekt | obiekt |
| G3 | projekt | miniatura |
| G4 | tablica | tablica |
| G5 | obiekt | brak przypisania |

Sporządź dwie notatki odpowiadające C1 i C2. W obu wymień regułę, zbiór identyfikatorów, jeden przykład nieuwzględnionej karty oraz granicę. G5 jest szczególnym przykładem: brak hasła nie przesądza tematu karty; jak napisać to bez domysłu? Utwórz alternatywną notatkę dla celu C3, który łączy oba wyraźne warunki spójnikiem „lub”. Porównaj C3 z C1 i C2: zamiast jednego rozmiaru podaj konkretnie, które karty zostały dodane. Na koniec opisz, dlaczego żadna z notatek nie wykazuje jakości ani kompletności wiedzy poza zamkniętym katalogiem gry.

