# Scripts Kompi-video's 14 t/m 27 dec 2026 (akkoord Nathan 11 dec 2026). Bron: projectdoc claude/kompi-scripts-planning.md
CLOSE=[("Probeer nu 7 dagen gratis. Daarna vanaf 3,75 euro per maand.",("close",1)),("En de eerste 100 gebruikers krijgen daar nog 10% korting op, 12 maanden lang. Link in bio.",("close",2))]
SUF=" Probeer nu 7 dagen gratis via de link in bio. Daarna vanaf €3,75 per maand (bij het jaarabonnement van €44,99; maandelijks €4,99), opzeggen kan altijd; je start met een iDEAL-controle van €0,01. De eerste 100 gebruikers krijgen daar nog 10% korting op, 12 maanden lang."
DISC=" Algemene info, geen persoonlijk financieel advies."
def S(t,*scene): return (t,scene)
def card(*lines,sub=None,shades=False): return ("card",list(lines),sub,shades)
def sp(date,tag,partner,bar,scenes,body,tags,key=None):
    return dict(date=date,tag=tag,partner=partner,bar=bar,scenes=scenes+CLOSE,
        caption=("#ad " if partner else "")+body+SUF+DISC+" "+tags)
EX="Voorbeeld, jouw bedrag kan anders zijn"
SPECS={}
SPECS["abonnementen"]=sp("2026-12-14","abonnementen",False,EX,[
 S("Slimme jij zet al haar abonnementen op een rij.","split","Abonnementen","zet ze op een rij","kijkt niet",None,None,None),
 S("Eén gebruikt ze al maanden niet meer.","split","Abonnementen","ziet het ongebruikte","",  "A","Dit gebruik ik niet meer",None),
 S("Stel dat dat 12 euro per maand is. Dat is 144 euro per jaar.",*card(("12 euro x 12 maanden",56,"w"),("144 euro per jaar",96,"g"),sub="Voorbeeld")),
 S("Slimme jij zegt het op.","split","Abonnementen","zegt het op","","A","Opgezegd!",None),
 S("Jij die niets doet betaalt gewoon door.","split","Abonnementen","","betaalt gewoon door","B",None,"Het loopt nog door..."),
 S("Het gaat er niet om hoeveel het is. Het gaat erom dat je het ziet.",*card(("Zien wat er vastzit",84,"g"),("is de eerste stap",56,"w"))),
 S("Kijk in de app waar jouw geld heen gaat.",*card(("Kijk in de app",84,"g"),("waar jouw geld heen gaat",60,"w"),shades=True)),
 ],"Soms betaal je al maanden voor iets wat je niet meer gebruikt. Zet je abonnementen eens op een rij. Een voorbeeld: 12 euro per maand is 144 euro per jaar.","#abonnementen #geldtips #mijnbudgetkompas")
SPECS["energie"]=sp("2026-12-15","energie",True,"Reclame",[
 S("Slimme jij kijkt wanneer haar energiecontract afloopt.","split","Energiecontract","kijkt de einddatum na","",None,None,None),
 S("En of het tarief nog past bij haar verbruik.","split","Energiecontract","past het tarief nog?","","A","Past dit nog bij mij?",None),
 S("Jij die niets doet laat het contract vanzelf verlengen.","split","Energiecontract","","laat het verlengen","B",None,"Het loopt vanzelf door..."),
 S("Vergelijken doe je snel, bijvoorbeeld via onze partner Overstappen.",*card(("Vergelijk bijvoorbeeld via",52,"w"),("partner Overstappen",84,"g"),sub="Wat past, verschilt per huishouden",shades=True)),
 S("Wat past, verschilt per huishouden.",*card(("Einddatum contract?",72,"g"),("Tarief nog passend?",72,"w"))),
 S("Kijk in de app wat jij nu aan energie betaalt.",*card(("Kijk in de app",84,"g"),("wat jij nu aan energie betaalt",56,"w"),shades=True)),
 ],"Wanneer loopt jouw energiecontract af? En past het tarief nog bij je verbruik? Vergelijk bijvoorbeeld via onze partner Overstappen. Wat past, verschilt per huishouden.","#energie #geldtips #mijnbudgetkompas")
