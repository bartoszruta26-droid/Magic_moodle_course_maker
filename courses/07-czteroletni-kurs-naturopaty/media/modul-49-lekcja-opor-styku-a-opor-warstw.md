# Moduł 49. Opór cieplny warstw a opór styku

**Cel:** obliczysz przepływ ciepła w modelu dwóch warstw z oporem styku i wskażesz, dlaczego temperatury po jego obu stronach mogą się różnić.

## Teoria

W stanie ustalonym, bez bocznych strat, przez każdą warstwę płynie ta sama moc cieplna P. Każdy opór R daje różnicę temperatur ΔT = P·R. Nawet jeśli materiały się stykają, ich powierzchnie mogą przylegać tylko w części. W uproszczonym modelu wprowadzamy wtedy osobny **opór cieplny styku** (K/W), dodawany szeregowo do oporów warstw. Skok temperatury na wykresie odpowiada różnicy między temperaturami powierzchni tuż po obu stronach styku. Nie oznacza, że część ciepła zniknęła.

## Rozwiązany przykład

W fikcyjnym modelu zewnętrzne strony układu mają 32°C i 20°C. Opory warstw A i B to odpowiednio 1 i 2 K/W, a opór styku wynosi 1 K/W. Moc wynosi **(32 − 20)/(1 + 1 + 2) = 3 W**. Idąc od ciepłej strony, spadki na warstwie A, styku i warstwie B to **3, 3 i 6 K**. Tuż przed stykiem jest **29°C**, tuż za nim **26°C**. W każdej części płynie 3 W.

## Zrób samodzielnie

Zostaw obie temperatury zewnętrzne oraz opory warstw bez zmian. Zmniejsz opór styku do 0 K/W, co w modelu oznacza idealny kontakt. Oblicz nową moc i obie temperatury przy styku. Czy zero różnicy na styku oznacza zero przepływu?

### Odpowiedź i uzasadnienie

Nowa moc to **12/(1 + 0 + 2) = 4 W**. Po warstwie A temperatura wynosi **32 − 4 = 28°C**. Po drugiej stronie styku jest również **28°C**, a na warstwie B spadek wynosi **4 × 2 = 8 K**, więc otrzymujemy 20°C. Zerowy opór idealnego styku oznacza zerowy spadek **na tym styku**, nie zerową moc w układzie.

Model na papierze, bez ogrzewania lub chłodzenia ciała i bez zaleceń zabiegowych. Źródło: [Lienhard i Lienhard, A Heat Transfer Textbook, §2.3](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf#page=90).
