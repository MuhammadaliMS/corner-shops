"""A pastel Floridian walk-up with a fluted soft-serve landmark."""
from details import *

def soft_serve():
  """Sweep a fluted star nozzle along a tightening helix ending in a curled tip."""
  with group('Landmark | soft serve',(1.019,.971,3.699),.04,1.092):
    cyl('Plinth',(0,0,.073),.428,.146,'turq',.033,48)
    turn('Waffle cone',XYZ,[(.122,.132),(1.377,.586),(1.394,.614),(1.493,.614),(1.508,.56)],'croissant',64,b=.008)
    for k in range(15):
      for side in [-1,1]:
        points=[]
        for j in range(17):
          t=j/16
          a=k*TAU/15+side*2.438*t
          r=.133+.454*t
          points.append((r*cos(a),r*sin(a),.122+t*1.255))
        wire('Biscuit | lattice',points,.019,'bake',True,res=2,sides=1)
    ring('Rolled rim',(0,0,1.436),.618,.045,'bake')
    turn('Vanilla',XYZ,[(1.436,.556),(1.65,.552),(2.096,.363),(2.36,.116)],'vanilla',48)
    def center(t):
      a=TAU*(3.126*t+.185)
      r=.458*(1-t**1.64)
      tip=max(0,(t-.855)/.145)
      return Vector((r*cos(a)+tip**2*.124,r*sin(a),1.519+1.137*t+.284*tip**2))
    vs,fs,ids=[],[],[]
    n,m=168,36
    for i in range(n+1):
      t=i/n
      c=center(t)
      tangent=(center(t+.0001)-center(max(t-.0001,0))).normalized()
      normal=tangent.cross(Vector((0,0,1))).normalized()
      other=tangent.cross(normal)
      for j in range(m):
        a=j*TAU/m
        r=(.301-.076*t)*(1-.986*max(0,(t-.736)/.264)**1.591)
        r*=1+.109*cos(6*a)
        vs.append(c+r*(cos(a)*normal+sin(a)*other))
        if i<n:
          u=i*m+j
          v=i*m+(j+1)%m
          fs.append((u,v,v+m,u+m))
          ids.append(1 if j in (2,3,4,20,21,22) else 0)
    fs.extend([tuple(reversed(range(m))),tuple(range(n*m,(n+1)*m))])
    mesh('Piped strawberry ribbon',vs,fs,['vanilla','shell'],inds=ids+[0,0],smooth=True)
    ball('Cherry',(-.321,-.165,2.551),.177,'carmine')
    wire('Stem',[(-.32,-.16,2.679),(-.389,-.153,2.876),(-.566,-.126,2.961)],.017,'loden')

def sign():
  """A hand-bent script tube on a Deco fin."""
  with group('Swirl | blade',(-.642,-.363,3.769),0,1.12):
    slab('Frame',XYZ,(3.161,.223,1.267),.566,'candycoat',.033,'xz')
    slab('Rim',(0,-.124,0),(3.016,.046,1.123),.495,'shell',.012,'xz')
    slab('Label',(0,-.155,0),(2.923,.055,1.035),.456,'cherry',.015,'xz')
    # Letter strokes in local coordinates on the sign face.
    strokes=[
      [(-.512,.191),(-.612,.321),(-.98,.328),(-1.152,.149),(-.984,.013),(-.672,-.111),(-.671,-.243),(-.927,-.347),(-1.159,-.291),(-1.135,-.178)],
      [(-.489,.117),(-.505,-.277),(-.397,-.247),(-.196,.09),(-.2,-.275),(-.041,-.199),(.102,.116),(.073,-.032),(.254,-.053)],
      [(.317,.115),(.207,-.25),(.311,-.284),(.481,-.157),(.581,.119),(.487,-.278),(.61,.018),(.77,.099),(.806,.006)],
      [(.749,-.203),(.939,-.031),(1.135,.351),(.996,.354),(.86,.147),(.778,-.273),(.933,-.283),(1.132,-.159)]]
    for path in strokes:
      wire('Neon script',[(x,-.219,z+.073*x) for x,z in path],.043,'tube',res=8,sides=4)
    ball('Dot',(.357,-.219,.312),.061,'tube')
  for x in [-1.472,.382]:
    box('Blade support',(x,-.156,3.389),(.104,.497,.943),'nickel')