SPECS["app"]=sp("2026-12-16","app",False,None,[
 S("Aan het eind van de maand vraag je je af waar het geld gebleven is.","split","Waar gaat je geld heen?","","vraagt zich af waar het is","B",None,"Waar is het gebleven?"),
 S("Jij die niets doet blijft zich dat afvragen.","split","Waar gaat je geld heen?","","blijft zich afvragen","B",None,"Geen idee..."),
 S("Slimme jij houdt haar uitgaven bij in de app.","split","Waar gaat je geld heen?","houdt het bij in de app","","A","Zo zie ik het!",None),
 S("En ziet per onderdeel waar het heen gaat.",*card(("Per onderdeel",72,"g"),("zie je waar het heen gaat",56,"w"))),
 S("Geen ingewikkeld bestand. Gewoon overzicht.",*card(("Geen ingewikkeld bestand",56,"w"),("Gewoon overzicht",84,"g"),shades=True)),
 ],"Weet jij aan het eind van de maand waar je geld heen is gegaan? Met een overzicht van je uitgaven zie je het.","#budget #geldtips #mijnbudgetkompas")
SPECS["spaarrente"]=sp("2026-12-17","spaarrente",False,None,[
 S("Slimme jij kijkt één keer per jaar naar de rente op haar spaarrekening.","split","Spaarrente","kijkt eens per jaar","","A","Even checken",None),
 S("En naar de voorwaarden.",*card(("Rente?",96,"g"),("Voorwaarden?",96,"w"))),
 S("Jij die niets doet laat het geld staan, ook als de rente laag is.","split","Spaarrente","","laat het staan","B",None,"Het staat er al jaren..."),
 S("Let op: een andere rente kan andere voorwaarden hebben.",*card(("Andere rente",64,"w"),("kan andere voorwaarden",64,"w"),("hebben",64,"g"))),
 S("Kijk dus goed wat bij jou past.","split","Spaarrente","kijkt wat bij haar past","","A","Dit past bij mij",None),
 S("Kijk in de app waar jouw geld heen gaat.",*card(("Kijk in de app",84,"g"),("waar jouw geld heen gaat",60,"w"),shades=True)),
 ],"Wanneer keek je voor het laatst naar de rente op je spaarrekening? Kijk ook naar de voorwaarden. Wat past, verschilt per persoon.","#sparen #spaarrente #geldtips #mijnbudgetkompas")
SPECS["boodschappen"]=sp("2026-12-18","boodschappen",False,None,[
 S("Slimme jij schrijft een lijstje voor ze naar de supermarkt gaat.","split","Boodschappen","schrijft een lijstje","","A","Lijstje klaar!",None),
 S("En ze eet eerst iets.","split","Boodschappen","eet eerst iets","","A","Eerst eten",None),
 S("Jij die niets doet loopt met honger door de winkel.","split","Boodschappen","","loopt met honger rond","B",None,"Dat zie ik ook nog..."),
 S("Dan zit er meer in het mandje dan op het lijstje stond.",*card(("Meer in het mandje",72,"g"),("dan op het lijstje stond",56,"w"))),
 S("Kijk na afloop naar de bon. Zo zie je wat er echt aan boodschappen uitgaat.",*card(("Kijk naar de bon",84,"g"),("zo zie je wat er echt uitgaat",52,"w"),shades=True)),
 ],"Een lijstje en eerst eten helpt bij de boodschappen. Kijk na afloop naar de bon om te zien wat je echt uitgeeft.","#boodschappen #geldtips #mijnbudgetkompas")
