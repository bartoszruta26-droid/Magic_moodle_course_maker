# 4.4 | 🧩 Nakładające się zestawienia i odzyskiwanie składowych

**Ćwiczenie formujące, bez oceniania**, powiązane z [tematem 4.4](../4_4_badania_moczu_w_endokrynologii.md). Celem jest logiczne odczytywanie zakresu sumarycznej informacji z dokumentów. Używamy wyłącznie fikcyjnych papierowych kopert i żetonów. Litery A, B, C, D oznaczają rozłączne pola rejestru gry; liczby są wyłącznie liczbami żetonów. Nie opisują materiału biologicznego, jednostek laboratoryjnych, zbiórek, terminów pomiaru ani ustaleń klinicznych. Nie wykonujemy żadnej czynności na człowieku, nie korzystamy z rzeczywistej dokumentacji i nie określamy progów lub rozpoznań.

## Cel i sposób pracy

Po ćwiczeniu potrafisz ustalić, czy kilka zestawień sumarycznych dotyczy rozłącznych, powtarzanych lub nakładających się zakresów. Umiesz zbudować tabelę pokrycia informacji, obliczyć zgodność kilku podanych sum, wyznaczyć możliwe składowe i wykazać niejednoznaczność przez utworzenie dwóch rozwiązań. Rozróżniasz brak możliwości odzyskania jednej liczby od wykazania formalnej sprzeczności. Potrafisz też odróżnić wartość wyprowadzoną algebraicznie z istniejących danych od nowej, niezależnej informacji.

Potrzebujesz kartki, ołówka oraz czterech wyrysowanych prostokątów nazwanych A, B, C, D. Żetony możesz zastąpić kreskami. Na drugiej kartce zapisuj zakres każdej koperty, np. A+B. Nie układaj prawdziwych materiałów i nie używaj żadnych danych z badań. [Klucz](4_4_praktyka_sumy_i_pokrycie_klucz.md) otwórz po własnym rozwiązaniu, a [samosprawdzenie](4_4_praktyka_sumy_i_pokrycie_samosprawdzenie.gift) stanowi odrębny zestaw, bez zapisywania oceny.

## Teoria: liczba w podsumowaniu jest funkcją zakresu

W grze każde pole A–D zawiera nieznaną, nieujemną całkowitą liczbę żetonów. Różne instrukcje podsumowania mogą dotyczyć tych samych pól. Jeżeli jedna koperta raportuje A+B, druga B+C, wspólne pole B zostało objęte obydwoma zestawieniami. Dodanie dwóch podsumowań jest zwykłą poprawną operacją rachunkową, ale daje A+2B+C, nie A+B+C. Trzeba wiedzieć, które składniki są już policzone, zanim nada się sumie znaczenie. 

Czasem znamy sumę całego zakresu, np. A+B+C, oraz sumy częściowe. Możemy algebraicznie ustalić wspólny fragment: (A+B)+(B+C)−(A+B+C)=B. To tożsamość w dokładnie opisanym modelu rozłącznych pól, nie uniwersalna reguła dla dowolnych danych. W szczególności nie wystarczy, że dwa raporty mają tę samą nazwę, datę, jednostkę lub liczbę. Musimy znać tożsamość zakresów, regułę agregacji i zgodność wersji dokumentu. 

Warto rozróżnić trzy pytania:

* **Czy układ ograniczeń ma rozwiązanie?** Możemy ustalić, czy istnieje choć jeden zestaw składowych spełniających wszystkie jawne sumy.
* **Czy rozwiązanie jest jednoznaczne?** Jeśli istnieją dwa różne zestawy spełniające wszystkie podane sumy, nie można jednoznacznie odzyskać każdej składowej.
* **Czy pewna dodatkowa suma jest identyfikowalna?** Nawet gdy pojedyncze pola nie są wyznaczone, jakaś suma może być wyznaczona dokładnie, ponieważ wynika z jawnej zależności.

