# Moduł 107. Tekst widoczny teraz a szkic po ponownym otwarciu

**Cel:** Na podstawie dwóch prób rozpoznasz, czy formularz zachował treść na otwartym ekranie, czy udostępnia ją także po ponownym otwarciu.

## Teoria

Po błędzie wiadomość może pozostać w polu, bo formularz nadal jest otwarty. To nie dowodzi, że odzyskamy ją po zamknięciu. Osobno sprawdzaj ponowne otwarcie i dokładną wersję lub treść, którą wtedy widzisz. Przetrwanie przeładowania w jednym środowisku nie oznacza jeszcze synchronizacji z innym urządzeniem. Przy komunikacie o błędzie podaj to, co potwierdzono, i użyteczny następny krok.

## Przykład rozwiązany

W fikcyjnym projekcie edukacyjnym otwarty formularz nadal pokazuje wersję „Zielona karta 2” mimo braku potwierdzenia zapisu. Po ponownym otwarciu w makiecie pojawia się „Zielona karta 1”. W pierwszej próbie zachowano tekst na ekranie. Druga potwierdza dostęp do starszej wersji, nie odzyskanie nowszej ani trwałą utratę nowszej w każdym miejscu.

## Ćwiczenie samodzielne

Zespół testuje wyłącznie fikcyjne dane. Po błędzie ekran A i ekran B nadal pokazują zdanie „Próba 12: dodatkowy akapit”. Po ponownym otwarciu A pokazuje „Próba 12” bez dodatkowego akapitu. B pokazuje całe zdanie; ta próba odbyła się tylko w tej samej przeglądarce. Napisz po jednym komunikacie o tym, co wykazano. Zaproponuj osobną próbę pozwalającą sprawdzić, czy wersja B jest dostępna na drugim urządzeniu, bez korzystania z prywatnych danych.

## Odpowiedź i uzasadnienie

- **A:** „Dodatkowy akapit pozostał na otwartym ekranie, ale nie odtworzył się przy ponownym otwarciu”. Nie oznacza to bez dodatkowych dowodów, że jest nieodwracalnie utracony.
- **B:** „W tej samej przeglądarce przy ponownym otwarciu odtworzono również dodatkowy akapit”. To nie jest jeszcze dowód zapisu na serwerze ani synchronizacji.
- **Próba oddzielna:** W środowisku szkolnym użyj fikcyjnego konta i unikatowego tekstu. Otwórz ten sam szkic w odrębnym, czystym środowisku testowym bez kopiowania lokalnych danych. Sprawdź identyfikator szkicu i pełny tekst. Nie uznawaj samego tytułu za potwierdzenie synchronizacji.

Źródło dla projektowania komunikatu o zachowaniu treści: [GOV.UK Design System: błąd usługi](https://design-system.service.gov.uk/patterns/problem-with-the-service-pages/). Próby opisano do wykonania na makiecie, nie przeprowadzono ich na żywo.