SPECS["feestdagen"]=sp("2026-12-19","feestdagen",False,None,[
 S("Slimme jij spreekt vooraf een bedrag af voor de feestdagen.","split","Feestdagen","spreekt vooraf een bedrag af","","A","Dit is mijn bedrag",None),
 S("Eten, cadeaus, uitjes.",*card(("Eten",72,"w"),("Cadeaus",72,"w"),("Uitjes",72,"g"))),
 S("Jij die niets doet kijkt pas in januari naar de rekening.","split","Feestdagen","","kijkt pas in januari","B",None,"Oei, januari..."),
 S("Een bedrag vooraf geeft rust.",*card(("Een bedrag vooraf",72,"g"),("geeft rust",84,"w"))),
 S("Dan weet je waar je aan toe bent. Houd het bij in de app.",*card(("Houd het bij in de app",72,"g"),shades=True)),
 ],"Feestdagen zijn leuk. Spreek vooraf een bedrag af, dan weet je waar je aan toe bent. Houd het bij in de app.","#feestdagen #kerst #geldtips #mijnbudgetkompas")
SPECS["kleine_bedragen"]=sp("2026-12-20","kleine_bedragen",False,EX,[
 S("Een kop koffie, een broodje, een snack.",*card(("Een kop koffie",64,"w"),("een broodje",64,"w"),("een snack",64,"g"))),
 S("Bijvoorbeeld 4 euro per dag. Dat is ongeveer 120 euro per maand.",*card(("4 euro per dag",72,"w"),("≈ 120 euro per maand",72,"g"),sub="Voorbeeld")),
 S("En ruim 1.400 euro per jaar.",*card(("4 euro x 365 dagen",56,"w"),("1.460 euro per jaar",84,"g"),sub="Voorbeeld")),
 S("Slimme jij telt het één keer op en kiest wat het haar waard is.","split","Kleine bedragen","telt het één keer op","","A","Is mij dit waard?",None),
 S("Jij die niets doet merkt het pas als het saldo laag is.","split","Kleine bedragen","","merkt het pas later","B",None,"Het saldo is laag..."),
 S("Dit is een voorbeeld, jouw bedrag kan anders zijn. Kijk in de app wat jij uitgeeft.",*card(("Kijk in de app",84,"g"),("wat jij uitgeeft",60,"w"),shades=True)),
 ],"Kleine bedragen tellen op. Een voorbeeld: 4 euro per dag is ruim 1.400 euro per jaar. Jouw bedrag kan anders zijn.","#kleinebedragen #geldtips #mijnbudgetkompas")
SPECS["telefoon"]=sp("2026-12-21","telefoon",False,None,[
 S("Slimme jij kijkt of haar telefoonabonnement nog past bij hoeveel ze belt en surft.","split","Telefoonabonnement","kijkt naar haar gebruik","","A","Past dit nog?",None),
 S("Jij die niets doet betaalt voor een bundel die ze niet gebruikt.","split","Telefoonabonnement","","betaalt voor ongebruikt","B",None,"Veel bundel over..."),
 S("Kijk naar je gebruik van de afgelopen maanden.",*card(("Kijk naar je gebruik",72,"g"),("van de afgelopen maanden",56,"w"))),
 S("Past het niet meer, dan kun je kijken of overstappen kan als je contract dat toestaat.",*card(("Past het niet meer?",64,"w"),("Kijk of overstappen kan",64,"g"),sub="Als je contract dat toestaat")),
 S("Kijk in de app wat je nu betaalt.",*card(("Kijk in de app",84,"g"),("wat je nu betaalt",60,"w"),shades=True)),
 ],"Gebruik je je hele bundel? Kijk naar je gebruik van de afgelopen maanden en of je contract overstappen toestaat.","#telefoonabonnement #geldtips #mijnbudgetkompas")
