# Klucz prowadzącego. Kod jednostki w DICOM NUM a tekst na ekranie

1. **2 pkt:** 1 pkt za odpowiedź „tak”; 1 pkt za parę **UCUM + mm**, a nie zgodność tekstu.
2. **2 pkt:** 1 pkt za `12 mm ÷ 10 = 1,2 cm` lub równoważne przeliczenie w drugą stronę; 1 pkt za wskazanie tej samej długości mimo różnej liczby i jednostki.
3. **2 pkt:** 1 pkt za wskazanie sprzeczności kodu `mm` z opisem „centymetr”; 1 pkt za zaznaczenie rozbieżności i weryfikację u źródła, bez cichej zamiany kodu lub przeliczenia na podstawie opisu. Sam kod wyznacza jednostkę zapisaną technicznie, ale nie rozstrzyga, czy autor zapisał to, co zamierzał.
4. **2 pkt:** 1 pkt za odpowiedź „nie”; 1 pkt za wskazanie obowiązkowej `Measurement Units Code Sequence` z jednym elementem wewnątrz elementu zawierającego wartość. Ten przypadek dotyczy istniejącego pomiaru, nie pustej sekwencji przy braku wyniku.

**Suma: 8 pkt.** Dane fikcyjne. Ocena struktury zapisu i arytmetyki nie jest weryfikacją znaczenia klinicznego pomiaru.

Źródła: [DICOM PS3.3 C.18.1 Numeric Measurement Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.html#sect_C.18.1), [PS3.3 8.3 Code Meaning](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_8.3.html) i [PS3.16 CID 82 Measurement Unit](https://dicom.nema.org/medical/dicom/current/output/chtml/part16/sect_CID_82.html).
