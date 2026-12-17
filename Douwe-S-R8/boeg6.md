# R6 — boegdetails, groep 16_Boegdetails

`boeg6.build(mesh, surface, line, group, ref, main_z, bak_z)` eenmaal naast
`beslag4`, `mast4` en `kop5` aanroepen. Geen wijziging in de bouwvolgorde
of bestaande objecten. AP/CL/BL in mm, +Y BB. Alleen open werkvlakken en
lijnwerk. 1:1 is de modelschaal, geen garantie op fabricagenauwkeurigheid.

## SC4458-210-01 (bron4, 3)

Blad 1, rotatie 270°, PDF-punten naar rechts en omlaag. In plan en aanzicht
0,03102 punt/mm zoals in beslag4 (41,88 punten voor 1350). BB en SB volgens
het dubbele plan; één STB-profiel en één snede toegepast op beide zijden.

- Kluis: plan u=237,599, v=712,86 t.o.v. CL 760,98; FR127+100, Y=1550.
  De snede A-A loopt in plan van (233,279;721,80) naar (246,839;693,84).
  De afstand vanaf CL in de snede is dus niet rechtstreeks Y. Het dekhart
  (664,379;254,16) is op lokaal bakdek geregistreerd. Helling uit de
  buitenlijn (656,999;254,16)–(680,759;308,16). De andere rand eindigt op
  (698,039;313,80). De schuine eindlijn is als vlak doorgetrokken, niet
  als huidvorm. Buitendiameter circa 430: snede D, circa 66,7 punten bij
  vijfmaal de planschaal; ook 14,76 punten horizontaal in A-A na correctie
  voor de helling. Geen binnendiameter, huid- of dekuitsnijding.
- Anker: twee schachtlijnen en een asfragment in A-A, eindpunt bij
  (703,619;343,26). STB (254,579;382,26) ondersteunt de voorwaartse
  verplaatsing van circa 550 mm vanaf het kluishart. De foto recht van
  voren bevestigt twee openingen, geen diepte. Geen volumetrische vloeien,
  ankerzak of herhaling van het GA-zijprofiel op CL.
- Ketting: plan v=719,10, STB-as (179,399;271,50). Alleen de rechte
  getekende fragmenten boven dek en de lijn naar de bak. Geen koppeling
  over ontbrekende stukken, schakels of werkend mechaniek. De bestaande
  rechte referentielijn van beslag4 is geen ketting.
- Kettingbakken: FR123–125, B-B 93 punten bij 1:20, hart 104,67 punten
  naast CL, dus circa 1200 vierkant bij Y=±1350. STB bovenste bodemlijn
  v=436,38 t.o.v. 294,78. Bruto wanden; de openingen van de bestaande
  dekken zijn niet aangepast. Geen netto inhoud of waterdicht model.
- Trommelflenzen: u=162,659–196,559 met v=688,74/689,10 en
  705,36/705,78. Binnenrand begrensd op de bestaande trommelstraal.
  Dunne randen grafisch afgelezen, geen plaatbestek. De kop, trommel
  en lieras zijn niet opnieuw opgebouwd.

## Overige bronnen en grenzen

- SC4458-220-01 (bron4, 4): zes paar rechte voetranden bij FR122, E3
  en E6 op dek. Registratie FR119=979,079, CL=604,38, 0,01322 punt/mm.
  Geen afsluitbogen, dikte of extra bolders.
- SC4458-240-01A (bron4, 5) en GA `ga.py`: voormast op bestaande as
  X=82948, Y=0. Planboog 4BB3F, profiel 53944/45 en 5392C/D van
  X=82822 tot 83067, dus circa Ø245 tot Z=15867. Z=9970 uit profiel.
  Geen extrapolatie van de ronde snede naar de brede voetconstructie
  of bovenste segmenten. Lampen en steunen blijven in mast4.
- `foto.jpg` en `foto5.jpg` tonen de twee ventilatiekoppen, mast en
  dwarswand. GA 49326/49361–64 toont het klepsymbool alleen in profiel;
  4A8D2 en 4A994 begrenzen de kast, niet het klepblad. Geen bevestigde
  bordescontour met peil. Daarom geen tweede kast, klep, bordes of trap.

Mock met `.venv\Scripts\python -B` en testzeeg: 19 unieke objecten,
968 quads en 26 losse lijnsegmenten. Eindige punten, niet-nulle driehoeken
en lijnlengten gecontroleerd. Geen bouwrun of snijcontrole tegen de romp.
