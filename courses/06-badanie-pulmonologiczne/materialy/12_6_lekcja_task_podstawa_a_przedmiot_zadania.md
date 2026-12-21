# 12.6. Zadanie: co pozwala je wykonać, a co ma ono zrealizować?

**Cel:** odróżnić w zapisie organizacji opieki plan leżący u podstaw zadania od zlecenia, które to zadanie realizuje.

## Teoria

W [HL7 FHIR R5, definicje Task](https://hl7.org/fhir/R5/task-definitions.html) pole `Task.basedOn` może wskazywać nadrzędną podstawę upoważniającą do utworzenia zadania. Pole `Task.focus` wskazuje przedmiot zadania; jeżeli zadanie służy wykonaniu konkretnego zlecenia, to właśnie ono trafia do `focus`. W tym zastosowaniu nie wpisuje się tego samego zasobu w oba miejsca. `Task.partOf` oznacza inne zadanie, którego częścią jest dany krok, a nie sam plan ani zlecenie.

## Rozwiązany przykład

Na fikcyjnej tablicy koordynacji plan P stanowi podstawę działań, zlecenie S dotyczy przygotowania materiału edukacyjnego, a zadanie T ma wykonać to zlecenie. Przy takim modelu `T.basedOn → P`, `T.focus → S`. Zlecenie i plan pozostają odrębnymi rekordami. Sama obecność T nie dowodzi, że materiał jest gotowy lub że ktoś go otrzymał.

## Zadanie samodzielne

Zespół szkoleniowy pracuje na kartach:

- P-2: nadrzędny plan ćwiczenia koordynacyjnego.
- S-8: zlecenie uporządkowania materiałów do spotkania.
- T-4: zadanie wykonania zlecenia S-8, utworzone na podstawie P-2.
- T-5: podrzędny krok porównania wersji materiału, będący częścią T-4.

1. Wskaż wartość `basedOn` i `focus` dla T-4.
2. Wskaż wartość `partOf` dla T-5.
3. Na innej karcie zapisano tylko zadanie wykonania S-9, bez odrębnej podstawy. Które pole wskaże S-9? Czy należy uzupełnić drugie pole tym samym identyfikatorem?
4. Czy te odnośniki dowodzą wysłania lub odbioru materiałów?

## Odpowiedź i uzasadnienie

1. **`basedOn → P-2`**, bo plan jest odrębną podstawą utworzenia zadania; **`focus → S-8`**, bo zadanie wykonuje to zlecenie.
2. **`partOf → T-4`**. Zależność dotyczy dwóch zadań, nie zlecenia.
3. **`focus → S-9`**. Nie powiela się S-9 w `basedOn`; jeśli brak odrębnej podstawy w tym zapisie, pole może pozostać puste.
4. **Nie.** Odnośniki opisują strukturę procesu, nie zdarzenie wykonania, wysłania ani odbioru. Potrzebny byłby odrębny zapis odpowiadający temu zdarzeniu.

To ćwiczenie z powiązań w fikcyjnych rekordach FHIR R5, bez przekazywania dokumentów i bez decyzji klinicznych.
