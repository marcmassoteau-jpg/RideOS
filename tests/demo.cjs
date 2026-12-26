// Run with node tests/demo.cjs. Checks behavior with a minimal DOM substitute.
const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const html = fs.readFileSync(__dirname+'/../sim/index.html','utf8');
const controls = Object.fromEntries([...html.matchAll(/id="(\w+)"/g)].map(m=>[m[1],{}]));
const section = {};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{
  document:{getElementById:id=>controls[id],querySelector:key=>key==='section'?section:null}
});
for (const title of ['RIDE','DRIVETRAIN','CLIMB','RIDE']) {
  assert(section.innerHTML.includes(title+' / SIM'));
  const before=section.innerHTML;
  controls.loss.onclick();
  assert(section.innerHTML.includes('LINK LOST') && section.innerHTML.includes('—'));
  if(title==='DRIVETRAIN') assert(!section.innerHTML.includes('50 × 17'));
  if(title==='RIDE') assert(section.innerHTML.includes('68.2 km'));
  controls.loss.onclick();
  assert.equal(section.innerHTML,before);
  controls.next.onclick();
}
controls.prev.onclick();
assert(section.innerHTML.includes('RIDE / SIM'));
console.log('Demo behavior passed');
