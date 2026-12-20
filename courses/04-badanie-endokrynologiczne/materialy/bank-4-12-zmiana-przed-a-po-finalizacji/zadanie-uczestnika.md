# Zadanie 4.12. Zmiana raportu przed i po finalizacji

**Cel:** Rozpoznasz, który stan raportu FHIR opisuje zmianę przed finalizacją, korektę błędu po finalizacji lub dopisek po finalizacji. Maksymalnie **8 punktów**. Dokumenty są fikcyjne i nie zawierają wyników klinicznych.

## Przypomnienie i przykład

W FHIR R5 stan raportu informuje o jego etapie, a nie o samym fakcie pojawienia się nowego pliku. Przykład: kompletny raport zatwierdzono po raz pierwszy, bez wcześniejszego raportu końcowego. Pasuje stan `final`, nawet jeśli edytor wewnętrzny pokazuje wersję „3”.

## Zadanie

Dla każdego przypadku wybierz najdokładniejszy z kodów `modified`, `corrected`, `appended`, `final` i uzasadnij wybór.

1. Wydano raport wstępny. Zespół zmienił w nim opis metody; raport nadal nie jest końcowy. (2 pkt)
2. Po wydaniu raportu końcowego poprawiono błędnie wpisaną jednostkę. (2 pkt)
3. Po wydaniu raportu końcowego dodano informację o źródle metody. Treści już wydanej nie zmieniono i nie korygowano błędu. (2 pkt)
4. W systemie widać jedynie „wersja 2”. Wymień dwa pytania, na które trzeba odpowiedzieć, aby rozstrzygnąć, który z opisanych przypadków zaszedł. (2 pkt)
