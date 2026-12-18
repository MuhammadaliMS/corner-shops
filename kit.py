"""Miniature construction kit shared by the six independent storefronts. Units are metres."""
from contextlib import contextmanager
from math import pi, sin, cos, radians, atan2
from mathutils import Vector, Euler, Matrix
import bpy
import bmesh
import os

TAU = 2*pi
XYZ = (0, 0, 0)
C = bpy.context
S = C.scene
M = {}
stack = []
fonts = {}
geometry = {}
lettering = []
roots = {}
render_cameras = {}

def swatch(hexcode):
  """Convert an sRGB paint chip to linear RGB."""
  s = hexcode.lstrip('#')
  if len(s)!=6:
    raise ValueError('Use six-digit paint codes')
  def linear(c):
    t = c/255.0
    return t/12.92 if t<=0.04045 else ((t+0.055)/1.055)**2.4
  return tuple(linear(int(s[i:i+2],16)) for i in (0,2,4))+(1,)

def paint(key, col, rough=.44, metal=0, emit=0, gloss=0, texture=0):
  """Create a small-scale physical finish, with optional procedural grain."""
  mat = bpy.data.materials.new(key)
  mat.diffuse_color=swatch(col)
  mat.use_nodes=True
  nodes=mat.node_tree.nodes
  links=mat.node_tree.links
  bs=nodes.get('Principled BSDF')
  bs.inputs['Base Color'].default_value=swatch(col)
  bs.inputs['Roughness'].default_value=rough
  bs.inputs['Metallic'].default_value=metal
  bs.inputs['Coat Weight'].default_value=gloss
  if emit:
    bs.inputs['Emission Color'].default_value=swatch(col)
    bs.inputs['Emission Strength'].default_value=emit
  if texture:
    tex=nodes.new('ShaderNodeTexCoord')
    tex.location=(-980,260)
    noise=nodes.new('ShaderNodeTexNoise')
    noise.location=(-740,300)
    noise.inputs['Scale'].default_value=texture
    noise.inputs['Detail'].default_value=3
    links.new(tex.outputs['Object'],noise.inputs[0])
    bump=nodes.new('ShaderNodeBump')
    bump.location=(-300,-130)
    bump.inputs['Strength'].default_value=.26
    bump.inputs['Distance'].default_value=.008
    links.new(noise.outputs['Fac'],bump.inputs['Height'])
    links.new(bump.outputs[0],bs.inputs['Normal'])
    shade=nodes.new('ShaderNodeValToRGB')
    shade.location=(-420,260)
    for idx, value in enumerate((.78,1.09)):
      shade.color_ramp.elements[idx].color=tuple(v*value for v in swatch(col)[:3])+(1,)
    links.new(noise.outputs['Fac'],shade.inputs[0])
    links.new(shade.outputs[0],bs.inputs['Base Color'])
  M[key]=mat

def palette():
  """Mix lacquer, glaze, printed enamel, fabric, light and paper."""
  for key,color in dict(
    chalk='fff3d7',cream='f0e3c8',ivory='fff5e3',honey='ffb31c',lemon='ffdc50',
    coral='f15335',satsuma='ff8522',red='ce3925',ruby='8a2524',ink='142936',
    navy='17435b',ocean='256783',pool='72c3bc',aqua='a8e0d2',eau='dbf4db',
    celadon='51b39f',pine='1e7566',green='64973a',lime='acca4d',leaf='337655',
    jade='20938b',teal='126373',petrol='154454',midnight='193439',juniper='0a4148',
    denim='324f69',cocoa='522f2a',chocolate='382322',espresso='261a20',
    saffron='e89326',peach='ffc380',mist='b3cbc4',cloud='dfeddb',indigo='264d77',
    almond='d8aa76',skin='e5a176',lightSkin='ffc499',blush='d27a5e',gum='ce5254',
    rubber='262631',black='141721',coal='292c36',grout='c5b9a7',
    grey='818187',band='4c5360',ceramic='d4d7ce',orchid='cd6474',
    silk='ff959c',pink='ffb8c5',petal='ffdde0',rose='ff82a5',berry='e5547a',
    ice='c5eff2',letter='fffcee',sky='7bcbd8',lilac='9375ad',olive='53724b',
    moss='304d39',metalPaint='889598',night='132933'
    ).items():
    paint(key,color)
  for name,col,rough,metal in [
    ('brass','d59848',.27,.63),('nickel','c1cac8',.30,.7),('steel','78858a',.34,.6),
    ('silver','e9ece6',.19,.78),('copper','bd653b',.27,.52),('iron','454654',.43,.5),
    ('zinc','9ba8ae',.41,.53),('roof','255061',.35,.32),('seam','376677',.34,.32)]:
    paint(name,col,rough,metal)
  for name,col in [('vermilion','f44923'),('taxi','ffaf16'),('glaze','138f8c'),
                   ('sea','19656e'),('bottle','46957b'),('porcelain','f6ead4'),
                   ('duck','289792'),('emerald','087470')]:
    paint(name,col,.29,.06,gloss=.33)
  for i,c in enumerate(['276d79','36848b','52a8a4','71bdb0','439592','389c9e']):
    paint('glass'+str(i),c,.17,.22,.075,.46)
  for name,c,strength in [
      ('rice','ffe7a4',1.65),('amber','ff993a',1.15),('gold','ffc456',1.9),
      ('milk','fff2cd',1.4),('candle','ffcd79',2.45),('tube','fff3ce',3.4),
      ('lightRed','ff5021',.64),('soda','b5fbf5',1.1),('tea','e8822f',.39)]:
    paint(name,c,.28,emit=strength)
  for name,c,scale in [
    ('sidewalk','bbb3aa',28),('curb','d2cbbe',30),('gravel','88858a',55),
    ('concrete','afa296',19),('road','515464',42),('ground','f4eaf2',0),
    ('wood','a9532b',13),('cedar','d58a42',17),('walnut','743e2a',16),
    ('bark','5c3433',13),('linen','164755',58),('paper','ffdea0',40)]:
    paint(name,c,.64,texture=scale)

