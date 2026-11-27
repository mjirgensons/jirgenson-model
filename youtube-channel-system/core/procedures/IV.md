# IV: Ieiešana vadībā

Kanona septiņi soļi: no faktiem un datu audita līdz apstiprinātai vadības pasei.

Ieejas: IV1 (garantēts: INIT, GC); IV10 (garantēts: PASE, GC).

## IV1 (īpašnieks) Uzklausa
Uzklausa īpašnieku: kas ir kanāls, kādā valodā tas ir, kas notiek, ko viņš grib; sadala teikto faktos un pārbaudāmos pieņēmumos. Jautā konkrēti un pa vienam.
Lasa: ipasnieka_atbilde. Raksta: apgalvojumi, valoda, zurnals, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: atbildēts → IV2; nav atbildes → GAIDA.
Kanons: §11 (1. solis)

## IV2 (skripts) Datu audits
Katram kataloga rādītājam atrod vienu galveno avotu, precizitāti un aizkavi (ja pieslēgti abi ceļi, otrs kalpo salīdzināšanai); krustpārbaudes (skatīšanās laiks pret skatījumiem un vidējo ilgumu; klikšķi pret rādījumiem un klikšķu rādītāju).
Lasa: statistikas_katalogs, kanala_dati, piekluve_ok, piekluves_cels. Raksta: avoti, zurnals.
Tālāk: katram vajadzīgajam rādītājam ir avots → IV3; kādam avota nav → IV2a.
Kanons: §2.2, §2.4, §2.5

## IV2a (sistēma) Minimālais mērījums
Plāno minimālo mērījumu trūkstošajam (piemēram, saites ar UTM); līdz tam rādītājs ir nav mērīts.
Lasa: avoti. Raksta: avoti, hipotezes.
Tālāk: ieplānots → IV3.
Kanons: §2.6

## IV3 (skripts) Video inventārs
Sastāda visu kanāla video sarakstu.
Lasa: kanala_dati. Raksta: video_saraksts.
Tālāk: ir vismaz viens video → IV4; video nav → IV5.
Kanons: §11 (2. solis)

## IV4 (skripts) Video dati
Nākamajam video: metadati, nosaukums, tagi, apraksts, sīktēls, transkripts, visi kataloga rādītāji, līkne. Nezināmu lauku saglabā neapstrādātu un ieliek rindā mācībām.
Lasa: video_saraksts, kanala_dati, statistikas_katalogs, piekluves_cels. Raksta: video_dati, nolasijumi, notikumu_rinda.
Tālāk: nolasīts → IV4b.
Kanons: §2.5

## IV4b (sistēma) Rindas un tipi
Sadala transkriptu rindās un nodaļās un piešķir tipus; ja transkripta nav, to atzīmē.
Lasa: video_dati, noteikumi. Raksta: video_dati.
Tālāk: sadalīts vai atzīmēts → IV4c.
Kanons: §11 (2. solis)

## IV4c (skripts) Zudumi
Derīguma pārbaude; zudums uz 10 s pa rindām un nodaļām; fāžu fons.
Robeža: video saraksts ir galīgs; katrs video tiek apstrādāts vienu reizi.
Lasa: video_dati. Raksta: video_dati, likne_pa_rindam.
Tālāk: ir vēl neapstrādāti video → IV4; visi video apstrādāti → IV5.
Kanons: §2.3

## IV5 (skripts) Kanāla līmenis
Formāti, ritms, tonis un noskaņa, auditorija, satiksmes avoti; vai auditorija ir nosaukta un skaidra no video un no kanāla. Ja video nav: pieraksta, kas par kanālu ir zināms, pārējais nav mērīts.
Lasa: kanala_dati, video_saraksts. Raksta: kanala_limenis.
Tālāk: nolasīts → IV6.
Kanons: §2.1

## IV6 (skripts) Trajektorija
Galveno rādītāju laika rindas par kanāla mūžu: ātrums un paātrinājums, nevis punkts. Ja datu nav: nav mērīts.
Lasa: video_saraksts, nolasijumi, kanala_limenis. Raksta: trajektorijas.
Tālāk: aprēķināts → IV7.
Kanons: §11 (3. solis)

## IV7 (sistēma) Sadalīšana
Sadala pa formātiem, tēmām, periodiem, avotiem: kas uzlabojas, kas pasliktinās; labākie pret sliktākajiem video; hipotēzes.
Lasa: video_saraksts, trajektorijas, kanala_limenis. Raksta: sadalijums, hipotezes.
Tālāk: sadalīts → IV7a.
Kanons: §11 (4. solis)

## IV7a (sistēma) Vārtu diagnoze
Katram video ar pietiekamu paraugu: cik tālu tas tika cauri sešiem vārtiem (iziets, nav iziets, nav mērīts) un, ja nav iziets klikšķis, iepakojums vai auditorija. Kanālam kopā: pie kuriem vārtiem video apstājas visbiežāk. Ja video nav vai datu nepietiek: nav mērīts. Auditā tiek lietoti sākuma sliekšņi; atskaitē pateikts, ka īpašnieks tos vēl nav apstiprinājis.
Lasa: video_saraksts, video_dati?, nolasijumi, sadalijums, statistikas_katalogs, slieksni. Raksta: kanala_varti, hipotezes.
Tālāk: noteikts → IV8.
Kanons: §17.4, §17.6, §4.3

