# VC: Video cikls

No tēmas līdz apstiprinātam scenārijam ar prognozi; publicēšanas ieraksts un nolasījumu grafiks.

Ieejas: VC0 (garantēts: INIT, GC); VC14 (garantēts: PASE, GC).

## VC0 (sistēma) Priekšnosacījumi
Pārbauda, vai vadības pase ir apstiprināta.
Lasa: pase_versija. Raksta: neko.
Tālāk: pase apstiprināta → VC1 [garantē: PASE]; pases nav → VC0a.
Kanons: §1.9

## VC0a (sistēma) Vispirms pase
Pasaka: vispirms jāiziet ieiešana vadībā.
Lasa: neko. Raksta: izvade.
Tālāk: pateikts → ATGRIEZ.
Kanons: §13

## VC1 (īpašnieks) Vai ir ideja
Noskaidro, vai īpašniekam ir tēmas ideja.
Lasa: ipasnieka_komanda, ipasnieka_atbilde. Raksta: tema, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: ir ideja → VC3; idejas nav → VC2; nav atbildes → GAIDA.
Kanons: §15.3

## VC2 (sistēma) Tēmu piedāvājums
Piedāvā tēmas no nišas kandidātiem, kanāla datiem un mērķiem, katrai pamatojums un pieprasījuma pierādījums (1. vārti). Priekšroka tēmām, kas palīdz iziet kanāla pirmos neizietos vārtus. Ja darbojas sarkanais protokols, tikai tēmas, kas iedarbojas uz sarkano parametru.
Lasa: temu_kandidati, sadalijums, G, zonu_stavoklis, iesaldets, hipotezes, kanala_varti. Raksta: izvade.
Tālāk: piedāvāts → VC2a.
Kanons: §4.4, §4.7, §17.5

## VC2a (īpašnieks) Izvēlas tēmu
Īpašnieks izvēlas tēmu.
Lasa: ipasnieka_atbilde. Raksta: tema, lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: izvēlas → VC3; neviena neder → VC2; nav atbildes → GAIDA.
Kanons: §15.2

## VC3 (sistēma) Tēmas izvērtējums
1. vārti: vai šai tēmai ir skatītājs. Kuru mērķi tēma kustina; kas par to zināms no datiem; pieprasījuma pierādījums (nišas izcilie video, ko skatās kanāla auditorija, jautājumi komentāros).
Lasa: tema, G, sadalijums, temu_kandidati, raditaju_kede. Raksta: tema.
Tālāk: pieprasījumam ir pierādījums → VC4; pierādījuma nav → VC3a.
Kanons: §17.2, §3.5, §4.4

## VC3a (īpašnieks) Tēma bez pierādījuma
Pasaka: šai tēmai pieprasījuma pierādījuma nav, tātad pirmie vārti var palikt ciet. Īpašnieks izvēlas.
Lasa: tema, ipasnieka_atbilde. Raksta: tema, lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: cita tēma → VC2; turpina ar šo tēmu kā testu, zinot risku → VC4; nav atbildes → GAIDA.
Kanons: §17.2, §15.2, §15.3

## VC4 (īpašnieks) Autora ievades
Prasa trīs lietas šim video: paša piemērs vai pieredze, paša viedoklis, viens fakts ar avotu. Jautā konkrēti, pa vienam un ar piemēru, lai īpašnieks var atbildēt.
Lasa: ipasnieka_atbilde, tema. Raksta: autora_ievades, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: visas trīs dotas → VC5; kāda no trim nav dota → VC4a; nav atbildes → GAIDA.
Kanons: §15.2, §15.3, §15.8

## VC4a (īpašnieks) Bez ievadēm
Pasaka skaidri: bez tavām ievadēm es nevaru uzrakstīt video, kas ir tavs, un nevaru dot kvalitatīvu analīzi. Dod izvēli: es piedāvāju variantus, un tu apstiprini vai labo; vai gaidām, līdz tu vari atbildēt.
Lasa: ipasnieka_atbilde. Raksta: autora_ievades, lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: lai sistēma piedāvā pati → VC4b; īpašnieks iedod trūkstošās ievades → VC5; gaidām vai nav atbildes → GAIDA.
Kanons: §15.8, §15.3

## VC4b (sistēma) Piedāvā ievades
Piedāvā kandidātus trūkstošajām ievadēm: no tā, ko īpašnieks jau ir teicis vai publicējis, no kanāla datiem, faktu ar avotu. Katrs ir atzīmēts kā priekšlikums; piemērs, kas nav īpašnieka, ir atzīmēts kā ilustrācija. Īpašnieka pieredzi sistēma neizdomā.
Lasa: apgalvojumi, kanala_limenis, video_dati?, nisas_paka, tema. Raksta: autora_ievades, izvade.
Tālāk: piedāvāts → VC4c.
Kanons: §15.8, §15.2

## VC4c (īpašnieks) Apstiprina ievades
Īpašnieks katru priekšlikumu apstiprina, labo vai noraida. Apstiprinātais kļūst par viņa ievadi; fakts bez apstiprinājuma paliek pārbaudāms.
Lasa: autora_ievades, ipasnieka_atbilde. Raksta: autora_ievades, lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: apstiprina vai labo → VC5; noraida visus → VC4; nav atbildes → GAIDA.
Kanons: §15.3, §15.2

