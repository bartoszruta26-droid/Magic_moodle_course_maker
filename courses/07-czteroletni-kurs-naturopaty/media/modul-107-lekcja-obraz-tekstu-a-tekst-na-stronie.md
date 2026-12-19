# Moduł 107. Gdy instrukcję wklejono jako obraz tekstu

**Cel:** rozpoznasz instrukcję, którą należy zapisać jako zwykły tekst, i odróżnisz ją od grafiki, której wygląd niesie istotną informację.

## Teoria

Obraz tekstu to na przykład plik PNG, na którym zapisano jedno zdanie ozdobną czcionką. Powiększenie całego obrazka nie pozwala zmienić odstępów między słowami ani dopasować długości wiersza. Zwykły nagłówek lub akapit na stronie pozwala rozdzielić treść od jej wyglądu.

Kryterium WCAG 2.2 **1.4.5** (poziom AA) wymaga użycia tekstu zamiast obrazu tekstu, gdy technologia umożliwia uzyskanie oczekiwanego wyglądu. Dopuszcza wyjątki, gdy sposób przedstawienia jest istotą informacji (np. logotyp) albo gdy odbiorca może dostosować wygląd obrazu tekstu do swoich potrzeb. Schemat z liniami i podpisami, w którym same linie przekazują istotne relacje, nie jest tylko obrazem tekstu. Nadal wymaga odpowiedniego opisu lub równoważnej prezentacji informacji.

## Rozwiązany przykład

W fikcyjnej karcie projektu zdanie „Odpowiedz na dwa pytania pod tabelą” występuje wyłącznie w PNG. Dodanie opisu alternatywnego może umożliwić odczyt przez czytnik ekranu, ale nie daje osobie czytającej wzrokiem tekstu, którego wygląd można dostosować. Umieść zdanie jako widoczny akapit w edytorze Moodle i zapisz krój pisma jako styl, nie jako część obrazka. W podglądzie zwęź okno i powiększ tekst: sprawdź, czy całe polecenie pozostaje czytelne i mieści się w kolejnych wierszach. To próba instrukcji, nie pełny audyt strony.

## Samodzielna praktyka

W materiałach fikcyjnych są trzy ilustracje:

1. Baner PNG: „Oddaj kartę obserwacji w piątek”, a ta informacja nie występuje nigdzie indziej.
2. Logotyp pracowni z nazwą wpisaną w znak.
3. Schemat ścieżki projektu: podpisane pola oraz strzałki pokazujące, że dopiero po recenzji można oddać wersję końcową.

Dla każdego przypadku zdecyduj, co zachowasz jako obraz, co udostępnisz w tekście i dlaczego.

### Odpowiedź i uzasadnienie

1. Termin podaj jako widoczny tekst, np. w akapicie nad formularzem. Ozdobny baner może zostać jako dodatek; nie może być jedynym miejscem z terminem.
2. Można zachować logotyp, bo jego wygląd identyfikuje pracownię. Zapewnij tekst alternatywny odpowiedni do roli obrazu w tym miejscu.
3. Można zachować schemat, bo strzałki przekazują kolejność, której nie wyjaśniają same etykiety. Dodaj tekst opisujący relacje: „najpierw recenzja, następnie oddanie wersji końcowej”.

Źródło: [W3C: objaśnienie WCAG 2.2, kryterium 1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html).
