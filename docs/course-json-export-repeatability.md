# Powtarzalny eksport kursu do manifestu JSON

`course-export-json` przygotowuje manifest pośredni z wczytanego katalogu kursu. Nie jest to kopia Moodle MBZ, import z serwera ani dowód, że struktura odtworzy się w Moodle.

## Jak odróżnić zmianę treści od zmiany kolejności kluczy

W tej samej wersji konwertera wyeksportuj dwie lokalne kopie syntetycznego kursu. W drugiej zmień wyłącznie kolejność pól w mapie YAML, nie kolejność sekcji, aktywności, rozdziałów lub innych list. Następnie:

```sh
python -m magic_moodle course-export-json ./fixture-a ./out/manifest-a.json
python -m magic_moodle course-export-json ./fixture-b ./out/manifest-b.json
cmp ./out/manifest-a.json ./out/manifest-b.json
```

Brak komunikatu i kod 0 z `cmp` oznaczają zgodność bajtów. Przy wczytywaniu nie przestawiaj list. Eksport sortuje klucze zagnieżdżonych map, ale zachowuje kolejność sekcji, aktywności i list, dla których kolejność może mieć znaczenie. Nie porównuj bezpośrednio pliku z poprzednią implementacją bez ponownego wygenerowania punktu odniesienia: sama zmiana serializacji może dać inny skrót.

Jeżeli dwa różne klucze wejściowe stałyby się jednym kluczem tekstowym w JSON, eksport zgłasza błąd przed zapisem. Dotychczasowy plik docelowy pozostaje bez zmian. Najpierw rozstrzygnij, co oznaczają oba pola w źródle; nie wybieraj automatycznie ostatniej wartości.

Testy regresyjne: `python -m pytest -q tests/core/test_course_export.py`. Nie wymagają konta, danych produkcyjnych ani połączenia z Moodle. Test archiwum MBZ i odtworzenie aktywności pozostają oddzielnym etapem.

### Podsumowania sekcji w lokalnym manifeście

Jeśli `section.yaml` deklaruje plik Markdown w `summary.markdown_file`, manifest zachowuje jego tekst w opcjonalnym polu `summary_markdown`, łącznie z zakończeniami wierszy. Jawnie pusty plik pozostaje pustym tekstem. Sekcja bez takiej deklaracji nie otrzymuje nowego pola. Brak wskazanego pliku przerywa wczytywanie zamiast tworzyć niepełną migawkę. Jest to lokalny format pośredni; ta zmiana nie publikuje podsumowań przez REST i nie tworzy MBZ.
