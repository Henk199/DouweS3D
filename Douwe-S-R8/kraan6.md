# Douwe-S R6 — aanvulling op kraan4 en luiken4

`17_Kraandetails`: losse mesh-randen in scheepsmm, geen nieuwe solids.
De details zijn te beoordelen in zijaanzicht met zichtbare randen, voor
de inwendige luiksnede met doorzicht. Geen fabricage- of vrijloopmodel.

## Kraan in parkeerstand

`ga.data()` SC4458-100-05, X/Z als kraan4, afgerond op 0,1 mm vóór
dezelfde wielcontactcorrectie (+115,2 mm). De handles staan per object
in de bronvermelding. Dezelfde projectie op beide spoorharten Y ±6010
is een weergavekeuze: geen bewijs dat er twee bedieningsplaatsen zijn.
De GA levert geen betrouwbare Y voor ladder, bordes, reling of takels.

- Lange ladder X 15777,8–16140,7, inclusief onderbroken sport bij
  Z 10503,7 en de bovenste lijnen 49177–79. Korte ladder X
  16570,4–16881,5 met drie sporten. Geen regelmatige steek opgelegd.
- Bordes Z 10570,4–10637,0, hekwerk met afgeronde hoek en ringcontour.
  Bovenhek inclusief beide tussenregels, middenstijl en dubbele bovenrand
  tot Z 14488,9. Alle genoemde Z vóór contactcorrectie.
- Kopbalkverdeling, binnenligger, eindstukken, ringlijnen, schuine
  schoren, middenoog en naafcontouren. Open lijnstukken blijven open.
  Geen hartlijnen, kennelijke verbindingsstrepen tussen losse symbolen
  of nieuwe loopbalken, wielen, rails en dwarsverbindingen. Overlap van
  detailranden is verwijderd. De onverschoven CL-referenties uit R5
  blijven in hun eigen collectie.

## Luiken

`bron4.lines`, na 270° rotatie. Alle drie objecten volgen via `Luik_XX_`
de stand uit `luiken4.layout()`. CL is uitsluitend het projectievlak.

- PD-0020778.001 C: bij 07 en 01 alleen de bovenlip en binnenbocht
  van de uitstekende goot uit het open stapelbeeld, teruggerekend met
  de eigen X/Z-verplaatsing. De buitenbochten bestaan al als vaste
  open referenties in R5. Geen extrapolatie naar andere stapellagen.
- PD-0024481.001: alleen 05, snede 2-2 met beide goten, diagonalen,
  binnenprofielen en plaatranden. Selectie u 294,238–1030,087 en
  v 2180–2240,121, lijngewicht 0,96 als filter, geen plaatdikte.
  X op midden van u 317,290 en 1007,034 met steek 986 tussen
  606,246 en 717,369. Z op onderrand v 2239,520 en schouder
  2195,720 (460 − 80). Lokale afwijkingen van enkele mm t.o.v. de
  bruto kap blijven zichtbaar. Geen herhaling van de webvlakken.

Beide Rodenstaal-bladen zijn **In progress**. Geen doorlopende goot,
afdichting, aandrijving, hekdiameter of bordesdiepte afgeleid uit een
zijbeeld. Voor dwarsmaten blijft een leveranciersplan nodig.
