# 2.11 – Ćwiczenie formujące: różnicowy i nieróżnicowy błąd klasyfikacji

**Kurs badania endokrynologicznego, moduł 2, podtemat 2.11. Samodzielna praktyka na papierze, nieoceniana.** Wszystkie dane dotyczą wyłącznie wymyślonych kart katalogu dekoracji. Karty nie reprezentują osób, nie są dokumentacją medyczną, nie zawierają wyników badań i nie opisują żadnej procedury. Nie przeprowadzamy wywiadów, testów ani obserwacji ludzi. Materiał nie służy do rozpoznawania, leczenia, wyboru postępowania ani oceny klinicznej. 🎯 Celem jest odróżnienie zgodności ogółem od profilu błędów w jawnie określonych częściach katalogu.

## 1. Słownik modelu

Fikcyjny archiwista zestawia karty dwóch części wystawy A i B. Na każdej karcie znajduje się etykieta bazowa X, którą na potrzeby przykładu uznajemy za określoną i prawidłową w jawnej wersji słownika. Etykieta ma jedną z dwóch postaci: K albo M. Odrębny arkusz zawiera etykietę zapisaną Z. Może być K, M albo brak wpisu. Na papierze znamy wszystkie informacje, które jawnie podano; niczego nie pozyskujemy od osób ani z zewnętrznych systemów. Symbol G wskazuje część wystawy, A albo B. Fizyczne rozłożenie kartek nie ma tu znaczenia; rozpatrujemy wyłącznie podane tabele.

Termin błąd klasyfikacji oznacza w tym modelu, że etykieta Z nie jest zgodna z etykietą X, przy założeniu tego samego słownika oraz rozpoznanej tożsamości karty. Pomyłki mogą mieć dwa kierunki: prawdziwe K zapisano jako M albo prawdziwe M jako K. Wiersze stanowią podstawę do obliczenia odsetka danego rodzaju niezgodności względem liczby kart o **ustalonej etykiecie bazowej** w danym dziale. Nie obliczamy parametrów jakiegokolwiek narzędzia diagnostycznego.

Różnicowość oznacza, że udokumentowany profil niezgodności względem ustalonego rodzaju bazowego różni się między A i B. Nieróżnicowość, w sensie tego jawnego modelu, oznacza, że dla każdego porównywanego rodzaju bazowego odsetek konkretnej zmiany jest taki sam w obu częściach. Zatem nie wystarczy porównać ogólnej liczby poprawnych wpisów. Jeżeli w jednej części znajduje się dużo K i mało M, a w drugiej odwrotnie, ogólne odsetki niezgodności mogą być inne nawet przy tym samym profilu. Mogą też być identyczne przy profilach odmiennych.

**Ważne:** w rzeczywistych analizach statystycznych rozróżnienie różnicowości dotyczy zależności warunkowych, a nie stwierdzenia, że niewielka tabela przypadkowo ma równe liczby. Nasze zadania zakładają kompletne, deterministyczne katalogi, a nie losowe próby. Podpis „nieróżnicowy w przedstawionym kompletnym modelu A/B” jest prawidłowy tylko wtedy, gdy rzeczywiście można porównać odpowiednie kategorie; nie dowodzi zachowania procesu poza tą tabelą. Nieuprawnione jest automatyczne przypisywanie kierunku zniekształcenia, nawet gdy profil jest równy. W szczególności nie będziemy stosować tej klasyfikacji do jakichkolwiek danych zdrowotnych.

## 2. Przykład rozwiązany

| Dział | X | Z=K | Z=M | razem X |
|---|---|---:|---:|---:|
| A | K | 8 | 2 | 10 |
| A | M | 1 | 9 | 10 |
| B | K | 9 | 1 | 10 |
| B | M | 2 | 8 | 10 |

W A odsetek K→M wynosi 2/10, a M→K wynosi 1/10. W B odpowiednie liczby wynoszą 1/10 oraz 2/10. Każdy dział ma siedemnaście zgodnych wpisów w dwudziestu kartach, czyli 85% zgodności. Mimo tej identyczności profile są różne. W A zapisanych jako K jest 8+1=9 kart, w B 9+2=11. Etykieta bazowa K występowała w obu działach po dziesięć razy. Zatem przedstawiona różnica zapisanych K nie odtwarza rzeczywistej różnicy liczebności K, ponieważ na poziomie bazowym takiej różnicy nie było.

Inaczej opiszemy te wyniki, jeśli podamy tylko 17/20. Poprawny podpis brzmi: oba działy mają równą ogólną zgodność, ale pomyłki K→M i M→K rozkładają się odmiennie między działami, skutkiem czego liczba zapisanych K jest różna pomimo tej samej liczby bazowych K. Nie wynika z tego przyczyna pomyłek ani ocena pracowników, ponieważ są to wyłącznie rekordy sztucznego przykładu. Nie twierdzimy, że któraś etykieta jest bardziej pożądana.

