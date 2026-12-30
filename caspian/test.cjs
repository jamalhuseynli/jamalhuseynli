// Run the dashboard logic against lightweight DOM stubs in Node 18+.
const assert=require('assert'),fs=require('fs')
const fsels=[{},{},{}].map(x=>({value:'',add(){},set selectedIndex(i){this.value=''}}))
global.document={querySelectorAll:()=>fsels,createElement:()=>({click(){}})}
global.Option=class{}
for(let k of 'reset metric download story plot bars bodyrows kpis'.split(' '))global[k]={}
let csvBlob
URL.createObjectURL=b=>(csvBlob=b,'blob:mock')
eval(fs.readFileSync('Caspian.html','utf8').split('<script>')[1].split('</script>')[0])
assert(kpis.innerHTML.includes('1,729,137')&&kpis.innerHTML.includes('249,287'))
for(let city of ['Baku','Ganja','Sumgayit','Lankaran'])
for(let cat of ['Beauty','Fashion','Home','Electronics'])
for(let ch of ['Direct','Paid social','Search']){
 fsels.forEach((f,i)=>f.value=[city,cat,ch][i])
 for(let i of [0,1]){
 metric.selectedIndex=i;metric.onchange()
 assert(!/NaN|Infinity/.test(plot.innerHTML+kpis.innerHTML+story.innerHTML))
 assert.equal(plot.innerHTML.split('<circle').length,25)
 }
}
download.onclick()
csvBlob.text().then(s=>assert(s.trim().split('\n').slice(1).every(x=>x.includes('Lankaran,Electronics,Search'))))
reset.onclick()
assert(kpis.innerHTML.includes('10,400'))
console.log(story.innerHTML)
