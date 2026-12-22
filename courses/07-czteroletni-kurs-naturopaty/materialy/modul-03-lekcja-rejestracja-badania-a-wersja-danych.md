# Moduł 3. Numer badania nie zastępuje identyfikatora wersji danych

**Cel:** W przypisie do fikcyjnej analizy wtórnej rozróżnisz numer badania, identyfikator zbioru i wersję pliku faktycznie użytego w obliczeniach.

## Teoria

Numer rejestracji wskazuje badanie. Ułatwia powiązanie publikacji pierwotnej i analiz wtórnych, lecz nie gwarantuje, że analizy korzystały z tych samych bajtów lub tej samej wersji danych. Trwały identyfikator zbioru wskazuje udostępniony materiał. Jeśli repozytorium rozróżnia stronę całego zbioru od identyfikatorów kolejnych wersji, cytowanie użytej wersji pomaga odtworzyć wynik.

ICMJE zaleca przy analizie wtórnej danych z badania klinicznego wyraźnie oznaczyć analizę jako wtórną, wskazać publikację pierwotną oraz użyć numeru rejestracji badania macierzystego i trwałego identyfikatora zbioru. DataCite opisuje m.in. powiązania między identyfikatorem całego zbioru a jego wersjami. Nie oznacza to, że każde repozytorium nadaje osobny DOI każdej korekcie: trzeba sprawdzić, co identyfikator faktycznie wskazuje.

## Rozwiązany przykład

Fikcyjne badanie **E-12** ma zbiór **D-12**, a repozytorium nadało osobne identyfikatory jego wersjom **D-12-v1** i **D-12-v2**. W v2 skorygowano jednostkę zapisu dwóch rekordów, bez naboru nowych osób. Analiza korzystała z v2. W zapisie wskazujesz badanie E-12, publikację pierwotną i konkretnie D-12-v2. Nie opisujesz v2 jako kolejnego badania. Nie cytujesz też tylko strony zbioru D-12, jeśli kieruje ona na najnowszą wersję i za rok może już pokazywać inny plik.

## Zadanie do samodzielnego wykonania

Dwie fikcyjne analizy podają tę samą rejestrację **K-8**. W pierwszej przytoczono **K8-dane-v3** i informację o usunięciu jednego zduplikowanego wiersza w eksporcie tej wersji. Druga analiza podaje tylko **K8-dane**, czyli stronę zbioru, która obecnie pokazuje v4. Na tej stronie nie podano, kiedy druga analiza pobrała plik ani jaką wersję wykorzystała.

1. Co wpiszesz w przypisie do pierwszej analizy?
2. Czy możesz stwierdzić, że druga użyła v4 lub że obejmuje inny nabór uczestników?
3. Jakiej informacji brakuje, żeby porównać obliczenia bez zgadywania?

### Odpowiedź i uzasadnienie

Pierwszy przypis powinien wskazywać rejestrację K-8, cytowanie publikacji pierwotnej i trwały identyfikator K8-dane-v3; informacja o zduplikowanym wierszu należy do opisu wersji. Obecne wyświetlanie v4 nie dowodzi, że użyto jej wcześniej. Inna wersja pliku nie dowodzi też nowego naboru, a usunięcie powtórzonego wiersza nie jest automatycznie usunięciem uczestnika z badania. Potrzebujesz trwałego identyfikatora wersji drugiej analizy albo innego wiarygodnego zapisu wskazującego dokładny plik, oraz opisu, co zmieniono między wersjami.

**Źródła:** [ICMJE, Overlapping Publications, sekcja 5](https://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/overlapping-publications.html) i [DataCite, Versioning](https://support.datacite.org/docs/versioning). Oznaczenia i dane w zadaniu są fikcyjne.
