# 4.1. Jaką średnią dopuściłoby to samo zaokrąglenie?

**Cel:** Z dwóch zaokrąglonych zapisów ustalisz możliwy zakres średniej pierwotnych odczytów, zamiast uznawać jedną wartość za pewną.

## Teoria

Zaokrąglenie do jednej cyfry po przecinku zastępuje wiele możliwych odczytów jednym zapisem. Granice w tym ćwiczeniu leżą po 0,05 od zapisu. Przy dokładnej połowie wybieramy parzystą cyfrę dziesiątych: jeśli jest parzysta, obie granice pasują do danego zapisu; jeśli nieparzysta, żadna nie pasuje. Granice dla średniej obliczysz, uśredniając osobno dolne i osobno górne granice. Krańcowa średnia jest możliwa tylko wtedy, gdy wszystkie odczyty mogą jednocześnie osiągnąć swoje odpowiednie krańce. To ograniczenie wynikające z formatu raportu, nie przedział niepewności pomiaru ani gwarancja dotycząca prawdziwej wielkości.

## Przykład rozwiązany

Tabela z fikcyjnego stanowiska pokazuje 2,2 i 2,3. Pierwszy odczyt mógł wynosić od 2,15 do 2,25 włącznie; drugi musiał być większy od 2,25 i mniejszy od 2,35. Średnia przed zaokrągleniem jest więc **ściśle między 2,20 a 2,30**. Dolna granica wymagałaby drugiego odczytu 2,25, a ten zapisano by jako 2,2. Górna wymagałaby 2,35, a ten zapisano by jako 2,4. Same pola nie potwierdzają, że średnia była dokładnie 2,25.

## Ćwiczenie samodzielne

Z dwóch odczytów zostały tylko pola 4,0 i 4,2. Wiadomo, że zastosowano tę samą regułę, a odczyty przed zaokrągleniem mogły zawierać co najmniej setne. Podaj dolną i górną granicę średniej, sprawdź ich osiągalność, a następnie odpowiedz: czy średnia musiała być większa niż 4,10? Podeprzyj odpowiedź zestawem odczytów.

## Odpowiedź i uzasadnienie

Zakres to **od 4,05 do 4,15 włącznie**. Dla parzystych cyfr dziesiątych zarówno para (3,95; 4,15), jak i para (4,05; 4,25) daje zapis (4,0; 4,2). Pierwsza para ma średnią 4,05, druga 4,15, więc przekroczenie 4,10 nie jest pewne. Średnia wyświetlonych liczb 4,10 nie odtwarza usuniętych cyfr.

Źródła: [NIST GLP 9, reguła przy dokładnej połowie i unikanie przedwczesnego zaokrąglania](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.6969-2018.pdf#page=22) oraz [JCGM GUM, pojęcie niepewności pomiaru](https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/C045315e_FILES/MAIN_C045315e/03_e.html). Wszystkie dane są fikcyjne, bez progów klinicznych.