def freezer():
  """Open gelato well with steel pans, flavor tabs and a chrome guard."""
  flavors=['candy','pistachio','chocolate','vanilla','mango','cherry','mint','croissant']
  box('Cabinet | shadow',(-.606,.256,1.972),(3.716,.17,1.782),'porch')
  for j in range(8):
    x=-2.031+j*.409
    col=flavors[j]
    slab('Pan',(x,-.192,1.148),(.381,.606,.217),.072,'silver',.012)
    for i in range(3):
      ball('Gelato',(x,-.396+i*.184,1.272),(.175,.149,.134 if i!=1 else .179),col,n=16)
    box('Flavor label',(x,-.51,1.216),(.246,.041,.113),col,.009)
    box('Price strip',(x,-.533,1.217),(.12,.012,.023),'ivory',.002)
  for x in [-2.322,1.118]:
    wire('Chrome guard',[(x,-.581,1.12),(x,-.558,1.561),(x,-.441,1.631),(x,-.006,1.645)],.024,'silver')
  rod('Handrail',(-2.322,-.531,1.61),(1.118,-.531,1.61),.022,'silver')
  letter('Service','ICE CREAM',(-.61,.117,1.973),.203,'aquaLamp',face='heavy',space=1.138,width=1.926)
  for i in range(13):
    x=-.606+(i-6)*.281
    ball('Canopy bulb',(x,-.727,2.567),.048,'pearl',n=12)
  for x in [-1.957,-1.707,.427,.69]:
    for i in range(6):
      turn('Stacked cup',(x,-.019,1.372+i*.062),[(0,.079),(.219,.117),(.23,.122)],'shell' if i%2 else 'milkglass',20)
  for i in range(3):
    x=-1.804+i*1.207
    with group('Soda fountain stool',(x,-1.32,.021)):
      turn('Chrome pedestal',XYZ,[(0,.247),(.054,.259),(.116,.12),(.146,.062),(.655,.064),(.687,.222)],'silver')
      ring('Footrest',(0,0,.265),.211,.023,'nickel')
      for j in range(3):
        rod('Support',(0,0,.243),(.211*cos(j*TAU/3),.211*sin(j*TAU/3),.266),.014,'steel')
      cyl('Seat welt',(0,0,.693),.301,.091,'silver',.029)
      cyl('Vinyl cushion',(0,0,.773),.293,.137,'candycoat',.061,48)
      ring('Piping',(0,0,.769),.289,.011,'ivory')

def build():
  """A rounded Florida shop on a checkerboard apron with tropical planting."""
  tiles=[]
  for i in range(14):
    for j in range(5):
      tiles.append((((i-6.5)*.437,-1.973+j*.433,.009),(.429,.427,.02),'ivory' if (i+j)%2 else 'duckegg'))
  boxes('Pastel checkerboard',tiles,.005)
  with group('03 | Streamlined walls',folder=True):
    slab('Ice cream bar',(0,1.693,1.599),(5.201,2.851,3.197),.581,'shell',.044)
    slab('Counter',(-.592,.744,.57),(4.042,2.673,1.095),.316,'turq',.024)
    slab('Service ledge',(-.592,.704,1.094),(4.178,2.872,.144),.342,'oat',.042)
    for z in [.224,.37,.515]:
      slab('Horizontal speed line',(-.592,.733,z),(4.094,2.711,.052),.323,'mint',.012)
    for s in [-1,1]:
      x=-.605+s*1.788
      cyl('Pillar',(x,-.175,1.912),.082,1.562,'nickel')
      cyl('Pillar | trim',(x,-.175,2.496),.105,.147,'candycoat')
    for z,w,d,h,col in [(2.697,5.738,4.043,.222,'turq'),(2.859,5.751,4.051,.119,'ivory'),
                         (3.014,5.611,3.829,.197,'sherbet'),(3.235,5.296,3.347,.288,'shell'),
                         (3.419,5.439,3.542,.112,'oat'),(3.508,5.485,3.598,.087,'turq')]:
      slab('Deco canopy',(0,1.183 if z<3.1 else 1.488,z),(w,d,h),.742,col,.028)
    slab('Penthouse',(1.078,1.371,3.591),(2.393,2.46,.215),.532,'sherbet',.034)
    slab('Entry tower',(1.923,.861,1.308),(1.384,2.161,2.61),.337,'sherbet',.03)
    door((1.929,-.242,.026),1.031,2.38,'mint','ivory','porch',1,'silver')
    letter('Open','OPEN',(1.926,-.403,1.688),.147,'blushLamp',face='heavy',width=.708)
    with group('Side counter',(-2.611,1.529,0),-pi/2):
      window((0,0,1.65),1.856,1.207,'oat','glacier',3,1,'turq')
      for j in range(3):
        box('Racing stripe',(0,-.034,.324+j*.144),(1.966,.082,.073),'mint',.013)
      for x in [-.684,-.515,.194]:
        box('Glint',(x,-.195,1.75),(.056,.018,.683),'milkglass',.004,(0,.281,0))
    with group('Back',(0,3.118,0),pi):
      window((-1.007,0,1.623),1.81,1.249,'oat','glacier',3,1,'mint')
      door((1,0,.008),1.093,2.392,'mint','ivory','darkglass')
    sign()
    soft_serve()
  with group('03 | Frozen treats',folder=True):
    freezer()
    pot((2.726,-.962,.025),1.034,'carmine',21,'sherbet')
    pot((-2.778,-.996,.025),1.236,'biscuit',43,'saffron2')

