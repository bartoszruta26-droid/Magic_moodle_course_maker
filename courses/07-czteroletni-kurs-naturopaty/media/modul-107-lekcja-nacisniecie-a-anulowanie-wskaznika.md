# Moduł 107. Naciśnięcie, zwolnienie i anulowanie kliknięcia

**Cel:** sprawdź, czy uczestnik może wycofać niezamierzoną akcję wskaźnikiem, zanim formularz coś zmieni.

## Teoria

Osoba może nacisnąć przycisk myszy lub dotknąć ekranu w złym miejscu. Zwykła aktywacja przy zwolnieniu przycisku pozwala odsunąć wskaźnik poza kontrolkę i dopiero wtedy go zwolnić. Wizualne pokazanie naciśnięcia nie musi wykonywać danej operacji.

WCAG 2.2, kryterium 2.5.2 (A), dopuszcza kilka rozwiązań dla akcji uruchamianych jednym wskaźnikiem: naciśnięcie nie wykonuje funkcji; akcja kończy się przy zwolnieniu i można ją przerwać lub cofnąć; zwolnienie samo odwraca skutek naciśnięcia; albo uruchomienie przy naciśnięciu jest niezbędne. Nie traktuj ostatniej opcji jako wygodnego wyjątku dla zwykłego przycisku usuwania.

## Rozwiązany przykład

W makiecie „Usuń kartę próbnego projektu” usuwa element już po naciśnięciu. Odsunięcie myszy nic nie zmienia. Dobrym rozwiązaniem jest zwykły przycisk HTML i standardowa obsługa `click`, bez logiki usuwania przy `pointerdown`. Sprawdź dwie próby: **naciśnij, odsuń i puść** (karta zostaje), a potem **naciśnij i puść wewnątrz przycisku** (wykonuje się akcja). Zwykły przycisk powinien nadal działać z klawiatury.

## Zadanie

Porównaj trzy makiety z fikcyjną kartą projektu:

1. Przycisk A tylko zmienia wygląd po naciśnięciu. Akcja zachodzi po zwolnieniu na przycisku; zwolnienie poza nim niczego nie zapisuje.
2. Przycisk B trwale usuwa kartę w chwili naciśnięcia. Zwolnienie nic nie odwraca.
3. Przycisk C pokazuje tymczasowy podgląd od chwili naciśnięcia. Każde zwolnienie usuwa podgląd i przywraca stan wyjściowy.

Które zachowania spełniają którą z opisanych dróg? Co poprawisz w B?

## Odpowiedź i uzasadnienie

A spełnia drogę **bez wykonywania funkcji przy naciśnięciu**. C spełnia drogę **odwrócenia skutku przy zwolnieniu**, bo podgląd nie zostawia trwałej zmiany. B nie daje takiej ochrony. Przenieś operację na standardową aktywację i sprawdź anulowanie przez zwolnienie poza kontrolką; przy ryzykownej akcji rozważ też osobne potwierdzenie. Wynik tych prób dotyczy wskaźnika, a nie pełnej zgodności całego projektu.

Źródło: [W3C, WCAG 2.2: 2.5.2 Pointer Cancellation](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html).
