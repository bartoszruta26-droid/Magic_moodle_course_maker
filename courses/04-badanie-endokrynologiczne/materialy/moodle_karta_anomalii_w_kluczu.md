# Moodle 4.1: niski wynik pytania nie przesądza o błędzie klucza

**Karta dla prowadzącego kurs badania endokrynologicznego.** Sprawdzenie na kopii szkoleniowej, wyłącznie na fikcyjnych odpowiedziach. Przykład sprawdza rachunek organizacyjny, nie wiedzę kliniczną: „W raporcie ćwiczenia 3 z 12 pól nie wypełniono. Jaki procent pól pozostał pusty?”

1. W raporcie statystyk odnotuj kryterium wyboru prób i liczbę odpowiedzi. W szczegółach pytania zestaw najczęstsze odpowiedzi z tym, jak Moodle je ocenił. [MoodleDocs 4.1: raport statystyk quizu](https://docs.moodle.org/401/en/mod/quiz/statistics).
2. Zapisz wersję i dokładną treść pytania z próby, typ pytania, oczekiwaną wartość oraz reguły formatu. Oblicz wynik niezależnie od klucza: 3 ÷ 12 × 100 = 25. W poniższej symulacji pole przyjmuje liczbę bez znaku procentu.
3. Porównaj zachowanie w podglądzie tej wersji z faktycznym wzorcem odpowiedzi. Najpierw zbierz dowód, nie zmieniaj klucza ani ocen na podstawie samego wskaźnika.

| Wynik sprawdzenia | Co wynika z karty? |
| --- | --- |
| Większość wpisuje 25, lecz w kluczu zapisano 20; podgląd odrzuca 25 i przyjmuje 20. | Jest odtwarzalna niezgodność klucza z treścią. Zapisz oba wyniki podglądu i przekaż sprawę do przeglądu. |
| Większość wpisuje 0,25, a podgląd przyjmuje 25. | 0,25 to ułamek. Sprawdź, czy treść i pole wyraźnie wskazywały odpowiedź w procentach; sam rozkład odpowiedzi nie wskazuje błędu klucza. |
| Statystyka wygląda nietypowo, ale nie wiadomo, której wersji pytania dotyczy próba. | Nie można przypisać przyczyny. Oznacz brak dowodu i ustal właściwą wersję przed oceną klucza. |

**Odbiór:** w notatce oddziel obserwację z raportu, dowód z podglądu i decyzję osoby odpowiedzialnej. Karta nie uruchamia przeliczania ocen w rzeczywistym kursie.
