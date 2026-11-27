# Kur glabājas katrs mainīgais

Faili ir kanāla mapē (`channel/`). `sesija`: dzīvo tikai viena notikuma apstrādes laikā.

| Mainīgais | Nozīme | Glabājas | Izveidots sākumā |
|---|---|---|---|
| notikumu_rinda | gaidošie notikumi ar termiņu un veidu | `schedule.json` | jā |
| notikums | notikums, kas tiek apstrādāts tagad | `sesija` |  |
| marsruts | process un ieejas solis, ko izvēlējās šķirošana | `sesija` |  |
| kanons_ok | kanons, pielikums un prompts nolasīti pilnībā | `sesija` |  |
| kontrolsummas_ok | nemaināmā slāņa kontrolsummas sakrīt | `sesija` |  |
| ki_ok | komandas ietvars izpildīts; darbu drīkst turpināt | `sesija` |  |
| enkurs | īss kontroles kopsavilkums: versijas, režīms, sarkanie parametri, atvērtie lēmumi, pēdējais žurnāla ieraksts | `anchor.json` | jā |
| enkurs_laiks | kad enkurs pēdējoreiz pārbūvēts un pārlasīts | `anchor.json` | jā |
| atlaujas | ko īpašnieks atļāvis: lasīt, analizēt, pētīt nišu, ieteikt, rakstīt, automātiski nolasījumi, automātiska avotu apskate; sākumā nekas nav atļauts | `permissions.json` | jā |
| patstavibas_limenis | novērotājs, padomdevējs vai operators; sākumā novērotājs | `permissions.json` | jā |
| piekluves_cels | kā sistēma lasa kanāla datus: pārlūks, API, abi vai rokas režīms; sākumā nav izvēlēts | `permissions.json` | jā |
| valoda | īpašnieka valoda (kurā sistēma ar viņu runā) un kanāla valoda (kurā raksta scenārijus); sākumā valoda, kurā īpašnieks uzrakstīja pirmo ziņu | `channel.json` | jā |
| slieksni | visi vārtu un sistēmas zonu sliekšņi ar avotu, datumu un statusu; sākumā komplekta noklusējumi | `thresholds.json` | jā |
| piekluve_ok | lasīšanas piekļuve kanālam darbojas; nē nozīmē rokas režīmu | `permissions.json` | jā |
| aktivais_process | process, kas ir sākts un vēl nav pabeigts: notikums, maršruts, sākuma laiks; tukšs, ja nekas nav iesākts | `schedule.json` | jā |
| gaida_ipasnieku | noparkotie jautājumi īpašniekam: jautājums, solis, izsaukumu ķēde, sākotnējais notikums, atgādinājumu skaits | `schedule.json` | jā |
| izvade | atbildes vai atskaites melnraksts pirms pārbaudes | `sesija` |  |
| izvade_ok | izvade izturējusi pārbaudi | `sesija` |  |
| neveiksmju_skaits | cik reižu pēc kārtas izvade nav izturējusi pārbaudi | `sesija` |  |
| zurnals | vadības žurnāls: katrs notikums ar laiku un atsauci; tikai pieaug | `journal.jsonl` | jā |
| lemumi | īpašnieka lēmumi ar datumu un viņa vārdiem; tikai pieaug | `decisions.md` | jā |
| izmaksas | tokeni un laiks uz komandu | `system.json` | jā |
| sistemas_raditaji | sistēmas pašas rādītāji: skaitlis bez avota, video bez prognozes, prognozes kļūdas tendence, diapazona trāpījumi, derīgo nolasījumu daļa | `system.json` | jā |
| sistemas_zona | sistēmas stāvoklis: darba kārtībā vai sarkans | `system.json` | jā |
| kontroles_tests | pēdējā kontroles testa rezultāts un datums | `system.json` | jā |
| macisanas_aptureta | jā, kamēr sistēma ir sarkanā: noteikumi un prasmes netiek mainīti | `system.json` | jā |
| labojumi | diagnozes un labojuma apraksts incidentam | `system.json` |  |
| iesaldets | jā, kamēr darbojas sarkanais protokols: otršķirīgais darbs apturēts | `state.json` | jā |
| statistikas_katalogs | pilns saraksts ar rādītājiem, ko sistēma lasa: definīcija, avots, griezumi, aizkave, precizitāte, kam kalpo | `statistics.json` | jā |
| avoti | datu avotu reģistrs šim kanālam: kuram rādītājam kāds avots, precizitāte, aizkave | `statistics.json` |  |
| apgalvojumi | īpašnieka teiktais, sadalīts faktos un pārbaudāmos pieņēmumos | `passport.md` |  |
| video_saraksts | kanāla video inventārs | `videos/` |  |
| video_dati | katram video: metadati, iepakojums, transkripts, rindas ar tipiem, nodaļas, statistika, līkne, zudumi | `videos/<id>/` |  |
| kanala_limenis | kanāla līmeņa fakti: formāti, ritms, tonis, auditorija, satiksmes avoti; vai auditorija ir nosaukta un skaidra | `passport.md` |  |
| trajektorijas | galveno rādītāju laika rindas ar ātrumu un paātrinājumu | `reports/` |  |
| sadalijums | kas uzlabojas un kas pasliktinās pa formātiem, tēmām, periodiem, avotiem | `reports/` |  |
| hipotezes | hipotēzes ar testu, kas tās apstiprinātu, un statusu; tikai pieaug | `hypotheses.md` | jā |
| testi | testu reģistrs: ko salīdzina, vajadzīgais paraugs, apturēšanas noteikums, statuss | `tests.md` | jā |
| nolasijumi | laika rinda: katrs nolasītais skaitlis ar avotu, periodu un nolasīšanas laiku; tikai pieaug | `readings.csv` | jā |
| nolasijums | pašreizējais neapstrādātais nolasījums | `sesija` |  |
| nolasijums_derigs | nolasījums izturējis derīguma pārbaudi | `sesija` |  |
| parauga_klase | ko drīkst secināt pēc unikālo skatītāju skaita | `sesija` |  |
| likne_pa_rindam | noturēšanas līkne pa rindām un nodaļām: zudums uz 10 s, fons, problēmrindas | `videos/<id>/` |  |
| trauceti | traucētāji: skatījumi ne no rādījumiem, avoti, tests, TV daļa | `videos/<id>/` |  |
| varti | šī video vārtu stāvoklis: katriem no sešiem vārtiem iziets, nav iziets vai nav mērīts; pirmie neizietie vārti; 2. vārtiem: iepakojums, auditorija vai nav atdalīts | `videos/<id>/` |  |
| kanala_varti | vārtu stāvoklis katram video un kanālam kopā: pie kuriem vārtiem video apstājas visbiežāk; kanāla pirmie neizietie vārti | `state.json` |  |
| S | stāvokļa vektors: mērķu parametru izmērītās vērtības tagad | `state.json` |  |
| E | kļūdas vektors: stāvoklis pret mērķi katram parametram | `state.json` |  |
| zonu_stavoklis | katra parametra zona tagad: zaļa, dzeltena, sarkana, nav mērīts | `state.json` |  |
| merku_kandidati | mērķu kandidāti no sešu jomu skenējuma | `passport-draft.md` |  |
| G | mērķu vektors: parametri ar sešiem laukiem, četri slāņi, secība; līdz apstiprinājumam melnrakstā | `passport.md` |  |
| seciba_apstiprinata | īpašnieks apstiprinājis atteikšanās secību | `passport.md` |  |
| zonas | katra parametra zonu robežas ar iemeslu, ieejas un izejas sliekšņi | `passport.md` |  |
| sviras | sviru saraksts ar testu: var kustināt šodien, aizkave, atgriezeniskums | `passport.md` |  |
| apstakli | apstākļi, ko nevar mainīt; uz tiem neplāno | `passport.md` |  |
| faktori | vides faktori: virziens, stiprums, atpazīts vai aizdomas, instruments | `passport.md` |  |
| raditaju_kede | ķēde no rezultāta līdz svirām pa sešiem vārtiem, ar vadošajiem un aizsargrādītājiem | `passport.md` |  |
| prognozes_kanals | divas prognozes kanālam: ja nekas nemainās; ja plāns nostrādā | `forecasts.jsonl` |  |
| bistamakais_notikums | notikums ar datumu, kas draud ar tuvāko neatgriezenisko zaudējumu | `passport.md` |  |
| plani | viens plāns katram mērķim (pieci jautājumi) un atpakaļgaitas tabula | `passport.md` |  |
| rezerve | stabilitātes rezerve: gatavi scenāriji, īpašnieka laiks | `passport.md` |  |
| rezims | līdzsvara režīms vai manevrs | `channel.json` |  |
| manevrs | manevra palaišanas nosacījumi, koridors, kontrolpunkti; sākumā tukšs | `passport.md` | jā |
| kalendars | pārskatu ritms: nedēļa, ceturksnis, mērķu pārskats | `schedule.json` |  |
| pase_versija | vadības pases versija; 0 nozīmē, ka pase nav apstiprināta | `channel.json` | jā |
| sarkana_plans | rīcības priekšlikums sarkanajam parametram | `reports/` |  |
| konkurenti | nišas konkurentu kopa | `niche/` |  |
| nisas_video | atlasītie izcilie video | `niche/` |  |
| nisas_merijumi | izcilo video uzbūves un iepakojuma mērījumi | `niche/` |  |
| nisas_virziens | niša aug, sarūk vai nav mērīts | `niche/` |  |
| nisas_paka | nišas normu paka ar versiju; sākumā komplekta sākuma paka | `niche/` | jā |
| temu_kandidati | tēmu kandidāti ar pamatojumu | `niche/` |  |
| tema | izvēlētā tēma ar mērķi, ko tā kustina | `videos/<id>/` |  |
| autora_ievades | īpašnieka paša piemērs, viedoklis un fakts ar avotu | `videos/<id>/` |  |
| scenarijs | scenārijs: rindas ar tipiem, nodaļas, ko rādīt, versiju rinda | `videos/<id>/` |  |
| testa_plans | šī video tests: ko salīdzina, paraugs, apturēšanas noteikums; vai nav testa | `videos/<id>/` |  |
| parbaudes_rezultats | scenārija skripta pārbaudes rezultāts | `sesija` |  |
| iepakojums | nosaukums un sīktēla iecere | `videos/<id>/` |  |
| prognoze_video | prognoze trīs daļās ar diapazoniem un nosacījumiem | `videos/<id>/` |  |
| atbilstiba | atbilstības saraksts noteikumiem un ierobežojumiem | `videos/<id>/` |  |
| video_registrs | video reģistrs ar statusu; tikai pieaug | `videos/registry.csv` | jā |
| publicesanas_ieraksts | kas tiešām publicēts un kad | `videos/<id>/` |  |
| rindu_laiki | katras rindas sākuma laiks publicētajā video | `videos/<id>/` |  |
| nolasijumu_grafiks | nolasījumu termiņi šim video un mēģinājumu skaits | `schedule.json` |  |
| prognozes_zurnals | prognoze, fakts, kļūda, diapazona trāpījums; tikai pieaug | `forecasts.jsonl` | jā |
| prognozes_kluda | fakts mīnus prognoze trīs daļās; rindu trāpījums | `videos/<id>/` |  |
| jaunas_problemas | jaunās problēmas pēc šķirošanas | `sesija` |  |
| atskaite | gatavā atskaite | `reports/` |  |
| ipasnieka_komentars | īpašnieka komentārs par atskaiti | `reports/` |  |
| noteikumi | spēkā esošā noteikumu versija (scenārijs, iepakojums, tēmas) ar pakāpēm | `rules.md` | jā |
| noteikumu_zurnals | kas mainīts, kāpēc ar skaitļiem, spriedums vēlāk; tikai pieaug | `rules-log.md` | jā |
| kohortas | kohortu tabula pa noteikumu versijām; zudums pa rindu tipiem | `reports/` |  |
| pieradijumi | pierādījumi katram noteikumam un spriedums par iepriekšējo versiju | `reports/` |  |
| izmainu_piedavajums | noteikumu izmaiņu priekšlikums | `reports/` |  |
| parbauditaja_sledziens | neatkarīgā pārbaudītāja slēdziens | `reports/` |  |
| kalibracija | prognožu bāzes vērtības, diapazona platums, diapazona trāpījumu daļa | `calibration.json` | jā |
| prasmes | prasmju saturs pa zonām ar versiju, datumu un avotu; iepriekšējās versijas paliek | `skills/` | jā |
| prasmju_registrs | katrai zonai: versija, pēdējā mācīšanās, pēdējā pārbaude, nākamā pārbaude | `skills.json` | jā |
| macibu_zurnals | katrs apskatītais avota ieraksts ar iznākumu; tikai pieaug | `learning-log.jsonl` | jā |
| avotu_saraksts | definētie mācību avoti pa zonām | `skills.json` | jā |
| jaunie_ieraksti | avotu ieraksti, kas jaunāki par pēdējo redzēto, ar šķirojumu | `learning-pending.json` |  |
| macibu_kopsavilkums | īss kopsavilkums īpašniekam | `reports/` |  |
| macibu_lemumi | īpašnieka lēmums par katru punktu | `sesija` |  |

## Ārējās ievades

| Ievade | Kas tā ir |
|---|---|
| ipasnieka_komanda | tas, ko īpašnieks uzraksta sistēmai |
| ipasnieka_atbilde | īpašnieka atbilde uz sistēmas jautājumu (jā, nē, labojumi, izvēle) |
| pulkstenis | sistēmas laiks (avots: dators); lieto termiņiem un ierakstu laikam |
| kanala_dati | dati no īpašnieka YouTube kanāla, lasīti ar viņa atļauju (API vai pārlūks); tikai lasīšana |
| publiskie_dati | publiski redzami dati par citiem kanāliem un video |
| avotu_saturs | definēto oficiālo avotu saturs (15. sadaļa dokumentā 10) |
| komplekta_faili | nemaināmais slānis: kanons YouTube kanāliem (JMC-1-YT, §0 līdz §17), prompts, vārti, skripti, ar kontrolsummām |
| izdevja_versija | komplekta izdevēja jaunākā versija |
