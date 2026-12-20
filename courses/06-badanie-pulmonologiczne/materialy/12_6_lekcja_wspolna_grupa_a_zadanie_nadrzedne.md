# 12.6. Lekcja: wspólny numer grupy nie oznacza wspólnego zadania nadrzędnego

**Cel:** rozpoznać w fikcyjnym rejestrze organizacji opieki, które zadania należą do jednego pakietu, a które są krokami zadania nadrzędnego.

## Teoria

W FHIR R5 `Task.groupIdentifier` to wspólny identyfikator niezależnych zadań lub zleceń uruchomionych albo zatwierdzonych razem. Pomyśl o nim jak o numerze koperty: mówi, które pozycje zebrano razem. `Task.partOf` wskazuje zadanie, którego dana czynność jest częścią. To relacja między krokiem a zadaniem nadrzędnym, a nie numer pakietu. Brak `partOf` oznacza, że w tym zapisie nie wskazano zadania nadrzędnego; nie dowodzi, że w rzeczywistym procesie go nie ma.

## Przykład rozwiązany

W fikcyjnym rejestrze poradni „Sprawdzenie spisu załączników” i „Przygotowanie wersji do przekazania” zapisano z tym samym numerem grupy `F-04`. Oba wpisy mają osobne identyfikatory. Tylko przygotowanie wersji wskazuje w `partOf` rekord `Task/przekazanie`.

**Odczyt:** obie czynności są w grupie `F-04`. Tylko druga jest w tym rejestrze jawnie zapisana jako krok zadania `Task/przekazanie`. Z samego numeru grupy nie wynika, że pierwsza jest jego krokiem ani że którakolwiek została zakończona.

## Zadanie do samodzielnego wykonania

| Czynność | `groupIdentifier` | `partOf` |
|---|---|---|
| A. Sprawdź spis | G-8 | — |
| B. Zapisz opis | G-8 | Task/pakiet |
| C. Zweryfikuj numer wersji | — | Task/pakiet |

1. Które czynności zapisano razem pod numerem G-8?
2. Które czynności są udokumentowane jako kroki zadania `Task/pakiet`?
3. Czy z tej tabeli wynika, że A jest niezależna w rzeczywistym procesie albo że B zakończono?

## Odpowiedź i uzasadnienie

1. **A i B**: mają ten sam jawnie wpisany identyfikator grupy.
2. **B i C**: oba wpisy wskazują ten sam rekord w `partOf`. Przy C brak numeru grupy nie usuwa jawnej relacji do zadania nadrzędnego.
3. **Nie w obu przypadkach**: przy A brakuje zapisu relacji, a nie dowodu jej braku. Przy B podano strukturę zadania, nie jego stan wykonania.

Przykłady są fikcyjne. Lekcja dotyczy dokumentowania procesu, nie postępowania klinicznego.

Źródło: HL7, [FHIR R5, definicje Task.groupIdentifier i Task.partOf](https://hl7.org/fhir/R5/task-definitions.html#Task.groupIdentifier).
