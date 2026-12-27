# ✅ 4.12. Klucz: odporne podsumowania i zachowany zbiór kart

Wszystkie liczby odnoszą się wyłącznie do neutralnych kart. Nie oceniają wiarygodności rzeczywistych wyników badań i nie są podstawą usuwania danych. Porównuj własne obliczenia z kluczem, zachowując oryginalną listę. W równoważnych rozwiązaniach dopuszczalne są ułamki lub wartości zaokrąglone ze wskazaniem przybliżenia.

## A. Zmiana skrajna i centralna

| Wersja | Suma | Średnia | Mediana | T1 | MAD | Rozstęp |
|---|---:|---:|---:|---:|---:|---:|
| A1 | 63 | 9 | 9 | 9 | 4 | 12 |
| A2 | 91 | 13 | 9 | 9 | 4 | 40 |
| A3 | 64 | 64/7 ≈ 9,143 | 10 | 9,2 | 3 | 12 |

A1. Po sortowaniu dostępna jest centralna pozycja czwarta, wartość 9. Średnia wynosi 63/7=9. T1 korzysta z pięciu środkowych wartości: 5,7,9,11,13. Ich suma 45 dzielona przez 5 daje 9. Wartości 3 i 15 nie znikają z listy, tylko nie uczestniczą w definicji tej statystyki. Zachowujemy je w opisie całego zestawu.

A2. Zmieniona skrajna karta rośnie z 15 do 43, czyli o 28. Suma wzrasta do 91, średnia o 28/7=4, osiągając 13. Mediana nadal wynosi 9: centralna pozycja po sortowaniu nie zmieniła zawartości. Tak samo pięć środkowych pozycji pozostaje 5,7,9,11,13. Jeśli obliczyłeś średnią 9, to prawdopodobnie wykonałeś obliczenie T1 zamiast pełnej średniej.

A3. Nowa uporządkowana lista: 3,5,7,10,11,13,15. Średnia wynosi 64/7. Mediana jest teraz 10, T1=(5+7+10+11+13)/5=46/5=9,2. W odróżnieniu od skrajnej zamiany w A2, zmiana A3 dotyczy jednej z pozycji uwzględnionych we wszystkich tych opisach.

A4. Odległości A1 od mediany 9: 6,4,2,0,2,4,6; po uporządkowaniu 0,2,2,4,4,6,6; MAD=4. Dla A2: 6,4,2,0,2,4,34; po uporządkowaniu 0,2,2,4,4,6,34; MAD=4. Dla A3 od mediany 10 są to 7,5,3,0,1,3,5; po sortowaniu 0,1,3,3,5,5,7; MAD=3. Rozstępy A1 i A3 wynoszą 15−3=12, A2 ma 43−3=40. Zmiana centralnej pozycji może zmienić medianę odległości od nowego środka, choć krańce listy pozostają takie same.

A5. W tabeli zbiorczej T1 odnosi się zawsze do pięciu z siedmiu pozycji. A2: mediana, T1 i MAD są stałe względem A1, natomiast średnia oraz rozstęp nie. A3: mediana, T1, MAD i średnia zmieniają się, rozstęp pozostaje 12. Jeżeli nazwałeś „odporną” tylko jedną miarę, spróbuj rozróżnić jej zachowanie przy konkretnej zamianie, a nie przypisywać absolutną cechę niezależną od rozkładu.

A6. Model odpowiedzi: „W A2 zamieniono ostatnią wartość 15 na 43. Mediana 9, T1 9 i MAD 4 pozostały stałe, ale średnia wzrosła z 9 na 13, a rozstęp z 12 na 40”. Taki opis przedstawia pełne dane i własności skrótów. Bez dodatkowej informacji nie wskazuje błędu karty, jej przyczyny ani podstawy usunięcia. To celowa zamiana w fikcyjnym modelu, nie rzeczywista korekta.

## B. Rozproszenie i środek

| Wersja | Średnia | Mediana | MAD | Rozstęp |
|---|---:|---:|---:|---:|
| B1 | 10 | 10 | 1 | 4 |
| B2 | 10 | 10 | 1 | 16 |
| B3 | 14 | 10 | 0 | 20 |
| B4 | 10 | 10 | 2 | 8 |

