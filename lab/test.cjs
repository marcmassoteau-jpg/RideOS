const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const html=fs.readFileSync(__dirname+'/index.html','utf8')
const scope={performance:{now:()=>0},window:{},setInterval(){},speed:{value:36}}
for(const [,id] of html.matchAll(/id="(\w+)"/g)) scope[id]??={}
scope.cv={clientWidth:500,clientHeight:600,getContext:()=>new Proxy({},{get:()=>()=>{}})}
const run=code=>vm.runInNewContext(code,scope)
run(html.split('<script>')[1].split('</script>')[0])
assert.equal(run('report.tests.filter(t=>t.ok).length'),7)
run('press(0);press(2);e=1;draw()')
assert.equal(run('device.state.page'),3)
assert.equal(run('device.state.radio'),false)
run('run=true;last=-10000;tick()')
assert.equal(run('km'),.1)
run('lost=true;last=-5000;tick()')
assert.equal(run('km'),.1)
assert.equal(run('sec'),15)
for(const [,src] of html.matchAll(/href="([^#"][^"]*)"/g))assert(fs.existsSync(__dirname+'/'+src))
console.log(run('results.textContent'),'\nGPS and files OK')