def reset():
  """Start with only a single scene in a fresh background process."""
  if not bpy.app.background:
    raise RuntimeError('Run from the command line in background mode to protect your open scene.')
  for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj,do_unlink=True)
  for col in list(bpy.data.collections):
    bpy.data.collections.remove(col)
  for mat in list(bpy.data.materials):
    if mat.users==0:
      bpy.data.materials.remove(mat)
  S.name='Corner Shops'
  S.unit_settings.system='METRIC'
  S.render.fps=60
  S.render.fps_base=1
  palette()

def attach(name,data,loc=XYZ,rot=XYZ):
  """Link a local object to the current collection and anchor."""
  ob=bpy.data.objects.new(name,data)
  col,parent=stack[-1] if stack else (S.collection,None)
  col.objects.link(ob)
  ob.parent=parent
  ob.location=loc
  ob.rotation_euler=rot
  return ob

@contextmanager
def group(name,xyz=XYZ,yaw=0,scale=1,folder=False):
  """Build with local measurements so an assembly can move as a unit."""
  col,parent=stack[-1] if stack else (S.collection,None)
  if folder or not stack:
    child=bpy.data.collections.new(name)
    col.children.link(child)
    col=child
  stack.append((col,parent))
  ob=attach(name,None,xyz,(0,0,yaw))
  ob.empty_display_type='PLAIN_AXES'
  ob.empty_display_size=.16
  ob.scale=(scale,)*3
  if not parent:
    roots[name]=ob
    ob.empty_display_size=.42
  stack[-1]=(col,ob)
  try:
    yield ob
  finally:
    stack.pop()

def geo(name,verts,faces,mat=None,inds=None,smooth=False):
  """Build one reusable mesh with optional face colour assignments."""
  data=bpy.data.meshes.new(name)
  data.from_pydata(verts,[],faces)
  if mat:
    for m in ([mat] if isinstance(mat,str) else mat):
      data.materials.append(M[m])
  if inds is not None:
    data.polygons.foreach_set('material_index',inds)
  if smooth:
    data.polygons.foreach_set('use_smooth',[True]*len(faces))
  data.update()
  return data

def soften(ob,width,steps=3):
  """Roll an edge just enough for it to catch the softbox."""
  if width>0:
    bevel=ob.modifiers.new('Rolled edges','BEVEL')
    bevel.segments=steps
    bevel.width=width
    bevel.limit_method='ANGLE'
    bevel.angle_limit=.48
    bevel.harden_normals=True
    bevel.use_clamp_overlap=True
    wt=ob.modifiers.new('Face normals','WEIGHTED_NORMAL')
    wt.keep_sharp=True
  return ob

def mesh(name,v,f,mat,loc=XYZ,rot=XYZ,b=0,inds=None,smooth=False,steps=3):
  """Create and place an original mesh."""
  return soften(attach(name,geo(name,v,f,mat,inds,smooth),loc,rot),b,steps)

CF=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def corners(size):
  """Corners of a centred box in winding order."""
  x,y,z=[v*.5 for v in size]
  return [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),
          (-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]

def box(name,p,size,mat,b=.012,rot=XYZ,steps=3):
  """Make a bevelled box, sharing the mesh for matching parts."""
  if min(size)<=0:
    raise ValueError(f'Bad dimensions for {name}: {size}')
  key=('box',tuple(size),mat)
  if key not in geometry:
    geometry[key]=geo(name,corners(size),CF,mat)
  return soften(attach(name,geometry[key],p,rot),min(b,.475*min(size)),steps)

