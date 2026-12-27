# 5.4 · Odwracalny skrót i utrata szczegółu: papierowe zapisy obrazu

## 🎯 Samodzielna praktyka formująca

W module obrazowania 5.4 ważne jest rozumienie różnicy między informacją źródłową, jej reprezentacją i uproszczonym podglądem. Ten materiał wprowadza kompresję bezstratną i stratną wyłącznie na autorskich paskach papieru z literami i niebiologicznymi figurami. Nie przedstawia obrazów medycznych, zasad wykonywania tomografii, parametrów urządzeń, progów, wskazań, procedur ani zasad postępowania klinicznego. Nie służy do wybierania formatu archiwum medycznego. Nie uruchamiamy programów ani nie zapisujemy prawdziwych plików. Jest to warsztat rozumienia informacji.

Po zakończeniu potrafisz rozpoznać, kiedy skrócony zapis pozwala jednoznacznie odtworzyć źródło, kiedy zmniejszenie opisu jest tylko zamianą reprezentacji, kiedy dwie różne treści stają się nierozróżnialne, dlaczego identyczny wygląd podglądu nie gwarantuje identycznego źródła, oraz jak warunek rozmiaru opisu zależy od zadeklarowanego sposobu liczenia. Nauczysz się rozróżniać błąd zapisu, brak metadanych i zamierzoną utratę szczegółu. Nie potrzebujesz komputera. Wystarczą kartka, ołówek i ewentualnie kolorowe karteczki.

## 📘 Zapis źródłowy, reguła i odtworzenie

Na kartce mamy napis A A A A B B C C C C. Napis składa się z dziesięciu symboli. Ustalmy fikcyjny alfabet A, B, C oraz regułę, że para (symbol, liczba) oznacza kolejną maksymalną serię identycznych symboli. Możemy zanotować A4 B2 C4. Każda para określa zarówno symbol, jak i długość serii. Rozwijając pary w tej samej kolejności, odzyskujemy wszystkie dziesięć symboli. W tym sensie zapis jest bezstratny względem naszego modelu.

W literaturze ten ogólny pomysł określa się kodowaniem długości serii (run length encoding, RLE). Pracujemy na bardzo uproszczonej umowie papierowej. Jeżeli jeden symbol zajmuje jedno pole, a każda para zajmuje dwa pola, zapis A4 B2 C4 zajmuje sześć pól. To mniej niż dziesięć pól pierwotnego napisu. Nie jest to rzeczywista liczba bajtów, bitów lub wielkość żadnego pliku; ignorujemy koszty zapisu legendy, separatorów oraz nagłówka. W porównaniu opisów musimy stosować dokładnie tę samą konwencję. Reguła ma działać także wtedy, gdy skrót okaże się dłuższy od oryginału.

Inny napis A B A B A B A B ma osiem symboli. Każda seria ma długość jeden. Skrót złożony z ośmiu par wymaga szesnastu pól w tej samej konwencji. Jest odwracalny, ale nie jest krótszy. Użyteczność opisu zależy od wzorca, a nie od samego faktu, że zastosowano nazwane kodowanie. Kompresja bezstratna nie gwarantuje mniejszej reprezentacji każdego wejścia.

Wyobraź sobie teraz odrębną legendę podglądu, która zastępuje A i B wspólnym symbolem X, a C symbolem Y. Napisy ABA i BAA zmienią się w XXX. Gdy otrzymamy samo XXX, nie znamy położenia dawnych A i B. Wiele wejść daje to samo wyjście. To uproszczenie nie jest odwracalne na ogół. W konkretnej sytuacji można odzyskać źródło z dodatkowej informacji, lecz nie z samego uproszczonego zapisu. Nie wolno nazywać domysłu odzyskanym źródłem.

### Kolejność operacji

