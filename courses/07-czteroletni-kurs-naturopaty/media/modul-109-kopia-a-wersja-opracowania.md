# Moduł 109. Kopia pliku a wersja tego samego opracowania

**Cel:** w projekcie końcowym odróżnić liczbę plików od liczby opracowań i ustalić, z której wersji pochodzi omawiana informacja. Wszystkie rekordy są fikcyjne.

| Przykład | Obserwacja | Decyzja dla rejestru projektu |
| --- | --- | --- |
| A | PDF z dwóch katalogów ma tę samą sumę SHA-256 i opis wskazuje to samo wydanie. | Jedno wydanie w rejestrze, dwa miejsca przechowywania. Nie licz dwóch kopii jako dwóch źródeł. |
| B | Opracowanie oznaczone 1.1 wskazuje wydanie 1.0 jako poprzednie; w 1.1 poprawiono tabelę. | Jedno opracowanie w dwóch powiązanych wersjach. Zachowaj oba znaczniki i zacytuj dokładnie tę wersję, z której pochodzi tabela. |
| C | Dwa pliki mają podobny tytuł i różne sumy, ale brak autora, daty i informacji o relacji. | Status „relacja nieustalona”. Różne sumy nie przesądzają, czy to nowe wydanie, inny format czy niezależne opracowanie. Nie usuwaj żadnego bez sprawdzenia. |

**Klucz (3 punkty):** po 1 punkcie za opis relacji i decyzji w każdym wierszu. W przykładzie B dopisz, czy treść zmiany jest istotna dla omawianego wniosku. Przytoczenie dwóch wersji może być potrzebne do opisania zmiany, ale nie czyni z nich dwóch niezależnych źródeł.

Źródło techniczne: [DataCite, Versioning](https://support.datacite.org/docs/versioning). Standard pokazuje, jak rozróżniać numer wersji i relację między wydaniami; ćwiczenie nie wymaga nadawania DOI.