def boxes(name,items,b=0,steps=2):
  """Batch arrays of separate bricks into one mesh for easy facade editing."""
  v,f,mats,indices=[],[],[],[]
  for p,size,m,*rotation in items:
    if m not in mats:
      mats.append(m)
    offset=len(v)
    pts=corners(size)
    if rotation:
      R=Euler(rotation[0]).to_matrix()
      pts=[R@Vector(a) for a in pts]
    v.extend([tuple(p[i]+a[i] for i in range(3)) for a in pts])
    f.extend([tuple(i+offset for i in face) for face in CF])
    indices.extend([mats.index(m)]*6)
  return mesh(name,v,f,mats,b=b,inds=indices,steps=steps)

def prism(name,outline,lo,hi,mat,plane='xy',b=0,loc=XYZ,rot=XYZ,steps=3):
  """Extrude a simple 2D contour in any principal plane."""
  pts=list(outline)
  n=len(pts)
  if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:]+pts[:1]))<0:
    pts.reverse()
  def trans(x,y,d):
    return (x,y,d) if plane=='xy' else ((x,-d,y) if plane=='xz' else (d,x,y))
  if plane=='xz':
    lo,hi=-hi,-lo
  v=[trans(x,y,d) for d in (lo,hi) for x,y in pts]
  f=[tuple(reversed(range(n))),tuple(range(n,2*n))]
  f.extend((i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n))
  ob=mesh(name,v,f,mat,loc,rot,b,steps=steps)
  return ob

def rounded(w,h,r,steps=12):
  """Rounded rectangular outline, counterclockwise from its right side."""
  r=min(r,w*.499,h*.499)
  return [(sx*(w/2-r)+r*cos((q+j/steps)*pi/2),
           sy*(h/2-r)+r*sin((q+j/steps)*pi/2))
          for q,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))
          for j in range(steps+1)]

def slab(name,p,size,r,mat,b=.008,plane='xy',rot=XYZ):
  """Rounded architecture and enamel sign blanks."""
  x,y,z=size
  w,h,d=(x,y,z) if plane=='xy' else ((x,z,y) if plane=='xz' else (y,z,x))
  return prism(name,rounded(w,h,r),-d/2,d/2,mat,plane,b,p,rot)

def turn(name,p,sections,mat,n=32,rot=XYZ,b=0):
  """Lathe a profile of (height,radius) pairs, with flat caps."""
  key=('revolve',tuple(sections),mat,n)
  if key not in geometry:
    v=[(r*cos(TAU*i/n),r*sin(TAU*i/n),z) for z,r in sections for i in range(n)]
    f=[(j+i,j+(i+1)%n,j+(i+1)%n+n,j+i+n) for j in range(0,len(v)-n,n) for i in range(n)]
    f += [tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))]
    data=geo(name,v,f,mat)
    data.polygons.foreach_set('use_smooth',[True]*(len(f)-2)+[False,False])
    geometry[key]=data
  return soften(attach(name,geometry[key],p,rot),b)

def cyl(name,p,r,h,mat,b=.005,n=32,rot=XYZ):
  """Spin a cylindrical fitting around its local Z axis."""
  return turn(name,p,[(-h/2,r),(h/2,r)],mat,n,rot,min(b,h*.4,r*.4))

