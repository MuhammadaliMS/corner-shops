"""A blue record store and a corner taquería under papel picado."""
from street import *

def record(p,size=1,label='tangerine'):
  """Press a grooved disc with a colored paper label and a spindle hole."""
  with group('Vinyl record',p,scale=size):
    cyl('LP',XYZ,1,.079,'vinyl',.013,64,FRONT)
    for j in range(8):
      ring('Groove',(0,-.042,0),.461+j*.066,.008,'gunmetal','xz',48)
    cyl('Label',(0,-.051,0),.393,.014,label,.004,48,FRONT)
    ring('Fine print',(0,-.059,0),.322,.013,'paper','xz')
    cyl('Spindle',(0,-.068,0),.071,.017,'vinyl',.005,24,FRONT)
    for i in range(3):
      box('Label | title',(0,-.061,.129+.045*i),(.316-.064*i,.007,.018),'biscuit',.003)

def lp(p,j):
  """Make an individual abstract record sleeve."""
  colors=['saffron2','magenta','aqua','honey','skyBlue','coral','jade','lilac','turq']
  with group('Album',p):
    box('Sleeve',XYZ,(.411,.033,.418),colors[j%9])
    if j%3==0:
      cyl('Graphic',(0,-.019,.013),.137,.015,'vinyl',.004,24,FRONT)
      cyl('Graphic',(0,-.032,.013),.045,.014,'ivory',.002,16,FRONT)
    elif j%3==1:
      for k in range(4):
        box('Stripes',(-.12+k*.076,-.021,0),(.032,.013,.278),colors[(j+3+k)%9],.003,(0,.286,0))
    else:
      cyl('Sun',(.054,-.022,.046),.114,.015,'lemon',.004,24,FRONT)
      box('Horizon',(0,-.033,-.062),(.39,.024,.077),'oceanBlue')
    box('Band',(0,-.024,-.164),(.217,.016,.022),'paper',.002)

def sound(p):
  """A two-way speaker cabinet with rubber surrounds, cones and dust caps."""
  with group('Hi-fi',p):
    box('Walnut case',(0,0,.674),(.656,.549,1.329),'cedar',.039)
    box('Faceplate',(0,-.271,.674),(.574,.06,1.243),'ink',.019)
    for z,r in [(.419,.242),(.93,.148)]:
      cyl('Cone',(0,-.312,z),r,.062,'black',.013,32,FRONT)
      ring('Surround',(0,-.344,z),r*.895,.014,'grey','xz')
      ball('Dustcap',(0,-.35,z),(.497*r,.052,.497*r),'steel')
    box('Port',(0,-.311,1.176),(.248,.033,.041),'saffron2')

def garden():
  """A cascading bougainvillea planted against the side of the record store."""
  rng=Random(98)
  for j in range(3):
    wire('Vine',[(-2.213,-.238,.142),(-2.144,-.295,1.543),(-2.319,-.364,2.745),(-2.051,-.421,3.766),(-1.196+.339*j,-.416,4.537)],.043,'walnut')
  for i in range(34):
    x=-2.179+rng.uniform(-.17,.166)+max(0,i-23)*.14
    z=1.257+.145*min(i,22)+rng.uniform(-.234,.171)
    y=-.369-rng.random()*.259
    foliage('Climber',(x,y,z),.314,.299,9,10+i,('leaf','frond','moss'))
    for j in range(6):
      p=(x+rng.uniform(-.226,.226),y-.197*rng.random(),z+rng.uniform(-.134,.215))
      ball('Bougainvillea',p,(.102,.086,.108),rng.choice(['magenta','rose','hibiscus','petunia']),n=9)
      if j%2==0:
        flower((p[0],p[1]-.072,p[2]),.061,'pinkish',i)

