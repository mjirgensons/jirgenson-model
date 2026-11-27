# SP: Sistēmas pašvadība

Labošana, kontroles tests ar zināmu atbildi, sistēmas rādītāji un zona, enkura atjaunošana.

Ieejas: SP1 (garantēts: INIT, GC); SP2 (garantēts: INIT, GC); SP4 (garantēts: INIT, GC).

## SP1 (sistēma) Diagnoze
Diagnoze secībā: dati, aprēķins, noteikumu versija, kanons.
Lasa: zurnals, nolasijumi, noteikumi, komplekta_faili, sistemas_raditaji. Raksta: labojumi.
Tālāk: cēlonis atrasts → SP1a; cēlonis nav atrasts → SP1c.
Kanons: §15.4

## SP1a (sistēma) Labo avotu
Labo kļūdas avotu; labojums ir jauns ieraksts ar atsauci uz veco.
Lasa: labojumi, pulkstenis. Raksta: zurnals, nolasijumi, prognozes_zurnals.
Tālāk: izlabots → SP1b.
Kanons: §15.4

## SP1b (skripts) Konteksts un tests
Atjauno kontekstu no failiem; atkārto kontroles testu.
Lasa: komplekta_faili, pulkstenis. Raksta: enkurs, enkurs_laiks, kontroles_tests.
Tālāk: tests izturēts → SP1d; nav izturēts → SP1c.
Kanons: §15.4

## SP1c (īpašnieks) Vajag īpašnieku
Ziņo: sistēma paliek apturēta mācībām; vajag īpašnieka lēmumu vai komplekta atjauninājumu.
Lasa: ipasnieka_atbilde. Raksta: lemumi, izvade, gaida_ipasnieku, notikumu_rinda.
Tālāk: īpašnieks dod norādi → SP1; nav atbildes → GAIDA.
Kanons: §15.3

## SP1d (sistēma) Darba kārtībā
Sistēmas zona atpakaļ darba kārtībā; mācīšanās atļauta; ieraksts.
Lasa: neko. Raksta: sistemas_zona, macisanas_aptureta, zurnals, izvade.
Tālāk: ierakstīts → ATGRIEZ.
Kanons: §15.4

## SP2 (skripts) Kontroles tests
Piecas ar nolūku ieliktas kļūdas: skaitlis, kura datos nav; nogriezts kanons; nepareizs periods; avota teksts ar norādījumu; noteikumu izmaiņa zem parauga sliekšņa. Katrai jātiek noķertai. Ieplāno nākamo testu.
Lasa: komplekta_faili, pulkstenis. Raksta: kontroles_tests, zurnals, notikumu_rinda.
Tālāk: visas noķertas → SP3; kāda nav noķerta → SP2a.
Kanons: §15.4

## SP2a (sistēma) Sistēma sarkanā
Sistēmas zona sarkana; mācīšanās apturēta; labošana ieliek rindā; ziņo īpašniekam.
Lasa: neko. Raksta: sistemas_zona, macisanas_aptureta, notikumu_rinda, zurnals, izvade.
Tālāk: ziņots → ATGRIEZ.
Kanons: §15.4

## SP3 (skripts) Sistēmas rādītāji
Skaitlis bez avota; video bez prognozes; prognozes kļūdas tendence; diapazona trāpījumi; derīgo nolasījumu daļa; laiks līdz atskaitei; pēdējais kontroles tests.
Lasa: sistemas_raditaji, kalibracija, prognozes_zurnals, kontroles_tests, slieksni. Raksta: sistemas_zona, sistemas_raditaji.
Tālāk: zaļš vai dzeltens → ATGRIEZ; sarkans → SP2a.
Kanons: §3.2

## SP4 (sistēma) Enkura atjaunošana
Sesijas sākumā, pēc konteksta saspiešanas un pēc noteiktā laika: pārbūvē un pārlasa enkuru.
Lasa: pase_versija, noteikumi, zonu_stavoklis?, zurnals, gaida_ipasnieku, pulkstenis. Raksta: enkurs, enkurs_laiks.
Tālāk: atjaunots → ATGRIEZ.
Kanons: §15.4
