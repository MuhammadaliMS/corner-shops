"""Street, architectural joinery, shutters, plants and lighting shared across the set."""
from kit import *
from random import Random
from math import sqrt

def finishes():
  """Mix limestone, brick and hand-painted finishes. Keep the studio seamless."""
  for k,v in dict(
    wine='862132',oxblood='591c2b',brie='f9deb1',merlot='481624',croissant='df8229',
    crust='bc5a1e',bake='f2b355',pistachio='a1d67b',mint='6be0cf',oat='fff1d6',
    shell='fec0ba',cherry='ec3b5a',mango='ff9d30',sherbet='fa6c89',inkBlue='192c57',
    peachIce='ffbc82',vanilla='fff1cf',candy='fb94b1',milkglass='bfe4df',
    oceanBlue='0e4fa9',skyBlue='157cc9',ultramarine='123d92',magenta='e62377',
    blueBlack='17182d',tangerine='ff6423',ochre='e69938',sandal='db995b',clove='6d3724',
    aubergine='512657',loden='28583d',racing='073f39',richTeal='00695b',birch='dbbb8a',
    hibiscus='e93053',pinkish='ff6178',marigold='ffbf0f',savoy='2a484a',frond='347b43',
    spice='a93816',corn='ffcf33',duckegg='95d6ce',wineGlass='61343b',tile='00848e',
    atlas='185aa2',cobalt='214376',oldblue='203a57',saffron2='ffc33d',poppy='e6321c',
    plaster='ffefdc',waterLine='94d9d6',mortar='c8a995',woodlight='e6ae5c',
    raisin='47252b',bread='d17932',heart='ec5f84',pinkClay='ebab98',fawn='c0805e',
    blueSlate='3a5772',gunmetal='243347',darkGreen='053932',cacao='472117',
    fern='5a993a',olive2='97ac43',fig='673232',petunia='ba2265',rosewood='642a26'
    ).items():
    paint(k,v,.412)
  for k,v,grain in [('stone','dfcaa5',19),('stucco','e78b66',34),('limestone','f1d8ad',18),
       ('marl','d2ac88',11),('brick','984332',26),('kiln','bf5337',26),('burnt','783b33',21),
       ('pot','c4663b',24),('siena','ae4527',17),('fresco','eebf56',21),
       ('roadstone','8f9ca3',24),('brickRed','b54b2e',22),('lightbrick','b76044',24),
       ('slate1','3d5267',21),('slate2','364a60',21),('slate3','495c6e',21),
       ('pebbles','cfbca0',36),('salmon','db816f',21),('bluewall','195cab',22),
       ('greenwall','257666',26),('whitewall','fff1cf',22),('dune','e9b588',17)]:
    paint(k,v,.62,texture=grain)
  for k,v in [('glacier','91d7d8'),('turq','16b8ac'),('lemonPaint','ffc11b'),('carmine','e74047'),
      ('darkglass','294759'),('porch','1b4451'),('poolblue','1f8ea2'),('vinyl','151520'),
      ('candycoat','f26787'),('inkglaze','12457c'),('biscuit','fff2d5'),('greenpot','087b6d')]:
    paint(k,v,.222,.125,gloss=.44)
  paint('canal','246778',.126,.354,gloss=.50)
  paint('brushed','e8bb60',.245,.68)
  paint('haze','ffbd62',.32,emit=.75)
  paint('pearl','fff0c6',.26,emit=1.02)
  paint('blushLamp','ff3d67',.23,emit=1.12)
  paint('aquaLamp','85ffdf',.23,emit=.98)
  paint('whiteRoom','f5ede7',.72)

def base(style,w=6.55,y=.555,d=5.75,top='curb',trim='band',pattern='slabs'):
  """Cast a low rounded display tile. The walkable surface ends at Z = 0."""
  with group('Paving • '+style):
    slab('Base | foundation',(0,y,-.214),(w,d,.183),.259,trim,.034)
    slab('Base | stone',(0,y,-.076),(w-.015,d-.015,.153),.247,top,.023)
    if pattern=='none':
      return
    rng=Random(376)
    palette={'brick':['brick','burnt','lightbrick','brickRed','kiln'],
             'cobble':['gravel','roadstone','metalPaint','grey','concrete'],
             'sand':['dune','marl','almond','pebbles'],
             'slabs':[top,top,'curb']}.get(pattern,[top])
    ny,nx={'cobble':(10,17),'brick':(12,16),'sand':(7,14)}.get(pattern,(4,9))
    dz=(d/2-y-.095)/ny
    tiles=[]
    for row in range(ny):
      z0=y-d*.5+.065
      yy=z0+(row+.5)*dz
      m=nx+(row%2)
      dx=(w-.152)/m
      for j in range(m):
        tiles.append((((j+.5-m/2)*dx,yy,-.004),(dx-.016,dz-.014,.024),rng.choice(palette)))
    boxes('Front | individual pavers',tiles,.006)
    for j in range(8):
      x=(j-3.5)*(w-.32)/8
      box('Kerb | cut stone',(x,y-d/2+.053,-.062),((w-.32)/8-.012,.096,.135),top,.01)