Algebra liniowa dostarcza języka do rozróżnienia takich sytuacji. W podstawowym ujęciu układ równań może mieć jedno rozwiązanie, wiele rozwiązań albo nie mieć żadnego. W naszej grze istnieje dodatkowe ograniczenie, że liczby żetonów są nieujemnymi liczbami całkowitymi. Dlatego niektóre układy mają skończony zbiór możliwości. Nie każda algebraiczna wartość spełnia ograniczenie gry: ujemna liczba albo ułamek mogą stanowić rozwiązanie zapisanych równań w liczbach rzeczywistych, lecz są niezgodne z przyjętą definicją kartonika. Zwróć uwagę, co pochodzi z równań, a co z dodatkowego założenia.

Możliwe jest również, że nowy dokument nie dodaje żadnego samodzielnego warunku. Jeżeli znamy A+B=8, dokument informujący, że 2A+2B=16, jest powtórzeniem informacji w innej formie. Nie oznacza to, że dokument jest zbędny jako element dokumentacji, lecz nie pozwala obliczyć A oraz B osobno. Można wykorzystać ten drugi zapis do sprawdzenia zgodności rachunkowej. Nie można przedstawić dwóch zależnych raportów jako dwóch niezależnych informacji o składowych.

| Status | Co pokazuje model | Czego nie rozstrzyga |
|---|---|---|
| Pokrycie | Które pola obejmuje suma | Nie podaje wartości poszczególnych pól |
| Nakładanie | Które pola liczono więcej niż raz | Nie oznacza różnicy źródłowych wartości |
| Zależna informacja | Nowy zapis wynika z wcześniejszych | Nie daje nowego równania rozstrzygającego |
| Jednoznaczna suma | Pewien łączny zakres jest wyznaczony | Nie musi wyznaczać wszystkich jego części |
| Rozwiązanie formalne | Wartości spełniają równania | Mogą nie spełniać dodatkowych ograniczeń |
| Sprzeczność | Nie ma wartości zgodnej ze wszystkimi warunkami | Nie wskazuje automatycznie przyczyny |

![Trzy pola A B C, dwie nakładające się koperty A+B oraz B+C i całkowita suma A+B+C](4_4_praktyka_sumy_i_pokrycie.svg)

```mermaid
flowchart LR
 A["Zakresy A+B i B+C"] --> B["Dodanie: A+2B+C"]
 C["Suma A+B+C"] --> D["Różnica: B"]
 B --> D
 D --> E["Sprawdzenie ograniczeń modelu"]
```

Alternatywa tekstowa: dwie koperty obejmują wspólne pole B. Zwykła suma podwójnie uwzględnia B. Jeżeli dostępna jest zgodna suma całego zakresu, różnica pozwala wyznaczyć B; sprawdzamy, czy wartości spełniają wszystkie warunki gry.

## ✅ Rozwiązany przykład

W archiwum M zapisano A+B=9 oraz B+C=7. Nie ma sumy całego zakresu. Wariant 1: B=3, A=6, C=4. Wariant 2: B=5, A=4, C=2. Oba spełniają podane równania i nieujemność. Nie można z dostępnych zapisów wyznaczyć jednego B. Suma raportów 16 to A+2B+C. Suma wszystkich trzech pól zależy od wybranej wartości B: 13 w pierwszym wariancie, 11 w drugim.

Dodano kartę T: A+B+C=12. Teraz B=(9+7)−12=4, dalej A=5 i C=3. Weryfikujemy: 5+4=9, 4+3=7, 5+4+3=12. Wszystkie wartości spełniają regułę gry. Trzeci dokument dostarczył nowego warunku, ponieważ jego zakres nie powtarzał jedynie sumy dwóch wcześniejszych zapisów. Jeśli karta T miała w rzeczywistości inny zakres lub pochodziła z innej wersji tego samego katalogu, wniosek nie byłby uzasadniony. W zadaniu informacje o zgodności są podane jawnie.

## Stacja A — dwa podsumowania, wiele możliwych składowych

Archiwum P ma dwa zapisy dotyczące trzech rozłącznych pól A, B, C: S1=A+B=10, S2=B+C=8.