Podgląd można uprościć, a następnie zapisać długości serii. Jeżeli ABA przechodzi w XXX, a potem w X3, rozwinięcie X3 odtwarza XXX, ale nie ABA. Ostatni krok był bezstratny względem swojego wejścia, nie względem całej historii. To istotne rozróżnienie: bezstratne opakowanie nie przywraca wcześniej utraconego szczegółu. Stwierdzenie „ostatni format jest bezstratny” nie mówi samo, czy cała droga zachowała źródło.

W odwrotnym porządku możemy bezstratnie zapisać pierwotny napis jako A1 B1 A1. Jeżeli zachowamy go niezależnie od podglądu, zawsze możemy w ramach modelu odczytać wszystkie trzy symbole. Jeżeli zapis pierwotny został utracony, podgląd nie stanowi jego substytutu. Oryginał i reprezentacja pochodna odpowiadają na różne pytania. Nie wynika z tego żadna instrukcja postępowania z rzeczywistymi danymi medycznymi.

## 🧩 Rozwiązany przykład

| Źródło papierowe | Zapis długości serii | Pola źródła | Pola skrótu |
|---|---|---:|---:|
| A A A B B B B | A3 B4 | 7 | 4 |
| A B A B A B A | A1 B1 A1 B1 A1 B1 A1 | 7 | 14 |
| B B B B B B B | B7 | 7 | 2 |

Ustalamy, że każda para zajmuje dwa pola niezależnie od długości serii, wszystkie długości są jednocyfrowe, legenda dostępna jest osobno jednakowo dla wszystkich zapisów. Pierwszy napis można odtworzyć dokładnie, a oszczędność wynosi trzy pola, około 42,86% pierwotnego rozmiaru. Drugi można odtworzyć równie dokładnie, lecz rozmiar rośnie dwukrotnie. Trzeci ma jedną serię, dlatego zajmuje dwa pola.

Zastosujmy teraz uproszczenie podglądu A,B → X. Wszystkie trzy napisy dają siedem znaków X, a ich skrót to X7. Zapis X7 jest odwracalny względem podglądu. Nie ustala, czy źródłem było pierwsze, drugie, trzecie lub inne wejście. W dodatku wszystkie trzy warianty mają identyczne pole rozmiaru uproszczonego zapisu, mimo różnic struktury źródła.

Uczciwy opis: „Dostarczony zapis X7 odtwarza siedem symboli po uproszczeniu. Nie zawiera informacji o rozkładzie dawnych A i B. Do odtworzenia źródła konieczny byłby zachowany pierwotny zapis lub inna informacja, która jednoznacznie je rozróżnia”. Nie nazywamy tego błędem urządzenia. Przyczyna nierozróżnialności została bowiem ustalona przez zadeklarowaną regułę mapowania.

## 🖼️ Mapa pojęć

[Statyczna infografika SVG](5_4_praktyka_skrot_i_odtworzenie.svg) · [Interaktywna mapa H5P](../h5p/5_4_praktyka_skrot_i_odtworzenie.h5p) · [Klucz do ćwiczeń](5_4_praktyka_skrot_i_odtworzenie_klucz.md) · [Samosprawdzenie](5_4_praktyka_skrot_i_odtworzenie_samosprawdzenie.gift).

```mermaid
flowchart TD
A["Źródło A A B B"] --> B["Zapis serii A2 B2"]
B --> C["Odtworzenie A A B B"]
A --> D["Uproszczenie A i B do X"]
D --> E["Zapis podglądu X4"]
E --> F["Odtworzenie X X X X"]
F --> G["Źródło niejednoznaczne"]
```

Alternatywa: źródło AABB po zapisie serii A2 B2 odtwarzamy w całości. Po uproszczeniu A i B do X możemy odzyskać XXXX, lecz nie pierwotne symbole. W H5P odkryj cztery pola, przejdź nieruchome etapy albo obejrzyj jednorazową czterosekundową animację i odpowiedz na dwa pytania z feedback. Tekst i SVG zawierają odpowiednik animacji. Nie potrzeba dźwięku, rozpoznawania kolorów ani limitu czasu. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle.

