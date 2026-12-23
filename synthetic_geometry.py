"""Synthetic geometry qualification; no production assets or source dependencies."""
import hashlib,json,math,platform,sys,datetime
from pathlib import Path
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(a):return math.sqrt(dot(a,a))
def winding(vertices,faces,p):
 total=0.
 for i,j,k in faces:
  a,b,c=(sub(vertices[x],p) for x in (i,j,k))
  la,lb,lc=norm(a),norm(b),norm(c)
  total+=2*math.atan2(dot(a,cross(b,c)),la*lb*lc+dot(a,b)*lc+dot(b,c)*la+dot(c,a)*lb)
 return total/(4*math.pi)
def separated(a,b):
 return any(a[1][i]<b[0][i] or b[1][i]<a[0][i] for i in range(3))
def main():
 shard=sys.argv[1];out=Path(sys.argv[2]);start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 assert shard in ("containment","broadphase")
 rows=[]
 def test(name,ok):
  rows.append({"name":name,"passed":bool(ok)})
  assert ok,name
 if shard=="containment":
  v=[(0.,0.,0.),(1.,0.,0.),(0.,1.,0.),(0.,0.,1.)];t=[(0,2,1),(0,1,3),(0,3,2),(1,2,3)]
  test("inside_detected",abs(abs(winding(v,t,(.1,.1,.1)))-1)<1e-10)
  test("outside_clear",abs(winding(v,t,(2.,2.,2.)))<1e-10)
  test("orientation_reversal",abs(winding(v,[tuple(reversed(x)) for x in t],(.1,.1,.1))+winding(v,t,(.1,.1,.1)))<1e-10)
 else:
  a=((0,0,0),(1,1,1))
  test("separated",separated(a,((2,0,0),(3,1,1))))
  test("overlap_negative",not separated(a,((.5,.5,.5),(1.5,1.5,1.5))))
  test("containment_negative",not separated(a,((.1,.1,.1),(.9,.9,.9))))
  test("touch_not_clear",not separated(a,((1,0,0),(2,1,1))))
 out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps({"scope":"synthetic only","shard":shard,"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"runtime":sys.version,"platform":platform.platform(),"start_utc":start,"end_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"tests":rows},indent=2),encoding="utf8")
if __name__=="__main__":main()
