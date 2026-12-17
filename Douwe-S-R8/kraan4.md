# Douwe-S — luikenkraan, werkmodel

Scheepsmm vanaf AP, CL en BL; BB positief. De zichtbare groep bevat open
projectievlakken en losse mesh-randen, geen gesloten machine. Geen luiken
of luikhoofden. Maten uit lijnwerk zijn geen fabricagematen.

## Bronkoppeling

- SC4458-100-05: `ga.data()`, verschuiving (+116.19671, −195.21916)
  maal 5400/12.06228; voor het plan Y relatief aan 4B79A. Het plan
  toont in de parkeerzone de baan, niet de volledige kraan. Ook het
  vooraanzicht bij 4AAD9 toont geen identificeerbare kraandoorsnede.
  Daarom geen extrusie van het zijbeeld 490BD–49175.
- SC4458-110-01 NORMAL FRAME: spiegeling, 6010 uit hart, dus spoor
  12020; bovenvlak onder de baan 9300, bovenplaat 440×30. Het zware
  symbool boven de baan is niet als raildoorsnede geïnterpreteerd.
- GA 4E235/4E25C, 4E37C/D en sluitlijnen 4E415/423 bepalen de
  X-grenzen 13666,7–79703,7. De stroken liggen in GA iets binnen
  de nominale spoorharten; de bemate 6010 gaat voor. Niet de iets
  kortere buitenrand 4E234/258 gebruiken.
- `bron4.lines(1)`, Hatchcovers Rodenstaal, hoofdlijnen, pagina 270°
  gedraaid: planstroken u=237,841–2719,440; FR27 u=400,215 bij X=18000,
  FR20 u=216,115, spantafstand 700. Dit geeft circa X=13678–79727,
  een onafhankelijke controle. De twee pijlen van 60 kN bij
  u=240,243 en 341,760 geven circa 2702 mm tussenruimte, **niet**
  de GA-wielbasis. Geen belastingen omgezet naar geometrie.
- Dwarsdetail linksonder (1:10) toont een T op de buitenrand.
  Interpretatie als baan; lokale kalibratie op 30 mm plaat tussen
  v=2068,520 en 2077,041. Kop u=575,281–589,437, v=2051,601–2060,120.
  Daarmee circa 50 breed en totaal 59,6 hoog. Alleen loopvlak en
  middenvlakken; geen aangenomen lijfbreedte. De identificatie en
  loophoogte moeten nog door de leverancier bevestigd worden.

## Parkeerstand en onzekerheden

SC4458-220-01 en 240-01A (`bron4` indices 4 en 5) tonen beide hetzelfde
zijbeeld met twee wielen, twee staanders en bovenregel. Op 220-01
liggen de wielassen bij u=335,879 en 381,719. Dit zijn geen onafhankelijke
dieptematen. GA 49119/21/22/1A bepaalt X=15148,2 en 18614,8,
wielbasis 3466,6. Straal 222,3 volgt uit as en laagste punt 49117;
achterwiel gelijk genomen volgens 220-01. Alleen cirkelranden.

GA-wielonderkant 9244,4 valt zelfs beneden 9300. Voor contact is de
gehele zichtbare kraan als één geheel +115,2 mm verplaatst, zonder
schaling. Onverschoven ladder-, platform- en relinglijnen staan alleen
als bronreferentie op CL. Loopbalken en staanders zijn vereenvoudigde
zijcontouren op de twee spoorharten, onderlinge symmetrie aangenomen.
De twee dwarsverbindingen zijn uitsluitend schematische hartlijnen
tussen overeenkomstige staanderkoppen; exacte liggerindeling onbekend.
Geen aandrijving, hijsmiddel, aanslagen, geleiding of bevestigingen.

Nog nodig: de orderspecifieke **hatch cover gantry crane GA** met
bovenaanzicht en eindaanzicht, wielstel- en raildoorsnede inclusief
loopvlak boven BL, parkeermaat vanaf spant, baanbeëindiging en de
goedgekeurde wielbasis. Vooral het verschil met de lastpijlen en de
verticale passing eerst oplossen vóór gebruik voor vrije ruimte.