def build():
  """Two-storey record shop with crated singles, speakers and a huge rotating-sign style LP."""
  box('Cobalt plaster',(0,1.579,2.265),(4.433,3.051,4.514),'bluewall',.047)
  for z,w,h,m in [(.191,4.49,.349,'ultramarine'),(2.646,4.564,.102,'magenta'),(4.558,4.648,.183,'skyBlue'),(4.697,4.598,.095,'saffron2')]:
    cornice('Coping',z,w,3.393,-.202,h,m)
  for i,x in enumerate([-1.344,0,1.344]):
    window((x,.016,3.851),.894,.921,'saffron2','darkglass',2,2,'mango')
    for k in range(4):
      rod('Grille',(x+.201*(k-1.5),-.214,3.347),(x+.201*(k-1.5),-.214,4.326),.013,'iron')
    if i!=1:
      flowerbox((x,-.246,3.329),.992,31+i,'pot',('magenta','rose','milk'))
  for s in [-1,1]:
    with group('Side',(s*2.225,1.526,0),s*pi/2):
      window((0,0,3.739),1.397,.963,'honey','darkglass',3,2,'peach')
      record((0,-.031,1.527),.886)
  with group('Rear',(0,3.119,0),pi):
    window((0,0,3.837),1.989,1.149,'mango','porch')
    door((-.891,0,.012),col='teal')
    ac((.832,-.297,0))
  display((-.627,-.121,.384),2.492,1.987,'ultramarine',4)
  for j in range(4):
    for i in range(5):
      lp((-1.591+i*.478,-.527,.644+j*.494),i+j*4)
  door((1.388,-.084,.051),1.024,2.274,'honey','inkBlue','porch')
  for z in [.211,.354]:
    box('Step',(1.382,-.249,z*.25),(1.371,.553,z*.489),'mango')
  slab('Box sign',(0,-.217,2.859),(4.37,.452,.715),.117,'tangerine',.027,'xz')
  letter('Shop sign','DISCOS',(0,-.481,2.863),.484,'lemon',face='heavy',space=1.116,width=3.28)
  for x in [-1.884,1.884]:
    record((x,-.469,2.857),.201,'cherry')
  awning(-.619,2.516,2.693,12,'saffron2','mango',-.496,.672)
  for i in range(3):
    x=-1.344+.621*i
    box('Crate',(x,-1.129,.372),(.637,.711,.732),'wood',.022)
    for j in range(5):
      box('Slat',(x,-1.503,.096+j*.133),(.629,.048,.086),'cedar')
    for k in range(9):
      lp((x,-1.419+k*.071,.822+.018*k),i+2*k)
    record((x,-1.537,.361),.179,'mango')
  sound((.537,-.869,.018))
  garden()
  for x in [-.917,.076]:
    box('Sign mount',(x,.61,5.313),(.127,.129,1.226),'iron')
  record((-.373,.382,6.132),1.393,'tangerine')
  tank((1.231,2.014,4.751),.844,'gunmetal','steel')
  ac((-1.579,1.309,4.751),.769,'mint')
  pipes(-1.76,2.548,4.743,1.013)
  for x in [-2.064,2.068]:
    box('Roof trim',(x,1.556,4.884),(.19,3.252,.331),'oceanBlue')

def taco(p):
  """Folded tortillas with salad, salsa and lime wedges."""
  with group('Taco',p):
    cyl('Plate',XYZ,.202,.029,'porcelain',.006,28)
    for s in [-1,1]:
      ball('Tortilla',(0,s*.066,.111),(.161,.024,.107),'saffron2',(-s*.254,0,0))
    for j in range(6):
      ball('Filling',((j-2.5)*.043,0,.169+.025*sin(j*5)),(.052,.059,.06),['clove','fern','red'][j%3],n=10)

