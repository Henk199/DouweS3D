# R4 — beslag, open werkvlakken

Bronnen: `Bron_R4/AI/SC4458-210-01 Anchor arrangement Model (1).pdf`
en `SC4458-220-01 Mooring arrangement Model (3).pdf`, eerste blad,
`bron4` index 3 en 4, rotatie 270°. Aflezingen in PDF-punten (u rechts,
v omlaag), niet van de verkleinde previews. Model mm vanaf AP, +Y BB.
Maattekst gaat vóór grafische aflezing. De profielen zijn benaderingen,
geen fabricagematen. Onderkanten volgen de opgegeven dekfuncties; hoogten
vanaf lokaal dek in hart, zonder plaatdikte of fundatiecorrectie.

**Integratie:** laat alle vier `Bak_bolder_*` van R3 vervallen bij gebruik
van deze module; de oude GA-selectie is geen extra paar. Roep `build`
eenmaal aan met de twee dekfuncties. Geen wijzigingen aan het bouwscript.

## 220-01

Plan: CL v=604,38; FR0 u=135,659, FR5 175,319; FR119 u=979,079,
FR126 1034,639. Circa 0,01322 punt/mm. Spanten 600 tot FR9, 700 tot
FR115 en daarna 600; FR119 X=82000. Wegens onderbreking blad altijd lokaal
rekenen. Afwikkelingen circa 0,02645 punt/mm (750 ↔ 19,8; Ø450 ↔ 11,9).

- Pos. 1 negen dubbele bolders Ø323,9 en pos. 2 twee Ø355,6. E6 hartlijnen
  u=1068,479/1080,119; FR122 v=552,36/563,94. E3 hart uit midden van
  rechte voetranden rond (1018,77;535,56), F3 (145,95;531,12); hoeken
  66°/74° t.o.v. dwarsscheeps. Hoogten uit E6 19,08, E3 23,34, F3/G3
  20,34 punten. Overdracht E6 naar FR122 en F3 naar FR17 op type,
  niet afzonderlijk bevestigd. FR17 v=524,40; G3 op CL. BB/SB gespiegeld.
  Pos. 14 vier plansymbolen maar lijst twee: alleen projectielijnen.
- B450 pos. 5–8: E2 v≈572,04, F2/F5 FR0−55, F6 FR−2+330. Voetbreedten
  E2/F2/F5/F6 grafisch 23,88/20,28/22,74/21,54 punten. H volgens lijst;
  rol naar gemeenschappelijk E2-profiel rond u=733,65, onderrand v=782,28,
  hals u=739,6, rand 741,96. Totale 316 inclusief bovenstuk, alleen mantel.
- F1 pos. 10/11 as v=577,74, maat 2020; kop uit plan u=137,999–141,479.
  Kluismerken zijn globale planposities (o.a. E5 FR128+200, E7 v=574,98);
  hartniveau 400 uit afwikkelingen, geen scheepshuiddoorsnijding.

## 210-01

CL v=760,98, kettinghart 719,10 op 1350 → 0,03102 punt/mm. As u=179,579
FR124+30, hoogte 750 uit STB. Kop en middentrommel via omwenteling van
planlijnen (hals u=172,619/186,599; trommel 173,279/185,879), gecontroleerd
tegen E1 Ø450 op 220. Hartverbinding naar FR127+100 is alleen projectiehulp.
Geen ketting, remmen, aandrijving, ankers of onderdekse delen gereconstrueerd.

Mock met `.venv\Scripts\python -B`: 37 meshes, 4272 quads, 18 lijnen;
unieke namen, eindige coördinaten en niet-nulle eerste driehoek per quad.
Geen Blender- of aanvaringscontrole.
