(() => {
  const center=[17.4485835,78.3908035], bounds=[[17.4255,78.3552],[17.4745,78.4248]];
  const map=L.map('map',{preferCanvas:true}).setView(center,14);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:20,attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>'}).addTo(map);
  const definitions=[
    ['roads','Roads','../../public/world-data/madhavpur/roads.geojson','#e6a64c'],
    ['buildings','Buildings','../../public/world-data/madhavpur/buildings.geojson','#8796aa'],
    ['water','Water','../../public/world-data/madhavpur/water.geojson','#4ba6d8'],
    ['landuse','Land use','../../public/world-data/madhavpur/landuse.geojson','#c4a66a'],
    ['green_areas','Green areas','../../public/world-data/madhavpur/green_areas.geojson','#63a77a'],
    ['rail','Rail / metro','../../public/world-data/madhavpur/rail.geojson','#b58bd5'],
    ['sectors','500 m sectors','../../map/madhavpur-acquisition/sectors/madhavpur_500m_sectors.geojson','#e66b78']
  ];
  const layers=new Map(), features=[];
  const status=document.getElementById('status'), layerRoot=document.getElementById('layers');
  const details=document.getElementById('details'), results=document.getElementById('results');
  const styleFor=color=>({color,weight:2,opacity:.85,fillColor:color,fillOpacity:.12});
  function label(f){const p=f.properties||{};return p.name||p.ref||p.sector_id||p['name:en']||((f.id!==undefined)?String(f.id):'Unnamed feature')}
  function inspect(f){const p=f.properties||{};details.textContent=JSON.stringify({id:f.id??p.id??null,name:label(f),properties:p},null,2)}
  async function load(def){
    const [id,name,url,color]=def;
    try{const res=await fetch(url);if(!res.ok)throw Error('HTTP '+res.status);const data=await res.json();const layer=L.geoJSON(data,{style:styleFor(color),pointToLayer:(_,ll)=>L.circleMarker(ll,{radius:5,...styleFor(color)}),onEachFeature:(f,l)=>{features.push({f,l,layer:id});l.on('click',()=>inspect(f));l.bindPopup('<strong>'+label(f).replace(/[&<>"]/g,'')+'</strong>')}});layers.set(id,layer);return {count:data.features?.length??0,layer};}
    catch(e){return {error:e.message}}
  }
  (async()=>{
    const loaded=await Promise.all(definitions.map(load));let ok=0,total=0;
    definitions.forEach((d,i)=>{const [id,name,,color]=d, item=loaded[i];const row=document.createElement('label');row.className='layer';const cb=document.createElement('input');cb.type='checkbox';cb.disabled=!!item.error;cb.checked=!item.error;cb.addEventListener('change',()=>{const l=layers.get(id);if(cb.checked)l.addTo(map);else map.removeLayer(l)});row.append(cb,document.createTextNode(name+(item.error?' (not acquired)':'')));layerRoot.append(row);if(!item.error){item.layer.addTo(map);ok++;total+=item.count}});
    status.textContent=ok+' / '+definitions.length+' layers · '+total.toLocaleString()+' features';
    if(ok)document.getElementById('fit').click();else status.textContent='No local GeoJSON layers found';
  })();
  document.getElementById('fit').onclick=()=>{const group=L.featureGroup([...layers.values()].filter(l=>map.hasLayer(l)));if(group.getLayers().length)map.fitBounds(group.getBounds().pad(.05))};
  document.getElementById('home').onclick=()=>map.fitBounds(bounds);
  document.getElementById('search').addEventListener('input',e=>{const q=e.target.value.trim().toLowerCase();results.replaceChildren();if(!q){results.innerHTML='<p class="muted">Type to search loaded features.</p>';return}const matches=features.filter(({f})=>JSON.stringify(f.properties||{}).toLowerCase().includes(q)||String(f.id??'').includes(q)).slice(0,50);if(!matches.length){results.textContent='No matching loaded features.';return}matches.forEach(({f,l,layer})=>{const b=document.createElement('button');b.className='result';b.textContent=label(f)+' · '+layer;b.onclick=()=>{if(!map.hasLayer(layers.get(layer)))layers.get(layer).addTo(map);map.fitBounds(l.getBounds?l.getBounds():L.latLngBounds([l.getLatLng()]));if(l.openPopup)l.openPopup();inspect(f)};results.append(b)})});
  map.fitBounds(bounds);
})();