def neighbor():
  """An open taquería with a spit, salsa bottles, counter stools and an extractor chimney."""
  box('Ochre stucco',(0,1.793,1.688),(4.494,2.676,3.356),'fresco',.049)
  box('Counter',(0,.022,.549),(4.316,1.076,1.093),'greenwall',.019)
  batch=[]
  for j in range(5):
    for i in range(20):
      batch.append((((i-9.5)*.211,-.526,.108+j*.201),(.201,.03,.19),['jade','richTeal','tile'][(i+2*j)%3] if j!=2 else 'brie'))
  boxes('Counter tiles',batch,.008)
  slab('Worktop',(0,-.179,1.121),(4.535,1.209,.117),.114,'porcelain',.029)
  for x in [-2.151,2.151]:
    box('Post',(x,-.362,1.496),(.184,.172,2.983),'red')
  box('Tile kitchen',(0,.431,1.914),(4.178,.079,1.524),'brie')
  box('Back counter',(0,.255,1.268),(4.176,.441,.211),'steel')
  with group('Trompo',(-1.497,-.018,1.169)):
    cyl('Spit',(.044,0,.596),.033,1.182,'steel')
    cyl('Drip tray',XYZ,.361,.061,'iron')
    box('Heat',(.045,.261,.622),(.639,.166,1.075),'ruby',.019)
    for i in range(14):
      cyl('Adobo',(.045,0,.186+i*.053),.144+i*.009,.062,'brickRed' if i%2 else 'crust',.019,13)
    ball('Pineapple',(.045,0,1.002),(.141,.142,.146),'honey')
    foliage('Crown',(.043,0,1.112),.144,.166,9,64)
  for i in range(5):
    taco((-.851+i*.473,-.489,1.203))
  for i in range(4):
    turn('Sauce',(1.311+.179*i,-.311,1.181),[(0,.077),(.267,.082),(.314,.031),(.39,.021)],['red','honey','jade','red'][i])
  for x in [-.672,.23,1.133]:
    cyl('Foot',(x,-1.469,.111),.212,.202,'steel')
    cyl('Leg',(x,-1.469,.425),.058,.551,'silver')
    ring('Footrest',(x,-1.469,.341),.162,.024,'nickel')
    cyl('Stool',(x,-1.469,.733),.257,.127,'red',.044)
  box('Sign',(0,-.202,2.973),(4.479,1.517,.772),'red',.056)
  letter('Name','TACOS',(0,-.983,2.996),.539,'ivory',face='heavy',space=1.169,width=3.321)
  for j in range(15):
    ball('Marquee light',((j-7)*.294,-.983,2.657),.036,'gold',n=12)
  for x in [-1.926,1.926]:
    flower((x,-.997,3.021),.178,'saffron2')
  awning(0,2.764,4.408,16,'richTeal','ivory',-.683,.573)
  cornice('Roof',3.405,4.611,4.129,-.886,.113,'tangerine')
  cornice('Flashing',3.504,4.671,4.157,-.899,.091,'brie')
  slab('Exhaust hood',(-.879,1.622,3.771),(1.693,1.15,.456),.113,'steel',.034)
  pipes(-1.233,1.463,3.982,1.156,2)
  ac((1.097,.263,3.55),1.156)
  ac((1.031,1.341,3.55),.959)
  for s in [-1,1]:
    with group('Taqueria return',(s*2.253,1.78,0),s*pi/2):
      window((0,0,1.663),1.494,1.366,'richTeal','haze',3,2,'stone')
      box('Side sign',(0,-.109,2.966),(2.558,.173,.616),'red')
      letter('Menu','AL PASTOR',(0,-.219,2.966),.274,'cream',width=2.271,face='heavy')
  with group('Kitchen entry',(0,3.125,0),pi):
    door((.781,0,.042),col='richTeal')
    window((-1.113,0,1.633),1.395,1.387)

def street():
  """Paper bunting, a street tree and the evening crowd."""
  cables(-5.293,5.219,3.463,5.617)
  tree((5.302,1.842,0),.934,261)
  for x in [-5.244,5.196]:
    cyl('Festival post',(x,-1.947,2.576),.044,5.146,'greenpot')
    ball('Cap',(x,-1.947,5.212),.078,'honey')
  def line(x):
    return 5.17-.523*sin((x+5.244)*pi/5.22)**2
  points=[(-5.244+i*.261,-1.947,line(-5.244+i*.261)) for i in range(41)]
  wire('Bunting',points,.016,'ink',False)
  for i in range(20):
    x=-5.033+i*.526
    col=['magenta','mango','tile','lemon','cherry'][i%5]
    z=line(x)
    with group('Paper flag',(x,-1.948,z)) as flag:
      flag.rotation_euler.y=-atan2(line(x+.15)-line(x-.15),.3)
      box('Tissue',(0,0,-.143),(.398,.016,.287),col,.004)
      for j in range(4):
        cyl('Scallop',((j-1.5)*.099,0,-.272),.05,.016,col,.002,16,FRONT)
      box('Motif',(0,-.013,-.161),(.108,.012,.108),'brie',.003,(0,.785,0))
      for s in [-1,1]:
        cyl('Paper cut',(s*.121,-.013,-.146),.028,.012,'ivory',.002,12,FRONT)
  scooter((.556,-3.376,-.14),-.132,'carmine')
  figure('coat',(-2.476,-1.793,.011),2.324,.903,'rose','sandal')
  figure('bar',(3.327,-.029,.162),.052,.934,'ivory','fawn')
  figure('seat',(1.869,-1.451,.073),3.277,.965,'lemon','sandal')
  cat((-.303,-1.343,.012),-.606)
  sound((-4.664,-1.38,.011))
  for x,y,s in [(-5.117,-.191,1.27),(5.127,-.521,1.538),(4.71,-1.192,.812)]:
    pot((x,y,.012),s,'pot',17,'magenta')
  for x in [-4.427,-3.511,-1.211,2.491]:
    cyl('Guard',(x,-2.445,.304),.061,.605,'richTeal')
    cyl('Reflector',(x,-2.445,.518),.065,.086,'lemon')
  wire('Guard',[(-4.431,-2.446,.573),(-4.372,-2.446,.698),(-3.567,-2.446,.698),(-3.511,-2.446,.573)],.043,'richTeal')