1. Narysuj tabelę pokrycia: wiersze S1, S2, kolumny A,B,C. Wpisz 1, gdy pole wchodzi do sumy, i 0, gdy nie wchodzi. Nie utożsamiaj zera w tabeli pokrycia z zerową liczbą żetonów.
2. Dodaj S1 oraz S2, a następnie zapisz symbolicznie, co policzyłeś. Czy 18 jest całkowitą liczbą żetonów A+B+C? Ukaż to dla wariantu B=2.
3. Zbuduj co najmniej trzy zgodne zestawy (A,B,C) przy różnych B. Sprawdź każdy wariant przez podstawienie obu sum.
4. Wyznacz najmniejszą i największą dopuszczalną wartość B, korzystając z nieujemności A oraz C. Wyprowadź zakres sumy A+B+C i wskaż oba warianty skrajne.
5. Otrzymujesz nową kartę S3=A+B+C=13, zgodną wersją z S1 i S2. Wyznacz wszystkie trzy liczby. Następnie zamień S3 na A+2B+C=18. Czy wtedy uzyskasz jednoznaczne składowe? Uzasadnij.
6. Sporządź notatkę o stanie danych przed i po dodaniu S3. Odróżnij nowy warunek od kopii lub zależnej sumy. Wskaż jawnie ograniczenie nieujemności przy zakresie możliwych sum.

## Stacja B — kiedy nie znamy składowych, ale znamy łączny zakres

Nowy katalog R dotyczy czterech rozłącznych pól. Zapisano A+B=7 i C+D=11. Dodatkowo karta U ma treść B+C=8. Wszystkie trzy zestawienia odnoszą się do jednej ustalonej wersji.

1. Oblicz całkowitą liczbę żetonów A+B+C+D już na podstawie pierwszych dwóch zapisów. Wyjaśnij dlaczego nie potrzebujesz znać żadnej pojedynczej składowej.
2. Utwórz dwa warianty zgodne z trzema zapisami. Możesz zacząć od B=2 oraz B=5. Sprawdź każde z trzech równań.
3. Z wyrażenia B+C=8 wyprowadź C jako funkcję B; następnie zapisz A i D w zależności od B. Wyznacz dozwolony zakres B, pamiętając o nieujemnych liczbach całkowitych.
4. Sporządź dodatkową kartę V=A+D. Czy jest wyznaczona już teraz? Uzasadnij algebraicznie. Nie próbuj wybierać jednej wartości B, jeśli nie jest to potrzebne.
5. Jeśli ktoś błędnie odczytuje V jako „nowy pomiar A oraz D”, wskaż, czy dodanie V do trzech wcześniejszych zapisów rozstrzyga ich wartości osobno. Zbuduj kontrprzykład, używając swoich wariantów z B2.
6. Zapisz opis przeznaczony dla odbiorcy, który pyta tylko o liczbę żetonów w całym katalogu. Podaj tę liczbę z warunkiem zgodności zakresów oraz wyjaśnij, czego nie znamy o pojedynczych polach. Nie myl dokładnej sumy z pełną znajomością struktury.

## Stacja C — niezgodność, ograniczenie liczby całkowitej

Katalog T obejmuje A,B,C. Mamy trzy koperty: A+B=7, B+C=5, A+C=8. Każda dotyczy tej samej wersji.

1. Dodaj wszystkie trzy równania. Co dokładnie otrzymuje podwojoną wagę? Wyprowadź sumę A+B+C.
2. Korzystając z pełnej sumy, wyznacz kolejno A, B i C przez odejmowanie właściwego zakresu. Sprawdź wynik we wszystkich trzech zapisach.
3. Wariant T' różni się tylko ostatnią sumą A+C=9. Powtórz rachunek i sprawdź, czy rozwiązanie spełnia definicję gry. Wyjaśnij różnicę między rozwiązaniem układu w liczbach rzeczywistych a liczbami żetonów.
4. Wróć do T i dołącz czwartą kartę Z z treścią A+B+C=11. Czy wszystkie cztery raporty są zgodne? Wskaż, na czym polega sprzeczność, i nie wskazuj bez dowodów, który formularz jest błędny.
5. Zamiast Z dołącz kartę W z treścią 2A+2B=14. Czy dodaje ona nową informację rozdzielającą A i B? Uzasadnij, porównując ją z pierwszym zapisem.
6. Przygotuj trzy statusy do fikcyjnego dziennika: „rozwiązanie zgodne”, „rozwiązanie poza ograniczeniem całkowitości”, „sprzeczność raportów”. Dopisz po jednym konkretnym uzasadnieniu z T, T' i T+Z.