```mermaid
flowchart TD
 A["📄 G: dział A lub B"] --> B["X: etykieta bazowa"]
 B --> C["Z: etykieta zapisana"]
 C --> D["Porównaj K→M osobno"]
 C --> E["Porównaj M→K osobno"]
 D --> F["Porównaj profile warunkowe"]
 E --> F
 F --> H["Opisuj zgodność i zmianę liczebności oddzielnie"]
```

Alternatywa tekstowa: najpierw ustal dział, następnie etykietę bazową i zapisaną, porównaj odsetki dwóch kierunków niezgodności przy odpowiadających im mianownikach i dopiero potem opisz zgodność ogółem oraz zapisaną liczebność. [Infografika SVG](2_11_praktyka_profil_bledu.svg). [Pakiet H5P](../h5p/2_11_praktyka_profil_bledu.h5p) ma cztery pola odkrywane pojedynczo, cztery statyczne slajdy, jednorazową czterosekundową animację i dwa pytania z feedbackiem. Dostępny bez oglądania animacji odpowiednik jest w tym rozdziale. Bez dźwięku. Nie jest elementem oceniania ani dokumentacją medyczną.

## 3. Sześć stacji papierowych

Każdą stację rozwiązuj z jawną tabelą przed sobą, bez przeprowadzania pomiaru lub obserwacji innych osób. Zapisz obliczenia i jedno krótkie zdanie ograniczające interpretację. Nie zmieniaj podanych danych. Jeśli danej kolumny nie ma, oznacz niewiadomą. Można korzystać z ułamków zamiast procentów. Klucz służy do samodzielnej korekty, nie odnotowuje się ocen w dzienniku.

### A. Równa ogólna zgodność, różny profil

| Dział | X | Z=K | Z=M |
|---|---|---:|---:|
| A | K | 6 | 4 |
| A | M | 2 | 8 |
| B | K | 8 | 2 |
| B | M | 4 | 6 |

Oblicz cztery ułamki pomyłek, używając sumy odpowiedniego wiersza jako mianownika. Dla każdej części oblicz zgodność ogółem. Następnie zapisz liczbę K w bazie oraz w zapisie i porównaj części. Redaktor proponuje podpis „wszystkie parametry są takie same, ponieważ w A i B poprawiono tyle samo kart”. Wskaż dokładny kontrprzykład z tabeli, popraw podpis i nie utożsamiaj błędnego wpisu z faktyczną korektą, której proces nie jest opisany. Ostatnie zdanie powinno wskazywać, że przyczyna rozkładu błędów nie wynika z samych liczb. W szczególności nie przypisuj cech ludziom.

### B. Różna ogólna zgodność, równy model pomyłek

| Dział | X | Z=K | Z=M |
|---|---|---:|---:|
| A | K | 9 | 1 |
| A | M | 6 | 14 |
| B | K | 18 | 2 |
| B | M | 3 | 7 |

Wyznacz dla obu działów odsetek K→M i M→K. Oblicz zgodność ogółem jako suma zgodnych komórek przez liczbę wszystkich kart. Porównaj liczebność bazowych K i M w obu działach. Wyjaśnij, dlaczego ogólne odsetki zgodności mogą się różnić, gdy profil jest identyczny. Wskaż, czy do wykazania odmiennego profilu wystarcza sam fakt, że w A jest więcej niezgodnych zapisów M→K niż w B. Podaj mianownik każdej wartości. Ułóż zdanie zawierające zakres „w dwóch kompletnych działach przedstawionego modelu”, żeby nie rozciągać wniosku na nieobserwowane katalogi.

### C. Kierunek zniekształcenia zależy od liczby bazowych etykiet

W obu działach obowiązuje ta sama fikcyjna reguła omyłek: co czwarta bazowa karta K otrzymuje wpis M; co czwarta bazowa karta M otrzymuje wpis K. Przez „co czwarta” rozumiemy jawnie ustaloną liczebność, nie losowy proces. W A mamy 12 K i 4 M; w B 4 K i 12 M. Uzupełnij tabelę czterech wierszy z kolumnami Z=K i Z=M. W A i B oblicz różnicę między zapisaną oraz bazową liczbą K. Wskaż, czy ma ten sam znak w obu działach; uzasadnij za pomocą liczby zyskanych i utraconych K.

W innym fikcyjnym modelu C/F oba działy mają po 8 K i 8 M oraz tyle samo niezgodności obu kierunków. Czy zapisany udział K może pozostać bez zmiany nawet wtedy, gdy istnieją konkretne niezgodności etykiet? Podaj zgodny przykład. Popraw zdanie „brak zmiany łącznej liczby K dowodzi, że nie było pomyłki”. To zadanie dotyczy arytmetyki przepływu symboli w tabelach, nie rekomendacji metodologicznej dla rzeczywistych badań.

### D. Nieznana kolumna

Karta zbiorcza A pokazuje: bazowe K – 5 zapisów K, 1 zapis M, 2 pola bez wpisu; bazowe M – 2 zapisy K, 6 zapisów M, 0 pustych. Dla B: bazowe K – 6 zapisów K, 2 zapisy M, 0 pustych; bazowe M – 2 zapisy K, 6 zapisów M, 0 pustych. Odnotowano, że dwa brakujące pola A są rzeczywiście nieuzupełnione, nie są etykietami M.

