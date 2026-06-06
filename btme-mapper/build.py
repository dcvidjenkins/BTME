# -*- coding: utf-8 -*-
import json

BOOK = [
 ("Mt. Rainier","peak",46.8523,-121.7603),("Mt. Hood","peak",45.3736,-121.6960),
 ("Mt. Shasta","peak",41.4092,-122.1949),("Boundary Pk","peak",37.8468,-118.3510),
 ("Borah Pk","peak",44.1371,-113.7803),("Granite Pk","peak",45.1633,-109.8080),
 ("Gannett Pk","peak",43.1844,-109.6540),("Kings Pk","peak",40.7764,-110.3728),
 ("Humphreys Pk","peak",35.3467,-111.6785),("Mt. Elbert","peak",39.1178,-106.4452),
 ("Wheeler Pk","peak",36.5569,-105.4168),("Guadalupe Pk","peak",31.8912,-104.8605),
 ("Mt. Denali","peak",63.0692,-151.0070),("Mt. Marcus Baker","peak",61.4378,-147.7506),
 ("Redoubt Volcano","peak",60.4852,-152.7431),("Mt. Chamberlin","peak",69.2772,-144.9089),
 ("Mt. Tozi","peak",65.6869,-150.9478),("Mt. Oyukak","peak",67.5639,-155.5003),
 ("Mt. Crooked","peak",60.1458,-159.6072),("Mt. Osborn","peak",64.9931,-165.3292),
 ("Mt. Siniktanneyenak","peak",68.3325,-158.4794),
 ("Olympic NP","park",47.8021,-123.6044),("North Cascades NP","park",48.7718,-121.2985),
 ("Glacier NP","park",48.7561,-113.7797),("Waterton Lakes NP","park",49.0833,-113.9167),
 ("Columbia River Gorge NSA","park",45.7087,-121.7525),("Crater Lake NP","park",42.9295,-122.1279),
 ("Redwood NP","park",41.4017,-124.0417),("Hell's Canyon NRA","park",45.5158,-116.7567),
 ("Sawtooth NRA","park",43.5534,-114.7164),("Bob Marshall Wilderness","park",47.3495,-113.0796),
 ("Grand Teton NP","park",43.7904,-110.6818),("Yellowstone NP","park",44.5979,-110.5612),
 ("Devils Tower NM","park",44.5902,-104.7146),("Sinks Canyon SP","park",42.7470,-108.8132),
 ("Craters of the Moon NM","park",43.1718,-113.4821),("Great Basin NP","park",38.9399,-114.2550),
 ("Yosemite NP","park",37.8651,-119.5383),("Red Rock Canyon NCA","park",36.1944,-115.4383),
 ("Joshua Tree NP","park",33.8734,-115.9010),("Valley of Fire SP","park",36.4757,-114.5384),
 ("Zion NP","park",37.2982,-113.0263),("Bryce Canyon NP","park",37.5930,-112.1871),
 ("Arches NP","park",38.7328,-109.5746),("Mesa Verde NP","park",37.2309,-108.4618),
 ("Grand Canyon NP","park",36.2679,-112.3535),("Antelope Canyon","park",36.8619,-111.3743),
 ("Monument Valley","park",36.9385,-110.0916),("Saguaro NP","park",32.1831,-110.6127),
 ("Rocky Mountain NP","park",40.3428,-105.6836),("Garden of the Gods","park",38.8718,-104.8862),
 ("Great Sand Dunes NP","park",37.7658,-105.6236),("Heron Lake SP","park",36.6917,-106.6574),
 ("Bandelier NM","park",35.7876,-106.3301),("White Sands NP","park",32.7872,-106.3257),
 ("Carlsbad Caverns NP","park",32.1370,-104.5438),("Big Bend NP","park",29.2498,-103.2502),
 ("Denali NP","park",63.2828,-150.7894),("Wrangell-St. Elias NP","park",60.9234,-142.7339),
 ("Glacier Bay NP","park",58.6658,-136.9002),("Kenai Fjords NP","park",59.8487,-150.1879),
 ("Redmond","city",47.6740,-122.1215),("Olympia \u2605","city",47.0452,-122.8954),
 ("Boise \u2605","city",43.6150,-116.2023),("Helena \u2605","city",46.5891,-112.0391),
 ("Polaris","city",45.3701,-113.1190),("Dillon","city",45.2166,-112.6389),
 ("Cody","city",44.5263,-109.0565),("Cheyenne \u2605","city",41.1347,-104.8212),
 ("Sacramento \u2605","city",38.5781,-121.4944),("Carson City \u2605","city",39.1638,-119.7674),
 ("Big Sur","city",36.2704,-121.8081),("Salt Lake City \u2605","city",40.7606,-111.8881),
 ("Denver \u2605","city",39.7392,-104.9903),("Phoenix \u2605","city",33.4483,-112.0725),
 ("Tucson","city",32.2540,-110.9742),("Lukeville","city",31.8826,-112.8157),
 ("Santa Fe \u2605","city",35.6894,-105.9382),("Alamogordo","city",32.9008,-105.9602),
 ("Cloudcroft","city",32.9573,-105.7425),("Juneau \u2605","city",58.3005,-134.4201),
]
DATA_JSON = json.dumps([{"n":n,"c":c,"lat":a,"lng":o} for (n,c,a,o) in BOOK], ensure_ascii=False)

