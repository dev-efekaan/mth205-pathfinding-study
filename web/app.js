"use strict";

const TEXT = {
  tr: {
    course:"MTH205 · Ayrık Matematik",title:"Yol Bulma Laboratuvarı",subtitle:"Dijkstra ve A* aynı haritada nasıl arama yapıyor? Keşfet.",
    step1:"Haritayı ayarla",step1d:"Engel yoğunluğunu seç veya karelere tıklayarak düzenle.",step2:"Algoritmayı seç",step2d:"Dijkstra ya da A* sezgisellerinden birini dene.",step3:"Aramayı izle",step3d:"Yol bul veya aynı haritada sonuçları karşılaştır.",
    algorithm:"Algoritma",density:"Engel yoğunluğu",seed:"Harita kodu",newMap:"Yeni harita",findPath:"Yol bul",compare:"Karşılaştır",stop:"Durdur",map:"Harita",mapCaption:"Başlangıçtan hedefe giden yolu ara.",editHint:"Haritayı elle değiştirmek için boş karelere veya engellere tıkla.",
    aboutAlgorithm:"Algoritma hakkında",searchStatus:"Arama durumu",ready:"Harita hazır. Aramayı başlatmak için Yol bul'a bas.",pathLength:"Yol uzunluğu",pathLengthHelp:"Başlangıçtan hedefe adım",expandedCells:"İncelenen hücre",expandedHelp:"Arama sırasında kontrol edilenler",elapsedTime:"Hesaplama süresi",elapsedHelp:"Bu bilgisayardaki çalışma süresi",sameMap:"Aynı haritada karşılaştırma",compareHelp:"Üç yöntem de aynı başlangıç, hedef ve engelleri kullanır.",compareEmpty:"Karşılaştır düğmesine basınca sonuçlar burada görünür.",legend:"Renklerin anlamı",start:"Başlangıç",goal:"Hedef",obstacle:"Engel · geçilemez",visited:"İncelenen alan",shortestPath:"Bulunan yol",movement:"Hareket: yukarı · aşağı · sağ · sol",stepCost:"Her adımın maliyeti 1",projectCredit:"Proje çalışması · Dijkstra ve A* algoritmalarının karşılaştırılması",
    mapReady:d=>`Harita hazır · %${d} engel · Yol bul ile aramayı başlat.`,searching:a=>`${a} haritayı tarıyor… Mavi hücreler ziyaret ediliyor.`,found:"Hedef bulundu! En kısa yol sarı renkle çiziliyor…",done:"En kısa yol bulundu. Sarı çizgiyi başlangıçtan hedefe takip et.",noPath:"Bu haritada hedefe ulaşılamadı. Engel oranını azalt veya yeni harita üret.",stopped:"Animasyon durduruldu. Yeniden izlemek için Yol bul'a bas.",compareDone:"Karşılaştırma tamamlandı. Daha az incelenen hücre, bu haritada daha az arama işi demektir.",length:"Yol",expanded:"İncelenen",cells:"hücre",steps:"adım",ms:"ms",language:"EN",
    stepCost:"Her adımın maliyeti 1",unreachable:"Yol yok",
    descriptions:{dijkstra:"Hedef yönünde tahmin yapmaz. Ulaşılabilecek hücreleri maliyet sırasıyla inceler ve en kısa yolu garanti eder.",manhattan:"Hedefe yatay ve dikey uzaklığı tahmin eder. Dört yönlü ızgarada uygundur ve en kısa yolu garanti eder.",euclidean:"Hedefe kuş uçuşu uzaklığı tahmin eder. En kısa yolu bulur; incelenen hücre sayısı farklı olabilir."},
  },
  en: {
    course:"MTH205 · Discrete Mathematics",title:"Pathfinding Lab",subtitle:"Explore how Dijkstra and A* search the same map.",
    step1:"Set up the map",step1d:"Choose obstacle density or click cells to edit the map.",step2:"Choose an algorithm",step2d:"Try Dijkstra or one of the A* heuristics.",step3:"Watch the search",step3d:"Find a path or compare results on the same map.",
    algorithm:"Algorithm",density:"Obstacle density",seed:"Map seed",newMap:"New map",findPath:"Find path",compare:"Compare",stop:"Stop",map:"Map",mapCaption:"Search for a route from start to goal.",editHint:"Click an open cell or obstacle to edit the map.",
    aboutAlgorithm:"About this algorithm",searchStatus:"Search status",ready:"Map ready. Click Find path to start searching.",pathLength:"Path length",pathLengthHelp:"Steps from start to goal",expandedCells:"Expanded cells",expandedHelp:"Cells checked during search",elapsedTime:"Search time",elapsedHelp:"Runtime on this computer",sameMap:"Compare on the same map",compareHelp:"All three methods use the same start, goal, and obstacles.",compareEmpty:"Click Compare to see the results here.",legend:"Color key",start:"Start",goal:"Goal",obstacle:"Obstacle · blocked",visited:"Visited area",shortestPath:"Path found",movement:"Movement: up · down · left · right",stepCost:"Cost per step is 1",projectCredit:"Project study · Comparing Dijkstra and A* algorithms",
    mapReady:d=>`Map ready · ${d}% obstacles · Click Find path to start.`,searching:a=>`${a} is exploring the map… Blue cells are being visited.`,found:"Goal found! Drawing the shortest path in yellow…",done:"Shortest path found. Follow the yellow line from start to goal.",noPath:"The goal is unreachable on this map. Lower obstacle density or create a new map.",stopped:"Animation stopped. Click Find path to watch it again.",compareDone:"Comparison complete. Fewer expanded cells means less search work on this map.",length:"Path",expanded:"Expanded",cells:"cells",steps:"steps",ms:"ms",language:"TR",
    stepCost:"Cost per step is 1",unreachable:"No path",
    descriptions:{dijkstra:"Makes no guess about the goal's direction. Checks reachable cells by travel cost and guarantees a shortest path.",manhattan:"Estimates horizontal and vertical distance to the goal. Suited to four-direction grids and guarantees a shortest path.",euclidean:"Estimates straight-line distance to the goal. Finds a shortest path, but may check a different number of cells."},
  }
};