from street import *
from kerala import coconut

def board(p,paint,trim,lean=.144,size=1):
  """Shape a surfboard with a stringer, colored tail bands and a fin."""
  with group('Surfboard',p,scale=size) as item:
    item.rotation_euler=(radians(-7),lean,0)
    rim=[(.062,0),(.18,.119),(.244,.568),(.256,1.145),(.236,1.49),(.154,1.845),(.058,2.036),(0,2.085)]
    prism('Fiberglass',rim+[(-x,z) for x,z in reversed(rim[:-1])],-.047,.05,paint,'xz',.029)
    box('Stringer',(0,-.054,1.024),(.028,.012,2.024),'ivory',.004)
    for z,h in [(.647,.176),(.816,.066)]:
      box('Racing stripe',(0,-.063,z),(.489,.013,h),trim,.005,(0,-.174,0))
    cyl('Decal',(0,-.062,1.513),.104,.014,trim,.004,24,FRONT)
    prism('Fin',[(.016,.121),(.242,.06),(.064,.42)],-.021,.021,'ivory','yz',.009)

def neighbor():
  """A surf rental kiosk with a stepped tower and a furnished sun deck."""
  slab('Rental shop',(0,1.513,1.676),(3.964,3.088,3.35),.302,'peachIce',.05)
  for z,col in [(.123,'skyBlue'),(.281,'ivory'),(.381,'skyBlue')]:
    slab('Blue band',(0,1.511,z),(4.014,3.147,.111),.31,col,.019)
  window((.754,-.049,1.447),1.739,1.562,'vanilla','poolblue',3,2,'skyBlue')
  door((-1.064,-.079,.034),1.125,2.35,'oceanBlue','oat','glacier',2)
  for x in [-1.726,1.686]:
    sconce((x,-.093,2.306),'oceanBlue','pearl',.69)
  with group('Ocean view',(1.995,1.482,0),pi/2):
    window((0,0,1.52),2.093,1.53,'vanilla','glacier',4,2,'oceanBlue')
    for j in range(4):
      col=['oceanBlue','ivory','mint','ivory'][j]
      box('Sunshade slat',(0,-.329,2.391-j*.125),(2.441,.566,.055),col,.013,(.239,0,0))
    for s in [-1,1]:
      board((.416*s,-.531,.012),'tangerine' if s>0 else 'mint','ivory',s*.167,.864)
  with group('Supply door',(0,3.041,0),pi):
    door((-.892,0,.044),col='skyBlue')
    window((.945,0,1.447),1.272,1.467,'oat','porch')
  slab('Roof',(0,1.317,3.366),(4.231,3.696,.192),.34,'skyBlue',.022)
  slab('Roof lip',(0,1.317,3.489),(4.149,3.591,.109),.302,'oat',.022)
  for x,w,z,h in [(-.392,2.875,4.132,1.226),(-.39,2.387,4.805,.253),(-.396,1.98,5.011,.184)]:
    slab('Stepped parapet',(x,.992,z),(w,1.561,h),.18,'peachIce',.018)
    box('Cap',(x,.199,z+h*.5-.043),(w-.137,.128,.071),'vanilla',.018)
  for i in range(3):
    box('Vertical rib',(-1.488+.165*i,.125,4.174),(.074,.158,1.364),'shell',.023)
  crest('Sunset',(-.198,.074,4.256),.647,'mango','ivory')
  for j in range(3):
    wire('Wave',[(-.926+.108*k,-.023,3.857+.132*j+.069*sin(.871*k+.402*j)) for k in range(15)],.056,['oceanBlue','skyBlue','mint'][j])
  slab('Marquee',(0,-.327,2.919),(4.216,.482,.918),.191,'oceanBlue',.042,'xz')
  letter('Surf shop','SURF',(0,-.603,2.994),.501,'lemon',face='heavy',width=2.62,space=1.124)
  letter('Rental','BOARD RENTALS',(0,-.597,2.611),.113,'ivory',width=2.196,space=1.289)
  for s in [-1,1]:
    for k in range(3):
      box('Chrome wing',(s*(1.667+.051*k),-.593,3.142-.139*k),(.507-.095*k,.058,.049),'mint',.013)
  for x in [1.309,1.856]:
    rod('Deck rail',(x,.021,3.52),(x,.021,4.058),.025,'silver')
  for y in [.021,1.435,2.876]:
    rod('Deck rail',(1.856,y,3.52),(1.856,y,4.058),.025,'silver')
  for z in [3.738,4.021]:
    wire('Balustrade',[(1.239,.021,z),(1.856,.021,z),(1.856,2.876,z),(-1.762,2.876,z)],.023,'silver',False)
  ac((1.413,1.337,3.552),.763)
  pipes(.105,2.409,3.555,1.075)
  tank((-.846,2.353,3.553),1.084,'biscuit','turq')
  rod('Beach flagpole',(1.412,.672,3.53),(1.412,.672,6.397),.034,'silver')
  ball('Finial',(1.412,.672,6.429),.057,'lemonPaint')
  for i in range(3):
    x=1.412
    z=6.358-i*.404
    prism('Pennant',[(x,z),(x+.677,z-.171),(x,z-.312)],.65,.694,['cherry','lemon','turq'][i],'xz',.007)
  for j,(c,t) in enumerate([('honey','carmine'),('carmine','ivory'),('mint','skyBlue'),('oat','sherbet')]):
    board((-.103+.492*j,-.743,.012),c,t,(j-1.5)*.112,.915+.055*(j%2))
  for z in [.192,.935]:
    box('Board rack',(.632,-.521,z),(2.312,.141,.074),'cedar')
  sandwich((-1.376,-1.422,.007),'SURF','lessons','oceanBlue','poolblue',.114)