B1. Suma B1 wynosi 50 i mediana 10. Suma B2 także wynosi 50, a centralna pozycja ma 10. Obie miary środka są zatem nierozróżniające dla tych dwóch zestawów. Sam zapis 10 i 10 nie pozwoli odtworzyć pełnej listy. Zauważ, że różnica na dwóch krańcach B1/B2 jest symetryczna i znosi się przy liczeniu średniej; nie wynika stąd jednak równoważność całości.

B2. W B1 odległości od mediany wynoszą 2,1,0,1,2. Ich mediana wynosi 1. W B2 są to 8,1,0,1,8, mediana również 1. Rozstęp B1=12−8=4, B2=18−2=16. Wewnętrzne trzy pozycje są jednakowe, dwie krańcowe różne. MAD pokazuje tu pewną stałość centralnego opisu odległości, lecz nie odwzorowuje zakresu wszystkich wartości.

B3. Średnia wynosi 70/5=14, mediana 10. Odległości to 0,0,0,0,20 i ich mediana 0. Pozostałe wartości nie są wszystkie takie same, rozstęp wynosi 20. Nie ma sprzeczności: MAD wybiera pozycję centralną uporządkowanej listy odległości; cztery z pięciu odległości są równe zero. Gdyby MAD było średnią odległości, w tym przykładzie wyniosłoby 4, ale nie jest to nasza definicja.

B4. Suma 50, mediana 10. Odległości: 4,2,0,2,4; mediana 2. Rozstęp=14−6=8. B4 ma większą medianę odległości niż B1 i B2, ale jego rozstęp znajduje się między ich rozstępami. Żadna z tych miar nie tworzy uniwersalnego rankingu rozproszenia, gdy interesują nas różne części rozkładów.

B5. Przykład innej listy: 2,10,10,10,18. Mediana 10. Odległości od niej: 8,0,0,0,8; po uporządkowaniu 0,0,0,8,8, MAD 0. Rozstęp 16. Inna dopuszczalna lista to 10,10,10,11,12. Warunek trzech lub więcej zerowych odległości wystarcza w pięciokartowej liście o medianie równej 10. Jednocześnie odległość przynajmniej jednej innej wartości od 10 musi być dodatnia, aby rozstęp nie był zerowy.

B6. Przykład wniosku: „Identyczne środki B1 i B2 nie pokazują różnicy rozstępów 4 i 16. Jednakowy MAD równy 1 w tych samych dwóch zestawach także jej nie opisuje; potrzebujemy nazwanego opisu krańców albo pełnej listy”. Zawsze zachowujemy źródłową informację, nie próbujemy przywrócić jej poprzez zgadywanie na podstawie pojedynczej liczby.

## C. Obcięcie w rachunku, nie usunięcie kart

C1. Suma wynosi 90, średnia 90/9=10. Mediana pozycji piątej wynosi 6. Liczba 6 nie jest średnią pełnej listy, jest jej centralną pozycją. Duże wartości na końcu listy oddziałują na średnią.

C2. T1 pomija w obliczeniu jedną kartę z 0 i kartę z 40. Liczone pozycje to 0,2,4,6,8,10,20, ich suma 50. T1=50/7, około 7,143. Drugie zero pozostaje. Gdyby ktoś usunął wszystkie wartości zero, zmieniłby liczbę pozycji wbrew regule T1.

C3. T2 pomija dwie wartości z dołu (0,0) oraz dwie z góry (20,40). Liczone pozycje: 2,4,6,8,10; suma 30 i średnia 6. Różnica pomiędzy T1 i T2 wynika z definicji, nie z dowodu nieprawdziwości którejś karty. Należy zawsze podać regułę, zwłaszcza gdy dwa opisy tego samego zestawu są przekazywane w jednym dokumencie.

C4. C2 jako odrębna kopia listy ma 0,2,4,6,8,10,20,40. Liczebność 8, suma nadal 90, średnia 90/8=11,25. Mediana to (6+8)/2=7. T1 po pominięciu 0 i 40 w rachunku obejmuje 2,4,6,8,10,20; suma 50/6=8,333 w przybliżeniu. Reguła T1 pozostała taka sama, lecz zmieniła się lista, z której ją liczono. Porównując T1 między dwiema wersjami, trzeba zachować obie informacje.

C5. Tabela wartości i liczebności C1:

| Wartość | Liczba kart |
|---|---:|
| 0 | 2 |
| 2 | 1 |
| 4 | 1 |
| 6 | 1 |
| 8 | 1 |
| 10 | 1 |
| 20 | 1 |
| 40 | 1 |