## Stacja D — wersja, zakres i pochodzenie

W archiwum U zachowano kartę A+B=12 wersji 1 i B+C=9 wersji 1. Karta T zawiera sumę A+B+C=16, ale identyfikator wersji jest nieznany. Karta R jest kopią pierwszej karty, opatrzoną nowym numerem dokumentu, bez zmiany treści.

1. Oblicz sumę obu jawnych raportów częściowych wersji 1 i wskaż formalne wyrażenie dla wyniku. Nie licz R jako dodatkowego pola.
2. Przyjmij warunkowo, że T odnosi się do wersji 1 i ma dokładnie zadany zakres A+B+C. Wyznacz trzy składowe, sprawdź oba wcześniejsze równania oraz T. Wyraźnie oznacz warunek.
3. Przyjmij alternatywnie, że T dotyczy wersji 2, niezwiązanej z sumami wersji 1. Zbuduj dwa warianty składowych wersji 1 zgodne z A+B=12 i B+C=9. Wyjaśnij dlaczego T nie pozwala wybrać między nimi.
4. R ma inną nazwę dokumentu. Wskaż, które metadane powinny być wspólne, a które odrębne pomiędzy pierwotną kartą i kopią. Zapisz możliwą notatkę o pochodzeniu, nie dodając informacji o osobach.
5. Ktoś wpisał warunkowe rozwiązanie z D2 do tabeli „bezpośrednio zaobserwowane składowe”. Popraw status tych trzech wartości. Podaj różnicę między wnioskowaniem algebraicznym pod warunkiem i odczytem bezpośrednim.
6. Przygotuj krótkie zapytanie do fikcyjnego archiwisty o informację niezbędną do ustalenia zgodności raportów. Wskaż, jaki dokładnie element wniosku zmieni się po potwierdzeniu wersji. Nie proponuj zbierania danych medycznych ani interpretowania dokumentacji ludzi.

## 🎬 Literatura i wizualne H5P

[Pakiet H5P: cztery etapy nakładających się sum](../h5p/4_4_praktyka_sumy_i_pokrycie.h5p) — cztery hotspoty, cztery nawigowane plansze, oryginalna czteroklatkowa animacja, trzy pytania i alternatywa tekstowa. Pakiet jest szkicem GitHub, bez potwierdzonego renderu w Moodle. 

* OpenStax, [Precalculus 2e, Systems of Linear Equations: Three Variables](https://openstax.org/books/precalculus-2e/pages/9-2-systems-of-linear-equations-three-variables), 2021, angielski: źródło matematyczne rozróżnienia rozwiązań i sprzeczności.
* Gilbert Strang, MIT OpenCourseWare, [Lecture 6: Column space and nullspace](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-6-column-space-and-nullspace/), edycja 2010, nagranie 1999, angielski, USA. Materiał do głębszego zrozumienia zależnych ograniczeń.
* MIT OpenCourseWare, [Lecture 8: Solving Ax = b](https://www.ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-8-solving-ax-b-row-reduced-form-r/), edycja 2010, nagranie 1999, angielski, USA.
* Khan Academy, [Problema verbal de sistemas de ecuaciones: infinito número de soluciones](https://es.khanacademy.org/kmap/operations-and-algebraic-thinking-i/oat228-systems-of-equations/oat228-systems-of-equations-word-problems/v/system-with-not-enough-information), hiszpański, USA, data niepotwierdzona.
* Khan Academy, [Resolver sistemas con tres variables: sin solución](https://es.khanacademy.org/math/algebra-home/alg-system-of-equations/alg-systems-with-three-variables/v/solutions-to-three-variable-system-2), hiszpański, USA, data niepotwierdzona.

Zweryfikowano publiczne opisy i metadane, bez odtwarzania i bez kopiowania nagrań. Licencje poszczególnych zasobów trzeba potwierdzić przed ich ponownym użyciem. Grafika i animacja w pakiecie są autorskie. Nie przenoś tych modeli na rzeczywiste badania.