def convertible():
  """A compact seaside runabout with recessed wheel wells and whitewall tires."""
  with group('Sunshine roadster',(-1.411,-3.592,-.135),-.039,.946):
    slab('Chrome bumper',(0,0,.392),(3.521,1.452,.163),.391,'nickel',.049)
    slab('Body',(0,0,.632),(3.441,1.357,.438),.29,'candycoat',.13)
    slab('Hood',(1.021,0,.862),(1.175,1.287,.161),.171,'sherbet',.063)
    slab('Deck',(-1.241,0,.831),(.869,1.303,.189),.181,'sherbet',.041)
    slab('Cockpit',(-.267,0,.872),(1.452,1.148,.068),.195,'espresso',.023)
    for s in [-1,1]:
      slab('Seat',(-.611,.274*s,1.003),(.192,.488,.427),.106,'vanilla',.041,'yz')
      for i in range(4):
        box('Leather seam',(-.507,s*.274+(i-1.5)*.097,1.034),(.029,.011,.251),'brie')
      rod('Chrome belt',(-1.379,s*.676,.678),(1.37,s*.676,.678),.026,'silver')
      cyl('Lamp surround',(1.695,s*.393,.728),.145,.088,'silver',.016,32,RIGHT)
      cyl('Lens',(1.747,s*.393,.728),.111,.05,'pearl',.009,32,RIGHT)
      for x in [-1.023,1.023]:
        y=s*.652
        cyl('Tyre',(x,y,.351),.351,.179,'rubber',.041,36,FRONT)
        ring('Whitewall',(x,y+.087*s,.351),.24,.049,'ivory','xz')
        cyl('Hub',(x,y+.123*s,.351),.167,.033,'silver',.014,32,FRONT)
        cyl('Badge',(x,y+.147*s,.351),.066,.014,'turq',.009,24,FRONT)
    slab('Windscreen',(.341,0,1.123),(.053,1.217,.539),.073,'glacier',.012,'yz',(0,-.467,0))
    rod('Chrome rail',(.222,-.613,1.359),(.222,.613,1.359),.029,'silver')
    for j in range(4):
      box('Grille',(1.733,0,.512+.058*j),(.053,.459,.025),'ink')
    box('Plate',(1.777,0,.397),(.032,.413,.12),'ivory')
    letter('Plate','SUN',(1.802,0,.396),.074,'oceanBlue',pi/2,width=.341)

def street():
  """A sunny promenade with twin palms, beach cruiser and two visitors."""
  coconut((-5.136,1.659,0),1.03)
  coconut((5.426,2.845,0),1.019)
  convertible()
  bike((3.929,-2.013,.012),-.013,'skyBlue')
  figure('seat',(-2.696,-1.301,.127),3.069,.966,'oceanBlue','sandal')
  figure('bar',(2.116,-1.226,.012),.64,.963,'ivory','skin','walnut')
  pot((5.221,-.501,.009),1.231,'turq',18)
  for x in [-5.087,-4.473,.113,.728]:
    cyl('Bollard',(x,-2.32,.409),.063,.801,'turq')
    ball('Bollard cap',(x,-2.32,.812),.071,'silver')
    for z in [.451,.639]:
      cyl('White stripe',(x,-2.32,z),.066,.084,'porcelain')
