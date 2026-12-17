# Moduł 4.12 — Sprawdzaj parę okna i czasu, nie wszystkie kombinacje

**Fikcyjna karta dokumentacji laboratoryjnej.** Rejestr dopuszcza dwa okna: A = **[16,0; 16,2)** lub B = **[16,1; 16,3)**, w sekundach. Dolny kraniec jest włączony, górny wyłączony. Dziennik techniczny podaje kompletne alternatywy „okno i przypisany mu czas znacznika”. Nie można dowolnie łączyć czasu z oknem z innej alternatywy.

| Wariant dziennika | Dopuszczalne pary | Czy X mieści się w przypisanym oknie? |
|---|---|---|
| I | (A, 16,0 s) lub (B, 16,2 s) | Tak w obu parach, chociaż dokładny czas i wybór okna są nieznane. |
| II | (A, 16,2 s) lub (B, 16,2 s) | Tylko w parze z B: 16,2 jest wyłączonym końcem A. |
| III | (A, 16,2 s) lub (B, 16,0 s) | Nie w żadnej z podanych par. |

**Pytanie.** W wariancie I czas 16,0 nie mieści się w B. Dlaczego mimo to można zagwarantować przynależność do przypisanego okna? A co zmienia informacja, że dziennik mógł nie zawierać wszystkich alternatyw?

**Klucz:** para (B, 16,0 s) jest niedopuszczalna w wariancie I. Gwarancja dotyczy tylko podanego kompletnego zestawu. Jeżeli jego kompletności nie potwierdzono, zapisz, że obie znane pary pasują, ale nie deklaruj gwarancji dla nieznanych par. To ćwiczenie o dokumentacji, nie interpretacji wyniku.

Zobacz też: [Jak wygląda próba bez powiązania między oknem i znacznikiem](4_12_niepewny_znacznik_w_dwoch_oknach.md).