## VC5 (sistēma) Scenārijs
Raksta kanāla valodā pēc spēkā esošās noteikumu versijas: rindas ar tipiem, nodaļas, ko rādīt; pirmajā rindā versijas. Pa vārtiem: pirmās sekundes apstiprina nosaukuma solījumu (3.); katra rinda notur (4.); solītā atbilde tiešām tiek dota (5.); beigas ved uz vienu nākamo video (6.).
Lasa: tema, autora_ievades, noteikumi, nisas_paka, G, valoda. Raksta: scenarijs.
Tālāk: uzrakstīts → VC6.
Kanons: §4.1, §5.2, §15.7, §17.2

## VC6 (sistēma) Tests
Ja šim video ir tests: līdz 3 sākuma varianti un testa plāns (ko salīdzina, vajadzīgais paraugs, apturēšanas noteikums). Sarkanajā zonā atļauta noteikumu pakete, ārpus tās viena svira.
Lasa: testi, hipotezes, noteikumi, zonu_stavoklis, scenarijs. Raksta: testa_plans, scenarijs.
Tālāk: noteikts → VC7.
Kanons: §4.7

## VC7 (skripts) Skripta pārbaude
Scenārija pārbaude: vārdi, garums, teikumi, tipi, ko rādīt, versiju rinda.
Robeža: ne vairāk par 3 labošanas mēģinājumiem; pēc tam kļūdas redz īpašnieks solī VC11.
Lasa: scenarijs. Raksta: parbaudes_rezultats.
Tālāk: kārtībā → VC8; ir labojamais, mēģinājumi atlikuši → VC5; ir labojamais pēc pēdējā mēģinājuma: kļūdas paliek atbilstības sarakstā → VC8.
Kanons: §2.3

## VC8 (sistēma) Iepakojums
2. vārti: nosaukums un sīktēla iecere pēc 20 konkurentu metodes un iepakojuma noteikumiem; solījums, ko scenārija sākums tiešām izpilda.
Lasa: scenarijs, nisas_paka, noteikumi. Raksta: iepakojums.
Tālāk: sagatavots → VC9.
Kanons: §4.1, §16.4

## VC9 (sistēma) Prognoze
Trīs daļas ar diapazonu un nosacījumiem, pa vārtiem: klikšķu rādītājs (2.); noturēšana kontrolpunktos un trīs rindas ar lielāko gaidāmo zudumu (3. un 4.); rādījumi 14. dienā (1.). Jaunam kanālam: atzīmēts pieņēmums no aizgūtām normām.
Lasa: scenarijs, iepakojums, kalibracija, nolasijumi, nisas_paka, testa_plans. Raksta: prognoze_video.
Tālāk: pierakstīta → VC10.
Kanons: §7.6

## VC10 (sistēma) Atbilstība
Atbilstības saraksts: jā vai nē katram noteikumam un ierobežojumam; skripta rezultāts; kuras ievades ir īpašnieka paša, kuras ir sistēmas priekšlikums ar viņa apstiprinājumu un kas ir ilustrācija; pa vārtiem: vai sākums izpilda nosaukuma solījumu, vai atbilde ir dota, uz kuru video ved beigas.
Lasa: scenarijs, iepakojums, noteikumi, G, parbaudes_rezultats, autora_ievades. Raksta: atbilstiba, izvade.
Tālāk: sagatavots → VC11.
Kanons: §1.10

## VC11 (īpašnieks) Apstiprinājums
Īpašnieks: jā, labojumi vai noraida.
Lasa: scenarijs, prognoze_video, atbilstiba, ipasnieka_atbilde. Raksta: lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: jā → VC12; labojumi → VC5; noraida tēmu → VC1; nav atbildes → GAIDA.
Kanons: §15.3

## VC12 (sistēma) Ieraksts pirms publicēšanas
Video reģistrā: apstiprināts; prognoze prognožu žurnālā pirms publicēšanas; tests testu reģistrā. Video ražošana notiek ārpus sistēmas.
Lasa: scenarijs, prognoze_video, testa_plans, pulkstenis. Raksta: video_registrs, prognozes_zurnals, testi, zurnals, izvade.
Tālāk: ierakstīts → ATGRIEZ.
Kanons: §7.6

## VC14 (sistēma) Publicēšanas ieraksts
Kas tiešām publicēts un kad; atšķirības no apstiprinātā. Nav svarīgi, kā video tapis.
Lasa: kanala_dati, ipasnieka_komanda, video_registrs, prognozes_zurnals. Raksta: publicesanas_ieraksts, video_registrs, zurnals.
Tālāk: prognoze bija pierakstīta pirms publicēšanas → VC15; prognozes nav → VC14a.
Kanons: §2.5

## VC14a (sistēma) Video bez prognozes
Ja scenāriju rakstīja sistēma, tas ir sistēmas pārkāpums un tiek pierakstīts sistēmas rādītājos. Ja video tapis ārpus sistēmas, tā ir tikai atzīme. Abos gadījumos video analizē bez prognozes kļūdas.
Lasa: neko. Raksta: sistemas_raditaji, zurnals.
Tālāk: pierakstīts → VC15.
Kanons: §15.4

## VC15 (skripts) Rindu laiki
Rindu sākuma laiki no publicētā video transkripta ar laikiem; ja nav, novērtējums ar atzīmi.
Lasa: kanala_dati, video_registrs. Raksta: rindu_laiki.
Tālāk: noteikti → VC16.
Kanons: §2.4

## VC16 (sistēma) Nolasījumu grafiks
Ieplāno pēc piekļuves ceļa: pirmo datu pārbaude pēc 24 līdz 48 h (pārlūks) vai pēc 72 h (API), tad 7., 14. un 28. diena.
Lasa: publicesanas_ieraksts, piekluves_cels, pulkstenis. Raksta: nolasijumu_grafiks, notikumu_rinda, izvade.
Tālāk: ieplānots → ATGRIEZ.
Kanons: §9.6