SPECS["sparen"]=sp("2026-12-22","sparen",False,EX,[
 S("Slimme jij begint klein.","split","Klein beginnen","begint klein","","A","Elke maand een beetje",None),
 S("Bijvoorbeeld 25 euro per maand opzij. Dat is 300 euro per jaar.",*card(("25 euro per maand",72,"w"),("300 euro per jaar",84,"g"),sub="Voorbeeld")),
 S("Jij die niets doet wacht tot er genoeg overblijft.","split","Klein beginnen","","wacht tot er genoeg is","B",None,"Er blijft niets over..."),
 S("Dat gebeurt vaak niet vanzelf. Zet het bedrag opzij zodra je salaris binnen is.",*card(("Zet het opzij",72,"g"),("zodra je salaris binnen is",56,"w"))),
 S("Dit is een voorbeeld, jouw bedrag kan anders zijn.",*card(("Jouw bedrag",72,"w"),("kan anders zijn",84,"g"),shades=True)),
 ],"Sparen hoeft niet groot te beginnen. Een voorbeeld: 25 euro per maand is 300 euro per jaar. Zet het opzij zodra je salaris binnen is.","#sparen #geldtips #mijnbudgetkompas")
SPECS["zorg"]=sp("2026-12-23","zorg",True,"Reclame  ·  Verbeelding, geen belofte",[
 S("Overstappen van zorgverzekeraar kan nog tot en met 31 december.",*card(("Overstappen kan",72,"w"),("t/m 31 december",96,"g"))),
 S("Slimme jij vergelijkt nog even.","split","Zorgverzekering","vergelijkt nog even","","A","Even vergelijken",None),
 S("Jij die niets doet zit er weer een jaar aan vast.","split","Zorgverzekering","","zit er een jaar aan vast","B",None,"Weer een jaar vast..."),
 S("Voor 2027 is het verschil tussen de laagste en de hoogste basispremie tot ongeveer 649 euro per jaar.",*card(("Basisverzekering 2027",44,"s"),("Verschil laagste en hoogste premie",40,"w"),("tot ± €649",110,"g"),("per jaar",60,"g"))),
 S("Dat is het uiterste. Bij jou kan het minder zijn, of niets.",*card(("Uiterste verschil",64,"w"),("Bij jou kan het minder zijn,",52,"w"),("of niets",72,"g"),sub="Bron: Welingelichte Kringen, 13 nov 2026")),
 S("Vergelijk bijvoorbeeld via onze partner Zorgkiezer.",*card(("Vergelijk bijvoorbeeld via",52,"w"),("partner Zorgkiezer",84,"g"),sub="Wat past, verschilt per persoon",shades=True)),
 ],"Overstappen van zorgverzekeraar kan nog tot en met 31 december. Voor 2027 is het verschil tussen de laagste en de hoogste basispremie tot ±€649 per jaar (bron: Welingelichte Kringen, 13 nov 2026). Dat is het uiterste, bij jou kan het minder zijn of niets. Vergelijk bijvoorbeeld via onze partner Zorgkiezer.","#zorgverzekering #overstappen #geldtips #mijnbudgetkompas")
SPECS["kerstcadeaus"]=sp("2026-12-24","kerstcadeaus",False,None,[
 S("Het is bijna kerst.",*card(("Het is bijna kerst",84,"g"))),
 S("Slimme jij weet wat er al aan cadeaus is besteed en wat er nog op de lijst staat.","split","Kerstcadeaus","kent haar cadeaulijst","","A","Alles op een rij",None),
 S("Jij die niets doet koopt nog snel iets erbij.","split","Kerstcadeaus","","koopt nog snel iets erbij","B",None,"Nog even dit erbij..."),
 S("Een extra cadeau hier, een snack daar. Dat kan in januari wel opvallen.",*card(("Een extra cadeau hier",56,"w"),("een snack daar",56,"w"),("valt in januari op",64,"g"))),
 S("Kijk in de app wat je deze maand al hebt uitgegeven. Fijne feestdagen.",*card(("Kijk in de app",84,"g"),("wat je deze maand uitgaf",56,"w"),sub="Fijne feestdagen!",shades=True)),
 ],"Fijne feestdagen! Weet je wat je deze maand al hebt uitgegeven? Kijk er even naar in de app.","#kerst #cadeaus #geldtips #mijnbudgetkompas")