## 🧪 Stacje samodzielne

### 1 · Zapis długości serii i koszt

Trzy paski z tej samej wystawy zawierają: U = AAAABBBAA, V = ABABABABA, W = AAAAAAAAA. Zasada zapisu: symbol i liczba zajmują po jednym polu, serie nie mogą zmieniać kolejności, legendę przyjmujemy jako wspólną. Wszystkie długości mieszczą się w pojedynczym polu. W katalogu ktoś napisał, że zastosowanie skrótu zawsze zmniejsza wielkość zapisu.

a) Zapisz każdą serię w U, V i W. b) Podaj rozmiar źródeł i skrótów, różnicę w polach i rozmiar względny. c) Odtwórz U i V z własnego skrótu, sprawdzając każdą pozycję. d) Popraw wypowiedź katalogera, odróżniając odwracalność od zysku przestrzeni. Czy można z samego rozmiaru skrótu ustalić, jakie litery zawierał oryginał?

### 2 · Legenda zmienia znaczenie

Otrzymujesz zapis „3 2 4”. Instrukcja L1 mówi: serie zaczynają się od A, następna jest B, kolejna A. Instrukcja L2 mówi: serie zaczynają się od B, następna A, kolejna B. W obu wersjach znamy dwu-elementowy alfabet i wszystkie długości serii są dodatnie. Otrzymany ciąg nie zawiera informacji, która legenda obowiązywała.

a) Rozwiń cały zapis zgodnie z L1 oraz L2. b) Porównaj liczebność A i B w obu wynikach. c) Wskaż, czy brak legendy oznacza błąd w samym kodzie długości, utratę wybranych symboli przez uproszczenie, czy brak kontekstu niezbędnego do jednoznacznego odczytu. d) Napisz uczciwą notatkę o niepewności bez wybierania legendy na podstawie tego, która rekonstrukcja robi lepsze wrażenie.

### 3 · Zlanie kategorii w podglądzie

Legenda P: A i B przechodzą w X, C zachowuje Y. Paski źródłowe to AABC, BBAC oraz ABCB. Każdy składa się z czterech symboli. Nie mamy innych zasad dotyczących liczebności. Wyjaśniamy wyłącznie utratę informacji w fikcyjnej zamianie etykiet.

a) Przepisz każde źródło według P. b) Zapisz podglądy za pomocą par symbol i długość, rozwiń je i porównaj ze źródłami. c) Wskaż, które dwa źródła dają identyczny podgląd, a które pozostaje odróżnialne na tym poziomie. d) Czy podgląd XXYX określa wszystkie pozycje dawnych A i B? Podaj dwa różne przykłady źródła zgodnego z takim podglądem.

### 4 · Porządek dwóch etapów

Pierwotna karta to ABBA. Wariant R opisany jest jako „zapisano źródło A1 B2 A1, zachowano kartę, dodatkowo wykonano podgląd XXXX”. Wariant T: „tworzono podgląd XXXX i zachowano tylko X4”. Wariant Z: „zapisano podgląd X4 oraz dopisano liczbę dawnych A równą dwa”. Wszystkie dotyczą tego samego pierwotnego alfabetu A, B.

a) W każdym wariancie wypisz informacje faktycznie zapisane. b) Ustal, czy możemy jednoznacznie odzyskać pierwotne cztery symbole. c) Dla Z podaj co najmniej trzy zgodne źródła mające dwa A i dwa B. d) Wyjaśnij różnicę między odzyskaniem liczebności a odzyskaniem kolejności. Zaproponuj słowne sprostowanie dla zdania, że opakowanie X4 przywraca pełny oryginał.

### 5 · Uszkodzony opis czy inny poprawny wpis?

Regulamin mówi: zapis par dla paska o sześciu polach, wszystkie długości dodatnie, alfabet A,B. Karta P zawiera A2 B4, Q zawiera A0 B6, R zawiera A2 B2, S zawiera A3 B3. Wiadomo, że w katalogu źródłowym P miał odtworzyć AABBBB. Nie znamy źródeł Q, R ani S.