const N = 30;
const start = 0;
const goal = N * N - 1;
const canvas = document.querySelector("#grid");
const ctx = canvas.getContext("2d");
const el = Object.fromEntries(["algorithm","density","densityValue","seed","newMap","solve","compare","stop","status","statusDot","progress","lengthValue","expandedValue","timeValue","algorithmTitle","algorithmDescription","comparisonResults","languageButton"].map(id => [id, document.getElementById(id)]));
const color = {open:"#ffffff",wall:"#34445a",visited:"#91bafa",path:"#ffbf47",start:"#22a06b",goal:"#e34b5f",grid:"#e7edf4"};
let language = "tr", walls = new Set(), currentSearch = null, comparisonData = [], animationTimer = null, animating = false, exploredCount = 0, pathCount = 0;
let cellSize = 16, pad = 8;

function t(key){return TEXT[language][key]}
function algorithmKey(){return el.algorithm.value}
function algorithmName(key=algorithmKey()){return key==="dijkstra"?"Dijkstra":key==="manhattan"?"A* · Manhattan":language==="tr"?"A* · Öklid":"A* · Euclidean"}
function heuristic(index,key){if(key==="dijkstra")return 0;const r=Math.floor(index/N),c=index%N,gr=N-1,gc=N-1;return key==="manhattan"?Math.abs(r-gr)+Math.abs(c-gc):Math.hypot(r-gr,c-gc)}
function translate(){document.documentElement.lang=language;document.querySelectorAll("[data-i18n]").forEach(node=>{const key=node.dataset.i18n;node.textContent=t(key)});el.languageButton.textContent=t("language");el.densityValue.textContent=`${el.density.value}%`;[...el.algorithm.options].forEach(option=>option.textContent=algorithmName(option.value));el.algorithmTitle.textContent=algorithmName();el.algorithmDescription.textContent=TEXT[language].descriptions[algorithmKey()];document.title=t("title");if(animating)el.status.textContent=t("searching")(algorithmName());else if(currentSearch)finishDisplay();else el.status.textContent=t("ready");draw()}