SPECS["cadeaugeld"]=sp("2026-12-25","cadeaugeld",False,None,[
 S("Eerste kerstdag. Heb je geld of een tegoedbon gekregen?",*card(("Geld of een tegoedbon",64,"w"),("gekregen?",84,"g"))),
 S("Slimme jij geeft het een bestemming.","split","Cadeaugeld","geeft het een bestemming","","A","Dit is voor...",None),
 S("Sparen, of iets wat ze echt nodig heeft.",*card(("Sparen",72,"g"),("of iets wat je echt nodig hebt",52,"w"))),
 S("Jij die niets doet ziet het binnen een week tussen de gewone uitgaven verdwijnen.","split","Cadeaugeld","","het verdwijnt tussen de rest","B",None,"Waar is het gebleven?"),
 S("Een bestemming kiezen kost een minuut. Kijk in de app waar jouw geld heen gaat.",*card(("Kies een bestemming",72,"g"),("en kijk in de app",56,"w"),shades=True)),
 ],"Geld of een tegoedbon gekregen? Geef het een bestemming, dan weet je waar het gebleven is. Fijne kerst!","#kerst #geldtips #mijnbudgetkompas")
SPECS["uitverkoop"]=sp("2026-12-26","uitverkoop",False,None,[
 S("De uitverkoop begint.",*card(("De uitverkoop",84,"g"),("begint",72,"w"))),
 S("Slimme jij wacht een dag voor ze iets koopt.","split","Uitverkoop","wacht een dag","","A","Eerst een nachtje slapen",None),
 S("Past het in het budget? Heeft ze het echt nodig?",*card(("Past het in het budget?",56,"w"),("Heb je het echt nodig?",56,"g"))),
 S("Jij die niets doet koopt omdat het afgeprijsd is.","split","Uitverkoop","","koopt omdat het afgeprijsd is","B",None,"Het is afgeprijsd!"),
 S("Afgeprijsd is niet hetzelfde als nodig. Zo houd je grip op wat je uitgeeft.",*card(("Afgeprijsd",72,"w"),("is niet hetzelfde als nodig",56,"g"),shades=True)),
 ],"Uitverkoop? Wacht een dag en kijk of het in je budget past en of je het echt nodig hebt.","#uitverkoop #geldtips #mijnbudgetkompas")
SPECS["verlengen"]=sp("2026-12-27","verlengen",False,None,[
 S("Aan het begin van het jaar verlengt er vaak iets vanzelf.",*card(("Aan het begin van het jaar",52,"w"),("verlengt er vaak iets",64,"g"),("vanzelf",64,"g"))),
 S("Abonnementen, verzekeringen, lidmaatschappen.",*card(("Abonnementen",64,"w"),("Verzekeringen",64,"w"),("Lidmaatschappen",64,"g"))),
 S("Slimme jij zet op een rij wat er aankomt.","split","Wat verlengt er?","zet op een rij wat er aankomt","","A","Dit komt eraan",None),
 S("Jij die niets doet merkt het pas bij de afschrijving.","split","Wat verlengt er?","","merkt het pas bij de afschrijving","B",None,"Oh, dit ook nog..."),
 S("Kijk een keer per jaar wat er verlengt. Dan kun je nog bijsturen als het kan.",*card(("Eén keer per jaar kijken",60,"g"),("dan kun je bijsturen",60,"w"))),
 S("Kijk in de app wat er vast staat.",*card(("Kijk in de app",84,"g"),("wat er vast staat",60,"w"),shades=True)),
 ],"Wat verlengt er in januari vanzelf? Zet het op een rij, dan kun je bijsturen als het kan.","#vastelasten #geldtips #mijnbudgetkompas")

# Week 53: 28 dec 2026 t/m 3 jan 2027 (akkoord Nathan 14 dec 2026, onderwerpen en tekst)
SPECS["jaaroverzicht"]=sp("2026-12-28","jaaroverzicht",False,None,[
 S("Slimme jij weet waar haar geld dit jaar heen ging.","split","Jaaroverzicht","weet waar het heen ging","","A","Even terugkijken",None),
 S("Boodschappen, wonen, abonnementen.",*card(("Boodschappen",72,"w"),("Wonen",72,"w"),("Abonnementen",72,"g"))),
 S("Jij die niets doet heeft alleen een vermoeden.","split","Jaaroverzicht","","heeft alleen een vermoeden","B",None,"Ik denk dat..."),
 S("Slimme jij kiest één uitgavepost die ze in 2027 anders wil.","split","Jaaroverzicht","kiest één uitgavepost","","A","Deze ene",None),
 S("Houd je uitgaven bij in de app, dan zie je het per onderdeel.",*card(("Houd het bij in de app",72,"g"),("en zie het per onderdeel",56,"w"),shades=True)),
 ],"Waar ging jouw geld in 2026 heen? Kies één uitgavepost die je in 2027 anders wilt.","#budget #jaaroverzicht #geldtips #mijnbudgetkompas")
