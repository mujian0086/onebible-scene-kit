import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {demo,evaluate} from './check.mjs'
import {readMesh,closest,geometry,compareBounds} from './mesh.mjs'

const cases = demo()
assert.equal(cases.length,8)
for (const item of cases) assert.ok(item.asExpected, item.id)
let count=0
const check = (id,key,expected,tol=.001)=>{
  const row = cases.find(r=>r.id===id)
  for (let i=0;i<2;i++) {
    const value = row.levels[i][key]
    assert.ok(Math.abs(value-expected[i])<=tol, id+' '+key+' '+value)
    count++
  }
}
check('axis','contactMm',[9.5,9])
check('axis','proposedMm',[0,.5])
check('surface','contactMm',[0,.5])
check('match','topMm',[0,0])
check('match','scale',[.5,.5])
check('tall','baseMm',[0,0])
check('tall','topMm',[40,40])
check('floating','baseMm',[12,12])
check('wall','baseMm',[0,0])
check('wall','topMm',[35.714269,41.802906])
check('wall-detail','contactMm',[0,20.490517])
check('wall-stable','contactMm',[0,.132976])

const read = p=>readFileSync(new URL(p,import.meta.url))
const raw = read('./models/near.glb')
const spec = JSON.parse(read('./cases/axis.json'))
const mesh = readMesh(raw,'Handle')
const invalid = [
  [()=>readMesh(raw,'Missing'),/missing or ambiguous/],
  [()=>readMesh(raw.subarray(0,raw.length-1),'Base'),/GLB/],
  [()=>geometry([[0,0,0],[1,0,1],[1,1,0]],[0,1,4]),/index/],
  [()=>closest(geometry([[0,0,0],[1,0,0],[2,0,0]],[0,1,2]),[0,0,0]),/degenerate/],
  [()=>closest(mesh,[0,1,NaN]),/metres/],
  [()=>evaluate({...spec,units:'mm'},()=>mesh),/metres/],
  [()=>evaluate({...spec,up:'Z'},()=>mesh),/metres/],
  [()=>evaluate({...spec,limitsMm:{top:10}},()=>mesh),/limit/],
  [()=>evaluate({...spec,swap:{}},()=>mesh),/exactly one/],
  [()=>compareBounds(mesh.box,mesh.box,'match'),/mode/]
]
for(const [fn,re] of invalid) assert.throws(fn,re)
console.log('PASS | '+cases.length+' scenario pairs | '+count+' numeric checks | '+invalid.length+' invalid inputs rejected')