HTML = r"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"/>
<title>BTME Alignment Mapper</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"/>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<style>
  :root{--bg:#0b0f14;--panel:#10171f;--panel2:#0d1319;--line:#1f2c38;--ink:#cdd9e5;--dim:#7d8da0;
    --true:#56d4dd;--mag:#f0a202;--hot:#ff7b72;--ok:#3fb950;--sel:#d2a8ff;
    --peak:#f0a202;--park:#3fb950;--city:#58a6ff;--mono:ui-monospace,"SF Mono","JetBrains Mono",Menlo,Consolas,monospace;}
  *{box-sizing:border-box}
  html,body{height:100%;margin:0;background:var(--bg);color:var(--ink);font-family:var(--mono);font-size:12.5px;-webkit-font-smoothing:antialiased}
  #map{position:absolute;inset:0;background:#000}.leaflet-container{background:#000}
  #panel{position:fixed;top:10px;right:10px;bottom:10px;z-index:1000;width:312px;max-width:calc(100vw - 20px);display:flex;flex-direction:column;overflow:hidden;background:linear-gradient(180deg,var(--panel),var(--panel2));border:1px solid var(--line);border-radius:10px;box-shadow:0 14px 40px rgba(0,0,0,.55)}
  #panel.collapsed{bottom:auto}
  #panel.collapsed .body{display:none}
  .hd{display:flex;align-items:center;gap:8px;padding:11px 13px;border-bottom:1px solid var(--line);cursor:pointer;position:sticky;top:0;background:var(--panel);z-index:2}
  .hd .dot{width:8px;height:8px;border-radius:50%;background:var(--ok);box-shadow:0 0 8px var(--ok)}
  .hd h1{font-size:12px;letter-spacing:.14em;margin:0;font-weight:600;text-transform:uppercase;flex:1}
  .hd .tog{color:var(--dim)}
  .body{padding:10px 12px 14px;overflow-y:auto;-webkit-overflow-scrolling:touch;flex:1 1 auto;min-height:0;overscroll-behavior:contain}
  section{border-top:1px dashed var(--line);padding:11px 0 5px}section:first-child{border-top:0}
  .lab{color:var(--dim);text-transform:uppercase;letter-spacing:.13em;font-size:10px;margin:0 0 7px}
  .row{display:flex;gap:6px;align-items:center;margin-bottom:6px;flex-wrap:wrap}
  input,select,button{font-family:var(--mono);font-size:12px}
  input[type=text],select{background:#0a0f15;border:1px solid var(--line);color:var(--ink);border-radius:6px;padding:6px 7px;min-width:0}
  input:focus,select:focus{outline:none;border-color:var(--true)}.nm{flex:1}
  button{background:#162230;border:1px solid var(--line);color:var(--ink);border-radius:6px;padding:6px 9px;cursor:pointer;transition:.12s}
  button:hover{border-color:var(--true);color:#fff}button.go{background:#16323a;border-color:#1f5560}
  button.warn{background:#2a1416;border-color:#5a1f1f;color:#ffb4ae}button.sm{padding:5px 9px;font-size:11px}
  .pill{display:inline-flex;align-items:center;gap:5px;border:1px solid var(--line);border-radius:20px;padding:3px 9px;font-size:11px;cursor:pointer;color:var(--dim)}
  .pill.on{color:#fff;border-color:var(--true)}
  ul{list-style:none;margin:6px 0 0;padding:0}
  li{display:flex;align-items:center;gap:6px;padding:5px 6px;border:1px solid var(--line);border-radius:6px;margin-bottom:5px;background:#0a0f15}
  li .sw{width:10px;height:10px;border-radius:50%;flex:none}li .t{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .ovcl{font-size:10px;background:#0a0f15;border:1px solid var(--line);color:var(--dim);border-radius:4px;max-width:78px;margin:0 4px}
  li .exp{cursor:pointer;color:var(--dim);padding:0 5px;font-size:13px}li .exp:hover{color:var(--ok)}
  li .ll{color:var(--dim);font-size:10px}li .x{color:var(--dim);cursor:pointer;padding:0 3px}li .x:hover{color:var(--hot)}
  li.click{cursor:pointer}li.click:hover{border-color:var(--true)}
  .readout{font-size:11px;color:var(--dim);margin-top:5px;line-height:1.55}.readout b{color:var(--ink);font-weight:600}
  .map-ctl{position:fixed;top:76px;left:10px;bottom:10px;width:150px;background:rgba(11,15,20,.9);border:1px solid var(--line);border-radius:8px;padding:7px 8px;box-shadow:0 6px 20px rgba(0,0,0,.5);font-family:var(--mono);color:var(--ink);overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;z-index:800}
  .map-ctl label{font-size:11px}
  .stchips{display:grid;grid-template-columns:repeat(3,1fr);gap:1px 4px}
  .stchips label{gap:3px;font-size:10px}
  .grp{border-top:1px solid var(--line);margin-top:5px;padding-top:5px}
  .grphd{cursor:pointer;font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--dim);display:flex;align-items:center;gap:5px;user-select:none}
  .grp.open .grphd{color:var(--ink)}
  .grphd .ar{display:inline-block;transition:transform .15s}
  .grp.open .grphd .ar{transform:rotate(90deg)}
  .grpbody{display:none;margin-top:5px}
  .grp.open .grpbody{display:block}
  .map-ctl select{width:100%;background:#0a0f15;border:1px solid var(--line);color:var(--ink);border-radius:6px;padding:4px 6px;font-size:11.5px;margin-bottom:6px}
  .map-ctl label{display:flex;align-items:center;gap:6px;font-size:11.5px;padding:2px 0;cursor:pointer;color:var(--dim)}
  .map-ctl input{accent-color:var(--ok)}
  .leaflet-control-attribution{font-size:9px!important}
  .ix-lbl{background:rgba(11,15,20,.85);border:1px solid var(--hot);color:#ffd7d2;border-radius:4px;padding:1px 5px;font:600 10px var(--mono);white-space:nowrap}
  .wp-lbl{background:rgba(11,15,20,.8);border:1px solid var(--sel);color:#eaddff;border-radius:4px;padding:1px 5px;font:600 10px var(--mono);white-space:nowrap}
  .bk-lbl{background:rgba(11,15,20,.72);border:1px solid #2b3b49;color:#d7e2ee;border-radius:4px;padding:0 4px;font:600 9.5px var(--mono);white-space:nowrap}
  #smaLegend{position:absolute;left:10px;bottom:36px;z-index:900;max-width:212px;max-height:46%;overflow:auto;background:rgba(11,15,20,.93);border:1px solid var(--line);border-radius:8px;padding:8px 9px;display:none;box-shadow:0 6px 20px rgba(0,0,0,.5)}
  #smaLegend .smahd{font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);margin-bottom:6px}
  #smaLegend .smarow{display:flex;align-items:center;gap:7px;font-size:11px;padding:1.5px 0;line-height:1.2}
  #smaLegend .smarow img{width:16px;height:12px;border:1px solid #2b3b49;flex:none;image-rendering:pixelated}
  .pin{width:16px;height:16px;border-radius:50%;background:#d2a8ff;border:2px solid #0b0f14;box-shadow:0 0 0 1px #d2a8ff;display:flex;align-items:center;justify-content:center;font:700 10px var(--mono);color:#0b0f14;cursor:grab}
  .pin.found{background:#f0c040;box-shadow:0 0 0 1px #f0c040}
  li .fnd{cursor:pointer;color:var(--dim);padding:0 2px;font-weight:700}li .fnd.on{color:#f0c040}
  .clbuild{border:1px solid var(--sel);border-radius:7px;padding:8px;margin:6px 0}
  .clbuild .clhint{color:var(--dim);font-size:10px;margin:5px 0}
  .grid-lbl{color:#000;background:rgba(255,255,255,.85);border-radius:3px;font:600 10px var(--mono);white-space:nowrap;padding:0 3px;margin:1px 0 0 3px}
  #curCoord{position:fixed;z-index:1500;background:#fff;color:#000;border-radius:4px;padding:1px 6px;font:600 11px var(--mono);pointer-events:none;display:none;box-shadow:0 1px 4px rgba(0,0,0,.4)}
  #trailTip{position:fixed;z-index:1600;display:none;background:#0d1b14;border:1px solid #2bffb0;color:#eaf7ef;border-radius:7px;padding:6px 9px;font:11px var(--mono);max-width:210px;pointer-events:auto;box-shadow:0 6px 20px rgba(0,0,0,.55)}
  #trailTip .tn{font-weight:700;color:#7dffc4;margin-bottom:1px;line-height:1.2}
  #trailTip .ts{color:var(--dim);font-size:10px;margin-bottom:3px}
  #trailTip a{color:#56d4dd;text-decoration:none}
  #trailTip a:hover{text-decoration:underline}
  .pk-lbl{background:rgba(11,15,20,.82);border:1px solid #ff1ecb;color:#ffd9f4;border-radius:4px;padding:0 4px;font:600 10px var(--mono);white-space:nowrap;box-shadow:0 0 6px #ff1ecb}
  .zip-lbl{background:rgba(11,15,20,.78);border:1px solid #19e0ff;color:#d6f7ff;border-radius:4px;padding:0 4px;font:700 10px var(--mono);white-space:nowrap;box-shadow:0 0 5px rgba(25,224,255,.7)}
  .zip-lbl:before{display:none}
  #eleRead{position:fixed;z-index:1600;display:none;background:rgba(11,15,20,.9);border:1px solid #b6ff2e;color:#eaffcf;border-radius:6px;padding:3px 8px;font:600 11px var(--mono);pointer-events:none;box-shadow:0 4px 14px rgba(0,0,0,.5)}
  button.on{border-color:var(--mag);color:#fff}
  #drawLine.on,#drawFree.on{background:var(--mag);border-color:var(--mag);color:#0b0f14}
  #searchRes .cbk{margin-right:6px;vertical-align:middle;accent-color:var(--mag)}
  #searchRes .finderbar{border:0;background:none;display:flex;gap:6px;align-items:center;padding-top:5px}
  #searchRes #finderCnt{color:var(--dim);font-size:10px}
  .gl_wolv{filter:drop-shadow(0 0 1.5px #ff7e29) drop-shadow(0 0 4px #ff7e29)}
  .gl_redfox{filter:drop-shadow(0 0 1.5px #ff2d78) drop-shadow(0 0 4px #ff2d78)}
  .gl_ferret{filter:drop-shadow(0 0 1.5px #2bffb0) drop-shadow(0 0 4px #2bffb0)}
  .gl_marten{filter:drop-shadow(0 0 1.5px #c45cff) drop-shadow(0 0 4px #c45cff)}
  .gl_lynx{filter:drop-shadow(0 0 1.5px #19e0ff) drop-shadow(0 0 4px #19e0ff)}
  .gl_pika{filter:drop-shadow(0 0 1.5px #b6ff2e) drop-shadow(0 0 4px #b6ff2e)}
  .gl_griz{filter:drop-shadow(0 0 1.5px #ff3b3b) drop-shadow(0 0 4px #ff3b3b)}
  @media (max-width:560px){#panel{width:calc(100vw - 20px)}}
</style></head>
<body>
<div id="map"></div>
<div id="smaLegend"></div>
<div id="curCoord">&mdash;</div>
<div id="eleRead"></div>
<div id="trailTip"></div>
<div id="panel">
  <div class="hd" id="hd"><span class="dot"></span><h1>BTME Alignment Mapper</h1><span class="tog" id="tog">&#9662;</span></div>
  <div class="body">

    <section>
      <div class="row">
        <input id="search" class="nm" type="text" placeholder="Search a place" autocomplete="off" style="max-width:148px"/>
        <button class="go sm" id="findBtn">Find</button>
        <button class="go sm" id="dropBtn">Drop Pin</button>
      </div>
      <ul id="searchRes"></ul>
      <ul id="wpList"></ul>
    </section>

    <section>
      <p class="lab">Cast your Pole!</p>
      <div class="readout" id="selInfo">From: &mdash;</div>
      <div class="row">
        <button class="sm" data-card="N">N</button><button class="sm" data-card="E">E</button>
        <button class="sm" data-card="S">S</button><button class="sm" data-card="W">W</button>
        <button class="sm" data-card="ALL">N&middot;S&middot;E&middot;W</button>
        <span class="pill on" id="cardRef">True</span>
      </div>
      <div class="row" style="margin-top:4px">
        <button class="sm" id="rotMinus" title="rotate -5&deg;">&minus;</button>
        <input id="castAngle" class="nm" type="number" min="0" max="359" step="1" value="0" autocomplete="off" style="width:48px;text-align:center" title="bearing in degrees"/>
        <button class="sm" id="rotPlus" title="rotate +5&deg;">+</button>
        <button class="go sm" id="castManual">Cast at angle</button>
      </div>
    </section>

    <section>
      <p class="lab">Draw on map</p>
      <div class="row">
        <button class="go sm" id="drawLine">Draw line</button>
        <button class="go sm" id="drawFree">Freehand</button>
      </div>
      <div class="row" id="drawActions" style="display:none">
        <button class="sm" id="drawDone">Done</button>
        <button class="sm warn" id="drawCancel">Cancel</button>
      </div>
      <div id="drawHint" style="color:var(--dim);font-size:10px;margin:2px 0"></div>
      <div class="readout" id="lineRead"></div>
    </section>

    <section>
      <p class="lab">Clue Clusters</p>
      <ul id="clList"></ul>
      <div id="clBuilder"></div>
      <div class="row"><button class="go sm" id="clNew">+ New cluster</button></div>
    </section>

    <section>
      <p class="lab">Overlays</p>
      <div class="row"><button class="sm warn" id="clrOv">Clear overlays</button></div>
      <ul id="ovList"></ul>
      <div class="readout" id="ixRead"></div>
    </section>

    <section>
      <p class="lab">Save / load</p>
      <div class="row">
        <button class="go" id="exp">Export GeoJSON</button>
        <button id="impBtn">Import</button>
        <input id="imp" type="file" accept=".json,.geojson" style="display:none"/>
        <button class="sm" id="copy">Copy points</button>
        <button class="sm" id="expCl">Export clusters</button>
      </div>
    </section>
  </div>
</div>

<script>
var BOOK_LOCATIONS = /*__BOOK_DATA__*/;
var SNAKE_MAIN = /*__SNAKEMAIN_DATA__*/;
var SNAKE_TRIB = /*__SNAKETRIB_DATA__*/;
var ZIP_LIST=["83602","83604","83605","83607","83610","83611","83612","83615","83616","83617","83619","83622","83623","83624","83626","83627","83628","83629","83631","83632","83633","83634","83636","83637","83638","83639","83641","83642","83643","83644","83645","83646","83647","83648","83650","83651","83654","83655","83656","83657","83660","83661","83666","83669","83670","83672","83676","83677","83686","83687"];
var STATES = /*__STATES_DATA__*/;
var CANADA = /*__CANADA_DATA__*/;
var MEXICO = /*__MEXICO_DATA__*/;
var TZ_PAC = /*__TZPAC_DATA__*/;
var TZ_MTN = /*__TZMTN_DATA__*/;
window.addEventListener('load', function(){
  var M=L.Projection.SphericalMercator, E=20037508.342789244, R=6371000;
  function rad(d){return d*Math.PI/180} function deg(r){return r*180/Math.PI}
  function n360(b){return ((b%360)+360)%360}
  var DECL=13.0; // fixed internal magnetic declination for the search region

  var map=L.map('map',{zoomControl:true,worldCopyJump:false,maxZoom:22}).setView([44.5,-112.0],5);
  L.control.scale({imperial:true,metric:true,position:'bottomleft'}).addTo(map);
  var bases={
    sat:L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{maxNativeZoom:19,maxZoom:22,attribution:'Imagery (c) Esri'}),
    topo:L.tileLayer('https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}',{maxNativeZoom:16,maxZoom:22,attribution:'USGS'}),
    otopo:L.tileLayer('https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png',{maxNativeZoom:17,maxZoom:22,attribution:'(c) OpenTopoMap'})
  };
  var placeLabels=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}',{maxNativeZoom:19,maxZoom:22,opacity:.9});
  var curBase=bases.sat.addTo(map);
  var bookLayer=L.layerGroup().addTo(map), ovLayer=L.layerGroup().addTo(map),
      wpLayer=L.layerGroup().addTo(map), ixLayer=L.layerGroup().addTo(map);

  var oid=0,wid=0,overlays=[],userPts=[],bookPts=[],sel=null,ptA=null,ptB=null;
  var ixOn=true,cardMag=false,bookLabelsOn=false,dragging=false;
  var palette=['#3fb950','#58a6ff','#f0a202','#ff7b72','#d2a8ff','#39d0d8','#e3b341','#7ee787'];
  var catColor={peak:'#f0a202',park:'#3fb950',city:'#58a6ff'};

  function project(lat,lng){return M.project(L.latLng(lat,lng));}
  function unproj(p){return M.unproject(L.point(p.x,p.y));}
  function rhumb(a,b){var f1=rad(a.lat),f2=rad(b.lat),df=f2-f1,dl=rad(b.lng-a.lng);
    if(Math.abs(dl)>Math.PI)dl=dl>0?-(2*Math.PI-dl):(2*Math.PI+dl);
    var dps=Math.log(Math.tan(Math.PI/4+f2/2)/Math.tan(Math.PI/4+f1/2));
    var q=Math.abs(dps)>1e-12?df/dps:Math.cos(f1);
    return {dist:Math.sqrt(df*df+q*q*dl*dl)*R,brng:n360(deg(Math.atan2(dl,dps)))};}
  function halfLine(P,th){var dx=Math.sin(rad(th)),dy=Math.cos(rad(th)),tx=Infinity,ty=Infinity;
    if(dx>1e-12)tx=(E-P.x)/dx;else if(dx<-1e-12)tx=(-E-P.x)/dx;
    if(dy>1e-12)ty=(E-P.y)/dy;else if(dy<-1e-12)ty=(-E-P.y)/dy;
    var t=Math.min(tx,ty);return {x:P.x+dx*t,y:P.y+dy*t};}
  function inter(p1,p2,p3,p4){var d=(p2.x-p1.x)*(p4.y-p3.y)-(p2.y-p1.y)*(p4.x-p3.x);if(Math.abs(d)<1e-6)return null;
    var t=((p3.x-p1.x)*(p4.y-p3.y)-(p3.y-p1.y)*(p4.x-p3.x))/d,u=((p3.x-p1.x)*(p2.y-p1.y)-(p3.y-p1.y)*(p2.x-p1.x))/d,e=1e-7;
    if(t<-e||t>1+e||u<-e||u>1+e)return null;return {x:p1.x+t*(p2.x-p1.x),y:p1.y+t*(p2.y-p1.y)};}

  // selection (arms a point for ray casting)
  function selectPoint(o){sel={name:o.name,lat:o.lat,lng:o.lng};
    document.getElementById('selInfo').innerHTML='From: <b>'+sel.name+'</b> ('+sel.lat.toFixed(4)+', '+sel.lng.toFixed(4)+')';}
  function allPoints(){var a=userPts.map(function(w){return {name:w.name,lat:w.lat,lng:w.lng};})
    .concat(bookPts.map(function(b){return {name:b.name,lat:b.lat,lng:b.lng};}));
    if(typeof clusters!=='undefined')clusters.forEach(function(c){c.places.forEach(function(p){a.push({name:c.name+': '+p.name,lat:p.lat,lng:p.lng});});});return a;}
  function renderPtList(){var dl=document.getElementById('ptOptions');if(!dl)return;dl.innerHTML=
    allPoints().map(function(p){return '<option value="'+p.name.replace(/"/g,'')+'">';}).join('');}
  function resolvePt(v){v=(v||'').trim();if(!v)return null;
    var m=v.match(/^(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)$/);if(m)return {name:v,lat:parseFloat(m[1]),lng:parseFloat(m[2])};
    var all=allPoints(),lv=v.toLowerCase();
    var ex=all.filter(function(p){return p.name.toLowerCase()===lv;});if(ex.length)return ex[0];
    var pa=all.filter(function(p){return p.name.toLowerCase().indexOf(lv)>=0;});return pa.length?pa[0]:null;}

  // book layer
  function buildBook(){BOOK_LOCATIONS.forEach(function(b){
    var col=catColor[b.c]||'#ccc';
    var m=L.circleMarker([b.lat,b.lng],{radius:4.5,color:col,weight:2,fillColor:'#0b0f14',fillOpacity:1}).addTo(bookLayer);
    m.bindTooltip(b.n,{permanent:false,direction:'right',className:'bk-lbl',offset:[7,0]});
    var rec={name:b.n,cat:b.c,lat:b.lat,lng:b.lng,marker:m};
    m.on('click',function(){selectPoint(rec);clTryAdd(rec.name,rec.lat,rec.lng);});bookPts.push(rec);});}
  function setBookLabels(on){bookLabelsOn=on;bookPts.forEach(function(r){r.marker.unbindTooltip();
    r.marker.bindTooltip(r.name,{permanent:on,direction:'right',className:'bk-lbl',offset:[7,0]});});}

  // user points + list (draggable, Uber-style pins)
  function pinIcon(found){return L.divIcon({className:'',iconSize:[16,16],iconAnchor:[8,8],
    html:'<div class="pin'+(found?' found':'')+'">'+(found?'\u2713':'')+'</div>'});}
  function addUserPoint(lat,lng,name,found){var id=++wid;name=name||('P'+id);
    var m=L.marker([lat,lng],{icon:pinIcon(!!found),draggable:true,autoPan:true,autoPanPadding:[60,60]}).addTo(wpLayer);
    m.bindTooltip(name,{permanent:true,direction:'right',className:'wp-lbl',offset:[10,0]});
    var rec={id:id,name:name,lat:lat,lng:lng,found:!!found,marker:m};
    m.on('click',function(){selectPoint(rec);clTryAdd(rec.name,rec.lat,rec.lng);});
    m.on('dragstart',function(){dragging=true;});
    m.on('dragend',function(){dragging=false;var p=m.getLatLng();rec.lat=p.lat;rec.lng=p.lng;if(sel&&sel.name===rec.name)selectPoint(rec);renderWps();});
    userPts.push(rec);clTryAdd(rec.name,rec.lat,rec.lng);renderWps();return rec;}
  function delUserPoint(id){var i=userPts.findIndex(function(w){return w.id===id});if(i<0)return;
    wpLayer.removeLayer(userPts[i].marker);userPts.splice(i,1);renderWps();refreshFinder();}
  function renderWps(){var ul=document.getElementById('wpList');ul.innerHTML='';
    userPts.forEach(function(w){var li=document.createElement('li');li.className='click';
      li.innerHTML='<span class="sw" style="background:'+(w.found?'#f0c040':'#d2a8ff')+'"></span><span class="t">'+w.name+'</span><span class="ll">'+w.lat.toFixed(3)+', '+w.lng.toFixed(3)+'</span><span class="fnd'+(w.found?' on':'')+'" title="mark found">\u2713</span><span class="x">&#10005;</span>';
      li.onclick=function(e){if(e.target.classList.contains('x'))delUserPoint(w.id);
        else if(e.target.classList.contains('fnd')){w.found=!w.found;w.marker.setIcon(pinIcon(w.found));renderWps();}
        else{selectPoint(w);map.panTo([w.lat,w.lng]);}};
      ul.appendChild(li);});renderPtList();}

  // overlays
  function pushOverlay(o){o.id=++oid;o.color=o.color||palette[oid%palette.length];o.visible=true;o.clusterId=o.clusterId||null;
    o.poly=L.polyline(o.latlngs,{color:o.color,weight:o.weight||2,opacity:.92,dashArray:o.dash||null}).addTo(ovLayer);
    overlays.push(o);renderOverlays();recomputeIx();return o;}
  function castRay(th,label){if(!sel){flash('Select a point first');return;}
    var P=project(sel.lat,sel.lng),f=halfLine(P,th);
    pushOverlay({kind:'ray',label:sel.name+' \u00b7 '+label,latlngs:[unproj({x:P.x,y:P.y}),unproj(f)],m1:{x:P.x,y:P.y},m2:f,anchorM:{x:P.x,y:P.y}});}
  function delOverlay(id){var i=overlays.findIndex(function(o){return o.id===id});if(i<0)return;
    ovLayer.removeLayer(overlays[i].poly);overlays.splice(i,1);renderOverlays();recomputeIx();}
  function clOptions(sel){var list=(typeof clusters!=='undefined'?clusters.slice():[]);
    if(typeof activeCl!=='undefined'&&activeCl)list=[activeCl].concat(list);
    return '<option value="">\u2014 no cluster</option>'+list.map(function(c){return '<option value="'+c.id+'"'+(sel===c.id?' selected':'')+'>'+(c.name||'unnamed').replace(/</g,'')+'</option>';}).join('');}
  function assignOverlayCluster(o,cid){o.clusterId=cid||null;var c=(typeof clById!=='undefined')&&cid?clById(cid):null;
    if(c){o.color=c.color;o.poly.setStyle({color:c.color});}renderClusters();recomputeIx();}
  function renderOverlays(){var ul=document.getElementById('ovList');ul.innerHTML='';
    overlays.forEach(function(o){var li=document.createElement('li');
      li.innerHTML='<input type="checkbox" '+(o.visible?'checked':'')+' style="accent-color:var(--ok)"> <span class="sw" style="border-radius:2px;background:'+o.color+'"></span><span class="t">'+o.label+'</span><select class="ovcl" title="group into a clue cluster">'+clOptions(o.clusterId)+'</select><span class="x">&#10005;</span>';
      li.querySelector('input').onchange=function(e){o.visible=e.target.checked;if(o.visible)o.poly.addTo(ovLayer);else ovLayer.removeLayer(o.poly);recomputeIx();};
      li.querySelector('.ovcl').onchange=function(e){assignOverlayCluster(o,e.target.value?parseInt(e.target.value):null);};
      li.querySelector('.x').onclick=function(){delOverlay(o.id);};ul.appendChild(li);});}

  function recomputeIx(){ixLayer.clearLayers();var ixs=[];
    if(ixOn){var vis=overlays.filter(function(o){return o.visible});
      for(var i=0;i<vis.length;i++)for(var j=i+1;j<vis.length;j++){
        var p=inter(vis[i].m1,vis[i].m2,vis[j].m1,vis[j].m2);
        if(p){var na=function(o){return o.anchorM&&((p.x-o.anchorM.x)*(p.x-o.anchorM.x)+(p.y-o.anchorM.y)*(p.y-o.anchorM.y))<1;};
          if(na(vis[i])||na(vis[j]))continue;var ll=unproj(p);if(Math.abs(ll.lat)<=85&&Math.abs(ll.lng)<=180)ixs.push(ll);}}
      ixs.forEach(function(ll){L.circleMarker(ll,{radius:5,color:'#ff7b72',weight:2,fillColor:'#ff7b72',fillOpacity:.9}).addTo(ixLayer)
        .bindTooltip(ll.lat.toFixed(5)+', '+ll.lng.toFixed(5),{className:'ix-lbl'})
        .on('click',function(ev){var nm=prompt('Save intersection as point named:','X'+(userPts.length+1));if(nm){var r=addUserPoint(ll.lat,ll.lng,nm);selectPoint(r);}L.DomEvent.stop(ev);});});}
    document.getElementById('ixRead').innerHTML= (ixOn&&ixs.length)? '<b>'+ixs.length+'</b> intersection'+(ixs.length===1?'':'s')+' \u2014 click a red node to save it as a point.' : '';}

  // search: live book type-ahead + Find(online) + Add
  function panSelect(o){map.setView([o.lat,o.lng],Math.max(map.getZoom(),9));selectPoint(o);}
  function bookMatches(q){var ql=q.toLowerCase();return bookPts.filter(function(b){return b.name.toLowerCase().indexOf(ql)>=0;}).slice(0,8);}
  var lastMatches=[],lastRawItems=[];
  function isPlaced(lat,lng){
    function near(p){return Math.abs(p.lat-lat)<0.002&&Math.abs(p.lng-lng)<0.002;}
    if(userPts.some(near))return true;
    if(typeof clusters!=='undefined'&&clusters.some(function(c){return c.places.some(near);}))return true;
    if(typeof activeCl!=='undefined'&&activeCl&&activeCl.places.some(near))return true;
    return false;}
  function dedupeItems(items){var seen={},out=[];items.forEach(function(b){var k=b.name.toLowerCase()+'|'+b.lat.toFixed(4)+'|'+b.lng.toFixed(4);if(seen[k])return;seen[k]=1;out.push(b);});return out;}
  function refreshFinder(){if(document.getElementById('search').value.trim()&&lastRawItems.length)renderFinderList();}
  function updateAddBtn(){var btn=document.getElementById('finderAdd'),cnt=document.getElementById('finderCnt');if(!btn)return;
    var n=document.querySelectorAll('#searchRes .cbk:checked').length;
    var toCl=(typeof activeCl!=='undefined'&&activeCl);
    btn.textContent=toCl?('Add '+n+' \u2192 cluster'):('Add '+n+' as point'+(n===1?'':'s'));
    btn.disabled=!n;if(cnt)cnt.textContent=toCl?('building \u201c'+(activeCl.name||'unnamed')+'\u201d'):'';}
  function addSelected(){var sel=[];document.querySelectorAll('#searchRes .cbk:checked').forEach(function(cb){var b=lastMatches[parseInt(cb.dataset.idx)];if(b)sel.push(b);});
    if(!sel.length)return;var toCl=(typeof activeCl!=='undefined'&&activeCl);
    sel.forEach(function(b){if(toCl)clTryAdd(b.name,b.lat,b.lng);else addUserPoint(b.lat,b.lng,b.name);});
    flash(toCl?('Added '+sel.length+' to cluster'):('Added '+sel.length+' point'+(sel.length===1?'':'s')));
    renderFinderList();}
  function renderFinderList(){var res=document.getElementById('searchRes');res.innerHTML='';
    var matches=dedupeItems(lastRawItems).filter(function(b){return !isPlaced(b.lat,b.lng);});
    lastMatches=matches;
    if(!matches.length){res.innerHTML='<li style="border:0;background:none;color:var(--dim)">nothing left to add \u2014 all matches are already on the map</li>';return;}
    matches.forEach(function(b,idx){var li=document.createElement('li');li.className='click';
      li.innerHTML='<input type="checkbox" class="cbk" data-idx="'+idx+'"><span class="sw" style="background:'+(catColor[b.cat]||'#ccc')+'"></span><span class="t">'+b.name+'</span><span class="ll">'+(b.cat?'book':'find')+'</span>';
      var cb=li.querySelector('.cbk');
      cb.onclick=function(e){e.stopPropagation();updateAddBtn();};
      li.onclick=function(e){if(e.target.classList.contains('cbk'))return;cb.checked=!cb.checked;updateAddBtn();};
      res.appendChild(li);});
    var bar=document.createElement('li');bar.className='finderbar';
    bar.innerHTML='<button class="go sm" id="finderAdd">Add</button><button class="sm" id="finderAll">Select all</button><span id="finderCnt"></span>';
    res.appendChild(bar);
    document.getElementById('finderAll').onclick=function(){res.querySelectorAll('.cbk').forEach(function(c){c.checked=true;});updateAddBtn();};
    document.getElementById('finderAdd').onclick=addSelected;
    updateAddBtn();}
  function liveFilter(){var q=document.getElementById('search').value.trim();
    if(!q||/^-?\d/.test(q)){document.getElementById('searchRes').innerHTML='';lastRawItems=[];return;}
    lastRawItems=bookMatches(q).map(function(b){return {name:b.name,lat:b.lat,lng:b.lng,cat:b.cat};});
    renderFinderList();}
  function addFromBook(b){var r=addUserPoint(b.lat,b.lng,b.name);panSelect(r);
    document.getElementById('searchRes').innerHTML='';document.getElementById('search').value='';}
  function doAdd(){var box=document.getElementById('search'),q=box.value.trim();if(!q)return;
    var m=q.match(/^(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)$/);
    if(m){var r=addUserPoint(parseFloat(m[1]),parseFloat(m[2]),m[1]+', '+m[2]);panSelect(r);box.value='';document.getElementById('searchRes').innerHTML='';return;}
    var hits=bookMatches(q);if(hits.length){addFromBook(hits[0]);return;}
    doFind();}
  var SEARCH_STATES={'Washington':1,'California':1,'Nevada':1,'Idaho':1,'Montana':1,'Wyoming':1,'Utah':1,'Arizona':1,'New Mexico':1,'Alaska':1};
  function doFind(){var box=document.getElementById('search'),res=document.getElementById('searchRes'),q=box.value.trim();if(!q)return;
    res.innerHTML='<li style="border:0;background:none;color:var(--dim)">searching the in-play states\u2026</li>';
    var b=map.getBounds(),vb=b.getWest()+','+b.getNorth()+','+b.getEast()+','+b.getSouth();
    fetch('https://nominatim.openstreetmap.org/search?format=json&addressdetails=1&countrycodes=us&limit=20&bounded=1&viewbox='+vb+'&q='+encodeURIComponent(q),{headers:{'Accept':'application/json'}})
      .then(function(r){return r.json();}).then(function(list){
        list=(list||[]).filter(function(it){return it.address&&SEARCH_STATES[it.address.state];});
        if(!list.length){res.innerHTML='<li style="border:0;background:none;color:var(--dim)">no match in the in-play search states (CO &amp; OR excluded) \u2014 pan the map, or paste \u201clat, lng\u201d</li>';lastRawItems=[];return;}
        lastRawItems=list.map(function(it){return {name:(it.name||it.display_name.split(',')[0]).trim(),lat:parseFloat(it.lat),lng:parseFloat(it.lon)};});
        renderFinderList();})
      .catch(function(){res.innerHTML='<li style="border:0;background:none;color:var(--dim)">online search blocked here \u2014 open the file in your browser, or paste \u201clat, lng\u201d</li>';});}
  document.getElementById('search').addEventListener('input',liveFilter);
  document.getElementById('search').addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();doAdd();}});
  document.getElementById('findBtn').onclick=doFind;

  // cast controls (NSEW only)
  document.getElementById('cardRef').onclick=function(){cardMag=!cardMag;this.textContent=cardMag?'Magnetic':'True';this.classList.add('on');};
  var CARD={N:0,E:90,S:180,W:270};
  Array.prototype.forEach.call(document.querySelectorAll('[data-card]'),function(btn){btn.onclick=function(){
    var c=btn.dataset.card,list=c==='ALL'?['N','E','S','W']:[c];
    list.forEach(function(k){var base=CARD[k],th=cardMag?n360(base+DECL):base;castRay(th,k+' '+(cardMag?base+'\u00b0M':base+'\u00b0T'));});};});
  // manual rotation: cast at any typed/nudged bearing (honors True/Magnetic toggle)
  var angEl=document.getElementById('castAngle');
  function castManual(){var v=parseFloat(angEl.value);if(isNaN(v)){flash('Enter a bearing');return;}var base=n360(v);angEl.value=base;
    var th=cardMag?n360(base+DECL):base;castRay(th,base+'\u00b0'+(cardMag?'M':'T'));}
  function nudge(d){angEl.value=n360((parseFloat(angEl.value)||0)+d);}
  document.getElementById('castManual').onclick=castManual;
  document.getElementById('rotMinus').onclick=function(){nudge(-5);};
  document.getElementById('rotPlus').onclick=function(){nudge(5);};
  angEl.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();castManual();}});

  // ---- Drawing tools: click-to-place line + freehand; both commit to overlays ----
  var drawMode=null,linePts=[],lineTmp=null,lineRubber=null,freePts=[],freeTmp=null,freeDrawing=false,spacePan=false;
  var dLine=document.getElementById('drawLine'),dFree=document.getElementById('drawFree'),
      dActions=document.getElementById('drawActions'),dHint=document.getElementById('drawHint'),
      lineRead=document.getElementById('lineRead'),mcEl=map.getContainer();
  function snapLatLng(latlng){var best=null,bd=12,cp=map.latLngToContainerPoint(latlng);
    function consider(lat,lng,name){var q=map.latLngToContainerPoint([lat,lng]),d=Math.hypot(q.x-cp.x,q.y-cp.y);if(d<bd){bd=d;best={lat:lat,lng:lng,name:name};}}
    bookPts.forEach(function(b){consider(b.lat,b.lng,b.name);});userPts.forEach(function(w){consider(w.lat,w.lng,w.name);});
    return best||{lat:latlng.lat,lng:latlng.lng,name:null};}
  function clearLineTmp(){if(lineTmp){ovLayer.removeLayer(lineTmp);lineTmp=null;}if(lineRubber){ovLayer.removeLayer(lineRubber);lineRubber=null;}}
  function exitDraw(){clearLineTmp();if(freeTmp){ovLayer.removeLayer(freeTmp);freeTmp=null;}
    linePts=[];freePts=[];freeDrawing=false;spacePan=false;drawMode=null;dActions.style.display='none';dHint.textContent='';lineRead.innerHTML='';
    dLine.classList.remove('on');dFree.classList.remove('on');mcEl.style.cursor='';
    map.dragging.enable();map.doubleClickZoom.enable();}
  function startLine(){if(drawMode==='line'){exitDraw();return;}exitDraw();drawMode='line';dLine.classList.add('on');
    dActions.style.display='flex';dHint.textContent='Click points (snaps to nearby). Hold Space to drag the map. Done/Enter saves, Backspace undoes.';mcEl.style.cursor='crosshair';map.doubleClickZoom.disable();}
  function startFree(){if(drawMode==='free'){exitDraw();return;}exitDraw();drawMode='free';dFree.classList.add('on');
    dActions.style.display='flex';dHint.textContent='Press & drag to draw; release to save. Hold Space to drag the map. Done when finished.';mcEl.style.cursor='crosshair';map.dragging.disable();map.doubleClickZoom.disable();}
  dLine.onclick=startLine;dFree.onclick=startFree;
  function updateLineRead(){if(linePts.length<2){lineRead.innerHTML=linePts.length?'1 point \u2014 click another':'';return;}
    var A={lat:linePts[0][0],lng:linePts[0][1]},B={lat:linePts[linePts.length-1][0],lng:linePts[linePts.length-1][1]},rb=rhumb(A,B);
    lineRead.innerHTML='<b>'+linePts.length+' pts</b> \u00b7 '+rb.brng.toFixed(1)+'\u00b0T \u00b7 '+n360(rb.brng-DECL).toFixed(1)+'\u00b0M \u00b7 '+(rb.dist/1609.344).toFixed(2)+' mi end-to-end';}
  function commitLine(){if(linePts.length<2){flash('Click at least two points');return;}
    var lls=linePts.slice(),A=lls[0],B=lls[lls.length-1],rb=rhumb({lat:A[0],lng:A[1]},{lat:B[0],lng:B[1]});
    var o=pushOverlay({kind:'line',color:'#ff3b30',label:'line \u00b7 '+rb.brng.toFixed(1)+'\u00b0T'+(lls.length>2?' ('+lls.length+'pts)':''),latlngs:lls,m1:project(A[0],A[1]),m2:project(B[0],B[1])});
    if(typeof activeCl!=='undefined'&&activeCl){assignOverlayCluster(o,activeCl.id);renderBuilder();}
    clearLineTmp();linePts=[];lineRead.innerHTML='';flash(activeCl?'Line added to cluster':'Line saved \u2014 keep clicking for another');}
  map.on('click',function(e){if(drawMode!=='line'||spacePan)return;var p=snapLatLng(e.latlng);linePts.push([p.lat,p.lng]);
    if(!lineTmp)lineTmp=L.polyline(linePts,{color:'#ff3b30',weight:2.4,opacity:.95}).addTo(ovLayer);else lineTmp.setLatLngs(linePts);updateLineRead();});
  map.on('mousemove',function(e){if(drawMode!=='line'||!linePts.length||spacePan)return;var last=linePts[linePts.length-1];
    if(!lineRubber)lineRubber=L.polyline([last,[e.latlng.lat,e.latlng.lng]],{color:'#ff3b30',weight:1.5,opacity:.5,dashArray:'5,6'}).addTo(ovLayer);
    else lineRubber.setLatLngs([last,[e.latlng.lat,e.latlng.lng]]);});
  // freehand via pointer events (mouse + touch)
  mcEl.addEventListener('pointerdown',function(e){if(drawMode!=='free'||spacePan)return;e.preventDefault();freeDrawing=true;
    var ll=map.mouseEventToLatLng(e);freePts=[[ll.lat,ll.lng]];freeTmp=L.polyline(freePts,{color:'#ff9500',weight:3,opacity:.95}).addTo(ovLayer);});
  window.addEventListener('pointermove',function(e){if(drawMode!=='free'||!freeDrawing)return;var ll=map.mouseEventToLatLng(e);
    var last=freePts[freePts.length-1],p=map.latLngToContainerPoint(ll),lp=map.latLngToContainerPoint(L.latLng(last[0],last[1]));
    if(Math.hypot(p.x-lp.x,p.y-lp.y)<2)return;freePts.push([ll.lat,ll.lng]);freeTmp.setLatLngs(freePts);});
  window.addEventListener('pointerup',function(e){if(drawMode!=='free'||!freeDrawing)return;freeDrawing=false;
    if(freeTmp){ovLayer.removeLayer(freeTmp);freeTmp=null;}
    if(freePts.length>=2){var lls=freePts.slice();var o=pushOverlay({kind:'freehand',color:'#ff9500',weight:3,label:'freehand ('+lls.length+' pts)',latlngs:lls,m1:project(lls[0][0],lls[0][1]),m2:project(lls[lls.length-1][0],lls[lls.length-1][1])});if(typeof activeCl!=='undefined'&&activeCl){assignOverlayCluster(o,activeCl.id);renderBuilder();}flash(activeCl?'Freehand added to cluster':'Freehand saved');}freePts=[];});
  document.getElementById('drawDone').onclick=function(){if(drawMode==='line')commitLine();else exitDraw();};
  document.getElementById('drawCancel').onclick=exitDraw;
  document.addEventListener('keydown',function(e){if(!drawMode)return;
    var t=document.activeElement;if(t&&/INPUT|TEXTAREA|SELECT/.test(t.tagName))return;
    if(e.code==='Space'){e.preventDefault();if(!spacePan){spacePan=true;mcEl.style.cursor='grab';if(lineRubber){ovLayer.removeLayer(lineRubber);lineRubber=null;}map.dragging.enable();}return;}
    if(e.key==='Enter'){e.preventDefault();if(drawMode==='line')commitLine();}
    else if(e.key==='Escape'){e.preventDefault();exitDraw();}
    else if(e.key==='Backspace'&&drawMode==='line'){e.preventDefault();linePts.pop();if(lineTmp)lineTmp.setLatLngs(linePts);updateLineRead();if(!linePts.length)clearLineTmp();}});
  document.addEventListener('keyup',function(e){if(!drawMode||e.code!=='Space')return;
    var t=document.activeElement;if(t&&/INPUT|TEXTAREA|SELECT/.test(t.tagName))return;
    e.preventDefault();spacePan=false;mcEl.style.cursor='crosshair';if(drawMode==='free')map.dragging.disable();});

  document.getElementById('clrOv').onclick=function(){overlays.slice().forEach(function(o){delOverlay(o.id);});exitDraw();};

  // export / import / copy
  document.getElementById('exp').onclick=function(){var fc={type:'FeatureCollection',features:[]};
    userPts.forEach(function(w){fc.features.push({type:'Feature',properties:{kind:'point',name:w.name},geometry:{type:'Point',coordinates:[w.lng,w.lat]}});});
    overlays.forEach(function(o){fc.features.push({type:'Feature',properties:{kind:o.kind,label:o.label,color:o.color},geometry:{type:'LineString',coordinates:o.latlngs.map(function(p){var ll=Array.isArray(p)?{lat:p[0],lng:p[1]}:p;return [ll.lng,ll.lat];})}});});
    var b=new Blob([JSON.stringify(fc,null,2)],{type:'application/geo+json'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='btme_overlays.geojson';a.click();};
  document.getElementById('impBtn').onclick=function(){document.getElementById('imp').click();};
  document.getElementById('imp').onchange=function(e){var f=e.target.files[0];if(!f)return;var rd=new FileReader();
    rd.onload=function(){try{var fc=JSON.parse(rd.result);var touched={};(fc.features||[]).forEach(function(ft){
      var pr=ft.properties||{},cl=pr.cluster;
      if(ft.geometry.type==='Point'){var c=ft.geometry.coordinates;
        if(cl){var cc=findOrCreateCluster(cl,pr.color);if(!cc.places.some(function(p){return p.name===(pr.name||'imported')&&Math.abs(p.lat-c[1])<1e-6&&Math.abs(p.lng-c[0])<1e-6;}))cc.places.push({name:pr.name||'imported',lat:c[1],lng:c[0]});touched[cc.id]=1;}
        else addUserPoint(c[1],c[0],pr.name||'imported');}
      else if(ft.geometry.type==='LineString'){var lls=ft.geometry.coordinates.map(function(c){return [c[1],c[0]];});
        var o=pushOverlay({kind:pr.kind||'line',label:pr.label||'imported',color:pr.color,latlngs:lls,m1:project(lls[0][0],lls[0][1]),m2:project(lls[lls.length-1][0],lls[lls.length-1][1])});
        if(cl){var cc2=findOrCreateCluster(cl,pr.color);o.clusterId=cc2.id;touched[cc2.id]=1;}}});
      clusters.forEach(function(c){if(touched[c.id])buildClusterLayer(c);});
      renderClusters();renderOverlays();renderPtList();refreshFinder();}catch(err){flash('Could not parse file');}};rd.readAsText(f);};
  document.getElementById('copy').onclick=function(){var txt=userPts.map(function(w){return w.name+'\t'+w.lat.toFixed(6)+', '+w.lng.toFixed(6);}).join('\n');
    if(navigator.clipboard)navigator.clipboard.writeText(txt).then(function(){flash('Copied your points');},function(){flash('Copy failed');});};

  // collapse + flash
  document.getElementById('hd').onclick=function(e){if(e.target.id==='tog'||e.target.id==='hd'||e.target.tagName==='H1'){var p=document.getElementById('panel');p.classList.toggle('collapsed');document.getElementById('tog').innerHTML=p.classList.contains('collapsed')?'&#9656;':'&#9662;';}};
  function flash(msg){var t=document.createElement('div');t.textContent=msg;t.style.cssText='position:absolute;bottom:24px;left:50%;transform:translateX(-50%);background:#162230;border:1px solid #1f5560;color:#fff;padding:8px 14px;border-radius:8px;z-index:2000;font:12px var(--mono);box-shadow:0 8px 24px rgba(0,0,0,.5)';document.body.appendChild(t);setTimeout(function(){t.remove();},1600);}

  // Layers control (top-left on map)
  var LayersCtl=L.Control.extend({options:{position:'topleft'},onAdd:function(){
    var d=L.DomUtil.create('div','map-ctl');
    d.innerHTML='<select id="base"><option value="sat">Satellite</option><option value="topo">USGS Topo</option><option value="otopo">OpenTopoMap</option></select>'+
      '<label><input type="checkbox" id="t_ix" checked> Intersections</label>'+
      '<label><input type="checkbox" id="t_edge" checked> Edge-pan</label>'+
      '<label><input type="checkbox" id="t_ele"> Elevation at cursor (ft)</label>'+
      '<div class="grp" id="grp_pl"><div class="grphd"><span class="ar">\u25b8</span> Public Lands</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_sma"> Show public lands</label>'+
        '<label><input type="checkbox" id="t_dimpriv"> Dim private land</label>'+
        '<label><input type="checkbox" id="t_access"> Dim limited-access (not 24/7)</label>'+
        '<div id="accessNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 18px">zoom in to load</div>'+
        '<label><input type="checkbox" id="t_trails"> Trails (USGS)</label>'+
        '<div id="trailNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 18px">zoom in for local trails</div>'+
        '<label><input type="checkbox" id="t_trailheads"> Trailheads</label>'+
        '<div id="thNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 18px">zoom in to load trailheads</div>'+
      '</div></div>'+
      '<div class="grp" id="grp_water"><div class="grphd"><span class="ar">\u25b8</span> Water</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_snake"> <span style="color:#ffe600">\u25fc</span> Snake River \u2014 main waterways</label>'+
        '<label style="margin-left:16px"><input type="checkbox" id="t_snake_fine"> <span style="color:#ffe600;opacity:.55">\u2509</span> creeks &amp; small streams (faint)</label>'+
        '<div id="snakeFineNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 30px">zoom in to load detail</div>'+
        '<label><input type="checkbox" id="t_weiser"> <span style="color:#ff1111">\u25fc</span> Weiser River (source \u2192 Snake)</label>'+
        '<div id="weiserNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 18px">loading\u2026</div>'+
      '</div></div>'+
      '<div class="grp" id="grp_peaks"><div class="grphd"><span class="ar">\u25b8</span> Peaks by elevation</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_peaks"> <span style="color:#ff1ecb">\u25b2</span> Highlight peaks in range</label>'+
        '<label style="gap:6px">Range <input id="pkMin" type="number" value="2260" style="width:50px;text-align:center"> \u2013 <input id="pkMax" type="number" value="2290" style="width:50px;text-align:center"> ft</label>'+
        '<div id="peakNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 18px">zoom in to load peaks</div>'+
      '</div></div>'+
      '</div></div>'+
      '<div class="grp" id="grp_zip"><div class="grphd"><span class="ar">\u25b8</span> ZIP codes</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_zips"> <span style="color:#19e0ff">\u25a2</span> ZIP outlines + labels (50)</label>'+
        '<div id="zipNote" style="display:none;font-size:10px;color:var(--dim);margin:0 0 2px 18px">loading\u2026</div>'+
      '</div></div>'+
      '<div class="grp" id="grp_mam"><div class="grphd"><span class="ar">\u25b8</span> Mammals (approx.)</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_wolv"> <span style="color:#ff7e29">\u25fc</span> Wolverine</label>'+
        '<label><input type="checkbox" id="t_redfox"> <span style="color:#ff2d78">\u25fc</span> Sierra Nevada red fox</label>'+
        '<label><input type="checkbox" id="t_ferret"> <span style="color:#2bffb0">\u25fc</span> Black-footed ferret</label>'+
        '<label><input type="checkbox" id="t_marten"> <span style="color:#c45cff">\u25fc</span> Marten</label>'+
        '<label><input type="checkbox" id="t_lynx"> <span style="color:#19e0ff">\u25fc</span> Canada lynx</label>'+
        '<label><input type="checkbox" id="t_pika"> <span style="color:#b6ff2e">\u25fc</span> American pika</label>'+
        '<label><input type="checkbox" id="t_griz"> <span style="color:#ff3b3b">\u25fc</span> Grizzly activity (high)</label>'+
      '</div></div>'+
      '<div class="grp" id="grp_grid"><div class="grphd"><span class="ar">\u25b8</span> Lat / Long grid</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_grid"> Show graticule</label>'+
        '<label style="gap:6px">Spacing <select id="grid_step" style="flex:1"><option value="1">1\u00b0</option><option value="0.5">0.5\u00b0</option><option value="0.25">0.25\u00b0</option><option value="0.1">0.1\u00b0</option></select></label>'+
      '</div></div>'+
      '<div class="grp" id="grp_casts"><div class="grphd"><span class="ar">\u25b8</span> Book casts (NSEW)</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_castT"> True \u2013 from all book pts</label>'+
        '<label><input type="checkbox" id="t_castM"> Magnetic \u2013 from all book pts</label>'+
      '</div></div>'+
      '<div class="grp" id="grp_tz"><div class="grphd"><span class="ar">\u25b8</span> Time zones</div><div class="grpbody">'+
        '<label><input type="checkbox" id="t_tz"> Show zones</label>'+
        '<div style="font-size:10px;margin:3px 0 1px;display:flex;gap:10px">'+
          '<span style="color:#00e5ff;text-shadow:0 0 5px #00e5ff">\u25cf Pacific</span>'+
          '<span style="color:#ff2bd6;text-shadow:0 0 5px #ff2bd6">\u25cf Mountain</span>'+
        '</div>'+
      '</div></div>'+
      '<div class="grp" id="grp_focus"><div class="grphd"><span class="ar">\u25b8</span> Focus Areas</div><div class="grpbody">'+
        '<div style="font-size:10px;color:var(--dim);margin:2px 0 3px">States within map area:</div>'+
        '<div id="stateBlackout" class="stchips"></div>'+
        '<label style="margin-top:4px"><input type="checkbox" id="t_outside" checked> Outside BTME Map</label>'+
        '<label><input type="checkbox" id="t_canada" checked> Canada</label>'+
        '<label><input type="checkbox" id="t_mexico" checked> Mexico</label>'+
        '<label><input type="checkbox" id="t_tribal"> Tribal lands</label>'+
        '<label><input type="checkbox" id="t_borders"> State borders</label>'+
        '<div style="border-top:1px solid var(--line);margin:6px 0 4px"></div>'+
        '<label><input type="checkbox" id="t_book" checked> Book Map locations</label>'+
        '<label><input type="checkbox" id="t_blbl"> Book Map Labels</label>'+
        '<label><input type="checkbox" id="t_plbl"> Place labels</label>'+
      '</div></div>';
    L.DomEvent.disableClickPropagation(d);L.DomEvent.disableScrollPropagation(d);return d;}});
  map.addControl(new LayersCtl());
  Array.prototype.forEach.call(document.querySelectorAll('.grphd'),function(h){h.onclick=function(){h.parentNode.classList.toggle('open');};});
  document.getElementById('base').onchange=function(e){map.removeLayer(curBase);curBase=bases[e.target.value].addTo(map);curBase.bringToBack();};
  document.getElementById('t_book').onchange=function(e){if(e.target.checked)bookLayer.addTo(map);else map.removeLayer(bookLayer);};
  document.getElementById('t_blbl').onchange=function(e){setBookLabels(e.target.checked);};
  document.getElementById('t_plbl').onchange=function(e){if(e.target.checked)placeLabels.addTo(map);else map.removeLayer(placeLabels);};
  document.getElementById('t_ix').onchange=function(e){ixOn=e.target.checked;recomputeIx();};

  // Public-lands (BLM Surface Management Agency) overlay
  map.createPane('smaPane');map.getPane('smaPane').style.zIndex=350;map.getPane('smaPane').style.filter='sepia(1) saturate(2.4) brightness(1.12) contrast(1.05)';
  var SMA_URL='https://gis.blm.gov/arcgis/rest/services/lands/BLM_Natl_SMA_Cached_without_PriUnk/MapServer';
  var sma=L.tileLayer(SMA_URL+'/tile/{z}/{y}/{x}',{pane:'smaPane',opacity:0.6,maxNativeZoom:16,maxZoom:22,attribution:'Surface Management Agency: BLM'});
  var smaLoaded=false;
  function loadSmaLegend(){if(smaLoaded)return;smaLoaded=true;var box=document.getElementById('smaLegend');
    box.innerHTML='<div class="smahd">Surface management</div><div class="smarow" style="color:var(--dim)">loading legend\u2026</div>';
    fetch(SMA_URL+'/legend?f=json').then(function(r){return r.json();}).then(function(j){
      var seen={},rows='';(j.layers||[]).forEach(function(ly){(ly.legend||[]).forEach(function(it){var lab=(it.label||'').trim();if(!lab||seen[lab])return;seen[lab]=1;
        rows+='<div class="smarow"><img src="data:'+(it.contentType||'image/png')+';base64,'+it.imageData+'"> '+lab+'</div>';});});
      box.innerHTML='<div class="smahd">Surface management</div>'+(rows||'<div class="smarow" style="color:var(--dim)">no legend returned</div>');
    }).catch(function(){box.innerHTML='<div class="smahd">Surface management</div><div class="smarow" style="color:var(--dim)">Legend blocked in this preview \u2014 the color-coded tiles still load in your browser (BLM, USFS, NPS, USFWS, Tribal/BIA, Reclamation, DOD, State).</div>';});}
  document.getElementById('t_sma').onchange=function(e){var box=document.getElementById('smaLegend');
    if(e.target.checked){sma.addTo(map);box.style.display='block';loadSmaLegend();}else{map.removeLayer(sma);box.style.display='none';}};
  // dim private land: draw ONLY private/unknown SMA polygons (BLM) and force them black,
  // so public land is left completely clear (base map fully visible)
  map.createPane('dimPrivPane');var dpp=map.getPane('dimPrivPane');dpp.style.zIndex=330;dpp.style.filter='brightness(0)';
  var PRIV_URL='https://gis.blm.gov/arcgis/rest/services/lands/BLM_Natl_SMA_PriUnk_Only_NoAccess/MapServer';
  var R3857=20037508.342789244;
  var EsriDyn=L.TileLayer.extend({getTileUrl:function(c){var n=Math.pow(2,c.z),span=(2*R3857)/n;
    var xmin=-R3857+c.x*span,xmax=xmin+span,ymax=R3857-c.y*span,ymin=ymax-span;
    return this._url+'/export?bbox='+xmin+','+ymin+','+xmax+','+ymax+'&bboxSR=3857&imageSR=3857&size=256,256&format=png32&transparent=true&'+(this.options.exp||'layers=show:5')+'&dpi=96&f=image';}});
  var dimPriv=new EsriDyn(PRIV_URL,{pane:'dimPrivPane',opacity:0.6,maxZoom:22,exp:'layers=show:5'});
  document.getElementById('t_dimpriv').onchange=function(e){if(e.target.checked)dimPriv.addTo(map);else map.removeLayer(dimPriv);};
  // Trails: USGS National Map managed trails (National Scenic/Historic = layer 11, all trails = layer 37), live per-tile
  map.createPane('trailPane');var tpane=map.getPane('trailPane');tpane.style.zIndex=357;tpane.style.filter='saturate(2.6) brightness(1.4) contrast(1.25) drop-shadow(0 0 1px #000)';
  var TRAIL_URL='https://carto.nationalmap.gov/arcgis/rest/services/transportation/MapServer';
  var trails=new EsriDyn(TRAIL_URL,{pane:'trailPane',opacity:0.95,maxZoom:22,exp:'layers=show:11,37'});
  function trailNoteUpd(){var nb=document.getElementById('trailNote');if(nb)nb.style.display=(map.hasLayer(trails)&&map.getZoom()<11)?'block':'none';}
  document.getElementById('t_trails').onchange=function(e){if(e.target.checked)trails.addTo(map);else{map.removeLayer(trails);document.getElementById('trailTip').style.display='none';}trailNoteUpd();};
  map.on('zoomend',trailNoteUpd);
  // hover a trail -> identify against the USGS service, show name + details + info link
  (function(){
    var tip=document.getElementById('trailTip'),tipOver=false,timer=null,tmc=map.getContainer();
    function esc(s){return (s||'').toString().replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
    tip.addEventListener('mouseenter',function(){tipOver=true;});
    tip.addEventListener('mouseleave',function(){tipOver=false;});
    function hideTip(){if(!tipOver)tip.style.display='none';}
    function identify(ll,cx,cy){
      var b=map.getBounds(),sz=map.getSize();
      var url=TRAIL_URL+'/identify?f=json&geometryType=esriGeometryPoint&sr=4326&tolerance=6&returnGeometry=false&layers=all:11,37'+
        '&geometry='+ll.lng+','+ll.lat+'&mapExtent='+b.getWest()+','+b.getSouth()+','+b.getEast()+','+b.getNorth()+'&imageDisplay='+sz.x+','+sz.y+',96';
      fetch(url).then(function(r){return r.json();}).then(function(d){
        var res=(d&&d.results)||[];if(!res.length){hideTip();return;}
        res.sort(function(a,b){return (a.layerId===11?0:1)-(b.layerId===11?0:1);});
        var r0=res[0],at=r0.attributes||{};
        function fa(re){for(var k in at){if(re.test(k)&&at[k]&&at[k]!=='Null'&&at[k]!=='null')return at[k].toString().trim();}return '';}
        var nm=(r0.value&&r0.value!=='Null'?r0.value:fa(/^name$|trail name/i)).trim();
        var num=fa(/number/i),surf=fa(/surface/i),scenic=(r0.layerId===11);
        if(!nm)nm=num?('Trail '+num):'Unnamed trail';
        var sub=[];if(scenic)sub.push('National Scenic/Historic');if(num&&nm.indexOf(num)<0)sub.push('#'+num);if(surf&&surf!=='Unknown')sub.push(surf);
        var q=encodeURIComponent((nm==='Unnamed trail'?(num?('trail '+num):'trail'):nm)+' trail');
        var href='https://www.google.com/maps/search/'+q+'/@'+ll.lat.toFixed(5)+','+ll.lng.toFixed(5)+',13z';
        tip.innerHTML='<div class="tn">'+esc(nm)+'</div>'+(sub.length?'<div class="ts">'+esc(sub.join(' \u00b7 '))+'</div>':'')+
          '<a href="'+href+'" target="_blank" rel="noopener">trail info \u2197</a>';
        tip.style.left=Math.min(cx+14,window.innerWidth-220)+'px';tip.style.top=Math.max(8,cy-12)+'px';tip.style.display='block';
      }).catch(function(){});
    }
    tmc.addEventListener('mousemove',function(ev){
      if(!map.hasLayer(trails)||map.getZoom()<11){tip.style.display='none';return;}
      if(tipOver)return;
      if(ev.target.closest&&ev.target.closest('.leaflet-control,#smaLegend,#trailTip,.leaflet-marker-icon'))return;
      clearTimeout(timer);var cx=ev.clientX,cy=ev.clientY,ll=map.mouseEventToLatLng(ev);
      timer=setTimeout(function(){identify(ll,cx,cy);},280);
    });
    map.on('movestart zoomstart',function(){tip.style.display='none';tipOver=false;});
  })();
  // Trailheads: designated federal trailheads (USGS structures layer 61), drawn as markers w/ name + info link
  map.createPane('thPane');map.getPane('thPane').style.zIndex=605;
  var TH_URL='https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer/61/query';
  var thLayer=L.geoJSON(null,{pane:'thPane',pointToLayer:function(f,ll){
      var p=f.properties||{},nm=(p.Name||p.name||'Trailhead').toString().trim()||'Trailhead';
      var m=L.circleMarker(ll,{pane:'thPane',radius:5,color:'#0b0b0b',weight:1.5,fillColor:'#ffd400',fillOpacity:1});
      m.bindTooltip(nm,{direction:'top',offset:[0,-4]});
      var q=encodeURIComponent(nm+' trailhead');
      var href='https://www.google.com/maps/search/'+q+'/@'+ll.lat.toFixed(5)+','+ll.lng.toFixed(5)+',13z';
      m.bindPopup('<b>'+nm.replace(/[&<>]/g,'')+'</b><br>Trailhead<br><a href="'+href+'" target="_blank" rel="noopener">trailhead info \u2197</a>');
      return m;}}),thOn=false;
  function refreshTH(){if(!thOn)return;var nb=document.getElementById('thNote');
    if(map.getZoom()<10){thLayer.clearLayers();if(nb)nb.style.display='block';return;}
    if(nb)nb.style.display='none';
    var b=map.getBounds(),env=b.getWest()+','+b.getSouth()+','+b.getEast()+','+b.getNorth();
    var url=TH_URL+'?f=geojson&where='+encodeURIComponent('1=1')+'&geometry='+encodeURIComponent(env)+
      '&geometryType=esriGeometryEnvelope&inSR=4326&outSR=4326&spatialRel=esriSpatialRelIntersects&returnGeometry=true&outFields=Name&resultRecordCount=2000';
    fetch(url).then(function(r){return r.json();}).then(function(g){thLayer.clearLayers();if(g&&g.features)thLayer.addData(g);}).catch(function(){});}
  document.getElementById('t_trailheads').onchange=function(e){thOn=e.target.checked;if(thOn){thLayer.addTo(map);refreshTH();}else{map.removeLayer(thLayer);thLayer.clearLayers();var nb=document.getElementById('thNote');if(nb)nb.style.display='none';}};
  map.on('moveend',function(){if(thOn)refreshTH();});
  // Snake River watershed — visual hierarchy: bold mainstem, medium tributaries, faint optional creek detail
  map.createPane('snakeNhdPane');var snp=map.getPane('snakeNhdPane');snp.style.zIndex=356;snp.style.filter='saturate(1.5) brightness(1.15)';
  map.createPane('snakeAccPane');var sap=map.getPane('snakeAccPane');sap.style.zIndex=359;sap.style.filter='drop-shadow(0 0 1px #fff200)';
  var NHD_URL='https://hydro.nationalmap.gov/arcgis/rest/services/nhd/MapServer';
  var snakeDef="REACHCODE LIKE '1704%' OR REACHCODE LIKE '1705%' OR REACHCODE LIKE '1706%' OR (GNIS_NAME = 'Columbia River' AND (REACHCODE LIKE '1707%' OR REACHCODE LIKE '1708%'))";
  var fineDef='('+snakeDef+") AND FCODE IN (46006,46000,55800)";  // perennial + river + artificial path; drops intermittent clutter
  var snakeExp='layers=show:4,6&layerDefs='+encodeURIComponent(JSON.stringify({"4":fineDef,"6":fineDef}));
  var snakeNhd=new EsriDyn(NHD_URL,{pane:'snakeNhdPane',opacity:0.4,maxZoom:22,exp:snakeExp});
  var snakeTrib=L.geoJSON(SNAKE_TRIB,{pane:'snakeAccPane',interactive:false,style:{color:'#ffe600',weight:1.6,opacity:0.95,lineJoin:'round',lineCap:'round'}});
  var snakeMain=L.geoJSON(SNAKE_MAIN,{pane:'snakeAccPane',interactive:false,style:{color:'#ffe600',weight:3.4,opacity:1,lineJoin:'round',lineCap:'round'}});
  var snakeOn=false,fineWant=false;
  function fineUpd(){var nb=document.getElementById('snakeFineNote');
    var show=snakeOn&&fineWant&&map.getZoom()>=9;
    if(show){if(!map.hasLayer(snakeNhd))snakeNhd.addTo(map);}else{if(map.hasLayer(snakeNhd))map.removeLayer(snakeNhd);}
    if(nb)nb.style.display=(snakeOn&&fineWant&&map.getZoom()<9)?'block':'none';}
  document.getElementById('t_snake').onchange=function(e){snakeOn=e.target.checked;
    if(snakeOn){snakeTrib.addTo(map);snakeMain.addTo(map);}else{map.removeLayer(snakeTrib);map.removeLayer(snakeMain);}
    fineUpd();};
  document.getElementById('t_snake_fine').onchange=function(e){fineWant=e.target.checked;fineUpd();};
  map.on('zoomend',fineUpd);
  // Weiser River (source -> Snake confluence): fetched live by name from NHD, drawn bright red
  map.createPane('weiserPane');var wpane=map.getPane('weiserPane');wpane.style.zIndex=361;wpane.style.filter='drop-shadow(0 0 1px #ff0000)';
  var WQ=function(layer){return NHD_URL+'/'+layer+'/query?where='+encodeURIComponent("GNIS_NAME='Weiser River'")+'&outFields=GNIS_NAME&returnGeometry=true&outSR=4326&resultRecordCount=2000&f=geojson';};
  var weiserLayer=null,weiserLoading=false;
  function wNote(t){var nb=document.getElementById('weiserNote');if(nb){nb.textContent=t||'';nb.style.display=t?'block':'none';}}
  function showWeiser(){
    if(weiserLayer){weiserLayer.addTo(map);wNote('');return;}
    if(weiserLoading)return;weiserLoading=true;wNote('loading\u2026');
    fetch(WQ(4)).then(function(r){return r.json();}).then(function(g){
      if(g&&g.features&&g.features.length)return g;
      return fetch(WQ(6)).then(function(r){return r.json();});
    }).then(function(g){
      weiserLoading=false;
      if(!g||!g.features||!g.features.length){wNote('not found');return;}
      weiserLayer=L.geoJSON(g,{pane:'weiserPane',interactive:false,style:{color:'#ff1111',weight:3.4,opacity:1,lineJoin:'round',lineCap:'round'}});
      if(document.getElementById('t_weiser').checked){weiserLayer.addTo(map);wNote('');}
    }).catch(function(){weiserLoading=false;wNote('load failed');});
  }
  document.getElementById('t_weiser').onchange=function(e){if(e.target.checked)showWeiser();else{if(weiserLayer)map.removeLayer(weiserLayer);wNote('');}};
  // Peaks by elevation: OSM natural=peak nodes within view, filtered to the elevation band, brightly marked
  map.createPane('peakPane');var pkp=map.getPane('peakPane');pkp.style.zIndex=620;pkp.style.filter='drop-shadow(0 0 3px #ff1ecb)';
  var peakLayer=L.layerGroup(),peaksOn=false,peakBusy=false,peakTimer=null;
  var OVERPASS=['https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter'];
  function peakNote(t){var nb=document.getElementById('peakNote');if(nb){if(t){nb.textContent=t;nb.style.display='block';}else nb.style.display='none';}}
  function refreshPeaks(){
    if(!peaksOn)return;
    if(map.getZoom()<8){peakLayer.clearLayers();peakNote('zoom in to load peaks');return;}
    var mn=parseFloat(document.getElementById('pkMin').value),mx=parseFloat(document.getElementById('pkMax').value);
    if(isNaN(mn))mn=-1e9;if(isNaN(mx))mx=1e9;if(mn>mx){var t=mn;mn=mx;mx=t;}
    var mnM=mn/3.28084,mxM=mx/3.28084;  // inputs are feet; OSM ele is meters
    var b=map.getBounds(),bbox=b.getSouth().toFixed(5)+','+b.getWest().toFixed(5)+','+b.getNorth().toFixed(5)+','+b.getEast().toFixed(5);
    var q='[out:json][timeout:25];node["natural"~"peak|volcano"]["ele"]('+bbox+');out body;';
    peakNote('loading peaks\u2026');peakBusy=true;
    var tries=0;
    function go(){var url=OVERPASS[tries%OVERPASS.length]+'?data='+encodeURIComponent(q);
      fetch(url).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){
        peakBusy=false;peakLayer.clearLayers();
        var els=(d&&d.elements)||[],n=0;
        els.forEach(function(el){
          var raw=(el.tags&&el.tags.ele||'').toString().replace(',','.');var ele=parseFloat(raw);
          if(isNaN(ele)||ele<mnM||ele>mxM)return;n++;
          var ft=Math.round(ele*3.28084);
          var nm=(el.tags&&(el.tags.name||el.tags['name:en']))||'';
          var m=L.circleMarker([el.lat,el.lon],{pane:'peakPane',radius:6,color:'#3b0030',weight:1.5,fillColor:'#ff1ecb',fillOpacity:1});
          m.bindTooltip((nm?nm+' \u00b7 ':'')+ft+' ft',{className:'pk-lbl',direction:'top',offset:[0,-5],permanent:true});
          var q2=encodeURIComponent((nm||'peak')+' summit');
          m.bindPopup('<b>'+(nm||'Peak').replace(/[&<>]/g,'')+'</b><br>'+ft+' ft ('+Math.round(ele)+' m)<br><a href="https://www.google.com/maps/search/'+q2+'/@'+el.lat.toFixed(5)+','+el.lon.toFixed(5)+',13z" target="_blank" rel="noopener">peak info \u2197</a>');
          peakLayer.addLayer(m);
        });
        peakNote(n?'':'no peaks in range here');
      }).catch(function(){tries++;if(tries<OVERPASS.length){go();}else{peakBusy=false;peakNote('peak service busy \u2014 try again');}});
    }
    go();
  }
  document.getElementById('t_peaks').onchange=function(e){peaksOn=e.target.checked;if(peaksOn){peakLayer.addTo(map);refreshPeaks();}else{map.removeLayer(peakLayer);peakLayer.clearLayers();peakNote('');}};
  ['pkMin','pkMax'].forEach(function(id){document.getElementById(id).addEventListener('change',function(){if(peaksOn)refreshPeaks();});});
  map.on('moveend',function(){if(!peaksOn)return;clearTimeout(peakTimer);peakTimer=setTimeout(refreshPeaks,350);});
  // ZIP code outlines + labels (Census 2020 ZCTA boundaries, fetched live for the embedded list)
  map.createPane('zipPane');map.getPane('zipPane').style.zIndex=359;
  var ZIP_URL='https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/PUMA_TAD_TAZ_UGA_ZCTA/MapServer/4/query';
  var zipLayer=null,zipLoading=false;
  function zipNote(t){var nb=document.getElementById('zipNote');if(nb){if(t){nb.textContent=t;nb.style.display='block';}else nb.style.display='none';}}
  function showZips(){
    if(zipLayer){zipLayer.addTo(map);try{map.fitBounds(zipLayer.getBounds(),{padding:[30,30]});}catch(e){}zipNote('');return;}
    if(zipLoading)return;zipLoading=true;zipNote('loading ZIP boundaries\u2026');
    var where="GEOID IN ("+ZIP_LIST.map(function(z){return "'"+z+"'";}).join(',')+")";
    var url=ZIP_URL+'?where='+encodeURIComponent(where)+'&outFields=GEOID&returnGeometry=true&outSR=4326&geometryPrecision=5&f=geojson';
    fetch(url).then(function(r){return r.json();}).then(function(g){
      zipLoading=false;
      if(!g||!g.features||!g.features.length){zipNote('no ZIP boundaries returned');return;}
      zipLayer=L.geoJSON(g,{pane:'zipPane',style:{color:'#19e0ff',weight:2,opacity:.95,fillColor:'#19e0ff',fillOpacity:.06},
        onEachFeature:function(f,lyr){var z=(f.properties&&(f.properties.GEOID||f.properties.ZCTA5))||'';
          if(z)lyr.bindTooltip(z,{permanent:true,direction:'center',className:'zip-lbl'});
          lyr.bindPopup('ZIP '+z);}}).addTo(map);
      var found={};(g.features||[]).forEach(function(f){var z=f.properties&&(f.properties.GEOID||f.properties.ZCTA5);if(z)found[z]=1;});
      var miss=ZIP_LIST.filter(function(z){return !found[z];});
      try{map.fitBounds(zipLayer.getBounds(),{padding:[30,30]});}catch(e){}
      zipNote(miss.length?('loaded '+Object.keys(found).length+'/'+ZIP_LIST.length+'; missing '+miss.join(', ')):'');
    }).catch(function(){zipLoading=false;zipNote('ZIP service busy \u2014 try again');});
  }
  document.getElementById('t_zips').onchange=function(e){if(e.target.checked)showZips();else{if(zipLayer)map.removeLayer(zipLayer);zipNote('');}};
  // Elevation at cursor, in feet (USGS EPQS) \u2014 works over any basemap including OpenTopoMap
  (function(){var box=document.getElementById('eleRead'),eleOn=false,etimer=null,mc2=map.getContainer(),seq=0;
    var et=document.getElementById('t_ele');if(et)et.onchange=function(e){eleOn=e.target.checked;if(!eleOn)box.style.display='none';};
    function query(ll,cx,cy){var my=++seq;
      var url='https://epqs.nationalmap.gov/v1/json?x='+ll.lng.toFixed(6)+'&y='+ll.lat.toFixed(6)+'&units=Feet&wkid=4326&includeDate=false';
      fetch(url).then(function(r){return r.json();}).then(function(d){if(my!==seq||!eleOn)return;
        var v=parseFloat(d&&d.value);if(isNaN(v)||v<-99999){box.style.display='none';return;}
        box.textContent='\u2248 '+Math.round(v).toLocaleString()+' ft';
        box.style.left=Math.min(cx+14,window.innerWidth-120)+'px';box.style.top=(cy+16)+'px';box.style.display='block';
      }).catch(function(){});}
    mc2.addEventListener('mousemove',function(ev){if(!eleOn)return;
      if(ev.target.closest&&ev.target.closest('.leaflet-control,#panel,#smaLegend,#trailTip'))return;
      clearTimeout(etimer);var cx=ev.clientX,cy=ev.clientY,ll=map.mouseEventToLatLng(ev);
      etimer=setTimeout(function(){query(ll,cx,cy);},400);});
    map.on('movestart zoomstart',function(){if(eleOn)box.style.display='none';});
    mc2.addEventListener('mouseleave',function(){box.style.display='none';});})();
  // dim limited-access lands (PAD-US Public Access = Restricted or Closed): gated/permit/seasonal/day-use, military, etc.
  map.createPane('accessPane');map.getPane('accessPane').style.zIndex=331;
  var ACCESS_URL='https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/PADUS_Public_Access/FeatureServer/0/query';
  var accessLayer=L.geoJSON(null,{pane:'accessPane',interactive:false,style:{stroke:false,fillColor:'#000',fillOpacity:.55}}),accessOn=false;
  function refreshAccess(){if(!accessOn)return;var box=document.getElementById('accessNote');
    if(map.getZoom()<7){accessLayer.clearLayers();if(box)box.style.display='block';return;}
    if(box)box.style.display='none';
    var b=map.getBounds(),env=b.getWest()+','+b.getSouth()+','+b.getEast()+','+b.getNorth();
    var off=(360/(256*Math.pow(2,map.getZoom())))*1.5;
    var url=ACCESS_URL+'?f=geojson&where='+encodeURIComponent("Pub_Access IN ('RA','XA')")+
      '&geometry='+encodeURIComponent(env)+'&geometryType=esriGeometryEnvelope&inSR=4326&outSR=4326'+
      '&spatialRel=esriSpatialRelIntersects&returnGeometry=true&maxAllowableOffset='+off+'&resultRecordCount=2000&outFields=Pub_Access';
    fetch(url).then(function(r){return r.json();}).then(function(g){accessLayer.clearLayers();if(g&&g.features)accessLayer.addData(g);}).catch(function(){});}
  document.getElementById('t_access').onchange=function(e){accessOn=e.target.checked;if(accessOn){accessLayer.addTo(map);refreshAccess();}else{map.removeLayer(accessLayer);accessLayer.clearLayers();var nb=document.getElementById('accessNote');if(nb)nb.style.display='none';}};
  map.on('moveend',function(){if(accessOn)refreshAccess();});

  // ---- rare-mammal approximate ranges (illustrative, not survey data) ----
  map.createPane('rarePane');map.getPane('rarePane').style.zIndex=355;
  function rpoly(coords,color,nm,op,cls){return L.polygon(coords,{pane:'rarePane',className:cls,color:color,weight:2.4,opacity:1,fillColor:color,fillOpacity:(op||0.16)});}
  var rare={};
  rare.wolv=L.layerGroup([
    rpoly([[48.9,-114.6],[48.2,-112.3],[45.0,-109.3],[43.4,-109.9],[43.2,-111.2],[44.2,-114.8],[45.5,-115.6],[47.2,-116.1],[48.6,-115.2]],'#ff7e29','Wolverine \u2014 N. Rockies (approx.)',0.16,'gl_wolv'),
    rpoly([[49.0,-121.9],[48.0,-120.7],[47.1,-121.0],[47.5,-121.9],[48.5,-122.0]],'#ff7e29','Wolverine \u2014 N. Cascades (approx.)',0.16,'gl_wolv')
  ]);
  rare.redfox=L.layerGroup([
    rpoly([[40.6,-121.5],[40.3,-121.2],[38.0,-119.4],[37.6,-119.0],[37.5,-119.4],[38.1,-119.8],[40.2,-121.7]],'#ff2d78','Sierra Nevada red fox \u2014 Sierra crest (approx.)',0.16,'gl_redfox'),
    rpoly([[45.4,-121.8],[45.3,-121.5],[42.9,-122.0],[42.8,-122.3],[43.0,-122.3],[45.3,-122.0]],'#ff2d78','Sierra Nevada red fox \u2014 OR Cascades (approx.)',0.16,'gl_redfox')
  ]);
  var ferretSites=[[35.55,-113.10,'Aubrey Valley, AZ'],[35.60,-112.90,'Espee Ranch, AZ'],[42.05,-106.25,'Shirley Basin, WY'],[47.62,-108.20,'UL Bend, MT'],[40.30,-109.30,'Coyote Basin, UT/CO'],[39.83,-104.86,'Rocky Mtn Arsenal, CO'],[43.57,-103.48,'Wind Cave, SD'],[43.75,-102.30,'Conata Basin, SD']];
  rare.ferret=L.layerGroup(ferretSites.map(function(s){return L.circle([s[0],s[1]],{pane:'rarePane',className:'gl_ferret',radius:28000,color:'#2bffb0',weight:2.4,opacity:1,fillColor:'#2bffb0',fillOpacity:.2}).bindTooltip('Black-footed ferret \u2014 '+s[2]+' (reintro. site)',{sticky:true});}));
  rare.marten=L.layerGroup([
    rpoly([[49.0,-121.9],[48.0,-120.6],[46.6,-121.2],[46.6,-121.9],[47.6,-121.8],[48.7,-121.95]],'#c45cff','Marten \u2014 WA Cascades (approx.)',0.16,'gl_marten'),
    rpoly([[45.6,-121.9],[45.5,-121.5],[43.0,-122.0],[42.0,-122.3],[42.0,-121.9],[43.2,-121.6],[45.4,-121.6]],'#c45cff','Marten \u2014 OR Cascades (approx.)',0.16,'gl_marten'),
    rpoly([[40.5,-121.5],[39.5,-120.2],[37.5,-118.8],[36.5,-118.2],[36.3,-118.5],[37.4,-119.3],[39.3,-120.6],[40.3,-121.6]],'#c45cff','Marten \u2014 Sierra Nevada (approx.)',0.16,'gl_marten'),
    rpoly([[49.0,-115.5],[49.0,-113.5],[45.0,-109.5],[43.4,-109.8],[43.3,-111.3],[44.5,-114.8],[45.8,-116.2],[47.5,-116.3],[48.7,-116.0]],'#c45cff','Marten \u2014 N. Rockies (approx.)',0.16,'gl_marten'),
    rpoly([[40.9,-106.6],[40.5,-105.6],[37.5,-106.0],[37.4,-107.8],[38.5,-108.0],[39.5,-107.2],[40.6,-106.9]],'#c45cff','Marten \u2014 Colorado Rockies (approx.)',0.16,'gl_marten'),
    rpoly([[41.3,-111.5],[40.6,-110.4],[40.3,-110.8],[40.6,-111.6],[41.2,-111.7]],'#c45cff','Marten \u2014 Uinta/Wasatch (approx.)',0.16,'gl_marten')
  ]);
  rare.lynx=L.layerGroup([
    rpoly([[49.0,-116.5],[49.0,-113.0],[47.0,-112.8],[46.3,-114.5],[47.2,-116.4],[48.5,-116.6]],'#19e0ff','Canada lynx \u2014 NW Montana / N Idaho (approx.)',0.16,'gl_lynx'),
    rpoly([[45.2,-111.2],[44.9,-109.6],[43.6,-109.8],[43.5,-110.8],[44.2,-111.3]],'#19e0ff','Canada lynx \u2014 Greater Yellowstone (approx.)',0.16,'gl_lynx'),
    rpoly([[49.0,-121.6],[48.0,-120.4],[47.6,-120.9],[48.3,-121.6]],'#19e0ff','Canada lynx \u2014 N. Cascades (approx.)',0.16,'gl_lynx'),
    rpoly([[39.0,-107.3],[38.2,-106.3],[37.3,-106.6],[37.3,-108.0],[38.0,-108.2],[38.8,-107.6]],'#19e0ff','Canada lynx \u2014 San Juans, CO (reintro., approx.)',0.16,'gl_lynx')
  ]);
  // American pika (Ochotona princeps) - high-elevation talus across the western mountains (approx.)
  rare.pika=L.layerGroup([
    rpoly([[40.5,-121.4],[39.3,-120.1],[38.0,-119.2],[36.5,-118.2],[36.4,-118.6],[37.6,-119.4],[39.2,-120.6],[40.3,-121.6]],'#b6ff2e','American pika \u2014 Sierra Nevada (approx.)',0.16,'gl_pika'),
    rpoly([[49.0,-121.8],[47.0,-121.0],[44.0,-121.7],[42.0,-122.2],[42.2,-122.4],[44.2,-122.0],[47.2,-121.4],[48.9,-122.0]],'#b6ff2e','American pika \u2014 Cascades (approx.)',0.16,'gl_pika'),
    rpoly([[49.0,-115.3],[48.0,-112.5],[45.0,-109.5],[43.6,-110.0],[43.5,-111.4],[44.6,-114.6],[46.0,-116.0],[47.6,-116.2],[48.8,-115.9]],'#b6ff2e','American pika \u2014 N. Rockies (approx.)',0.16,'gl_pika'),
    rpoly([[45.2,-111.0],[44.8,-109.6],[43.0,-109.6],[42.8,-110.9],[43.8,-111.2],[44.6,-111.2]],'#b6ff2e','American pika \u2014 Greater Yellowstone / Tetons (approx.)',0.16,'gl_pika'),
    rpoly([[43.4,-109.9],[42.3,-108.8],[42.0,-109.6],[42.9,-110.5],[43.3,-110.3]],'#b6ff2e','American pika \u2014 Wind River / Wyoming ranges (approx.)',0.16,'gl_pika'),
    rpoly([[41.3,-111.5],[40.5,-110.3],[40.2,-111.0],[40.6,-111.8],[41.2,-111.8]],'#b6ff2e','American pika \u2014 Uinta / Wasatch (approx.)',0.16,'gl_pika'),
    rpoly([[41.0,-106.4],[40.3,-105.5],[37.4,-105.9],[37.3,-107.9],[38.6,-108.1],[39.7,-107.2],[40.6,-106.8]],'#b6ff2e','American pika \u2014 Colorado Rockies (approx.)',0.16,'gl_pika'),
    rpoly([[41.5,-115.5],[40.0,-114.3],[38.6,-115.9],[39.0,-117.4],[40.5,-117.0],[41.4,-115.7]],'#b6ff2e','American pika \u2014 Great Basin ranges (approx., patchy)',0.16,'gl_pika'),
    rpoly([[37.0,-105.2],[35.8,-105.4],[35.7,-106.0],[36.5,-106.2],[37.0,-105.6]],'#b6ff2e','American pika \u2014 Sangre de Cristo, N. NM (approx.)',0.16,'gl_pika')
  ]);
  // High grizzly activity = core occupied recovery ecosystems in the Lower 48 (approx.)
  rare.griz=L.layerGroup([
    rpoly([[45.6,-111.6],[45.3,-109.4],[44.0,-108.7],[42.6,-109.6],[42.4,-111.0],[43.2,-112.2],[44.4,-112.4],[45.2,-112.0]],'#ff3b3b','Grizzly \u2014 Greater Yellowstone Ecosystem (high)',0.18,'gl_griz'),
    rpoly([[49.0,-112.3],[48.9,-112.0],[47.0,-112.2],[46.7,-113.2],[47.2,-114.4],[48.3,-114.6],[49.0,-114.4]],'#ff3b3b','Grizzly \u2014 Northern Continental Divide / Glacier (high)',0.18,'gl_griz'),
    rpoly([[49.0,-115.4],[48.9,-115.0],[48.0,-115.3],[48.0,-116.2],[48.8,-116.4]],'#ff3b3b','Grizzly \u2014 Cabinet\u2013Yaak Ecosystem',0.18,'gl_griz'),
    rpoly([[49.0,-116.6],[48.9,-116.3],[48.3,-116.5],[48.3,-117.3],[49.0,-117.2]],'#ff3b3b','Grizzly \u2014 Selkirk Ecosystem',0.18,'gl_griz')
  ]);
  function rareTog(id,layer){document.getElementById(id).onchange=function(e){if(e.target.checked)layer.addTo(map);else map.removeLayer(layer);};}
  rareTog('t_wolv',rare.wolv);rareTog('t_redfox',rare.redfox);rareTog('t_ferret',rare.ferret);rareTog('t_marten',rare.marten);rareTog('t_lynx',rare.lynx);rareTog('t_pika',rare.pika);rareTog('t_griz',rare.griz);

  // ---- lat/long graticule ----
  map.createPane('gridPane');map.getPane('gridPane').style.zIndex=360;
  var gridLayer=L.layerGroup(),gridOn=false,gridStep=1.0;
  function fmtDeg(v,isLat){var dec=(gridStep===0.25)?2:(gridStep<1?1:0);var a=Math.abs(v).toFixed(dec);return a+'\u00b0'+(isLat?(v>=0?'N':'S'):(v>=0?'E':'W'));}
  function drawGrid(){gridLayer.clearLayers();if(!gridOn)return;var b=map.getBounds(),s=gridStep;
    var n0=Math.floor(b.getSouth()/s),n1=Math.ceil(b.getNorth()/s),e0=Math.floor(b.getWest()/s),e1=Math.ceil(b.getEast()/s);
    var latN=n1-n0+1,lngN=e1-e0+1;if(latN+lngN>1500)return;
    var W=b.getWest(),E=b.getEast(),S=b.getSouth(),N=b.getNorth(),i,v;
    for(i=n0;i<=n1;i++){v=Math.round(i*s*1e6)/1e6;
      L.polyline([[v,W],[v,E]],{pane:'gridPane',color:'#000',weight:.6,opacity:.5,interactive:false}).addTo(gridLayer);
      if(latN<=90)L.marker([v,W],{pane:'gridPane',interactive:false,icon:L.divIcon({className:'grid-lbl',iconSize:[0,0],html:fmtDeg(v,true)})}).addTo(gridLayer);}
    for(i=e0;i<=e1;i++){v=Math.round(i*s*1e6)/1e6;
      L.polyline([[S,v],[N,v]],{pane:'gridPane',color:'#000',weight:.6,opacity:.5,interactive:false}).addTo(gridLayer);
      if(lngN<=90)L.marker([N,v],{pane:'gridPane',interactive:false,icon:L.divIcon({className:'grid-lbl',iconSize:[0,0],html:fmtDeg(v,false)})}).addTo(gridLayer);}}
  document.getElementById('t_grid').onchange=function(e){gridOn=e.target.checked;if(gridOn){gridLayer.addTo(map);}else{map.removeLayer(gridLayer);document.getElementById('curCoord').style.display='none';}drawGrid();};
  document.getElementById('grid_step').onchange=function(e){gridStep=parseFloat(e.target.value);drawGrid();};
  map.on('moveend zoomend',drawGrid);

  // ---- live cursor coordinate ----
  map.on('mousemove',function(e){var el=document.getElementById('curCoord');if(!gridOn){el.style.display='none';return;}el.style.display='block';el.style.left=(e.originalEvent.clientX-el.offsetWidth-14)+'px';el.style.top=(e.originalEvent.clientY-6)+'px';el.textContent=e.latlng.lat.toFixed(4)+', '+e.latlng.lng.toFixed(4);});
  map.on('mouseout',function(){document.getElementById('curCoord').style.display='none';});

  // ---- focus areas ----
  map.createPane('borderPane');map.getPane('borderPane').style.zIndex=362;
  map.createPane('blackoutPane');map.getPane('blackoutPane').style.zIndex=366;
  var bordersLayer=L.geoJSON(STATES,{pane:'borderPane',interactive:false,style:{color:'#ffffff',weight:1,opacity:.7,fill:false}});
  document.getElementById('t_borders').onchange=function(e){if(e.target.checked)bordersLayer.addTo(map);else map.removeLayer(bordersLayer);};
  // time zones (neon) - Pacific cyan, Mountain magenta
  map.createPane('tzMtnPane');var tzmp=map.getPane('tzMtnPane');tzmp.style.zIndex=367;tzmp.style.filter='drop-shadow(0 0 2px #ff2bd6) drop-shadow(0 0 5px #ff2bd6)';
  map.createPane('tzPacPane');var tzpp=map.getPane('tzPacPane');tzpp.style.zIndex=368;tzpp.style.filter='drop-shadow(0 0 2px #00e5ff) drop-shadow(0 0 5px #00e5ff)';
  var tzPac=L.geoJSON({type:'Feature',geometry:TZ_PAC},{pane:'tzPacPane',interactive:false,style:{color:'#00e5ff',weight:2.2,opacity:.95,fillColor:'#00e5ff',fillOpacity:.14}});
  var tzMtn=L.geoJSON({type:'Feature',geometry:TZ_MTN},{pane:'tzMtnPane',interactive:false,style:{color:'#ff2bd6',weight:2.2,opacity:.95,fillColor:'#ff2bd6',fillOpacity:.14}});
  document.getElementById('t_tz').onchange=function(e){if(e.target.checked){tzMtn.addTo(map);tzPac.addTo(map);}else{map.removeLayer(tzMtn);map.removeLayer(tzPac);}};
  // book-wide NSEW casts (lazy-built; kept out of the intersection engine for performance)
  map.createPane('castPane');var cp=map.getPane('castPane');cp.style.zIndex=408;cp.style.filter='drop-shadow(0 0 1.5px #faff00) drop-shadow(0 0 3px #faff00)';
  var castTrue=null,castMag=null;
  function buildCastAll(magnetic){var g=L.layerGroup(),col='#faff00';
    bookPts.forEach(function(b){var P=project(b.lat,b.lng);[0,90,180,270].forEach(function(base){
      var th=magnetic?n360(base+DECL):base;var u=unproj(halfLine(P,th));
      L.polyline([[b.lat,b.lng],[u.lat,u.lng]],{pane:'castPane',color:col,weight:2,opacity:.9,interactive:false}).addTo(g);});});
    return g;}
  document.getElementById('t_castT').onchange=function(e){if(e.target.checked){if(!castTrue)castTrue=buildCastAll(false);castTrue.addTo(map);}else if(castTrue)map.removeLayer(castTrue);};
  document.getElementById('t_castM').onchange=function(e){if(e.target.checked){if(!castMag)castMag=buildCastAll(true);castMag.addTo(map);}else if(castMag)map.removeLayer(castMag);};
  // dim tribal lands (Census Federal American Indian Reservations)
  map.createPane('tribalPane');map.getPane('tribalPane').style.zIndex=356;
  var tribalLayer=L.geoJSON(null,{pane:'tribalPane',interactive:false,style:{stroke:false,fillColor:'#000',fillOpacity:.4}}),tribalOn=false;
  function refreshTribal(){if(!tribalOn||map.getZoom()<4)return;var b=map.getBounds();
    var env=b.getWest()+','+b.getSouth()+','+b.getEast()+','+b.getNorth();
    fetch('https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/AIANNHA/MapServer/2/query?f=geojson&where=1%3D1&returnGeometry=true&inSR=4326&outSR=4326&geometryType=esriGeometryEnvelope&spatialRel=esriSpatialRelIntersects&geometry='+encodeURIComponent(env))
      .then(function(r){return r.json();}).then(function(g){tribalLayer.clearLayers();if(g&&g.features)tribalLayer.addData(g);}).catch(function(){});}
  document.getElementById('t_tribal').onchange=function(e){tribalOn=e.target.checked;if(tribalOn){tribalLayer.addTo(map);refreshTribal();}else{map.removeLayer(tribalLayer);tribalLayer.clearLayers();}};
  map.on('moveend',function(){if(tribalOn)refreshTribal();});
  var blackouts={};
  function setBlackout(ab,on){
    if(on){if(!blackouts[ab]){blackouts[ab]=L.geoJSON({type:'FeatureCollection',features:STATES.features.filter(function(f){return f.id===ab;})},{pane:'blackoutPane',interactive:false,style:{stroke:false,fillColor:'#000',fillOpacity:.5}});}blackouts[ab].addTo(map);}
    else if(blackouts[ab]){map.removeLayer(blackouts[ab]);}
  }
  // states in play (user-selectable). Everything else is permanently blacked out by its own shape.
  var huntSet={WA:1,OR:1,CA:1,NV:1,ID:1,MT:1,WY:1,UT:1,CO:1,AZ:1,NM:1,AK:1};
  // Outside BTME Map = the US states outside the in-play area, dimmed by their own shapes (default on)
  var permaLayer=L.geoJSON({type:'FeatureCollection',features:STATES.features.filter(function(f){return !huntSet[f.id];})},
    {pane:'blackoutPane',interactive:false,style:{color:'#000',weight:.5,opacity:.35,fillColor:'#000',fillOpacity:.5}}).addTo(map);
  document.getElementById('t_outside').onchange=function(e){if(e.target.checked)permaLayer.addTo(map);else map.removeLayer(permaLayer);};
  // Canada / Mexico dimmed by their true outlines (default on)
  var canadaMask=L.geoJSON({type:'Feature',geometry:CANADA},{pane:'blackoutPane',interactive:false,style:{stroke:false,fillColor:'#000',fillOpacity:.55}}).addTo(map);
  document.getElementById('t_canada').onchange=function(e){if(e.target.checked)canadaMask.addTo(map);else map.removeLayer(canadaMask);};
  var mexicoMask=L.geoJSON({type:'Feature',geometry:MEXICO},{pane:'blackoutPane',interactive:false,style:{stroke:false,fillColor:'#000',fillOpacity:.55}}).addTo(map);
  document.getElementById('t_mexico').onchange=function(e){if(e.target.checked)mexicoMask.addTo(map);else map.removeLayer(mexicoMask);};
  // Dim all hunt-state land except the 41.8\u201343.2\u00b0N latitude band (which is left clear)
  (function(){var box=document.getElementById('stateBlackout');
    var fs=STATES.features.slice().filter(function(f){return huntSet[f.id];}).sort(function(a,b){return a.properties.name<b.properties.name?-1:1;});
    var elim={CO:1,OR:1};
    fs.forEach(function(f){var ab=f.id;var lab=document.createElement('label');lab.title=f.properties.name;
      lab.innerHTML='<input type="checkbox" data-st="'+ab+'"'+(elim[ab]?' checked':'')+'> '+ab;box.appendChild(lab);});
    box.querySelectorAll('input[data-st]').forEach(function(cb){cb.onchange=function(){setBlackout(cb.dataset.st,cb.checked);};});
    Object.keys(elim).forEach(function(ab){setBlackout(ab,true);});
  })();

  // ---- edge-pan ----
  var edgePan=true,panVec={x:0,y:0},panTimer=null,EDGE=58;
  function startPan(){if(!panTimer)panTimer=setInterval(function(){if(panVec.x||panVec.y)map.panBy([panVec.x,panVec.y],{animate:false});},30);}
  function stopPan(){if(panTimer){clearInterval(panTimer);panTimer=null;}panVec={x:0,y:0};}
  var mc=map.getContainer();
  mc.addEventListener('mousemove',function(ev){
    if(!edgePan||dragging){stopPan();return;}
    if(ev.target.closest&&ev.target.closest('.leaflet-control,#smaLegend')){stopPan();return;}
    var r=mc.getBoundingClientRect(),x=ev.clientX-r.left,y=ev.clientY-r.top,w=r.width,h=r.height,S=16,TILT=0.95,cl=function(v){return v<0?0:v>1?1:v;};
    // perpendicular ("straight") speed from proximity to each edge
    var pT=cl((EDGE-y)/EDGE),pB=cl((y-(h-EDGE))/EDGE),pL=cl((EDGE-x)/EDGE),pR=cl((x-(w-EDGE))/EDGE);
    var svY=S*(pB-pT),svX=S*(pR-pL);
    // position along the frame relative to center (-1..1): drives the tilt toward a corner
    var ax=(x/w-0.5)*2,ay=(y/h-0.5)*2;
    // when scrolling vertically, tilt left/right by how close the cursor is to a side; and vice-versa
    var vx=svX+TILT*Math.abs(svY)*ax, vy=svY+TILT*Math.abs(svX)*ay;
    panVec={x:vx,y:vy};if(vx||vy)startPan();else stopPan();});
  mc.addEventListener('mouseleave',stopPan);
  document.getElementById('t_edge').onchange=function(e){edgePan=e.target.checked;if(!edgePan)stopPan();};

  // ---- drop a manual pin at center (movable, named) ----
  document.getElementById('dropBtn').onclick=function(){var c=map.getCenter();
    var nm=prompt('Name this pin:','Pin '+(userPts.length+1));if(nm===null)return;
    var r=addUserPoint(c.lat,c.lng,nm||('Pin '+(userPts.length+1)));selectPoint(r);};

  // ---- Clue Clusters ----
  map.createPane('clPane');map.getPane('clPane').style.zIndex=620;
  var clusters=[],activeCl=null,clid=0,clColors=['#ffd166','#06d6a0','#ef476f','#118ab2','#f78c6b','#c77dff','#43aa8b','#ff9f1c'];
  function clById(id){for(var k=0;k<clusters.length;k++)if(clusters[k].id===id)return clusters[k];return null;}
  function clusterDrawings(c){return overlays.filter(function(o){return o.clusterId===c.id;});}
  function clTryAdd(name,lat,lng){if(!activeCl)return;
    var dup=activeCl.places.some(function(p){return p.name===name&&Math.abs(p.lat-lat)<1e-6&&Math.abs(p.lng-lng)<1e-6;});
    if(dup)return;activeCl.places.push({name:name,lat:lat,lng:lng});renderBuilder();}
  function syncClName(){var i=document.getElementById('clName');if(i&&activeCl)activeCl.name=i.value;}
  function newCluster(){activeCl={id:++clid,name:'',color:clColors[clusters.length%clColors.length],places:[]};renderBuilder();refreshFinder();}
  function cancelCluster(){if(activeCl){clusterDrawings(activeCl).forEach(function(o){o.clusterId=null;});renderOverlays();}activeCl=null;renderBuilder();refreshFinder();}
  function removeClPlace(i){if(!activeCl)return;syncClName();activeCl.places.splice(i,1);renderBuilder();refreshFinder();}
  function addClusterMarker(c,p){var m=L.circleMarker([p.lat,p.lng],{pane:'clPane',radius:6,color:c.color,weight:2,fillColor:c.color,fillOpacity:.85});
    m.bindTooltip(c.name+': '+p.name,{direction:'right',className:'bk-lbl',offset:[7,0]});m.on('click',function(){selectPoint(p);clTryAdd(p.name,p.lat,p.lng);});c.layer.addLayer(m);}
  function buildClusterLayer(c){if(c.layer)map.removeLayer(c.layer);c.layer=L.layerGroup();c.places.forEach(function(p){addClusterMarker(c,p);});if(c.visible!==false)c.layer.addTo(map);}
  function setClusterVisible(c,vis){c.visible=vis;if(vis)c.layer.addTo(map);else map.removeLayer(c.layer);
    clusterDrawings(c).forEach(function(o){o.visible=vis;if(vis)o.poly.addTo(ovLayer);else ovLayer.removeLayer(o.poly);});renderOverlays();recomputeIx();}
  function saveCluster(){if(!activeCl)return;syncClName();
    if(!activeCl.name.trim()){flash('Name the cluster');return;}
    if(!activeCl.places.length&&!clusterDrawings(activeCl).length){flash('Add a place or a drawing first');return;}
    var c=activeCl;c.name=c.name.trim();c.visible=true;buildClusterLayer(c);
    clusters.push(c);activeCl=null;renderBuilder();renderClusters();renderPtList();renderOverlays();flash('Saved cluster "'+c.name+'"');refreshFinder();}
  function renderBuilder(){var el=document.getElementById('clBuilder'),nb=document.getElementById('clNew');
    if(!activeCl){el.innerHTML='';nb.style.display='';return;}
    nb.style.display='none';
    var rows=activeCl.places.map(function(p,i){return '<li class="click"><span class="sw" style="background:'+activeCl.color+'"></span><span class="t">'+p.name+'</span><span class="x" data-i="'+i+'">&#10005;</span></li>';}).join('');
    var draws=clusterDrawings(activeCl);
    var drows=draws.map(function(o){return '<li class="click"><span class="sw" style="border-radius:2px;background:'+o.color+'"></span><span class="t">'+o.label+'</span><span class="x" data-oid="'+o.id+'">&#10005;</span></li>';}).join('');
    el.innerHTML='<div class="clbuild"><input id="clName" class="nm" type="text" placeholder="Name this cluster (e.g. Hope Surges)" value="'+activeCl.name.replace(/"/g,'&quot;')+'" style="width:100%"/>'+
      '<div class="clhint">Tick places then \u201cAdd \u2192 cluster\u201d, or click the map / Drop Pin. Any line or freehand you draw now joins this cluster.</div>'+
      '<ul id="clPlaces">'+(rows||'<li style="border:0;background:none;color:var(--dim)">no places yet</li>')+'</ul>'+
      (draws.length?'<div class="clhint">Drawings in this cluster:</div><ul id="clDraws">'+drows+'</ul>':'')+
      '<div class="row"><button class="go sm" id="clSaveBtn">Save cluster</button><button class="sm" id="clCancel">Cancel</button></div></div>';
    document.getElementById('clSaveBtn').onclick=saveCluster;
    document.getElementById('clCancel').onclick=cancelCluster;
    var i=document.getElementById('clName');i.oninput=function(){activeCl.name=this.value;};
    el.querySelectorAll('#clPlaces .x').forEach(function(x){x.onclick=function(){removeClPlace(parseInt(x.dataset.i));};});
    el.querySelectorAll('#clDraws .x').forEach(function(x){x.onclick=function(){var oid=parseInt(x.dataset.oid),o=overlays.filter(function(z){return z.id===oid;})[0];if(o)o.clusterId=null;renderOverlays();renderBuilder();};});}
  function renderClusters(){var ul=document.getElementById('clList');ul.innerHTML='';
    clusters.forEach(function(c,idx){var li=document.createElement('li');li.className='click';var dn=clusterDrawings(c).length;
      li.innerHTML='<span class="sw" style="background:'+c.color+'"></span><span class="t">'+c.name+'</span><span class="ll">'+c.places.length+(dn?'+'+dn+'\u270e':'')+'</span><span class="exp" title="export this cluster">\u2913</span><span class="x">&#10005;</span>';
      li.onclick=function(e){
        if(e.target.classList.contains('x')){map.removeLayer(c.layer);clusterDrawings(c).forEach(function(o){o.clusterId=null;});clusters.splice(idx,1);renderClusters();renderPtList();renderOverlays();refreshFinder();}
        else if(e.target.classList.contains('exp')){exportCluster(c);}
        else{setClusterVisible(c,!c.visible);if(c.visible&&c.places.length)map.setView([c.places[0].lat,c.places[0].lng],Math.max(map.getZoom(),7));li.style.opacity=c.visible?'1':'.5';}};
      ul.appendChild(li);});}
  function clusterFC(list){var fc={type:'FeatureCollection',features:[]};
    list.forEach(function(c){
      c.places.forEach(function(p){fc.features.push({type:'Feature',properties:{kind:'point',name:p.name,cluster:c.name,color:c.color},geometry:{type:'Point',coordinates:[p.lng,p.lat]}});});
      clusterDrawings(c).forEach(function(o){fc.features.push({type:'Feature',properties:{kind:o.kind,label:o.label,color:o.color,cluster:c.name},geometry:{type:'LineString',coordinates:o.latlngs.map(function(p){var ll=Array.isArray(p)?{lat:p[0],lng:p[1]}:p;return [ll.lng,ll.lat];})}});});
    });return fc;}
  function dlGeo(fc,name){var b=new Blob([JSON.stringify(fc,null,2)],{type:'application/geo+json'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;a.click();}
  function exportCluster(c){if(!c.places.length&&!clusterDrawings(c).length){flash('Nothing in this cluster');return;}dlGeo(clusterFC([c]),'btme_cluster_'+(c.name||'cluster').replace(/[^a-z0-9]+/gi,'_')+'.geojson');flash('Exported "'+c.name+'"');}
  function exportAllClusters(){if(!clusters.length){flash('No clusters yet');return;}dlGeo(clusterFC(clusters),'btme_all_clusters.geojson');flash('Exported all clusters');}
  function findOrCreateCluster(name,color){var c=clusters.filter(function(x){return x.name===name;})[0];
    if(!c){c={id:++clid,name:name,color:color||clColors[clusters.length%clColors.length],places:[],visible:true,layer:L.layerGroup()};c.layer.addTo(map);clusters.push(c);}return c;}
  document.getElementById('clNew').onclick=newCluster;
  var expClBtn=document.getElementById('expCl');if(expClBtn)expClBtn.onclick=exportAllClusters;
  renderBuilder();

  buildBook();renderOverlays();renderPtList();recomputeIx();
});
</script>
</body></html>
"""
STATES_JSON=open("data/states_all.json",encoding="utf-8").read()
CANADA_JSON=open("data/canada.json",encoding="utf-8").read()
MEXICO_JSON=open("data/mexico.json",encoding="utf-8").read()
TZPAC_JSON=open("data/tz_pacific.json",encoding="utf-8").read()
TZMTN_JSON=open("data/tz_mountain.json",encoding="utf-8").read()
SNAKEMAIN_JSON=open("data/snake_main.json",encoding="utf-8").read()
SNAKETRIB_JSON=open("data/snake_trib.json",encoding="utf-8").read()
out=HTML.replace("/*__BOOK_DATA__*/",DATA_JSON).replace("/*__STATES_DATA__*/",STATES_JSON).replace("/*__CANADA_DATA__*/",CANADA_JSON).replace("/*__MEXICO_DATA__*/",MEXICO_JSON).replace("/*__TZPAC_DATA__*/",TZPAC_JSON).replace("/*__TZMTN_DATA__*/",TZMTN_JSON).replace("/*__SNAKEMAIN_DATA__*/",SNAKEMAIN_JSON).replace("/*__SNAKETRIB_DATA__*/",SNAKETRIB_JSON)
open("docs/index.html","w",encoding="utf-8").write(out)
print("wrote",len(out),"bytes;",len(BOOK),"book locations")