SPECS["oudennieuw"]=sp("2026-12-29","oudennieuw",False,None,[
 S("Slimme jij spreekt vooraf een bedrag af voor oudjaar.","split","Oud en nieuw","spreekt een bedrag af","","A","Dit is mijn bedrag",None),
 S("Hapjes, drankjes, een avondje weg.",*card(("Hapjes",72,"w"),("Drankjes",72,"w"),("Een avondje weg",72,"g"))),
 S("Jij die niets doet telt het pas na het feest op.","split","Oud en nieuw","","telt het pas later op","B",None,"Even optellen..."),
 S("Is het bedrag op, dan is het op.",*card(("Is het bedrag op,",72,"w"),("dan is het op",84,"g"))),
 S("Zo simpel mag het zijn.",*card(("Zo simpel",96,"g"),("mag het zijn",72,"w"),shades=True)),
 ],"Oud en nieuw vieren? Spreek vooraf een bedrag af met jezelf.","#oudennieuw #budget #geldtips #mijnbudgetkompas")
SPECS["zorg_laatste_dag"]=sp("2026-12-30","zorg_laatste_dag",True,"Reclame",[
 S("Twee versies van jou, nog één dag voor 31 december.",*card(("Twee versies van jou",72,"w"),("nog één dag voor",56,"w"),("31 december",110,"g"))),
 S("Slimme jij kijkt vandaag of haar zorgverzekering nog past.","split","Zorgverzekering","kijkt of het nog past","","A","Even kijken",None),
 S("Jij die niets doet houdt dezelfde verzekering, zonder te kijken.","split","Zorgverzekering","","houdt dezelfde zonder te kijken","B",None,"Laat maar zo..."),
 S("Opzeggen kan tot en met 31 december.",*card(("Opzeggen kan",72,"w"),("t/m 31 december",96,"g"))),
 S("Wie dan zelf opzegt, heeft tot 1 februari om een nieuwe af te sluiten.",*card(("Zelf opgezegd?",64,"w"),("Nieuwe afsluiten kan",56,"w"),("tot 1 februari",96,"g"),sub="Bron: Rijksoverheid, dec 2026")),
 S("Vergelijk bijvoorbeeld via onze partner Zorgkiezer.",*card(("Vergelijk bijvoorbeeld via",52,"w"),("partner Zorgkiezer",84,"g"),sub="Wat past, verschilt per persoon",shades=True)),
 ],"Morgen is de laatste dag om je zorgverzekering op te zeggen. Wie zelf opzegt, heeft tot 1 februari om een nieuwe af te sluiten (bron: Rijksoverheid, dec 2026). Vergelijk bijvoorbeeld via onze partner Zorgkiezer. Wat past, verschilt per persoon.","#zorgverzekering #overstappen #geldtips #mijnbudgetkompas")
SPECS["gelddoel"]=sp("2026-12-31","gelddoel",False,None,[
 S("Slimme jij kiest één klein doel voor 2027.","split","Gelddoel 2027","kiest één klein doel","","A","Eén doel",None),
 S("Bijvoorbeeld een potje voor een onverwachte rekening.",*card(("Bijvoorbeeld",56,"w"),("een potje voor een",64,"w"),("onverwachte rekening",72,"g"))),
 S("Ze kiest een bedrag dat bij haar past.","split","Gelddoel 2027","kiest haar eigen bedrag","","A","Dit past bij mij",None),
 S("Jij die niets doet neemt zich alleen voor om beter op te letten.","split","Gelddoel 2027","","wil alleen beter opletten","B",None,"Ik let wel op..."),
 S("Een klein, duidelijk doel is makkelijker vol te houden.",*card(("Klein en duidelijk",84,"g"),("is makkelijker vol te houden",48,"w"),shades=True)),
 ],"Wat is jouw ene gelddoel voor 2027? Houd het klein en duidelijk.","#gelddoel #sparen #geldtips #mijnbudgetkompas")
