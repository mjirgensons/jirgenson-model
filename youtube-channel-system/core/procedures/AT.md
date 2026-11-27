# AT: Atpakaļsaite

Nolasījums, stāvokļa un zonu atjaunošana, līkne pa rindām, prognoze pret faktu, atskaite un saruna.

Ieejas: AT1 (garantēts: PUBL, GC).

## AT1 (skripts) Dati pieejami?
Pārbauda, vai dati šim nolasījumam ir pieejami (piemēram, vai līkne ir gatava).
Lasa: notikums, kanala_dati, nolasijumu_grafiks, piekluves_cels. Raksta: neko.
Tālāk: pieejami → AT2; vēl nav, mēģinājumi atlikuši → AT1a; vēl nav, mēģinājumi beigušies → AT1b; piekļuve šobrīd nav pieejama → AT1c.
Kanons: §3.2

## AT1c (sistēma) Piekļuves nav
Pārlūks nav atvērts vai API piekļuve ir beigusies: nolasījums paliek rindā un mēģinājumu skaits nemainās; īpašniekam tiek pateikts, kas jāatver vai jāatjauno.
Lasa: piekluves_cels, pulkstenis. Raksta: notikumu_rinda, zurnals, izvade.
Tālāk: pateikts → ATGRIEZ.
Kanons: §2.6, §15.3

## AT1a (sistēma) Pārceļ
Pārceļ nolasījumu par 24 h; pieraksta iemeslu.
Lasa: pulkstenis. Raksta: nolasijumu_grafiks, notikumu_rinda, zurnals.
Tālāk: pārcelts → ATGRIEZ.
Kanons: §3.2

## AT1b (sistēma) Nav mērīts
Pieraksta nolasījumu kā nav mērīts ar iemeslu; ziņo īpašniekam.
Lasa: pulkstenis. Raksta: nolasijumi, zurnals, izvade.
Tālāk: pierakstīts → ATGRIEZ.
Kanons: §3.2

## AT2 (sistēma) Automātika atļauta?
Pārbauda, vai automātiska analīze ir atļauta.
Lasa: atlaujas, patstavibas_limenis. Raksta: neko.
Tālāk: atļauta → AT3; nav atļauta → AT2a.
Kanons: §15.6

## AT2a (īpašnieks) Vai analizēt
Jautā: pirmie dati ir pieejami, vai analizēt?
Lasa: ipasnieka_atbilde. Raksta: lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: jā → AT3; nē → AT1b; nav atbildes → GAIDA.
Kanons: §15.3

## AT3 (skripts) Nolasa
Nolasa visus kataloga rādītājus šim video pēc izvēlētā ceļa procedūras (pārlūks: core/reading/browser.md; formāts, satiksmes avoti, līkne, iesaistīšanās, kanāla norma tā paša formāta video tajā pašā vecumā) un ieraksta vienā nolasījuma failā; nezināmu lauku saglabā neapstrādātu un ieliek rindā mācībām. Ja kanālā ir video, kura reģistrā nav, ieliek rindā publicēšanas ierakstu.
Lasa: kanala_dati, statistikas_katalogs, video_registrs, piekluves_cels. Raksta: nolasijums, notikumu_rinda.
Tālāk: nolasīts → AT4.
Kanons: §2.5

## AT4 (skripts) Derīgums
Derīguma pārbaude (core/scripts/reading.py): īstais kanāls, īstais video, periods, krustpārbaudes: avotu rindas summējas līdz kopsummai; engaged views reiz vidējais ilgums pret skatīšanās laiku (ne skatījumi, jo tos skaita no atskaņošanas sākuma).
Lasa: nolasijums, publicesanas_ieraksts, nolasijumu_grafiks. Raksta: nolasijums_derigs, zurnals.
Tālāk: derīgs → AT5; nederīgs, mēģinājumi atlikuši → AT1a; nederīgs, mēģinājumi beigušies → AT1b.
Kanons: §10 (b)

## AT5 (skripts) Parauga klase
Pēc unikālo skatītāju skaita nosaka, ko drīkst secināt; pieraksta nolasījumu laika rindā.
Lasa: nolasijums, pulkstenis. Raksta: parauga_klase, nolasijumi.
Tālāk: noteikta → AT6.
Kanons: §2.4

## AT6 (skripts) Stāvoklis un zonas
Atjauno stāvokli, kļūdu un zonas skartajiem parametriem ar ieejas un izejas sliekšņiem; ja parametrs ieiet sarkanajā, ieliek rindā sarkano protokolu.
Lasa: nolasijumi, G, zonas, parauga_klase. Raksta: S, E, zonu_stavoklis, notikumu_rinda.
Tālāk: atjaunots → AT7.
Kanons: §3.1, §3.3

## AT7 (skripts) Līkne pa rindām
Līkne pa rindām un nodaļām; fāžu fons; problēmrindas, ja paraugs to atļauj.
Lasa: nolasijums, rindu_laiki, parauga_klase. Raksta: likne_pa_rindam.
Tālāk: aprēķināta → AT8.
Kanons: §2.3, §2.4

