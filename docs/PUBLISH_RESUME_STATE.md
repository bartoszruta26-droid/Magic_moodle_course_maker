# Manifest wznowienia publikacji Moodle

Manifest jest opcjonalnym, lokalnym dziennikiem postępu publikacji. Nie zastępuje kopii zapasowej Moodle ani mechanizmu transakcji po stronie serwera.

## Użycie

```bash
python -m magic_moodle moodle-publish courses/03-kurs-masazysta-med10 \
  --category-id 2 \
  --state-file .local-state/med10-publish.json
```

W razie przerwania publikacji uruchom to samo polecenie z tym samym plikiem stanu. Klient ponownie sprawdza sekcje i aktywności w Moodle. Endpointy rozpoznają już utworzone aktywności po stabilnym identyfikatorze źródłowym, więc ponowienie nie powinno tworzyć duplikatów.

## Co zapisuje manifest

- wersję formatu;
- nazwę skróconą kursu;
- skrót planu publikacji;
- skrót adresu witryny Moodle;
- identyfikator kursu po stronie Moodle;
- listę zaktualizowanych sekcji;
- identyfikatory i wyniki obsłużonych aktywności;
- etap przerwania i typ wyjątku.

Manifest **nie zapisuje tokenu Moodle, hasła, treści pytań ani treści aktywności**. Zawiera identyfikatory Moodle i dane operacyjne, dlatego należy traktować go jako plik administracyjny i nie publikować w repozytorium.

## Zasady bezpieczeństwa

- Nie używaj tego samego pliku stanu dla różnych kursów, planów ani serwerów Moodle.
- Manifest v1 wymaga identycznego skrótu planu. Manifest v2 dopuszcza zmianę treści przy zachowaniu tożsamości kursu, sekcji i aktywności oraz witryny. Zmiana kolejności całego planu może wymagać uzgodnienia tożsamości przed zapisem.
- Jeśli zapisany kurs zniknie lub jego identyfikator przestanie pasować do nazwy skróconej, narzędzie nie utworzy automatycznie nowego kursu.
- Manifest jest zapisywany atomowo. Pliki będące dowiązaniami symbolicznymi są odrzucane.
- Zapisany postęp jest informacyjny. Przy wznowieniu operacje są ponownie weryfikowane w Moodle, a nie pomijane wyłącznie na podstawie lokalnego pliku.

## Ograniczenia

Manifest ułatwia wznowienie i audyt postępu, ale nie zapewnia atomowości całej publikacji kursu. Awaria może pozostawić częściowo opublikowany kurs. Wznowienie jest bezpieczne tylko w zakresie idempotencji endpointów. Aktualizacja istniejącej treści aktywności i trwała synchronizacja wersji źródłowej wymagają osobnych endpointów aktualizacji.
## Stabilna tożsamość i zmiana kolejności

Identyfikator aktywności zachowuje dotychczasowy algorytm SHA-256 z nazwy skróconej kursu, ID sekcji, typu i ref. Zmiana nazwy wyświetlanej lub kolejności aktywności nie zmienia tego identyfikatora. Powtórzone ID sekcji albo aktywności zatrzymują preflight. Zmiana ref/ID sekcji lub kolejności całego planu może nadal wymagać kontrolowanego uzgodnienia manifestu; nie należy usuwać go w celu obejścia bramki. Rozdziały książki z jawnym source_id zachowują mapowanie chapter ID po zmianie nazwy i kolejności. Automatyczna migracja dawnych rozdziałów identyfikowanych tytułem nie jest wykonywana.

Migracja v1 do v2 przy identycznym planie zachowuje idnumber aktywności i zapisane chapterids. Test symulowanego klienta sprawdza odtworzenie tego mapowania bez ponownego tworzenia kursu; nie zastępuje testu migracji rzeczywistej instancji Moodle. Poprawkę odzyskano z PR #123, bez dublowania kontroli powtórzonych ID ani cofania późniejszego kodu.
