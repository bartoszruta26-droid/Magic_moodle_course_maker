# Ćwiczenie interaktywne: nauka, ewolucja i kosmologia

[Pakiet treści H5P](content.h5p) — 10 pytań jednokrotnego wyboru, po trzy odpowiedzi, próg 65%. Powtórka po pracowni 03.01. Zadania sprawdzają rozróżnienia metodologiczne, arytmetykę na danych fikcyjnych i argumentację, nie deklarację wiary. Informacja zwrotna wyjaśnia odpowiedzi. Wynik nie jest automatycznie oceną kursową.

Pakiet wygenerowano za pomocą Interactify Beta, pobrano i sprawdzono jako archiwum ZIP. Zachowano bez zmian oryginalne h5p.json oraz content/content.json w wariancie content-only, bez ponownej dystrybucji bibliotek wykonawczych. Odbiorca musi mieć odpowiednie wersje bibliotek w Moodle; to nie jest instalator bibliotek. Pełny eksport jest dostępny w aktywności przekazanej prowadzącemu w rozmowie.

Główna biblioteka: H5P.QuestionSet 1.21. Zależności: H5P.MultiChoice 1.16, H5P.Question 1.5, H5P.JoubelUI 1.3, H5P.Transition 1.0, H5P.FontIcons 1.0, FontAwesome 4.5, H5P.Video 1.6, H5P.Components 1.0, jQuery.ui 1.10. Pakiet nie zawiera plików wideo lub audio ani ich kopii.

Kontrole: archiwum poprawne CRC, oba pliki JSON identyczne z eksportem, 10/10 pytań ma dokładnie jedną poprawną odpowiedź z trzech, próg 65%. SHA-256 pliku: 5e5f42210f2ebdae286c6583bcabdc8aeb9eefc780b379e2534601b0055e21aa. Rozmiar 4418 bajtów.

Źródłem pytań jest [pracownia 03.01](../page-01-nauka-ewolucja-i-kosmologia.md) i jej bibliografia. Metadane licencji eksportu nie wyznaczają licencji dołączanych bibliotek; w tym pakiecie nie ma ich kodu. Przed publikacją: przegląd merytoryczny, sprawdzenie wersji H5P w Moodle, import w środowisku testowym, sprawdzenie kompletu pytań, feedbacku, dostępności klawiaturowej i informacji zwrotnej. Importu ani wyników wykonania w Moodle nie potwierdzono.

Specyfikacja: https://h5p.org/documentation/developers/h5p-specification


## Dwa uzupełniające ćwiczenia animowane

1. [Mapa świadectwa historycznego](mapa_swiadectwa.h5p) — cztery klikalne pola z opisami, ręczne etapy i krótki autorski GIF. Rozróżnienie filmu, transkrypcji, przekładu i komentarza. Uzupełnia [pracownię filmu 03.02](../video-01/instructions.md). Nie zawiera kopii wywiadu.
2. [Przesunięcie widma – od modelu do wniosku](przesuniecie_widma.h5p) — klikalna mapa, cztery porównania widm, rzeczywiście zapisana czteroklatkowa animacja przesunięcia linii spektralnych oraz trzy pytania wraz z wyjaśnieniami. Autorskie grafiki matematyczne, **syntetyczne liczby**, nie widma rzeczywistych galaktyk. Górny rząd przedstawia linie odniesienia, dolny ich modelowo przesunięte odpowiedniki. Oba rzędy stosują tę samą skalę długości fali. GIF trwa 3,2 sekundy, bez pętli; cztery stany można odczytać ręcznie lub z tabeli.

| Stan | Linie wzorcowe (nm) | Linie modelowo obserwowane (nm) | z |
|---|---|---|---:|
| A | 400, 500, 600 | 400, 500, 600 | 0 |
| B | 400, 500, 600 | 440, 550, 660 | 0,1 |
| C | 400, 500, 600 | 480, 600, 720 | 0,2 |
| D | 400, 500, 600 | 520, 650, 780 | 0,3 |

Współczynnik z = (długość obserwowana − długość wzorcowa) / długość wzorcowa jest bezwymiarowy. Dla pary 500 i 550 nm otrzymujemy 50/500 = 0,1. W modelu wszystkie trzy linie wydłużają się proporcjonalnie, a nie o tę samą liczbę nanometrów. [NASA, Hubble Cosmological Redshift](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-cosmological-redshift/) i [Spectroscopy 101](https://science.nasa.gov/mission/webb/science-overview/science-explainers/spectroscopy-101-beyond-temperature-and-composition/) (EN, odczyt 26.12.2026) wyjaśniają zależność między widmem i rozszerzaniem się przestrzeni. Model nie jest analizą prawdziwych obserwacji i nie określa samodzielnie odległości, przyczyn przesunięcia konkretnego widma czy metafizycznej podstawy istnienia.

### Kontrola pilotażu i oceny

Oryginalny Question Set pozostaje bez zmian. W [MoodleDocs: H5P activity](https://docs.moodle.org/502/en/H5P_activity) opisano odrębne raportowanie prób H5P i ustawień ocen/ukończenia aktywności Moodle. Wewnętrzny próg 65% nie jest automatycznie progiem zaliczenia kursu; jeśli każde z dziesięciu pytań ma jeden punkt, siedem poprawnych odpowiedzi odpowiada 70%, sześć 60%. W realnym pilotażu należy sprawdzić wynik, informację zwrotną oraz relacje ustawień aktywności. Nie publikujemy wyników prób jako oceny światopoglądu.

Dla obu animowanych ćwiczeń sprawdź później: poprawne ładowanie zasobów, otwieranie hotspotów, ręczne przejście przez wszystkie cztery stany, GIF oraz równoważne opisy tekstowe, klawiaturę i czytnik ekranu. Nie wymagamy oglądania animacji do zaliczenia. Nowa animacja pokazuje zmianę położenia linii względem stałej skali, nie tylko wyróżnianie kart. Strukturę i zawartość ZIP, PNG oraz cztery klatki GIF sprawdzono programowo. Odtwarzanie w Moodle, dostępność i import nie zostały potwierdzone. Nie modyfikuj istniejącego quizu przy dodawaniu osobnej aktywności.
