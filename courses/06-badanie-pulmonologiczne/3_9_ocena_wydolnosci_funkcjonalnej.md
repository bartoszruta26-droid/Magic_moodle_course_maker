# 3.9. Ocena wydolności funkcjonalnej

**Status:** pierwsza wersja robocza do niezależnego przeglądu klinicznego i pilotażu w Moodle. Zadania służą wyłącznie czytaniu fikcyjnych zapisów, nie kwalifikacji do wysiłku, wykonaniu próby w domu ani zmianie leczenia. W praktyce dobór próby, nadzór i bezpieczeństwo należą do właściwie przygotowanego zespołu.

## 1. Cel: opisać pomiar, zanim porówna się wyniki

Po lekcji uczestnik potrafi wskazać, **jaka próba dała wynik**, **w której fazie zarejestrowano objaw lub odczyt** i **czego brakuje do porównania**. Opis funkcjonowania na co dzień, wynik standaryzowanej próby i ocena przyczyny ograniczenia odpowiadają na różne pytania. Nie wyprowadzaj rozpoznania z dystansu ani z pojedynczego wskazania urządzenia.

| Warstwa opisu | Przykład zapisu | Granica wnioskowania |
| --- | --- | --- |
| Codzienna aktywność | Osoba zgłasza przerwy podczas zwykłego dojścia do przystanku. | To relacja o konkretnej czynności i kontekście, nie wynik próby marszowej. |
| Przebieg monitorowanej próby | Zapis rozpoznaje typ próby, warunki i przerwanie albo sposób zakończenia. | Nie zastępuj rzeczywistego przebiegu nazwą protokołu. Nie oznaczaj przerwanej próby jako ukończonej. |
| Duszność | Zapis rozdziela wypowiedź osoby od obserwacji zespołu i umieszcza obie w czasie. | Opis objawu nie wskazuje sam z siebie mechanizmu ani rozpoznania. |
| Wskazanie pulsoksymetru | Oddziel odczyt sprzed próby, odczyt w określonym momencie i odczyt po zakończeniu. | Odczyt po zakończeniu nie dowodzi, jakie były wartości wcześniej; uwzględnij opis wiarygodności z [lekcji 3.8](3_8_ocena_krazenia_i_objawow_towarzyszacych.md). |

## 2. Porównywalność: różnica liczb nie musi oznaczać zmiany stanu

Standard techniczny ERS/ATS [1] opisuje wpływ sposobu wykonania na wynik sześciominutowej próby marszu (6MWT), w tym warunków trasy, stosowanego sprzętu, tlenu i sposobu zachęcania. Odnotowuje także efekt uczenia się przy kolejnych próbach. Zapis „dłuższy dystans” nie jest zdaniem „stan poprawił się z powodu leczenia”, jeśli zmieniły się warunki albo nie opisano ich porównywalności. Standard dotyczy monitorowanych prób w chorobach przewlekłych i nie ustanawia tu polskiego zakresu uprawnień, procedury działania ani indywidualnych progów.

~~~mermaid
flowchart TD
    A["Odczytaj typ próby i warunki"] --> B{"Próba ukończona według zapisu?"}
    B -->|Nie lub brak danych| C["Zachowaj status i odnotowaną przyczynę"]
    B -->|Tak| D{"Warunki i fazy odczytu porównywalne?"}
    D -->|Brak pewności| E["Zapisz różnicę danych bez wniosku o zmianie stanu"]
    D -->|Porównywalne| F["Opisz różnicę i jej ograniczenia"]
~~~

**Wariant tekstowy:** ustal rodzaj próby, warunki i status zakończenia. Następnie osobno sprawdź, kiedy opisano duszność i kiedy wykonano odczyt. Przy braku porównywalności opisz najpierw brak, a nie kierunek zmiany stanu.

## 3. Warsztat: przeczytaj fikcyjny zapis

| Karta | Materiał do oceny | Oczekiwany wniosek |
| --- | --- | --- |
| F1 | Drugi dystans jest większy, lecz trasy się różniły. | Można opisać różnicę wyników i zmianę warunków; nie przypisuj jej wyłącznie zmianie stanu. |
| F2 | Jest odczyt po zakończeniu i informacja o duszności podczas próby. Brak danych z chwili jej wystąpienia. | Zapisz osobno odczyt końcowy i moment zgłoszenia objawu. Nie wyliczaj z nich najniższego wskazania. |
| F3 | Zespół zakończył próbę wcześniej, a dokładnej przyczyny nie podano w karcie. | Zapisz „przerwana; przyczyna nieudokumentowana w dostępnym zapisie”. Nie dopisuj powodu, wyniku pełnej próby ani instrukcji powtórki. |
| F4 | Dwie próby przeprowadzono w podobnych opisanych warunkach, ale pierwsza była pierwszym kontaktem z zadaniem. | Opisz porównanie wraz z możliwym efektem uczenia się; nie twierdź, że wyjaśnia on różnicę u tej osoby. |

Uzupełnij [kartę porównania (CSV)](materialy/3_9_karta_porownania_prob.csv) lub zapisz: **typ próby / faza obserwacji / warunki / status / granica wniosku**. W scence przerwania nie proponuj kontynuacji ani modyfikacji tlenu. W sytuacji rzeczywistej nie organizuj samodzielnie próby na podstawie tej lekcji; zespół stosuje własne procedury kwalifikacji i przerwania.

[Trzy pytania GIFT](question-bank/3_9.gift) sprawdzają różnice między zakończeniem, porównywalnością i fazą odczytu.

## 4. Źródła i materiały

Nie dodano nagrania. Schemat z wariantem tekstowym, tabela i karta CSV pozwalają przeprowadzić ćwiczenie bez odtwarzacza.

1. Holland AE, Spruit MA, Troosters T, et al. [An official European Respiratory Society/American Thoracic Society technical standard: field walking tests in chronic respiratory disease](https://doi.org/10.1183/09031936.00150314). Eur Respir J. 2014;44(6):1428–1446. Standaryzacja i interpretacja, EN, odczyt 5 gru 2026. Przywołano warunki porównywania i efekt uczenia, nie zalecenia dotyczące rozpoczęcia lub przerwania próby.