def arch_outline(width,height,curve=1,n=28):
  """Topped opening from a rectangular stem and a half ellipse."""
  r=width/2
  h=min(curve*r,height*.86)
  return [(-r,0),(r,0)]+[(r*cos(j*pi/n),height-h+h*sin(j*pi/n)) for j in range(n+1)]

def arch(name,x,y,z,w,h,d,mat,curve=1,b=.01):
  """Vertical arched panel towards the street."""
  return prism(name,arch_outline(w,h,curve),-d*.5,d*.5,mat,'xz',b,(x,y,z))

def crest(name,p,r,mat,trim='brass',depth=.102):
  """Round projecting sign with raised rim, facing the pavement."""
  x,y,z=p
  cyl(name,p,r,depth,mat,.012,48,FRONT)
  ring(name+' | edge',(x,y-depth*.53,z),r-.027,.016,trim,'xz',48)

def window(p,w,h,colour='cream',pane='darkglass',nx=3,ny=3,sill='stone',curtains=False):
  """Recessed straight sash with a stone sill, optional fabric and reflected sky."""
  with group('Joinery | window',p):
    box('Window | shadow',XYZ,(w+.155,.095,h+.17),'espresso')
    box('Window | casing',(0,-.062,0),(w+.108,.102,h+.123),colour,.01)
    box('Window | glass',(0,-.121,0),(w,.043,h),pane,.008)
    if curtains:
      for s in [-1,1]:
        for j in range(3):
          box('Linen curtain',(s*(w*.425-j*.045),-.154,0),(.048,.025,h-.043),
              'ivory' if j%2 else 'cream',.006)
    for j in range(1,nx):
      box('Sash | mullion',(-w/2+j*w/nx,-.171,0),(.034,.053,h),colour,.006)
    for j in range(1,ny):
      box('Sash | glazing bar',(0,-.171,-h/2+j*h/ny),(w,.054,.034),colour,.005)
    box('Sash | sill',(0,-.124,-h/2-.096),(w+.252,.361,.111),sill,.019)

def shutters(p,w,h,col='pine',slat='richTeal'):
  """Pair of wooden louvered shutters."""
  x,y,z=p
  for s in [-1,1]:
    with group('Louvered shutter',(x+s*.739*w,y,z),s*.089):
      width=w*.435
      box('Shutter | stile',XYZ,(width,.092,h),col)
      for i in range(11):
        box('Shutter | blade',(0,-.057,h*(-.412+.0824*i)),(width-.077,.055,h*.066),
            slat,.005,(.261,0,0))
      for dz in [-h*.36,h*.36]:
        box('Hinge',(s*width*.31,-.089,dz),(width*.303,.023,.034),'iron')

def door(p,w=1,h=2.31,col='wine',edge='merlot',pane='haze',grid=2,knob='brass'):
  """Glazed timber door with kick plate and round brass pull."""
  with group('Shop door',p):
    box('Door | jamb',(0,0,h/2),(w+.168,.132,h+.075),edge)
    box('Door | frame',(0,-.069,h/2),(w,.081,h),col)
    box('Door | warm glass',(0,-.118,h*.633),(w-.158,.032,h*.59),pane)
    for j in range(1,grid):
      box('Door | muntin',((w-.158)*(j/grid-.5),-.153,h*.633),(.025,.038,h*.598),col,.004)
    for j in range(1,4):
      box('Door | muntin',(0,-.151,h*(.338+j*.147)),(w-.125,.043,.024),col,.005)
    box('Panel | reveal',(0,-.12,h*.181),(w-.17,.045,h*.206),edge)
    box('Panel | centre',(0,-.147,h*.181),(w-.249,.03,h*.161),col)
    box('Door | shoe',(0,-.153,.078),(w-.101,.023,.102),knob,.003)
    ball('Door | handle',(w*.397,-.202,h*.449),.048,knob)
    box('Door | threshold',(0,-.153,.041),(w+.178,.468,.082),'curb',.016)

def sconce(p,mat='iron',shade='candle',s=1):
  """Gooseneck lantern with four fine corner bars."""
  with group('Street lamp',p,scale=s):
    cyl('Lamp | foot',(0,0,.126),.093,.093,mat,.008,24,FRONT)
    wire('Lamp | crook',[(0,-.019,.127),(0,-.22,.181),(0,-.328,.122),(0,-.351,.07)],.022,mat)
    turn('Lamp | hood',(0,-.35,0),[(-.016,.155),(.014,.156),(.096,.049),(.113,.049)],mat,8)
    cyl('Lamp | globe',(0,-.35,-.156),.115,.27,shade,.01,8)
    cyl('Lamp | bottom',(0,-.35,-.301),.135,.036,mat,.005,8)
    for a in [pi*.25,pi*.75,pi*1.25,pi*1.75]:
      rod('Lamp | bar',(.113*cos(a),-.35+.113*sin(a),-.29),
          (.113*cos(a),-.35+.113*sin(a),0),.009,mat,8)
    ball('Lamp | finial',(0,-.35,-.352),.043,mat,n=12)