## IV8 (sistēma) Izpētes atskaite
Pirmā atskaite un saruna. Vispirms: pie kuriem vārtiem kanāla video apstājas. Tad: ko dati rāda, kas nav mērīts, kādi pieņēmumi vēl jāpārbauda. Sīkumi (tagi, tēmturi, publicēšanas laiks) netiek piedāvāti kā risinājums.
Lasa: apgalvojumi, avoti, video_saraksts, kanala_limenis, trajektorijas, sadalijums, kanala_varti. Raksta: atskaite, izvade, zurnals.
Tālāk: nodota → IV9.
Kanons: §2.3

## IV9 (sistēma) Niša atļauta?
Pārbauda, vai nišas izpēte ir atļauta.
Lasa: atlaujas. Raksta: neko.
Tālāk: atļauta → IV9a; nav atļauta → IV9b.
Kanons: §15.6

## IV9a (sistēma) Nišas izpēte
Izsauc nišas izpēti.
Izsauc: NI.
Lasa: neko. Raksta: neko.
Tālāk: nišas izpēte pabeigta vai noparkota → IV10.
Kanons: §11 (5. solis)

## IV9b (sistēma) Niša nav mērīta
Atzīmē nišu kā nav mērīts; izmanto komplekta sākuma normu paku.
Lasa: nisas_paka. Raksta: nisas_virziens, temu_kandidati, zurnals.
Tālāk: atzīmēts → IV10.
Kanons: §3.2

## IV10 (sistēma) Mērķu kandidāti
Sešu jomu skenējums no īpašnieka vārdiem un datiem: rezultāts, skatītāji, noturēšana, iepakojums, ražošana, īpašnieks.
Lasa: apgalvojumi, kanala_limenis, trajektorijas. Raksta: merku_kandidati.
Tālāk: sastādīti → IV11.
Kanons: §1.4

## IV11 (sistēma) Mērķu tabula
Raksta pases melnrakstā. Atdala mērķus no metodēm; katram mērķim seši lauki ar pašreizējo vērtību no nolasījumiem; četri slāņi (ierobežojumi, minimums, uzlabojumi, atlikuma sadale).
Lasa: merku_kandidati, avoti, nolasijumi, kanala_limenis. Raksta: G, S.
Tālāk: sastādīta → IV12.
Kanons: §1.5, §1.6, §1.10

## IV12 (īpašnieks) Atteikšanās secība
Sistēma piedāvā secību; īpašnieks apstiprina vai maina.
Lasa: G, ipasnieka_atbilde. Raksta: G, seciba_apstiprinata, lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: apstiprināta → IV13; īpašnieks maina → IV12; nav atbildes → GAIDA.
Kanons: §1.2

## IV13 (sistēma) Pieci defekti
Pārbauda: nesavienojami mērķi, zaudēta obligāta prasība, nestabili mērķi, pārkāpta secība, dublikāti.
Lasa: G, seciba_apstiprinata. Raksta: zurnals.
Tālāk: defektu nav → IV14; ir defekts → IV11.
Kanons: §1.7

## IV14 (sistēma) Rādītāju ķēde
Katram rezultāta mērķim vadošais rādītājs; ķēde līdz svirām iet pa sešiem vārtiem (ideja, klikšķis, solījums, uzmanība, rezultāts, turpinājums); aizsargrādītāju pāri.
Lasa: G, statistikas_katalogs, avoti, kanala_varti. Raksta: raditaju_kede.
Tālāk: sastādīta → IV15.
Kanons: §4.3, §2.7

## IV15 (skripts) Zonu un sliekšņu priekšlikums
Katram parametram zaļā, dzeltenā, sarkanā ar iemeslu; pārbauda, ka pielaide nav mazāka par mērījuma nenoteiktību; atšķirīgi ieejas un izejas sliekšņi. Vārtu sliekšņi pēc sliekšņu kārtības: kanons, oficiāls orientieris, paša dati, nišas norma, atzīmēts pieņēmums. Katram slieksnim avots, datums un statuss.
Lasa: G, avoti, nolasijumi, slieksni, nisas_paka, kanala_varti. Raksta: zonas, slieksni.
Tālāk: priekšlikums gatavs → IV15a.
Kanons: §3.2, §3.3, §2.4, §17.9

## IV15a (īpašnieks) Zonu un sliekšņu apstiprinājums
Sistēma parāda katru slieksni ar avotu un iemeslu vienkāršiem vārdiem; īpašnieks apstiprina vai maina. Ja viņš nezina, paliek priekšlikums ar atzīmi, ka tas ir sistēmas pieņēmums.
Lasa: zonas, slieksni, ipasnieka_atbilde. Raksta: zonas, slieksni, lemumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: apstiprina → IV16; maina → IV15; nav atbildes → GAIDA.
Kanons: §3.3, §15.3

