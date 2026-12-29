// Strict GLB subset. Geometry only, no scene execution, external resources or image decoding.
import { Vector3 } from './vendor/three/src/math/Vector3.js'
import { Box3 } from './vendor/three/src/math/Box3.js'
import { Triangle } from './vendor/three/src/math/Triangle.js'

export function requireFit(ok, message) {
  if (!ok) throw new Error(message)
}

const natural = n => Number.isSafeInteger(n) && n >= 0
const integer = n => natural(n) && n > 0
const point = p => Array.isArray(p) && p.length === 3 && p.every(Number.isFinite)

export function geometry(vertices, indices) {
  requireFit(vertices.length > 2 && indices.length > 0 && indices.length % 3 === 0, 'empty or incomplete triangle set')
  const points = Array.from(vertices, p => {
    requireFit(point(p), 'invalid vertex')
    return new Vector3(...p)
  })
  for (const i of indices) requireFit(natural(i) && i < points.length, 'invalid vertex index')
  const box = new Box3().setFromPoints(points)
  return {points, indices, box}
}

// Adapter for a static THREE.BufferGeometry. Bake all placement transforms
// before passing the geometry when measuring in a shared world frame.
export function fromThree(geo) {
  const p = geo.attributes.position
  return geometry(Array.from({length:p.count}, (_,i)=>[p.getX(i),p.getY(i),p.getZ(i)]),
    geo.index ? geo.index.array : Array.from({length:p.count},(_,i)=>i))
}

export function closest(mesh, xyz) {
  requireFit(point(xyz), 'expected a point in metres')
  const want = new Vector3(...xyz), tri = new Triangle(), tmp = new Vector3()
  let best = Infinity, hit
  const {points, indices} = mesh
  for (let i=0; i<indices.length; i+=3) {
    tri.set(points[indices[i]], points[indices[i+1]], points[indices[i+2]])
    if (tri.getArea() === 0) continue
    const d = tri.closestPointToPoint(want, tmp).distanceTo(want)
    if (d < best) { best = d; hit = tmp.toArray() }
  }
  requireFit(Number.isFinite(best), 'no nondegenerate face')
  return {pointM:hit, distanceMm:best*1000}
}

// A placed comparison leaves both bounds untouched. Footprint mode rescales
// uniformly without rotating and aligns the bottom centres in the XZ plane.
export function compareBounds(oldBox, newBox, mode) {
  requireFit(['footprint','placed'].includes(mode), 'mode must be footprint or placed')
  const a = oldBox.getSize(new Vector3()), b = newBox.getSize(new Vector3())
  requireFit([a.x,a.z,b.x,b.z].every(n=>n > 0), 'empty footprint')
  const fit = mode === 'footprint'
  const scale = fit ? Math.min(a.x/b.x, a.z/b.z) : 1
  const shift = fit ? oldBox.min.y - scale*newBox.min.y : 0
  const baseMm = (scale*newBox.min.y+shift-oldBox.min.y)*1000
  const topMm = (scale*newBox.max.y+shift-oldBox.max.y)*1000
  requireFit([scale, baseMm, topMm].every(Number.isFinite), 'nonfinite bounds')
  return {scale,baseMm,topMm}
}

export function readMesh(buf, name) {
  requireFit(typeof name === 'string' && name.trim(), 'node name required')
  const u = i => buf.readUInt32LE(i)
  requireFit(buf.length >= 28 && u(0)===0x46546c67 && u(4)===2 && u(8)===buf.length, 'expected GLB 2.0')
  const bin = 28+u(12)
  requireFit(bin <= buf.length && bin%4===0 && u(16)===0x4e4f534a && u(bin-4)===0x004e4942 &&
    bin+u(bin-8)===buf.length, 'invalid GLB chunks')
  const doc = JSON.parse(buf.toString('utf8',20,bin-8))
  const bytes = doc.buffers?.[0]?.byteLength
  requireFit(doc.asset?.version==='2.0' && doc.buffers?.length===1 && !('uri' in doc.buffers[0]) &&
    integer(bytes) && bytes <= buf.length-bin && buf.length-bin-bytes < 4, 'embedded buffer required')
  requireFit(!doc.extensionsRequired?.length && !doc.animations?.length && !doc.skins?.length, 'bake static geometry first')
  const nodes = doc.nodes.map((o,i)=>[o,i]).filter(([o])=>o.name===name)
  requireFit(nodes.length===1, 'missing or ambiguous node: '+name)
  const [node,id] = nodes[0]
  requireFit(doc.scenes[doc.scene??0].nodes?.includes(id) && !doc.nodes.some(o=>o.children?.includes(id)) &&
    !['rotation','translation','scale','matrix','skin','extensions','children','weights'].some(k=>k in node),
    'use a standalone root with baked transforms')
  const prims = doc.meshes[node.mesh].primitives, p = prims[0]
  requireFit(prims.length===1 && (p.mode??4)===4 && !p.targets && !p.extensions, 'expected one static TRIANGLES primitive')
  function accessor(i, position) {
    const x = doc.accessors[i]
    requireFit(x && integer(x.count) && !x.sparse && !x.normalized && (position ?
      x.type==='VEC3' && x.componentType===5126 : x.type==='SCALAR' && [5121,5123,5125].includes(x.componentType)),
      'expected float positions or unsigned indices')
    const view = doc.bufferViews[x.bufferView]
    requireFit(view?.buffer===0 && !view.extensions && integer(view.byteLength), 'invalid buffer view')
    const off = view.byteOffset??0, start = x.byteOffset??0
    const width = position ? 12 : ({5121:1,5123:2,5125:4})[x.componentType]
    const step = view.byteStride??width
    requireFit([off,start,step].every(natural) && step>=width && off+view.byteLength<=bytes &&
      start+(x.count-1)*step+width<=view.byteLength && x.count<=1000000, 'accessor exceeds bounds')
    return Array.from({length:x.count},(_,j)=>{
      const at = bin+off+start+j*step
      return position ? [0,4,8].map(k=>buf.readFloatLE(at+k)) : buf.readUIntLE(at,width)
    })
  }
  const verts = accessor(p.attributes.POSITION,true)
  return geometry(verts, p.indices===undefined ? verts.map((_,i)=>i) : accessor(p.indices,false))
}
