# Moduł 106. Zgodna suma pliku nie potwierdza jego pochodzenia

**Cel:** porównać kopię pliku z zaufanym punktem odniesienia i nazwać granicę tej kontroli. Lekcja uzupełnia [moduł 106 programu kursu](../course.md). Używamy skróconych etykiet na kartce, nie plików uczestników ani prawdziwych danych.

## Teoria

Suma kryptograficzna, czyli skrót obliczony z bajtów pliku, pomaga sprawdzić, czy plik odpowiada wcześniej znanej wersji. Różne wartości obliczone tym samym algorytmem oznaczają różne bajty. Zgodność z wiarygodną sumą odniesienia pozwala potwierdzić zgodność treści z plikiem, dla którego podano tę sumę. Nie zastępuje jednak ustalenia, kto zatwierdził wersję, ani próby, czy odtworzony plik da się użyć.

## Przykład rozwiązany

Zespół ma w rejestrze projektu zapisaną sumę zatwierdzonego formularza: umownie „ABC”. Odtworzona kopia ma „ABC”. Można odnotować zgodność ze wskazaną wersją, ale jeszcze nie to, że formularz otwiera się w używanej aplikacji. Jeśli natomiast wiadomość od niezweryfikowanego nadawcy zawiera zarówno formularz, jak i sumę „ABC”, ich zgodność nie dowodzi, kto zatwierdził formularz.

## Ćwiczenie samodzielne

Przyjmij, że wszystkie pary porównano tym samym algorytmem:

1. Rejestr zatwierdzonej wersji: „K72”. Kopia z archiwum: „K73”. Czy można uznać kopię za tę samą wersję?
2. Kopia i plik z sumą z tego samego nieznanego źródła: „A19”. Co ustalono, a czego nie?
3. Rejestr: „B20”. Kopia: „B20”. Próba otwarcia w docelowej aplikacji kończy się błędem. Jak zapisać osobno oba wyniki?

## Klucz

1. Nie. Różnica sum oznacza różnicę w bajtach. Z niej samej nie można odczytać, czy plik uległ uszkodzeniu, czy jest inną wersją.
2. Plik odpowiada dołączonej sumie. Nie potwierdzono niezależnie pochodzenia ani zatwierdzenia materiału. Potrzebne jest źródło odniesienia, któremu zespół ufa.
3. „Kopia zgodna z sumą w rejestrze; próba otwarcia nieudana”. Nie wpisujemy „kopię skutecznie odtworzono do pracy”, jeśli jej użyteczność nie przeszła próby.

**Źródło pojęcia:** [NIST CSRC: hash digest](https://csrc.nist.gov/glossary/term/hash_digest). Etykiety „K72”, „A19” i pozostałe są umowne, nie są prawdziwymi skrótami kryptograficznymi.