a) Sprawdź każdy zapis pod względem reguł i całkowitej długości. b) Który jest poprawnym zapisem P? Czy S jest poprawnym zapisem jakiegoś paska sześciopolowego? c) Czy poprawność formalna S dowodzi, że jest to źródło P? d) Wypisz trzy odrębne komunikaty: o niepoprawnej długości, o niepoprawnym polu liczby i o prawidłowej formie, która nie gwarantuje zgodności ze źródłem. Nie rekonstruuj brakujących danych R.

### 6 · Koszt legendy, granica porównania

Dwie rozpiski paska dziesięciopolowego: U to AAAAA BBBBB, V to AABBAABBAB. Zapis seriami w naszej umowie ma po dwa pola na parę. Zapis zwykły ma dziesięć pól. Nowy katalog wymaga, aby do skrótu dołączać legendę zajmującą cztery pola, jeśli nie była przekazana wcześniej. Legendę dla zapisu zwykłego uznajemy za dostępną. Kataloger twierdzi, że wystarczy porównać liczbę serii.

a) Policz serie U i V oraz koszt skrótu z legendą i bez legendy. b) Porównaj oba koszty z rozmiarem źródła. c) Czy zachodzi dokładne odtworzenie niezależnie od tego, który opis jest większy, pod warunkiem znajomości legendy? d) Napisz, dlaczego nie wolno przenosić tej liczby pól na rzeczywisty rozmiar pliku lub jakość obrazu. Jeżeli inna osoba proponuje legendę, która scala A i B w X i pozwala otrzymać krótszy opis, wskaż różnicę celu.

## 📚 Źródła i materiały

- [Computer Science Field Guide, Run length encoding](https://www.csfieldguide.org.nz/en/chapters/coding-compression/run-length-encoding/), University of Canterbury, Nowa Zelandia, EN, opis ogólnego pojęcia.
- [Computer Science Field Guide, Lossy vs Lossless compression](https://www.csfieldguide.org.nz/en/chapters/coding-compression/lossy-vs-lossless/), EN, edukacyjny opis odwracalności i kosztu; publiczny dostęp.
- [M. Rebollo Pedruelo, Data Compression](https://www.youtube.com/watch?v=HUVkLFBNFdY), Universitat Politècnica de València, Hiszpania, 21.09.2011, tytuł/opis EN, język mowy niepotwierdzony.
- [Crash Course Computer Science #21, Compression](https://www.youtube.com/watch?v=OtDxDvCpPL4), CrashCourse/PBS Digital Studios, USA, EN, 26.07.2017, ogólne rozróżnienie technik; program zawiera promocję sponsora.
- [Jens Dittrich, Run Length Encoding (RLE)](https://www.youtube.com/watch?v=9WF4VSftATc), Saarland University, Niemcy, 29.01.2014, opis EN, materiał akademicki o serii i kolejności; nie kopiujemy grafiki ani nagrania.
- [Computer Science Field Guide, Image compression using JPEG](https://www.csfieldguide.org.nz/en/chapters/coding-compression/image-compression-using-jpeg/), Nowa Zelandia, EN, akademicki materiał ilustrujący rozróżnienie odwzorowania i zapisu; nie wykorzystujemy jego przykładów rzeczywistej techniki ani żadnych obrazów.

Zweryfikowano publiczne metadane stron i nagrań, nie odtwarzano wideo ani audio. Licencje ponownego użycia nagrań nie zostały potwierdzone. Nie skopiowano żadnej grafiki, muzyki ani nagrania; wszystkie paski i ilustracje są autorskie. Nie znaleziono w tym przebiegu równie trafnych sprawdzonych filmów PL/CZ/SK/RU/ZH/JA. Źródła służą wyłącznie edukacji o informacji, nie zastępują eksperckiej walidacji metod medycznych.
