# Moduł 10. Kondensator po pierwszym cyklu i po wielu cyklach

**Cel:** Rozpoznasz, kiedy koniec cyklu ładowania i rozładowania jest taki sam jak jego początek, mimo że napięcie zmienia się w trakcie cyklu.

## Teoria

W idealnym modelu RC po stałym czasie napięcie kondensatora pokonuje stałą część różnicy do napięcia źródła. Załóżmy, że w każdym etapie znika połowa różnicy. Jeśli etap górny ma napięcie H, a dolny L, to dla napięcia początkowego U po pierwszym etapie otrzymasz (U + H)/2. Po drugim jest to **(U + H + 2L)/4**. Stan okresowy występuje, jeśli koniec cyklu ma tę samą wartość co początek. Nie jest to stan o stałym napięciu przez cały cykl.

## Rozwiązany przykład

W fikcyjnym modelu H = 12 V, a L = 0 V. Startując od 0 V, otrzymasz w pierwszym cyklu 6 V, a potem 3 V. W następnym cyklu: 7,5 V i 3,75 V. W stanie okresowym U = (U + 12)/4, więc **U = 4 V**. W połowie cyklu jest **8 V**, po czym napięcie wraca do 4 V. Po każdym pełnym cyklu różnica względem 4 V maleje czterokrotnie, bo każdy etap zmniejsza ją o połowę.

## Zadanie samodzielne

Teraz przyjmij H = 10 V i L = 1 V. Start jest równy 4 V. Policz napięcie po każdym etapie i oceń, czy ten cykl już jest okresowy. Czy powrót do 4 V oznacza, że w trakcie cyklu napięcie się nie zmieniło?

### Odpowiedź i uzasadnienie

Po pierwszym etapie jest **7 V**, po drugim **4 V**. Napięcie końcowe jest równe początkowemu przy tym samym przełączaniu, więc kolejne cykle powtórzą przebieg 4 → 7 → 4 V. Napięcie się zmienia; powtarza się cały cykl, nie pojedyncza stała wartość.

To model rachunkowy, bez budowania układu ani zastosowania medycznego.
