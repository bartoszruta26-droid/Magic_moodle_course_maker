# 7.3 — NIEOPERACYJNA SPECYFIKACJA H5P: cztery warstwy porządku

Nie jest to plik .h5p. W sprawdzonym drzewie kursu i wcześniejszej odpowiedniej gałęzi nie znaleziono kompatybilnego pakietu H5P do zweryfikowania. Nie instalowano bibliotek ani nie podejmowano importu. Projekt może być zrealizowany po potwierdzeniu zgodności lokalnych bibliotek. Autorskie zasoby już istnieją: [SVG](7_3_praktyka_element_pozycja_porzadek.svg), [GIF](7_3_praktyka_element_pozycja_porzadek_etapy.gif). Oryginalny zapis na kartce w pełni zastępuje interakcję.

## 🎬 Ekrany i działania

| Faza | Obraz i treść | Działanie | Feedback |
|---|---|---|---|
| 1 — wzorzec | A B C D, z indeksami 1–4 | Odkryj kartę E | Wszystkie cztery symbole są określone |
| 2 — zamiana | B A C D, indeksy 1–4 | Zaznacz, co pozostało zgodne | E=4/4; M=2/4, P=5/6, bo odwrócono AB |
| 3 — brak | A C D w zwartym zapisie, bez pełnych indeksów | Wyjaśnij, czego nie znamy | E=3/4, M nieustalone; P=3/3 tylko dla wspólnych par |
| 4 — raport | E, M i P w oddzielnych polach | Wybierz zdanie o zakresie | Nie interpretujemy wyniku jako sprawności człowieka |

Projekt przewiduje cztery punkty odkrywania, 4 przełączalne stany, autorską jednorazową animację odsłaniającą poziomy i trzy pytania z feedback pod każdą odpowiedzią. Przewidziane oznaczenia: znaki i napisy, nie sam kolor. Każdy punkt ma nazwę i alternatywę tekstową w tabeli. Dla użytkownika klawiatury przewidzieć kolejność fokusu 1–4 i odczyt treści po Enter; przy ograniczonym ruchu stosować statyczny SVG lub tekst. Nie twierdzimy, że takie zachowanie zostało uruchomione. GIF ma cztery nieruchome stany, odtwarza się jednokrotnie, bez błysków; można nie otwierać animacji.

## Trzy wybory i odpowiedzi

1. B A C D wobec A B C D: „wszystkie elementy wspólne” — poprawnie, cztery symbole; „wszystkie miejsca zgodne” — nie, A i B zamienione; „żaden symbol nie jest wspólny” — nie, zbiory są identyczne.
2. Zwarty zapis A C D: „M nieustalone” — poprawnie, brak indeksów; „M=3/4” — nie, to E; „M=0/4” — nie, brak danych nie jest zerem.
3. P=3/3: „trzy wspólne pary zgodne” — poprawnie; „wszystkie sześć par wzorca zgodne” — nie, brak B; „dowód dobrej pamięci” — nie, model papierowy bez osób.

**Zadanie końcowe:** przepisz raport E, M, P z fazy 3 i nazwij brakujące informacje. W arkuszu analogiczny cel realizują stacje 2 i 5. Dla rysunków oraz animacji tekst w tej specyfikacji jest równoważny informacyjnie. Nie wykonano testu renderu Moodle.