Suma liczebności wynosi 9, nie 8. Ważona suma wartości to 2×0+2+4+6+8+10+20+40=90. Przy ustalaniu mediany wartość 0 zajmuje pierwszą i drugą pozycję, a wartość 6 piątą. W tej reprezentacji nadal mamy dziewięć elementów; liczba różnych wartości nie może w tej sytuacji zastąpić liczby kart.

C6. Przykład etykiety: „C1; dziewięć kart zachowanych, T2 pomija po dwie pozycje skrajne wyłącznie w rachunku; średnia z pięciu środkowych wynosi 6”. C2 jest inną wersją listy o ośmiu kartach, nie wynikiem T2. Jeśli etykieta nie określa C1, odbiorca może pomylić sam opis środkowej części z fizycznie sporządzoną kopią.

## D. Niepełna lista i kopia

D1. Suma 84, średnia 12, mediana 12. T1 z wartości 8,10,12,14,16 ma średnią 12. Odległości 6,4,2,0,2,4,6, MAD 4. Odwrócenie kolejności kart w D2 nie zmienia tych miar, ponieważ opisują ich wartości jako nieuporządkowany wielozbiór. Nie oznacza to, że dowolny opis rzeczywistego procesu byłby niezależny od porządku. W tym ćwiczeniu nie modelujemy czasu.

D2. Znanych sześć wartości w D3: 6,8,10,14,16,18; suma 72, średnia 12, mediana (10+14)/2=12. Ten zapis dotyczy dostępnej części, pomimo że dwie liczby są takie same jak w D1. Nie odzyskaliśmy utraconego d, tylko podsumowaliśmy to, co jest widoczne.

D3. Gdy w hipotetycznej alternatywie d=0, pełna lista ma sumę 72 i średnią 72/7≈10,286; uporządkowana 0,6,8,10,14,16,18 ma medianę 10. Gdy d=30, suma 102, średnia 102/7≈14,571; lista 6,8,10,14,16,18,30 ma medianę 14. Obydwie są zgodne z sześcioma znanymi liczbami w D3.

D4. Dwa różne pełne opisy mogą pozostawać zgodne z tym samym częściowym zestawem. Dlatego średnia oraz mediana 12 z sześciu kart nie rozstrzygają tych wartości dla całej siódemki. W tym ćwiczeniu oryginalna D1 ma znane 12 na d, ale odbiorca dysponujący samą D3 tego nie wie. Nie podstawiamy wartości poznanej w innym wariancie bez informacji, czy dotyczy tej samej wersji.

D5. Osiem wpisów w D4 ma sumę 100, średnią 100/8=12,5. Siedem unikalnych kart ma 84/7=12. Średnia wpisów odpowiada liczbie wierszy w wydruku, średnia kart liczbie różnych obiektów. Druga kopia f nie dostarcza nieznanej wartości d w D3.

D6. Możliwy komunikat: „D1 i D2 to siedem tych samych kart w różnej kolejności, średnia/mediana 12. D3 zawiera sześć kart z dostępnymi wartościami (średnia/mediana 12 tej części), jednej wartości brakuje. D4 prezentuje osiem wpisów, lecz siedem różnych kart; średnia wpisów 12,5, średnia kart 12”. Porównanie D1 i D3 wymaga jawnego zakresu. Sama równość liczb nie dowodzi pełnej zgodności list.

## 📝 Rubryka samorefleksji

| Cel | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Odróżniam trzy miary środka | Stosuję definicje w A | Korzystam z W | Mylę pozycję z pełną średnią |
| Rozpoznaję różnice rozproszenia | Przywołuję B1/B2/B3 | Sprawdzam listę odległości | Utożsamiam MAD z rozstępem |
| Zachowuję zakres T1/T2 | Podpisuję liczbę pozycji i pełną wersję | Korzystam z C6 | Usuwam wszystkie równe wartości |
| Opisuję część i kopię | Wskazuję różne zakresy D1–D4 | Porównuję klucz | Uzupełniam nieznane przez domysł |

Wybierz jedną właściwość, którą umiesz wyjaśnić bez podpowiedzi, i jedno zadanie na nowej neutralnej liście do przećwiczenia. Nie wystawia się tutaj oceny ani progu zaliczenia.