def ball(name,p,radii,mat,rot=XYZ,n=20):
  """Create a smooth ellipsoid with a shared unit sphere."""
  key=('sphere',n,mat)
  if key not in geometry:
    bm=bmesh.new()
    bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(6,n//2),radius=1)
    data=bpy.data.meshes.new(name)
    bm.to_mesh(data)
    bm.free()
    data.materials.append(M[mat])
    data.polygons.foreach_set('use_smooth',[True]*len(data.polygons))
    geometry[key]=data
  ob=attach(name,geometry[key],p,rot)
  ob.scale=(radii,)*3 if isinstance(radii,(int,float)) else radii
  return ob

def rod(name,a,b,r,mat,n=12,bevel=0,r2=None):
  """Connect arbitrary points with a round bar or a taper."""
  a,b=Vector(a),Vector(b)
  vec=b-a
  h=vec.length/2
  if h<1e-6:
    raise ValueError('Zero length rod in '+name)
  angles=vec.to_track_quat('Z','Y').to_euler()
  return turn(name,(a+b)*.5,[(-h,r),(h,r if r2 is None else r2)],mat,n,angles,bevel)

def wire(name,pts,r,mat,smooth=True,closed=False,res=6,sides=2):
  """Bend a pipe, electrical wire, or inlaid stroke through local points."""
  cv=bpy.data.curves.new(name,'CURVE')
  cv.dimensions='3D'
  cv.resolution_u=res
  cv.bevel_depth=r
  cv.bevel_resolution=sides
  cv.use_fill_caps=True
  sp=cv.splines.new('BEZIER' if smooth else 'POLY')
  sp.use_cyclic_u=closed
  data=sp.bezier_points if smooth else sp.points
  data.add(len(pts)-1)
  for node,pt in zip(data,pts):
    if smooth:
      node.co=pt
      node.handle_left_type=node.handle_right_type='AUTO'
    else:
      node.co=tuple(pt)+(1,)
  cv.materials.append(M[mat])
  return attach(name,cv)

def ring(name,p,r,w,mat,plane='xy',n=48):
  """A toroidal band in the requested plane."""
  pts=[]
  for j in range(n):
    x,y=r*cos(TAU*j/n),r*sin(TAU*j/n)
    pts.append((x,y,0) if plane=='xy' else ((x,0,y) if plane=='xz' else (0,x,y)))
  ob=wire(name,pts,w,mat,False,True,sides=3)
  ob.location=p
  return ob

def letter(name,label,p,height,mat,yaw=0,depth=.016,face='sans',width=None,space=1.03):
  """Set a physical sign in local type. Convert to outlines before delivery."""
  if face not in fonts:
    names={'sans':'DIN Alternate Bold','serif':'Georgia Bold','italic':'Georgia Bold Italic',
           'heavy':'Arial Black','tall':'Impact','thin':'Georgia'}
    folder=os.environ.get('CORNER_SHOPS_FONT_DIR','/System/Library/Fonts/Supplemental')
    path=os.path.join(folder,names[face]+'.ttf')
    # A missing system font leaves the new curve's built-in Blender face intact.
    fonts[face]=bpy.data.fonts.load(path) if os.path.isfile(path) else None
  cv=bpy.data.curves.new(name,'FONT')
  cv.body=label
  if fonts[face] is not None:
    cv.font=fonts[face]
  cv.space_character=space
  cv.align_x='CENTER'
  cv.align_y='CENTER'
  cv.size=1
  cv.extrude=.001
  cv.resolution_u=8
  cv.materials.append(M[mat])
  ob=attach(name,cv,p,(pi/2,0,yaw))
  lettering.append((ob,height,depth,width))
  return ob

def bake_type():
  """Centre each glyph by its ink bounds and remove external font dependencies."""
  C.view_layer.update()
  dg=C.evaluated_depsgraph_get()
  for ob,height,depth,width in lettering:
    cv=ob.data
    data=bpy.data.meshes.new_from_object(ob.evaluated_get(dg),depsgraph=dg)
    verts=data.vertices
    if not len(verts):
      raise ValueError('Font shape missing for '+cv.body)
    mn=[min(v.co[i] for v in verts) for i in (0,1,2)]
    mx=[max(v.co[i] for v in verts) for i in (0,1,2)]
    k=height/(mx[1]-mn[1])
    sx=k if width is None else min(k,width/(mx[0]-mn[0]))
    scale=Matrix.Diagonal((sx,k,depth/(mx[2]-mn[2]),1))
    data.transform(scale @ Matrix.Translation(Vector([(a+b)*-.5 for a,b in zip(mn,mx)])))
    replacement=bpy.data.objects.new('Type',data)
    ob.users_collection[0].objects.link(replacement)
    replacement.parent=ob.parent
    replacement.location=ob.location
    replacement.rotation_euler=ob.rotation_euler
    name=ob.name
    replacement['Inscription']=cv.body
    bpy.data.objects.remove(ob,do_unlink=True)
    replacement.name=name
    bpy.data.curves.remove(cv)
  for f in list(bpy.data.fonts):
    if f in fonts.values() or (f.filepath and not f.users):
      bpy.data.fonts.remove(f,do_unlink=True)
  lettering.clear()
  fonts.clear()

def light(name,p,color,power,size,target=None,kind='AREA'):
  """Place a warm practical, arched skylight or a soft key."""
  data=bpy.data.lights.new(name,kind)
  data.energy=power
  data.color=swatch(color)[:3]
  if kind=='AREA':
    data.shape='DISK'
    data.size=size
  if kind=='SUN':
    data.angle=size
  if kind=='POINT':
    data.shadow_soft_size=size
  ob=attach(name,data,p)
  if target is not None:
    ob.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
  return ob

def camera(name,look,azimuth,elevation,span):
  """Make a real orthographic camera on a three-quarter view."""
  data=bpy.data.cameras.new(name)
  data.type='ORTHO'
  data.ortho_scale=span
  data.clip_end=250
  data.dof.use_dof=False
  a,e=radians(azimuth),radians(elevation)
  offset=Vector((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))*34
  ob=attach(name,data,Vector(look)+offset)
  ob.rotation_euler=(-offset).to_track_quat('-Z','Y').to_euler()
  render_cameras[name]=ob
  return ob

FRONT=(pi/2,0,0)
RIGHT=(0,pi/2,0)