class MinHeap{
  constructor(){this.data=[]}
  get size(){return this.data.length}
  push(item){const a=this.data;a.push(item);let i=a.length-1;while(i>0){const p=(i-1)>>1;if(compare(a[p],item)<=0)break;a[i]=a[p];i=p}a[i]=item}
  pop(){const a=this.data,top=a[0],last=a.pop();if(a.length){let i=0;while(true){let c=i*2+1;if(c>=a.length)break;if(c+1<a.length&&compare(a[c+1],a[c])<0)c++;if(compare(last,a[c])<=0)break;a[i]=a[c];i=c}a[i]=last}return top}
}
function compare(a,b){return a.f-b.f||a.g-b.g||a.seq-b.seq}
function search(key){
  const dist=new Float64Array(N*N);dist.fill(Infinity);dist[start]=0;
  const parent=new Int32Array(N*N);parent.fill(-1);
  const visited=new Uint8Array(N*N),heap=new MinHeap(),order=[];let seq=0,expanded=0;
  heap.push({i:start,g:0,f:heuristic(start,key),seq:seq++});const then=performance.now();
  while(heap.size){const cur=heap.pop();if(cur.g!==dist[cur.i]||visited[cur.i])continue;visited[cur.i]=1;order.push(cur.i);expanded++;
    if(cur.i===goal){const path=[];let p=goal;while(p!==-1){path.push(p);if(p===start)break;p=parent[p]}path.reverse();return{found:true,path,order,expanded,ms:performance.now()-then}}
    const r=Math.floor(cur.i/N),c=cur.i%N;
    for(const next of [r?cur.i-N:-1,r<N-1?cur.i+N:-1,c?cur.i-1:-1,c<N-1?cur.i+1:-1]){if(next<0||walls.has(next)||visited[next])continue;const g=cur.g+1;if(g<dist[next]){dist[next]=g;parent[next]=cur.i;heap.push({i:next,g,f:g+heuristic(next,key),seq:seq++})}}
  }
  return{found:false,path:[],order,expanded,ms:performance.now()-then}
}
function generateMap(){cancelAnimation();const density=Number(el.density.value)/100;let seed=Number(el.seed.value)||0;const rand=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};walls=new Set();for(let i=0;i<N*N;i++)if(i!==start&&i!==goal&&rand()<density)walls.add(i);currentSearch=null;exploredCount=0;pathCount=0;clearMetrics();clearComparison();el.status.textContent=t("mapReady")(el.density.value);setStatus("idle");draw()}
function randomSeed(){el.seed.value=String(Math.floor(Math.random()*90000000)+1000000);generateMap()}
function clearMetrics(){el.lengthValue.textContent="—";el.expandedValue.textContent="—";el.timeValue.textContent="—"}
function setStatus(state){el.statusDot.className="status-dot"+(state==="running"?" is-running":state==="success"?" is-success":state==="error"?" is-error":"");el.progress.parentElement.className="progress-track"+(state==="running"?" is-running":"");if(state!=="running")el.progress.style.width=state==="success"?"100%":"0%"}
function lockControls(lock){el.solve.disabled=lock;el.compare.disabled=lock;el.newMap.disabled=lock;el.density.disabled=lock;el.seed.disabled=lock;el.algorithm.disabled=lock;el.stop.hidden=!lock}
function solve(){if(animating)return;const key=algorithmKey();currentSearch=search(key);exploredCount=0;pathCount=0;animating=true;lockControls(true);el.status.textContent=t("searching")(algorithmName(key));el.lengthValue.textContent="…";el.expandedValue.textContent="0";el.timeValue.textContent="…";setStatus("running");animateExploration()}
function animateExploration(){if(!animating||!currentSearch)return;exploredCount=Math.min(exploredCount+8,currentSearch.order.length);el.expandedValue.textContent=String(exploredCount);el.progress.style.width=`${Math.round(exploredCount/Math.max(1,currentSearch.order.length)*72)}%`;draw();if(exploredCount<currentSearch.order.length){animationTimer=setTimeout(animateExploration,17);return}if(currentSearch.found){el.status.textContent=t("found");animationTimer=setTimeout(animatePath,100)}else finishDisplay()}
function animatePath(){if(!animating||!currentSearch)return;pathCount=Math.min(pathCount+2,currentSearch.path.length);draw();if(pathCount<currentSearch.path.length){animationTimer=setTimeout(animatePath,28)}else finishDisplay()}
function finishDisplay(){if(!currentSearch)return;animating=false;lockControls(false);setStatus(currentSearch.found?"success":"error");el.status.textContent=currentSearch.found?t("done"):t("noPath");el.lengthValue.textContent=currentSearch.found?String(currentSearch.path.length-1):t("unreachable");el.expandedValue.textContent=String(currentSearch.expanded);el.timeValue.textContent=`${currentSearch.ms.toFixed(3)} ${t("ms")}`;exploredCount=currentSearch.order.length;pathCount=currentSearch.found?currentSearch.path.length:0;draw()}
function cancelAnimation(){if(animationTimer!==null)clearTimeout(animationTimer);animationTimer=null;animating=false;lockControls(false);setStatus("idle")}
function stop(){if(!animating)return;cancelAnimation();finishDisplay();el.status.textContent=t("stopped")}
function compareAll(){if(animating)return;const keys=["dijkstra","manhattan","euclidean"];comparisonData=keys.map(key=>({key,result:search(key)}));renderComparison();el.status.textContent=t("compareDone");setStatus("success");el.algorithm.value="manhattan";updateAlgorithm();solve()}
function renderComparison(){el.comparisonResults.replaceChildren();if(!comparisonData.length){const empty=document.createElement("p");empty.className="empty-compare";empty.textContent=t("compareEmpty");el.comparisonResults.append(empty);return}const best=Math.min(...comparisonData.filter(x=>x.result.found).map(x=>x.result.expanded));for(const {key,result} of comparisonData){const row=document.createElement("div");row.className="comparison-row"+(result.found&&result.expanded===best?" best":"");const name=document.createElement("strong");name.textContent=algorithmName(key);const length=document.createElement("span");length.textContent=`${t("length")}: ${result.found?result.path.length-1:"—"} ${t("steps")}`;const nodes=document.createElement("span");nodes.textContent=`${t("expanded")}: ${result.expanded}`;row.append(name,length,nodes);el.comparisonResults.append(row)}const caption=document.createElement("p");caption.className="comparison-caption";caption.textContent=t("compareDone");el.comparisonResults.append(caption)}
function clearComparison(){comparisonData=[];renderComparison()}
function updateAlgorithm(){el.algorithmTitle.textContent=algorithmName();el.algorithmDescription.textContent=TEXT[language].descriptions[algorithmKey()]}
function draw(){const rect=canvas.getBoundingClientRect();if(!rect.width||!rect.height)return;const dpr=window.devicePixelRatio||1;const side=Math.min(rect.width,rect.height);canvas.width=Math.round(rect.width*dpr);canvas.height=Math.round(rect.height*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);cellSize=Math.floor((side-18)/N);const size=cellSize*N,x0=(rect.width-size)/2,y0=(rect.height-size)/2;ctx.clearRect(0,0,rect.width,rect.height);const seen=new Set(currentSearch?currentSearch.order.slice(0,exploredCount):[]),path=new Set(currentSearch?currentSearch.path.slice(0,pathCount):[]);for(let i=0;i<N*N;i++){const r=Math.floor(i/N),c=i%N;let fill=walls.has(i)?color.wall:seen.has(i)?color.visited:color.open;if(path.has(i))fill=color.path;if(i===start)fill=color.start;if(i===goal)fill=color.goal;const x=x0+c*cellSize,y=y0+r*cellSize;ctx.fillStyle=fill;ctx.fillRect(x+0.7,y+0.7,cellSize-1.4,cellSize-1.4)}}
function editCell(event){if(animating)return;const rect=canvas.getBoundingClientRect(),side=Math.min(rect.width,rect.height),size=cellSize*N,x0=(rect.width-size)/2,y0=(rect.height-size)/2;const c=Math.floor((event.clientX-rect.left-x0)/cellSize),r=Math.floor((event.clientY-rect.top-y0)/cellSize);if(r<0||c<0||r>=N||c>=N)return;const i=r*N+c;if(i===start||i===goal)return;if(walls.has(i))walls.delete(i);else walls.add(i);currentSearch=null;exploredCount=0;pathCount=0;clearMetrics();clearComparison();el.status.textContent=t("ready");setStatus("idle");draw()}

el.languageButton.addEventListener("click",()=>{language=language==="tr"?"en":"tr";translate();renderComparison()});
el.density.addEventListener("input",()=>{el.densityValue.textContent=`${el.density.value}%`});
el.algorithm.addEventListener("change",updateAlgorithm);
el.newMap.addEventListener("click",generateMap);
el.seed.addEventListener("keydown",event=>{if(event.key==="Enter")generateMap()});
el.solve.addEventListener("click",solve);el.compare.addEventListener("click",compareAll);el.stop.addEventListener("click",stop);
canvas.addEventListener("click",editCell);window.addEventListener("resize",draw);
generateMap();translate();