## AT8 (sistēma) Traucētāji un vārtu diagnoze
Traucētāji. Tad vārtu diagnoze: cik tālu video tika (katriem vārtiem iziets, nav iziets, nav mērīts) un kuri ir pirmie neizietie. Ja nav iziets klikšķis: iepakojums vai auditorija, pa satiksmes avotiem. Vēlākie vārti ar mazu paraugu ir nav mērīts, nevis labi vai slikti. Ja video gandrīz nav rādīts (rādījumi tālu zem kanāla iepriekšējiem video tajā pašā vecumā), neviens vārts nav vērtējams: sistēma to pasaka, salīdzina vienā vecumā un cēloņus tur kā hipotēzes (tēmas interese; kā skatītāji atbildēja uz iepriekšējiem video; sezona); scenāriju un iepakojumu nerādītam video nelabo.
Lasa: nolasijums, raditaju_kede, likne_pa_rindam, parauga_klase, statistikas_katalogs, slieksni. Raksta: trauceti, varti.
Tālāk: noteikts → AT9.
Kanons: §17.4, §17.6, §17.11, §3.0, §16.5

## AT9 (skripts) Prognoze pret faktu
Trīs daļās: kļūda, vai fakts ir diapazonā, vai prognozētās rindas krita. Ieraksts prognožu žurnālā. Ja šim video prognozes nav, pieraksta tikai faktu un kļūdu neaprēķina.
Lasa: prognozes_zurnals, nolasijums, likne_pa_rindam. Raksta: prognozes_kluda, prognozes_zurnals.
Tālāk: aprēķināts → AT10.
Kanons: §7.6, §3.8

## AT10 (sistēma) Šķiro problēmas
Katrai jaunai problēmai: pie kuriem vārtiem tā pieder; kuram mērķim; kurā zonā ir parametrs; vai tā ir svarīgāka par iesākto. Problēma pie vēlākiem vārtiem tiek pierakstīta, bet nav prioritāte, kamēr agrākie nav iziets.
Lasa: varti, likne_pa_rindam, zonu_stavoklis, G, trauceti. Raksta: jaunas_problemas.
Tālāk: sašķirots → AT11.
Kanons: §17.5, §3.5

## AT11 (sistēma) Hipotēzes un testi
Līdz 4 hipotēzēm ar testu katrai, vispirms par pirmajiem neizietajiem vārtiem; ja video bija tests, atjauno testa uzskaiti (vai paraugs sasniegts, vai apturēšanas noteikums izpildīts).
Lasa: jaunas_problemas, varti, prognozes_kluda, testi, parauga_klase. Raksta: hipotezes, testi.
Tālāk: pierakstīts → AT12.
Kanons: §17.5, §4.7

## AT12 (sistēma) Atskaite
Vispirms: vai sasniegta prognoze un cik tālu video tika (kuri vārti to aptur un kāpēc). Tad: kas bija pareizi un kas nē; zudums pa nodaļām; piedāvājums nākamajam video tikai pirmajiem neizietajiem vārtiem; kas nav mērīts. Sīkumi netiek piedāvāti kā risinājums.
Lasa: prognozes_kluda, varti, likne_pa_rindam, trauceti, hipotezes, parauga_klase, zonu_stavoklis. Raksta: atskaite, izvade.
Tālāk: sagatavota → AT13.
Kanons: §17.4, §17.5, §17.7, §4.4

## AT13 (īpašnieks) Saruna
Saruna ar īpašnieku par atskaiti.
Lasa: atskaite, ipasnieka_atbilde. Raksta: ipasnieka_komentars, lemumi.
Tālāk: komentē vai pieņem → AT14; nav atbildes: atskaite paliek spēkā → AT14.
Kanons: §15.3

## AT14 (sistēma) Ieraksts
Ieraksts žurnālos; video statuss; kanāla vārtu stāvoklis ar šo video; sistēmas rādītāji (prognozes kļūdas tendence, derīgo nolasījumu daļa).
Lasa: prognozes_kluda, nolasijums_derigs, ipasnieka_komentars, varti, kanala_varti, pulkstenis. Raksta: zurnals, sistemas_raditaji, video_registrs, kanala_varti.
Tālāk: ierakstīts → AT15.
Kanons: §15.6

## AT15 (skripts) Nosacījumu pārbaude
Vai kohorta sasniegusi 3 video ar rezultātiem vai 300 unikālos: ieliek rindā noteikumu pārskatu. Vai kāds sistēmas rādītājs ir sarkans: sistēmas zona.
Lasa: nolasijumi, noteikumi, video_registrs, sistemas_raditaji, slieksni. Raksta: notikumu_rinda, sistemas_zona.
Tālāk: pārbaudīts → ATGRIEZ.
Kanons: §9.6
