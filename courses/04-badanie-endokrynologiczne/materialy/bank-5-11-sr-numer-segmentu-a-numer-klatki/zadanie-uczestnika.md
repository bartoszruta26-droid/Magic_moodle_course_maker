# 5.11. DICOM SR: numer segmentu a numer klatki

**Cel:** wskażesz, czy odwołanie typu IMAGE wybiera segment, czy klatkę obiektu segmentacji. Maksymalnie 8 punktów.

## Teoria

Obiekt segmentacji może zawierać wiele klatek i wiele segmentów. DICOM SR w odwołaniu IMAGE wskazuje konkretną instancję obiektu. `Referenced Segment Number (0062,000B)` zawęża odwołanie do segmentu oznaczonego danym `Segment Number`. `Referenced Frame Number (0008,1160)` wskazuje numery klatek tej instancji, liczone od 1. Numer segmentu nie jest indeksem klatki. W tym ćwiczeniu każdy odsyłacz używa tylko jednego z tych pól i nie dotyczy obrazów źródłowych.

## Rozwiązany przykład

W fikcyjnym obiekcie M segment 2 występuje w klatkach 1 i 4. Odwołanie „M, Segment Number 2” wskazuje segment 2. Odwołanie „M, Frame Number 2” wskazuje drugą klatkę obiektu M. Powtórzenie cyfry 2 nie czyni obu odwołań równoważnymi.

## Zadanie

Ćwiczebny obiekt N ma sześć klatek. Segment o numerze 3 jest w klatkach 2 i 6, a klatka 3 zawiera segment 8. Wskaż: (1) pole i wartość dla odniesienia do całego segmentu 3; (2) pole i wartość dla odniesienia tylko do trzeciej klatki obiektu N; (3) które z odwołań obejmuje segment 3; (4) czy numer trzeciej klatki obiektu N identyfikuje trzeci obraz źródłowy.

Źródło: [DICOM PS3.3, C.18.4 Image Reference Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html).
