import bpy, math, random
from mathutils import Vector, Matrix, Euler, noise
C=bpy.context; D=bpy.data
FOG_L=(.20,.012,.028); FOG_R=(.012,.045,.17)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
_fog=None
def foggroup():
    """mistura qualquer cor com a névoa: vermelha à esquerda, azul à direita, conforme a distância"""
    g=D.node_groups.new('Fog','ShaderNodeTree')
    g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader')
    g.interface.new_socket('Amt',in_out='INPUT',socket_type='NodeSocketFloat').default_value=1
    g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader')
    N=g.nodes; L=g.links
    i=N.new('NodeGroupInput'); o=N.new('NodeGroupOutput')
    cam=N.new('ShaderNodeCameraData'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=9; mr.inputs[2].default_value=48; mr.inputs[4].default_value=.93
    pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=.8
    geo=N.new('ShaderNodeNewGeometry'); sx=N.new('ShaderNodeSeparateXYZ'); mx=N.new('ShaderNodeMapRange'); mx.inputs[1].default_value=-9; mx.inputs[2].default_value=9; mx.interpolation_type='SMOOTHSTEP'
    rp=N.new('ShaderNodeMix'); rp.data_type='RGBA'; rp.inputs[6].default_value=(*FOG_L,1); rp.inputs[7].default_value=(*FOG_R,1)
    em=N.new('ShaderNodeEmission'); ms=N.new('ShaderNodeMixShader'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'
    lp=N.new('ShaderNodeLightPath'); mu2=N.new('ShaderNodeMath'); mu2.operation='MULTIPLY'
    L.new(cam.outputs['View Distance'],mr.inputs[0]); L.new(mr.outputs[0],pw.inputs[0]); L.new(pw.outputs[0],mu.inputs[0]); L.new(i.outputs[1],mu.inputs[1])
    L.new(mu.outputs[0],mu2.inputs[0]); L.new(lp.outputs['Is Camera Ray'],mu2.inputs[1])
    L.new(geo.outputs['Position'],sx.inputs[0]); L.new(sx.outputs[0],mx.inputs[0]); L.new(mx.outputs[0],rp.inputs[0]); zr=N.new('ShaderNodeMapRange'); zr.inputs[1].default_value=-1; zr.inputs[2].default_value=17; zr.inputs[3].default_value=1.25; zr.inputs[4].default_value=.10; L.new(sx.outputs[2],zr.inputs[0]); L.new(zr.outputs[0],em.inputs[1]); L.new(rp.outputs[2],em.inputs[0])
    L.new(mu2.outputs[0],ms.inputs[0]); L.new(i.outputs[0],ms.inputs[1]); L.new(em.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],o.inputs[0])
    return g
def _mk(name):
    m=D.materials.new(name); m.use_nodes=True; m.node_tree.nodes.clear(); return m,m.node_tree.nodes,m.node_tree.links
def _finish(m,N,L,out,fog):
    global _fog
    if not _fog or _fog.name not in D.node_groups: _fog=foggroup()
    g=N.new('ShaderNodeGroup'); g.node_tree=_fog; g.inputs[1].default_value=fog
    o=N.new('ShaderNodeOutputMaterial'); L.new(out,g.inputs[0]); L.new(g.outputs[0],o.inputs[0]); return m
_cache={}
def mat(name,col,rough=.9,metal=0,emit=0,fog=1,noise_amt=0):
    if name in _cache: return _cache[name]
    m,N,L=_mk(name)
    p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    p.inputs['Specular IOR Level'].default_value=.15 if not metal else .6
    if noise_amt:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.2; t.inputs['Detail'].default_value=3
        tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],t.inputs['Vector'])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*[c*(1-noise_amt) for c in col],1); mx.inputs[7].default_value=(*[min(1,c*(1+noise_amt)) for c in col],1)
        L.new(t.outputs[0],mx.inputs[0]); L.new(mx.outputs[2],p.inputs['Base Color'])
    _cache[name]=_finish(m,N,L,p.outputs[0],fog); return _cache[name]
def glow(name,col,s,fog=.4,alpha=1):
    if name in _cache: return _cache[name]
    m,N,L=_mk(name); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=s; out=e.outputs[0]
    if alpha<1:
        t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=alpha; L.new(t.outputs[0],x.inputs[1]); L.new(out,x.inputs[2]); out=x.outputs[0]
    _cache[name]=_finish(m,N,L,out,fog if alpha==1 else 0); return _cache[name]
def ink():
    if 'ink' in _cache: return _cache['ink']
    m,N,L=_mk('ink'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.002,.002,.005,1)
    t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); g=N.new('ShaderNodeNewGeometry'); lp=N.new('ShaderNodeLightPath')
    a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[0].default_value=1; L.new(g.outputs['Backfacing'],a.inputs[1])
    b=N.new('ShaderNodeMath'); b.operation='MULTIPLY'; L.new(a.outputs[0],b.inputs[0]); L.new(lp.outputs['Is Camera Ray'],b.inputs[1])
    L.new(b.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2])
    _cache['ink']=_finish(m,N,L,x.outputs[0],0); return _cache['ink']
def reset_cache(): _cache.clear()
def add(name,me,m,parent=None,loc=(0,0,0),rot=(0,0,0),scl=(1,1,1),line=.036,smooth=True,thick=0,sub=0,bevel=0):
    o=D.objects.new(name,me); C.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=scl
    if parent: o.parent=parent
    me.materials.clear(); me.materials.append(m); me.materials.append(ink())
    for p in me.polygons: p.use_smooth=smooth; p.material_index=0
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2; b.limit_method='ANGLE'
    if thick: s=o.modifiers.new('t','SOLIDIFY'); s.thickness=thick; s.offset=0
    if sub: u=o.modifiers.new('u','SUBSURF'); u.levels=sub; u.render_levels=sub
    if line:
        s=o.modifiers.new('ink','SOLIDIFY'); s.thickness=line/((abs(scl[0])+abs(scl[1])+abs(scl[2]))/3); s.offset=1; s.use_flip_normals=True; s.material_offset=1; s.use_rim=False; s.use_even_offset=False
    return o