def flower(p,r,mat,tilt=0):
  """Small radial blossom on the front of a planter."""
  x,y,z=p
  for j in range(5):
    a=j*TAU/5+tilt
    ball('Flower | petal',(x+r*.52*cos(a),y+.015*sin(a),z+r*.52*sin(a)),
         (.51*r,.367*r,.41*r),mat,(0,-a,0),10)
  ball('Pollen',(x,y-.023,z),r*.294,'corn',n=10)

def foliage(name,p,width,height,count,seed,colours=('frond','pine','fern','olive2'),hang=0):
  """Fold each leaf along its vein. All foliage in one editable mesh."""
  rng=Random(seed)
  verts=[]; faces=[]; inds=[]
  for j in range(count):
    a=j*2.399+.16
    d=Vector((cos(a),sin(a),0))
    u=Vector((-sin(a),cos(a),0))
    length=width*rng.uniform(.42,1.11)
    tall=height*rng.uniform(.47,1.202)
    r=width*rng.uniform(.083,.218)
    col=rng.randrange(len(colours))
    for k in range(7):
      t=k/6
      ctr=Vector(p)+d*length*(t*.37+.65*t*t)+Vector((0,0,tall*t*(1.362-t*(.288+.629*length/width))-hang*t*t))
      side=r*sin(pi*t)**.6+.0001
      idx=len(verts)
      verts += [tuple(ctr-u*side),tuple(ctr+Vector((0,0,side*.46))),tuple(ctr+u*side)]
      if k:
        faces += [(idx-3,idx-2,idx+1,idx),(idx-2,idx-1,idx+2,idx+1)]
        inds += [col,col]
  return mesh(name,verts,faces,list(colours),inds=inds)

def pot(p,scale=1,finish='pot',seed=1,bloom=None):
  """Flowering porch plant in a tapered clay container."""
  with group('Patio planter',p,scale=scale):
    turn('Fired clay',XYZ,[(.008,.159),(.042,.172),(.331,.235),(.34,.255),(.397,.255),(.41,.226)],finish)
    cyl('Potting soil',(0,0,.405),.211,.012,'espresso')
    foliage('Planter | sprays',(0,0,.399),.351,.591,21,seed)
    if bloom:
      for j in range(5):
        a=j*2.042
        q=(.216*cos(a),.215*sin(a),.789+.119*sin(a+1.477))
        rod('Stem',(0,0,.42),q,.008,'leaf',8)
        flower(q,.089,bloom,a)

def flowerbox(p,width,seed=0,mat='pine',blooms=('red','pinkish','milk')):
  """A planted trough, complete with a second tier of flowers."""
  with group('Flower box',p):
    rng=Random(seed)
    box('Trough',(0,0,0),(width,.253,.161),mat,.024)
    box('Trough | lip',(0,0,.074),(width+.049,.281,.044),mat)
    for i in range(max(3,round(width*5))):
      x=(i/(max(3,round(width*5))-1)-.5)*(width-.137)
      foliage('Trough | foliage',(x,0,.09),.207,.297,11,seed+i)
      for z in [.18,.277]:
        flower((x+rng.uniform(-.072,.071),-.136,z+.068*rng.random()),.062,rng.choice(blooms),i)

def sandwich(p,word,sub,colour='walnut',board='juniper',yaw=.16):
  """A real hinged pavement board with hand-set type."""
  with group('Pavement board',p,yaw):
    for side in [-1,1]:
      for x in [-.333,.333]:
        box('Easel | leg',(x,side*.151,.546),(.059,.063,1.11),colour,.007,(side*.238,0,0))
    rod('Easel | hinge',(-.407,0,1.06),(.407,0,1.06),.034,'brass')
    with group('Menu face',(0,-.159,.591)) as holder:
      holder.rotation_euler.x=-.238
      box('Frame',XYZ,(.677,.075,.882),colour)
      box('Print',(0,-.047,0),(.598,.041,.779),board)
      letter('Daily selection',word,(0,-.075,.14),.135,'ivory',width=.509,face='serif')
      letter('Hand-painted',sub,(0,-.076,-.136),.11,'peach',width=.472)
      for z in [-.31,.306,0]:
        box('Flourish',(0,-.075,z),(.452 if z else .21,.012,.014),'brass',.002)

def cornice(name,z,w,d,front,h,mat,b=.02):
  """Straight shelf from the stated front Y to its rear."""
  return box(name,(0,front+d/2,z),(w,d,h),mat,b)
