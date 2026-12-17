# Douwe-S R6 — gangboord en baktrap

Scheeps-mm vanaf AP, CL (+BB), BL. Groep `18_Gangboorddetails` bevat
open projecties, geen constructie- of loopvlakmaten. SC4458-100-05 GA
volgens `ga.data()` en registratie in `trappen.md`. SC4458-220-01
Mooring arrangement na 270°: CL v604,41, schaal 13400/177,18 mm/pt.
Geen globale X-schaal over de bladbreuk. SC4458-110-02 FINAL volgens
`dekken.py`. Handles en lokaal gebruikte aanzichten per object.

## Koppeling
De gangboordbovenregel krijgt het zijbeeld tussen 49D9F en 49DA0 waar
beide lijnen bestaan, op het hart van de horizontale R4-strook. De twee
vlakken kruisen elkaar; geen aanname over doorsnede, stijlen of uiteinden.

Mooring toont in beide plannen per zijde **twee** langsymbolen, niet één
lange vlucht zoals 53C0E–21 in de GA. Onder u916,799–931,439, boven
u954,539–969,179. Onder beginnen de vier volle binnenlijnen op u919,859,
922,319, 924,779, 927,239, exact bij de vier horizontale profielsegmenten.
Boven u957,599, 960,059, 962,519, 964,919 tegenover profiel u957,539,
959,879, 962,219, 964,559 (verschil tot 27 mm). Vijfde lijn per symbool
valt bij de uittrede, geen vijfde losse trede. GA 49DC8–5 en 49DB0–49DAD
leveren X, Z en geprojecteerde lengte. Boven leveren de eerste vier
GA-planlijnen X80319/80511/80689/80882 een vergelijkbare afwijking van
0/22/15/30 mm. Resterende GA-lijnen niet doorgezet door het bakbordes.
Onder Y uit mooring BB v524,28–518,58, SB 684,48–690,24; boven uit GA.
Gedeeld langsprofiel voor de afzonderlijke BB/SB-plannen.

Leuningcontouren op binnenrand van de symbolen, geen bevestigde
montagezijde. Onderbrekingen in de tussenleuning zijn tekenstreepjes,
geen bewezen openingen. Geen tweede leuning, trapboom of dikte afgeleid.

## Aansluitingen en conflicten
- Voet 49DCC op Z7793 tegenover lokaal hoofddek circa 7804–7818.
  Onderste vier treden per zijde liggen binnen `Kop_Oploop`; tot de
  nominale luikkaprand |Y|5750 blijft in plan circa 306 mm of meer.
  Geen bewegingscontrole van luiken, beslag of kraan.
- Tussenpeil Z8889 (49DC9, 49DB5–A, 49DB3) wel zichtbaar, breedte
  niet bewezen. R5 versmalt daar plaatselijk tot circa |Y|6266 bij
  X80341. Geen bordes tussen de vluchten ingevuld.
- Alle vier bovenste tredeprojecties per zijde **snijden de R5-oploop**.
  Volledige rechthoeken alleen als bronlijnen. Groepsvlakken eindigen op
  de berekende driehoeksneden, circa |Y|6292–6375 tegen plan 6489/6496.
  Dit is geen voorstel om treden af te korten. Snijpunten zijn vastgelegd
  voor `kop5.py` en het R5-grid; na elke rompwijziging opnieuw bepalen.
- 110-02 2/2: u1171,08–1183,08, v741,42–752,52 en 942,72–953,76
  geven zijuitbouwen X81243–82000, |Y| circa 6000–6700. GA 49DA1/2
  X81185–81948, Z9956–9963; vergelijk bakpeil circa 9970. De uitbouwen
  liggen buiten het R5-bakdek achter FR119 en kruisen de oploop.
  Alleen planreferenties, geen sluitvlak. Golfbreker eindigt bij
  |Y|5844/5852. Geen bewezen vrije doorgang. Dwarssymbolen 53AA0/1
  blijven los: geen koppeling aan dit profiel of de BB-deur.

Venv-mock zonder Blender: 36 groepsobjecten, 50 vierhoeken en 12
bronlijnen. Eindige punten, niet-nul vlakken, opwaartse treden en
tredehoekpunten tegen beide R5-oplopen gecontroleerd. Geen volledige
botsingscontrole of vrijgave voor bouw.