def empty(name,loc=(0,0,0),rot=(0,0,0),parent=None,scl=1):
    e=D.objects.new(name,None); C.scene.collection.objects.link(e); e.location=loc; e.rotation_euler=rot; e.scale=(scl,)*3
    if parent: e.parent=parent
    return e
def mesh(v,f):
    me=D.meshes.new('m'); me.from_pydata([tuple(x) for x in v],[],f); me.validate(); me.update(); return me
def ball(rx,ry,rz,e=1.0,nu=40,nv=24,shape=None):
    """superelipsoide; e<1 deixa mais quadrado"""
    v=[];f=[]
    sp=lambda x:math.copysign(abs(x)**e,x)
    for j in range(nv+1):
        ph=-math.pi/2+math.pi*j/nv
        for i in range(nu):
            th=2*math.pi*i/nu
            p=[rx*sp(math.cos(ph))*sp(math.cos(th)),ry*sp(math.cos(ph))*sp(math.sin(th)),rz*sp(math.sin(ph))]
            v.append(shape(*p) if shape else p)
    for j in range(nv):
        for i in range(nu): a=j*nu+i;b=j*nu+(i+1)%nu; f.append((a,b,b+nu,a+nu))
    me=mesh(v,f)
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def lathe(prof,nu=40,a0=0,a1=2*math.pi,hem=None,off=(0,0)):
    """prof: (z,rx,ry) de baixo para cima. ângulo 0 = +X, frente = -Y"""
    full=abs(a1-a0-2*math.pi)<1e-6; n=nu if full else nu+1; v=[];f=[]
    for k,(z,rx,ry) in enumerate(prof):
        for i in range(n):
            a=a0+(a1-a0)*i/nu; zz=z+(hem(a) if hem and k==0 else 0)
            v.append((rx*math.cos(a),ry*math.sin(a),zz))
    for k in range(len(prof)-1):
        for i in range(nu): a=k*n+i;b=k*n+(i+1)%n; f.append((a,b,b+n,a+n))
    return mesh(v,f)
def sheet(fn,nu,nv):
    v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; n=nu+1
    return mesh(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(nv) for i in range(nu)])
def tube(pts,rad,n=10,flat=1.0,res=8):
    """tubo afinando que passa pelos pontos (catmull-rom); rad = lista ou função(t)"""
    P=[Vector(p) for p in pts]; Q=[]
    PP=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]
    for s in range(len(P)-1):
        a,b,c,d=PP[s:s+4]
        for k in range(res):
            t=k/res; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    Q.append(P[-1]); m=len(Q); v=[];f=[]
    rf=rad if callable(rad) else (lambda t:rad[min(int(t*(len(rad)-1)),len(rad)-2)]*(1-(t*(len(rad)-1)-min(int(t*(len(rad)-1)),len(rad)-2)))+rad[min(int(t*(len(rad)-1)),len(rad)-2)+1]*(t*(len(rad)-1)-min(int(t*(len(rad)-1)),len(rad)-2)))
    up=Vector((0,0,1)) if abs((Q[1]-Q[0]).normalized().z)<.9 else Vector((0,1,0))
    for k,q in enumerate(Q):
        d=(Q[min(k+1,m-1)]-Q[max(k-1,0)]).normalized(); x=d.cross(up).normalized(); up=x.cross(d).normalized(); r=max(rf(k/(m-1)),.002)
        for i in range(n): a=2*math.pi*i/n; v.append(q+x*r*math.cos(a)+up*r*flat*math.sin(a))
    for k in range(m-1):
        for i in range(n): a=k*n+i;b=k*n+(i+1)%n; f.append((a,b,b+n,a+n))
    f.append(tuple(range(n-1,-1,-1))); f.append(tuple((m-1)*n+i for i in range(n)))
    me=mesh(v,f); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def prism(poly,depth):
    """polígono em XZ extrudado em Y"""
    n=len(poly); v=[(x,-depth/2,z) for x,z in poly]+[(x,depth/2,z) for x,z in poly]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=mesh(v,f); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def torus(R,r,n=64,k=8,a0=0,a1=2*math.pi):
    full=abs(a1-a0-2*math.pi)<1e-6; m=n if full else n+1; v=[];f=[]
    for i in range(m):
        a=a0+(a1-a0)*i/n
        for j in range(k): b=2*math.pi*j/k; v.append(((R+r*math.cos(b))*math.cos(a),r*math.sin(b),(R+r*math.cos(b))*math.sin(a)))
    for i in range(n):
        for j in range(k): a=i*k+j;b=i*k+(j+1)%k;c=((i+1)%m)*k; f.append((a,b,c+(j+1)%k,c+j))
    me=mesh(v,f); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def light(kind,loc,col,power,size=1,target=None,parent=None):
    l=D.lights.new(kind,kind); l.color=col; l.energy=power
    if kind=='AREA': l.size=size
    elif kind!='SUN': l.shadow_soft_size=size
    o=D.objects.new(kind,l); C.scene.collection.objects.link(o); o.location=loc
    o.visible_camera=False; o.visible_transmission=False
    if parent:o.parent=parent
    if target: o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def camera(loc,target,lens=35,roll=0):
    c=D.cameras.new('cam'); o=D.objects.new('cam',c); C.scene.collection.objects.link(o); c.lens=lens; o.location=loc
    q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); C.scene.camera=o; return o
