# 5.11. „Zawiera dane syntetyczne” nie oznacza „nie zawiera danych rzeczywistych”

**Cel:** odczytaj deklarację DICOM o danych syntetycznych i odróżnij ją od potwierdzenia pochodzenia całego pliku.

## Teoria

DICOM ma opcjonalne pole `Synthetic Data` (0008,001C). Wartość `YES` oznacza deklarację, że część lub całość zawartości instancji została wytworzona sztucznie zamiast wiernie odzwierciedlać zebrane dane. Sama deklaracja nie mówi, która część jest sztuczna, i nie potwierdza anonimizacji. Brak pola nie rozstrzyga pochodzenia. Standard przewiduje zachowanie `YES` również w treści pochodnej z danych tak oznaczonych.

## Przykład rozwiązany

W fikcyjnym katalogu dydaktycznym rekord A ma `Synthetic Data=YES`, a karta wytworzenia opisuje, że wszystkie piksele i metadane utworzono od zera. Rekord B ma taki sam znacznik, lecz jego karta mówi tylko, że sztuczny jest fragment treści. Same tagi są jednakowe, dowody różne: tylko przy A podano zakres obejmujący całość. Z pola B nie można wnioskować, że obiekt wolno udostępnić.

## Ćwiczenie samodzielne

- C ma `YES`, ale nie ma karty wytworzenia.
- D nie ma pola `Synthetic Data`, lecz ma realistyczną nazwę modelu urządzenia.
- E jest pochodną C i ma wpis `NO`.

Dla każdego rekordu napisz, co potwierdza sam zapis, czego nie potwierdza i który wpis trzeba wyjaśnić przed uznaniem katalogu za w pełni syntetyczny. Czy któryś rekord można na tej podstawie dopuścić do udostępnienia?

## Odpowiedź i uzasadnienie

C deklaruje obecność danych sztucznych, nie mówi o ich zakresie. D nie ma deklaracji; nazwa modelu nie wystarcza do ustalenia pochodzenia. E wymaga wyjaśnienia, bo standard przewiduje zachowanie `YES` w pochodnej C. W każdym przypadku do wniosku o pełnej syntetyczności brakuje udokumentowanej historii całej zawartości. Żaden z trzech opisów sam nie potwierdza uprawnienia do udostępnienia. Zadanie używa wymyślonych metadanych, bez rzeczywistych obrazów i bez decyzji klinicznych.

Źródło: [DICOM PS3.3, SOP Common Module, Synthetic Data](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.html#table_C.12-1).
