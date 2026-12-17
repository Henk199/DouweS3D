import {build} from 'esbuild';
import {readFileSync,writeFileSync} from 'node:fs';
const dir=new URL('../Douwe-S-R8/',import.meta.url);
const name='Douwe-S-R8-FR105';
const glb=readFileSync(new URL(name+'.glb',dir)).toString('base64');
const license=readFileSync(new URL('node_modules/three/LICENSE',import.meta.url),'utf8');
const js=await build({bundle:true,write:false,minify:true,stdin:{resolveDir:import.meta.dirname,contents:`
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const canvas=document.querySelector('canvas'),msg=document.querySelector('#msg');
function error(e){msg.hidden=false;msg.textContent='3D-weergave niet beschikbaar. Open dit bestand in Edge of Chrome met grafische versnelling ingeschakeld.';console.error(e)}
async function start(){
 const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true});
 renderer.setPixelRatio(Math.min(devicePixelRatio,2));
 const scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,.1,1000);
 const controls=new OrbitControls(camera,canvas);
 controls.zoomToCursor=true;controls.minZoom=.1;controls.maxZoom=120;
 const bytes=Uint8Array.from(atob(document.getElementById('model').textContent),c=>c.charCodeAt(0));
 const {scene:ship}=await new GLTFLoader().parseAsync(bytes.buffer,'');
 scene.add(ship,new T.HemisphereLight(0xffffff,0xbacbdc,1.65));
 const sun=new T.DirectionalLight(0xfff9ec,2.05);sun.position.set(4,9,6);scene.add(sun);
 const parts=[];
 ship.traverse(o=>{
  if(!o.isMesh&&!o.isLine)return;
  parts.push(o);
  if(o.isLine){
   o.material=new T.LineBasicMaterial({color:o.name.includes('Sjor')?0xdd6600:0x273c48});
  }else{
   o.material.side=T.DoubleSide;o.material.metalness=0;o.material.roughness=.84;
   o.material.polygonOffset=true;o.material.polygonOffsetFactor=1;o.material.polygonOffsetUnits=1;
  }
 });
 ship.updateMatrixWorld(true);
 function draw(){renderer.render(scene,camera)}
 const dirs={vrij:[.72,.58,1],zij:[0,0,1],boven:[0,1,0],voor:[1,0,0],achter:[-1,0,0],kop:[-1,.54,.56],vent:[1,.38,.72],opbouw:[-1,.48,1.12],hek:[-1,.66,-.64]};
 let mode='vrij';
 function view(key){
  mode=key;
  const bounds=new T.Box3();
  const focus=key==='opbouw'?/^(Schoorsteen_|Uitlaat_|Casing_|Stuurhuis_|Bootdek_|Kompasdek_|Hek_Dwars)/:key==='hek'?/^(Casing_|Hek_Dwars|Achterlier_|Hulpboot_|Schoorsteen_)/:key==='kop'?/^(Golfbreker_|Vent_voor_|Bakdek_)/:key==='vent'?/^Vent_achter_/:null;
  if(focus&&hold.checked){hold.checked=false;visibility()}
  const framed=parts.filter(o=>o.visible&&(!focus||focus.test(o.name)));
  framed.forEach(o=>bounds.expandByObject(o));
  const center=bounds.getCenter(new T.Vector3());
  controls.target.copy(center);
  camera.up.set(0,1,0);
  camera.position.copy(center).addScaledVector(new T.Vector3(...dirs[key]).normalize(),200);
  camera.lookAt(center);controls.update();camera.updateMatrixWorld();
  let w=0,h=0;
  const point=new T.Vector3();
  for(const m of framed){
   const pos=m.geometry.attributes.position;
   for(let i=0;i<pos.count;i++){
    point.fromBufferAttribute(pos,i).applyMatrix4(m.matrixWorld).applyMatrix4(camera.matrixWorldInverse);
    w=Math.max(w,Math.abs(point.x));h=Math.max(h,Math.abs(point.y));
   }
  }
  camera.zoom=.89*Math.min(camera.right/w,camera.top/h);
  camera.updateProjectionMatrix();draw();
 }
 function resize(){
  const w=canvas.clientWidth,h=canvas.clientHeight;
  renderer.setSize(w,h,false);
  camera.right=50*w/h;camera.left=-camera.right;camera.top=50;camera.bottom=-50;
  camera.updateProjectionMatrix();view(mode)
 }
 controls.addEventListener('change',draw);
 for(const b of document.querySelectorAll('[data-view]'))b.onclick=()=>view(b.dataset.view);
 const hold=document.querySelector('#ruim'),open=document.querySelector('#luiken');
 function visibility(){
   parts.forEach(o=>{
     const move=o.userData.stapel_m;
     o.visible=hold.checked?o.name.startsWith('FR105_'):!move||open.value!=='hide';
     if(move)o.position.set(...(open.value==='open'?[move[0],move[2],-move[1]]:[0,0,0]));
   });
   ship.updateMatrixWorld(true);
   open.disabled=hold.checked;
 }
 open.onchange=()=>{visibility();draw()};
 hold.onchange=e=>{
   visibility();view(e.target.checked?'boven':'vrij');
 };
 window.addEventListener('resize',resize);visibility();resize();msg.hidden=true;
}
start().catch(error);
`}});
writeFileSync(new URL(name+'.html',dir),`<!doctype html>
<html lang="nl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Douwe-S · R8 · Spant 105</title>
<style>
*{box-sizing:border-box}body{margin:0;font:15px 'Segoe UI',sans-serif;color:#19374b;background:#edf3f6;display:flex;flex-direction:column;height:100dvh}
header,nav,footer,label{display:flex;align-items:center;flex-wrap:wrap;gap:10px}
header,footer{padding:16px 3%;justify-content:space-between;background:white;border-bottom:1px solid #d7e1e8}
h1{font-size:23px;margin:0;letter-spacing:-.6px}small{color:#506b7b;font-size:14px}
nav{gap:5px}button,label{border-radius:7px;font:inherit;padding:8px 12px;cursor:pointer;background:#f0f5f7;border:1px solid transparent;color:inherit}
button:hover,label:hover{border-color:#7098aa}button:first-child{background:#195772;color:white}
input{accent-color:#195772;margin:0}main{position:relative;flex:1;min-height:0;background:radial-gradient(#fff,#e1ebf0)}
select{font:inherit;color:#195772;font-weight:600;background:transparent;border:0;cursor:pointer}
canvas{width:100%;height:100%;display:block;touch-action:none}#msg{position:absolute;inset:35% 10% auto;text-align:center}
footer{border-top:1px solid #d7e1e8;font-size:14px;color:#496679}strong{color:#955014}
@media(max-width:700px){header,footer{padding:10px}button,label{padding:6px 8px;font-size:13px}}
</style>
<header><div><h1>Douwe-S</h1><small>R8 &nbsp; / &nbsp; Spant 105 &nbsp; / &nbsp; Werkmodel 1:1</small></div>
<nav><button data-view="vrij">3D herstellen</button><button data-view="zij">Stuurboord</button><button data-view="boven">Boven</button><button data-view="voor">Voor</button><button data-view="achter">Achter</button>
<button data-view="opbouw">Accommodatie</button><button data-view="hek">Achterdek</button><button data-view="kop">Kop</button><button data-view="vent">Ventilatie achter</button>
<label>Luiken<select id="luiken"><option value="closed">Dicht</option><option value="open">Open · gestapeld</option><option value="hide">Verbergen</option></select></label>
<label><input id="ruim" type="checkbox">Alleen ruim</label></nav></header>
<main><canvas aria-label="Driedimensionaal model Douwe-S"></canvas><p id="msg">Model laden…</p></main>
<footer><span>Slepen: draaien &nbsp; · &nbsp; Scrollen: zoomen &nbsp; · &nbsp; Rechtermuisknop: verschuiven</span><strong>Tussenstand · Schip nog niet compleet</strong></footer>
<!-- ${license} -->
<script type="application/octet-stream" id="model">${glb}</script>
<script>${js.outputFiles[0].text.replaceAll('</script','<\\/script')}</script></html>`);
