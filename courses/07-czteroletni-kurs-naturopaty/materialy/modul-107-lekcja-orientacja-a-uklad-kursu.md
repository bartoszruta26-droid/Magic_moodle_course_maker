# Moduł 107. Kurs w pionie i poziomie: układ może się zmienić, zadanie ma pozostać dostępne

**Cel:** odróżnić wymuszenie orientacji urządzenia od dopuszczalnej zmiany układu treści.

## Teoria

WCAG 2.2, kryterium 1.3.4 (AA), nie pozwala ograniczać oglądania i obsługi treści wyłącznie do pionu albo poziomu, chyba że określona orientacja jest niezbędna dla funkcji. Układ nie musi wyglądać identycznie: w pionie karta i odpowiedzi mogą być pod sobą, w poziomie obok siebie. Treść nie powinna jednak zastępować działającego ćwiczenia komunikatem „Obróć ekran” tylko dlatego, że w innym układzie lepiej się mieści. Blokada w ustawieniach urządzenia to decyzja użytkownika; nie usprawiedliwia blokady narzuconej przez kurs.

## Przykład rozwiązany

W fikcyjnym ćwiczeniu uczestnik czyta kartę i wybiera jedną odpowiedź. W poziomie widzi kartę obok odpowiedzi. W pionie twórca ukrył pole odpowiedzi i pokazał polecenie „Obróć tablet”. Wybór odpowiedzi nie wymaga sam w sobie poziomego ekranu. Rozwiązanie: w pionie przenieść odpowiedzi pod kartę, zachowując wskazówki, wybór i przycisk sprawdzenia.

## Zadanie do samodzielnego wykonania

Projekt końcowy ma trzy elementy:
1. Słownik działa w pionie i poziomie, ale menu w pionie zwija się pod przyciskiem „Otwórz słownik”.
2. Quiz słowny w pionie wyświetla wyłącznie komunikat „Ustaw poziomo, aby odpowiedzieć”.
3. W odtwarzaczu krótki film poziomy ma w pionie czarne pasy; nadal można go włączyć, zapauzować i włączyć napisy.

Wskaż problem z orientacją, podaj poprawkę i zaproponuj próbę z urządzeniem zablokowanym w pionie. Czy czarne pasy same dowodzą naruszenia tego kryterium?

## Odpowiedź i uzasadnienie

Problem jest w **2**: kurs blokuje zwykłą odpowiedź tekstową w jednej orientacji, choć zadanie nie wymaga poziomu. Ułóż pytanie, odpowiedzi i przycisk pionowo. Sprawdź od początku do końca, czy na urządzeniu lub w środowisku testowym zablokowanym w pionie da się odczytać pytanie, odpowiedzieć i odebrać informację zwrotną. Następnie powtórz próbę w poziomie. **1** zmienia układ, nie odbiera funkcji. W **3** same pasy nie są dowodem blokady orientacji, bo odtwarzacz nadal działa. Inne cechy dostępności należy zbadać oddzielnie.

Źródło: [W3C, WCAG 2.2: orientacja](https://www.w3.org/WAI/WCAG22/Understanding/orientation.html).