Podaj opis niezgodności K→M osobno dla kart z ustaloną zapisaną etykietą oraz dla całej bazowej kategorii K. W drugim przypadku określ tylko dolną i górną granicę liczby ewentualnych niezgodności, gdyby później brakujące pola okazały się K albo M. Czy dokumentacja rozstrzyga, czy profile obu działów byłyby równe po uzupełnieniu? Podaj dwa warianty, z których jeden daje równe K→M, a drugi inne. Nie uzupełniaj faktycznie pustych pól. Zapisz zdanie, które warunkuje wniosek od hipotetycznego uzupełnienia i wskazuje liczbę braków.

### E. Klucz a zmiana etykiety

Wersja słownika V1: znaki L/Ł mają kategorię K, znaki P/S kategorię M. W V2 znak Ł zostaje przeklasyfikowany do M, pozostałe przypisania pozostają takie same. Dział A przygotował tabelę względem V1; dział B względem V2. Oba pokazują po cztery karty oznaczone Ł jako K w zapisie. W kartach A ten zapis zgadza się z V1; w kartach B nie zgadza się z V2. Pozostałe sumy nie są dostępne. Redaktor twierdzi, że różnica w zgodności stanowi dowód różnicowego błędu względem działu.

Wyjaśnij, dlaczego różnica klucza komplikuje takie porównanie. Utwórz tabelę z trzema kolumnami: bazowa kategoria Ł w danej wersji, zapisana kategoria K oraz zgodność względem właściwego klucza. Kiedy można rozważyć porównanie tych działów według jednej definicji kategorii? Zapisz konieczną informację: możliwość jawnego odniesienia obu katalogów do tej samej definicji i tych samych typów bazowych. Nie przypisuj brakujących liczb. Nie wyprowadzaj odsetków grupowych z czterech kart bez wiedzy o liczbie wszystkich typów.

### F. Recenzja podpisu

W recenzowanej notatce zapisano: „Jeśli ogólna zgodność jest równa, sposób pomyłek jest równy. Jeśli sposób pomyłek jest równy, liczba zapisanych K nie może przesunąć się w przeciwnych kierunkach. Puste pole traktujemy jako M, ponieważ M nie jest K. Zmienione klucze nie mają znaczenia, gdy zapisane napisy są identyczne”. Dla każdego zdania wskaż po jednej wcześniejszej stacji, która daje kontrprzykład. Podaj precyzyjnie liczbę albo jawny fakt, który obala daną inferencję. Zredaguj krótką wersję poprawioną dotyczącą wyłącznie fikcyjnego katalogu: opis ogólnej zgodności, dwa kierunki niezgodności według wspólnej definicji, stan nieustalony oraz granica interpretacji. Nie opisuj mechanizmu powstania błędów jako ustalonego, gdy tabela zawiera jedynie rezultat.

## 4. Źródła i materiały uzupełniające

- Yland i in. (2022), *Misconceptions About the Direction of Bias From Nondifferential Misclassification*, [American Journal of Epidemiology](https://doi.org/10.1093/aje/kwac035), oraz [korekta](https://doi.org/10.1093/aje/kwac129). Źródło wyjaśniające ograniczenia popularnej heurystyki kierunku błędu. EN; nie przenosimy przykładów badań na zadania.
- Flegal, Keyl i Nieto (1991), [Differential misclassification arising from nondifferential errors in exposure measurement](https://doi.org/10.1093/oxfordjournals.aje.a116026), praca pierwotna, EN. Pokazuje, dlaczego definicje kategorii mają znaczenie; tutaj wyłącznie fikcyjny katalog.
- [Bias in Epidemiological Studies](https://www.youtube.com/watch?v=I01OwOUKm7M), Thierry Ancelle, 4.12.2022, opis EN, kategoria błędów klasyfikacji.
- [Introduction to Methods in Epidemiology: Errors in Epidemiology Studies (L37)](https://www.youtube.com/watch?v=kQoaN2ark2o), Universiti Malaya, Rafdzah Ahmad Zaki, 6.04.2025, Malezja, opis EN. Opis materiału podaje uproszczoną heurystykę dotyczącą kierunku błędu; nie traktować jej jako bezwarunkowej reguły, porównaj z Yland i in.
- [Module 5: Radiation Epidemiologic Studies: What makes a study unreliable?](https://www.youtube.com/watch?v=LTblv6HEVQg), CDC, USA, opis EN, publikacja w 2022 według indeksu, materiał o ogólnych źródłach błędu. Nie korzystamy z opisanych tam rzeczywistych procedur ani danych.

Zweryfikowano publiczne tytuły, autorów i metadane. Nie pobierano filmu ani muzyki, licencja niepotwierdzona, nie zweryfikowano napisów i odtwarzania; używamy wyłącznie linków. Nie znaleziono potwierdzonego odpowiedniego materiału PL/CS/SK/RU/ZH/JA w tym przebiegu, nie dodano przypadkowych odsyłaczy. Wszystkie dane i obrazy ćwiczenia są własne, fikcyjne. W zadaniach nie wykorzystujemy realnych przykładów epidemiologicznych.
