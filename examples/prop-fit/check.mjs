import {readFileSync, statSync} from 'node:fs'
import {dirname, resolve} from 'node:path'
import {pathToFileURL, fileURLToPath} from 'node:url'
import {readMesh, requireFit, closest, compareBounds} from './mesh.mjs'

const here = dirname(fileURLToPath(import.meta.url))
const round = n => Number(n.toFixed(6))

export function evaluate(spec, getMesh) {
  requireFit(spec.units==='m' && spec.up==='Y', 'expected metres and Y up')
  requireFit(Object.keys(spec).every(k=>['units','up','near','far','limitsMm','contact','swap'].includes(k)), 'unknown field')
  requireFit(!!spec.contact !== !!spec.swap, 'supply exactly one contact or swap')
  const limit = spec.limitsMm
  for (const key of ['contact','base','top'])
    requireFit(Number.isFinite(limit?.[key]) && limit[key]>=0, 'missing or invalid limit: '+key)
  let proposal
  const levels = ['near','far'].map(lod=>{
    const reasons = []
    if (spec.contact) {
      const {node,pointM} = spec.contact
      const mesh = getMesh(lod,node)
      const measured = closest(mesh,pointM)
      if (lod==='near') proposal = measured.pointM.map(round)
      const proposed = closest(mesh,proposal)
      if (measured.distanceMm > limit.contact) reasons.push('CONTACT')
      return {lod,triangles:mesh.indices.length/3,contactMm:round(measured.distanceMm),
        proposedPointM:proposal,proposedMm:round(proposed.distanceMm),reasons}
    }
    const {before,after,mode} = spec.swap
    const a = getMesh(lod,before), b = getMesh(lod,after)
    const fit = compareBounds(a.box,b.box,mode)
    if (Math.abs(fit.baseMm)>limit.base) reasons.push('BASE')
    if (Math.abs(fit.topMm)>limit.top) reasons.push('TOP')
    return {lod,triangles:[a.indices.length/3,b.indices.length/3],scale:round(fit.scale),
      baseMm:round(fit.baseMm),topMm:round(fit.topMm),reasons}
  })
  return {pass:levels.every(x=>!x.reasons.length),levels}
}

export function run(file) {
  const spec = JSON.parse(readFileSync(file,'utf8'))
  const cache = new Map()
  return evaluate(spec,(lod,node)=>{
    const path = resolve(dirname(file),spec[lod])
    if (!cache.has(path)) {
      const stat = statSync(path)
      requireFit(stat.isFile() && stat.size<=32*1024*1024,'expected a GLB up to 32 MiB')
      cache.set(path,readFileSync(path))
    }
    return readMesh(cache.get(path),node)
  })
}

const expected = {axis:'CONTACT',surface:'',match:'',tall:'TOP',floating:'BASE,TOP',wall:'TOP','wall-detail':['','CONTACT'],'wall-stable':''}
export function demo() {
  return Object.entries(expected).map(([id,goal])=>{
    const result = run(resolve(here,'cases',id+'.json'))
    const asExpected = result.levels.every((level,i)=>level.reasons.join(',')===(Array.isArray(goal)?goal[i]:goal))
    return {id,...result,asExpected}
  })
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href===import.meta.url) {
  try {
    const args = process.argv.slice(2)
    if (args.length===0) {
      const rows = demo()
      for (const r of rows) {
        const summary = r.levels.map(l=>l.lod+' '+('contactMm' in l ?
          'contact '+l.contactMm+' mm, projected '+l.proposedMm+' mm' :
          'base '+l.baseMm+' mm, top '+l.topMm+' mm')).join(' | ')
        console.log(r.id.padEnd(10),r.pass?'PASS':'FAIL',[...new Set(r.levels.flatMap(l=>l.reasons))].join(','),summary)
      }
      console.log(rows.filter(r=>r.asExpected).length+'/'+rows.length+' cases matched the expected verdicts.')
      process.exitCode = rows.every(r=>r.asExpected) ? 0 : 1
    } else {
      requireFit(args.length===1,'usage: node check.mjs [case.json]')
      const result = run(args[0])
      console.log(JSON.stringify(result,null,2))
      process.exitCode = result.pass ? 0 : 1
    }
  } catch (e) {
    console.error('INPUT ERROR:', e.message)
    process.exitCode = 2
  }
}
