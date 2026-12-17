# Douwe-S R4 — gangboorden en relingen

`reling4.build(mesh,surface,line,group,ref,main_z,bak_z)` in scheeps-mm,
X vanaf AP naar voor, Y positief BB, Z boven BL. `08_Relingen` bevat
open stroken waar twee contouren zijn getekend en losse kanten voor
enkelvoudige lijnen. `As_` en `Binnenrand_` zijn aparte `line`-referenties.
De kanten zijn geen renderbare buizen en verdwijnen bij export naar
een formaat dat alleen vlakken ondersteunt. Geen doorsnede, wanddikte,
lasdetails, fabrieksmaten of belastbaarheid afleiden. Niet vrijgegeven.

## Hoofddek

- SC4458-100-05 GA DWG via `ga.data()`; factor 5400/12,06228, AP
  u=-116,19671, BL v=195,21916, CL v=170,66438; vooraanzicht CL
  u=112,92054. Lijnstap vaak 7,4 mm. Handles per object. Waarden in
  de code afgerond of gemiddeld tussen twee lijnen, geen maattekst.
- SC4458-220-01 Mooring arrangement, `bron4.lines(4)` na 270°.
  Horizontale bladonderbreking: **geen** doorgaande X-schaal. Lokale
  controle: planranden v=515,82 en 693,00 over 13400, dus 13,22 pt/m.
  Bovenregel BB v=516,30/516,96, SB 691,86/692,52; circa 50 breed.
  Profiel boven v=357,96/358,62, tussen 363,24 en 367,86, dek 371,16.
  Dus vanaf dek circa 998/948, 599 en 250 mm. X-begin boven profiel
  u=401,219, plan 401,339, einde beide 891,599. Dit ondersteunt de
  GA-koppeling 49D9D–A0 met 4A751–6. Niet onafhankelijk bemaat.
- GA bovenregel X 20081,5–75333,4, breedte circa 52, hoogteverschil
  44,5; alleen horizontale middenstrook op Z 8762,95. Ondercontour
  X 20303,7–75200 korter door schuine aansluiting. Tussenregels
  op hetzelfde Y geprojecteerd, ieder met eigen uiteinden. De 200 brede
  verticalen lopen ook bóven de regel door tot 9141; niet als scepters
  geïnterpreteerd. Geen standaardsteek of invulling van arceringen.
- Verschansingsranden: zichtbare bovenlijnen uit profiel gekoppeld aan
  binnen- en buitenkant in plan. Achter onderbreking 10496–11496
  behouden. Voorste oploop over onderbroken buitenlijn 4A2C7–D4;
  geen gaten uit streeplijnen afgeleid. De GA en de bruto verschansing
  uit 100-06A lopen plaatselijk uiteen, vooral rond de aflopende rand
  en bij de bak. Niet naar `main_z` of `bak_z` verplaatst: het betreft
  absolute profielhoogten, geen dekliggende delen. Overlap mogelijk.
- 220-01 NON-SLIP DECK SURFACE noemt Ø10 h=5 steek 100 rond
  meeruitrusting en in werkzones, geen begrensde gangboordstrook.
  Geen willekeurig patroon toegevoegd.

## Opbouw

XY-hulpbron SC4458-110-02 blad 2 volgens `bouw.py`: FR9 u=586,319 /
821,219 / 1001,939; 11,1 pt per 700; CL 847,605; 118,86 pt per
7500. Stijlvoeten op 11000/13700 i.p.v. GA 11052/13748. Bovenpeilen
uit GA. Randen dienen als projectievlakken, niet als bewezen montageas.

- Bootdek: FR14 bij X 8900. SB kettingsymbool tot X 7326 gereduceerd
  tot drie lijnen, verspringing bij 3796 open. Onduidelijke dwarsdelen
  en BB-langsprofiel niet gespiegeld.
- Brug: front op X 12444,5 uit hoekstijl, niet op afwijkende uiterste
  dekplanlijn X circa 12733. Schuine SB-overgang lineair naar GA-hoek;
  vleugel vooraan slechts van |Y| 5650 tot 6548. Onderregels niet
  doorgetrokken achter uitrusting. Kompasdek alleen SB langs schuine
  planrand; voeten eindigen op getekende lijst, niet op dek 16500.
  Frontaanzicht combineert meerdere X-vlakken; daar geen koppeling.
- 240-01A (5) is lichtopstelling met vereenvoudigde contouren,
  300-01 (8) interieur, 245-01 (6) sjorpunten in ruim op 5600 uit CL.
  Geen aanvullende buitenrelingmaten hieraan ontleend.

Venv-mock: 68 groepsobjecten, 68 bronlijnen, 36 vierhoeken en 38
losse kanten. Unieke namen, eindige meshpunten, positieve kantlengten
en niet-nul kruisproducten getest. Geen Blender- of aanvaringscontrole.