## IV16 (sistēma) Sviras un apstākļi
Sviras ar testu (var kustināt šodien, aizkave, atgriezeniskums); apstākļi atsevišķi; brīvie parametri.
Lasa: G, raditaju_kede, apgalvojumi. Raksta: sviras, apstakli.
Tālāk: sastādīts → IV17.
Kanons: §4.1, §4.2, §4.5

## IV17 (sistēma) Faktori
Vides faktori katram mērķim: virziens, stiprums, atpazīts vai aizdomas, instruments.
Lasa: nisas_virziens, kanala_limenis, apgalvojumi, sadalijums, G. Raksta: faktori.
Tālāk: sastādīti → IV18.
Kanons: §16.1, §16.4, §16.7

## IV18 (sistēma) Trīs nobīdes
Pārbauda: (a) vai mērķus var sasniegt kopā; (b) vai skaitļi sakrīt ar avotu; (c) vai vide aug vai mirst. Ja nobīdes ir vairākas: vispirms (b), tad (a), tad (c).
Lasa: G, avoti, nisas_virziens, faktori. Raksta: zurnals.
Tālāk: nobīžu nav → IV19; (a) mērķi nesavienojami → IV12; (b) skaitļi nesakrīt ar avotu → IV2; (c) vide mirst → IV18a.
Kanons: §10

## IV18a (īpašnieks) Mirstoša vide
Ziņo: vide mirst; īpašnieks izvēlas mainīt vidi vai mērķi, vai turpināt, zinot risku.
Lasa: ipasnieka_atbilde. Raksta: lemumi, faktori, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: maina mērķi vai vidi → IV10; turpina, zinot risku → IV19; nav atbildes → GAIDA.
Kanons: §10.1, §16.6

## IV19 (sistēma) Stāvoklis un prognozes
Kļūda un zonas tagad; divas prognozes ar skaitļiem un datumiem; lēmumu punkti; bīstamākais notikums; cik prognozējams kanāls ir.
Lasa: G, S, zonas, trajektorijas, faktori, kalibracija. Raksta: E, zonu_stavoklis, prognozes_kanals, bistamakais_notikums.
Tālāk: sastādīts → IV20.
Kanons: §3.1, §7.1, §7.7, §11 (6. solis)

## IV20 (sistēma) Koncepcija
Plāns katram mērķim (pieci jautājumi); plānu pāru pārbaude; atpakaļgaitas tabula; rezerve; režīms; pārskatu kalendārs.
Lasa: G, sviras, apstakli, faktori, raditaju_kede, prognozes_kanals. Raksta: plani, rezerve, rezims, kalendars.
Tālāk: sastādīta → IV21.
Kanons: §5.1, §5.2, §12.5, §3.6, §9.1, §9.6

## IV21 (sistēma) Pilnības tests
Deviņas kategorijas: mērķi, stāvoklis, kļūda, sviras, koncepcija, struktūras, prognoze ar faktoriem, shēma, režīms.
Lasa: G, S, E, sviras, plani, atlaujas, prognozes_kanals, faktori, rezims. Raksta: zurnals.
Tālāk: visas aizpildītas → IV21b; kāda ir tukša → IV21a.
Kanons: §13

## IV21a (īpašnieks) Prasa trūkstošo
Prasa īpašniekam trūkstošo ievadi.
Lasa: ipasnieka_atbilde. Raksta: apgalvojumi, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: saņemts → IV10; nav atbildes → GAIDA.
Kanons: §13

## IV21b (pārbaudītājs) Neatkarīgs pārbaudītājs
Aģents ar tīru kontekstu pārbauda pases melnrakstu pret datiem un kanonu; slēdziens iet pie īpašnieka kopā ar pasi.
Lasa: G, zonas, plani, prognozes_kanals, nolasijumi, komplekta_faili. Raksta: parbauditaja_sledziens.
Tālāk: slēdziens pievienots → IV22.
Kanons: §2.7

## IV22 (īpašnieks) Pases apstiprinājums
Īpašnieks apstiprina vadības pasi un pirmās darbības. Melnraksts kļūst par spēkā esošo pasi; iepriekšējā versija paliek vēsturē.
Lasa: G, zonas, plani, parbauditaja_sledziens, ipasnieka_atbilde. Raksta: pase_versija, lemumi, zurnals, gaida_ipasnieku, izvade, notikumu_rinda.
Tālāk: apstiprina → IV23; grib labot → IV10; nav atbildes → GAIDA.
Kanons: §11 (7. solis)

## IV23 (sistēma) Grafiks
Ieplāno: nedēļas atskaiti, mācību termiņus pa zonām, kontroles testu, ceturkšņa un mērķu pārskatu.
Lasa: kalendars, prasmju_registrs, pulkstenis. Raksta: notikumu_rinda, zurnals, izvade.
Tālāk: ieplānots → ATGRIEZ.
Kanons: §9.6
