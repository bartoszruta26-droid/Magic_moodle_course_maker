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
- Manifest v1 wymaga identycznego skrótu planu; manifest v2 pozwala zmieniać treść, lecz wymaga zgodnej tożsamości kursu, sekcji i aktywności oraz witryny. Zmiana kolejności może zmienić skrót tożsamości i zatrzymać wznowienie przed zapisem.
- Jeśli zapisany kurs zniknie lub jego identyfikator przestanie pasować do nazwy skróconej, narzędzie nie utworzy automatycznie nowego kursu.
- Manifest jest zapisywany atomowo. Pliki będące dowiązaniami symbolicznymi są odrzucane.
- Zapisany postęp jest informacyjny. Przy wznowieniu operacje są ponownie weryfikowane w Moodle, a nie pomijane wyłącznie na podstawie lokalnego pliku.

## Ograniczenia

Manifest ułatwia wznowienie i audyt postępu, ale nie zapewnia atomowości całej publikacji kursu. Awaria może pozostawić częściowo opublikowany kurs. Wznowienie jest bezpieczne tylko w zakresie idempotencji endpointów. Aktualizacja istniejącej treści aktywności i trwała synchronizacja wersji źródłowej wymagają osobnych endpointów aktualizacji.
## Stabilność identyfikatorów i migracja manifestu

Identyfikator aktywności `mm-<32 znaki SHA-256>` pozostaje zgodny z dotychczasowym kontraktem: nazwa skrócona kursu, identyfikator sekcji, typ i ścieżka źródłowa. Zmiana tytułu nie zmienia identyfikatora; zmiana ścieżki, typu lub sekcji może go zmienić. Nie usuwaj manifestu tylko po to, aby ominąć niezgodność tożsamości. Powtórzenie identyfikatora w planie jest błędem preflight blokującym publikację przed kontaktem z Moodle. Dla Book zalecane są jawne, niezmienne `source_id` rozdziałów; domyślne ID wyliczane z tytułu zmienia się po jego zmianie. Nie zastępuj historycznych ID bez jawnej migracji i odczytu istniejących mapowań. Migracja v1 do v2 przy identycznym planie zachowuje identyfikatory aktywności oraz mapowania chapterids; test klienta symulowanego nie zastępuje testu na natywnym Moodle.