SPECS["toeslagen"]=sp("2027-01-01","toeslagen",False,None,[
 S("Slimme jij kijkt of haar geschatte inkomen nog klopt.","split","Toeslagen","checkt haar geschatte inkomen","","A","Klopt dit nog?",None),
 S("Een toeslag is een voorschot, op basis van een schatting.",*card(("Een toeslag is",64,"w"),("een voorschot",96,"g"),("op basis van een schatting",48,"w"),sub="Bron: Belastingdienst")),
 S("Jij die niets doet ziet het verschil pas later.","split","Toeslagen","","ziet het verschil pas later","B",None,"Komt wel goed..."),
 S("Dan kun je moeten terugbetalen, of juist geld tegoed hebben.",*card(("Terugbetalen",72,"w"),("of juist",56,"w"),("geld tegoed",84,"g"))),
 S("Verandert je inkomen? Geef het door via Mijn toeslagen.",*card(("Inkomen veranderd?",64,"w"),("Geef het door via",56,"w"),("Mijn toeslagen",84,"g"),shades=True)),
 ],"Krijg je toeslag? Controleer of je geschatte inkomen voor 2027 klopt en geef wijzigingen door via Mijn toeslagen (bron: Belastingdienst).","#toeslagen #zorgtoeslag #geldtips #mijnbudgetkompas")
SPECS["weekbedrag"]=sp("2027-01-02","weekbedrag",False,EX,[
 S("Slimme jij verdeelt januari in weken.","split","Januari","verdeelt het in weken","","A","Per week bekijken",None),
 S("Eerst haalt ze de vaste lasten eraf.",*card(("Eerst",72,"w"),("de vaste lasten eraf",72,"g"))),
 S("Stel dat er 400 euro overblijft voor de hele maand.",*card(("400 euro over",96,"g"),("voor de hele maand",56,"w"),sub="Voorbeeld")),
 S("Dat is ongeveer 90 euro per week.",*card(("≈ 90 euro",110,"g"),("per week",72,"w"),sub="Voorbeeld: 400 euro over 31 dagen")),
 S("Jij die niets doet kijkt alleen naar het saldo.","split","Januari","","kijkt alleen naar het saldo","B",None,"Er staat nog wat..."),
 ],"Maak januari overzichtelijk met een bedrag per week. Voorbeeld: 400 euro over is ongeveer 90 euro per week.","#januari #budget #geldtips #mijnbudgetkompas")
SPECS["afschrijvingen"]=sp("2027-01-03","afschrijvingen",False,None,[
 S("Slimme jij loopt de eerste afschrijvingen van het jaar na.","split","Afschrijvingen","loopt ze even na","","A","Eens kijken",None),
 S("Klopt het bedrag? Weet ze nog waar het voor is?",*card(("Klopt het bedrag?",72,"w"),("Waar is het voor?",72,"g"))),
 S("Premies en abonnementen kunnen in januari anders zijn.",*card(("Premies en abonnementen",52,"w"),("kunnen in januari",56,"w"),("anders zijn",96,"g"))),
 S("Jij die niets doet kijkt er niet naar.","split","Afschrijvingen","","kijkt er niet naar","B",None,"Gaat vanzelf..."),
 S("Kijk in de app wat er vast staat.",*card(("Kijk in de app",84,"g"),("wat er vast staat",60,"w"),shades=True)),
 ],"Nieuwe maand, nieuwe bedragen? Loop je eerste afschrijvingen van 2027 even na.","#vastelasten #budget #geldtips #mijnbudgetkompas")
