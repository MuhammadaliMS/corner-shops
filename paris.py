"""Boulangerie with dormers, cut stone and a street-side bread counter."""
from details import *

def baguette(p,angle,scale=1):
  """Score four diagonal cuts into a baguette's golden upper crust."""
  with group('Baguette',p,scale=scale) as loaf:
    loaf.rotation_euler=angle
    ball('Baked crust',XYZ,(.072,.075,.484),'croissant')
    for i in range(5):
      z=(i-2)*.15
      ball('Score',(0,-.07*sqrt(1-(z/.484)**2),z),(.063,.012,.02),'brie',(0,-.34,0),12)

def bakery():
  """Build two open display tiers and the carved burgundy pilasters."""
  box('Shop core',(0,1.65,1.45),(4.81,2.75,2.9),'wine',.04)
  box('Oven glow',(-.731,.26,1.339),(2.99,.09,1.897),'haze')
  box('Paneled skirting',(-.734,-.08,.317),(3.08,.65,.631),'wine',.025)
  for i in range(3):
    x=-1.73+i
    for y,w,h,m in [(-.406,.924,.424,'oxblood'),(-.429,.853,.363,'wine')]:
      box('Carved panel',(x,y,.317),(w,.036,h),m)
    for j in [-1,1]:
      box('Panel | gilt',(x+j*.368,-.45,.317),(.014,.013,.284),'brushed',.002)
  for x in [-2.287,.822,2.287]:
    box('Fluted pilaster',(x,-.067,1.26),(.25,.718,2.5),'oxblood')
    for k in range(3):
      box('Painted flute',(x+(k-1)*.072,-.438,1.27),(.041,.052,1.95),'wine')
    for z in [.102,.257,2.236,2.354]:
      box('Column cap',(x,-.085,z),(.32,.802,.112),'wine',.022)
  box('Recess liner',(1.553,.111,1.245),(1.286,.34,2.483),'merlot')
  door((1.55,-.074,.112),1.108,2.242,'wine','oxblood','haze',2)
  box('Entry step',(1.562,-.322,.056),(1.417,.805,.112),'stone',.036)
  box('Entablature',(0,-.088,2.633),(4.966,.787,.568),'wine',.037)
  for z in [2.39,2.872]:
    box('Fascia | gold foil',(0,-.489,z),(4.809,.032,.033),'brushed',.008)
  letter('Fascia','BOULANGERIE',(0,-.51,2.644),.314,'paper',face='serif',width=4.23,space=1.12)
  for x in [-2.25,2.25]:
    ball('Fascia rosette',(x,-.518,2.63),(.068,.024,.068),'brushed')
    sconce((x,-.422,2.15),'black','candle',.88)
  arch('Arched recess',-.732,.175,.58,2.896,1.771,.12,'cocoa',.36)
  arch('Arched glass',-.732,.093,.62,2.785,1.639,.052,'tea',.347)
  for z in [.65,1.142,1.611]:
    box('Pastry counter',(-.731,-.156,z),(2.872,.635,.063),'cedar',.019)
    box('Counter | rim',(-.731,-.463,z),(2.868,.034,.049),'brass',.005)
    for i in range(6):
      x=-1.902+i*.467
      if z>1.4:
        baguette((x,-.21,1.885),(-.49,.342,0),.55)
        baguette((x+.153,-.26,1.88),(-.49,.342,0),.55)
      elif z>1:
        for j in range(5):
          a=(j-2)*.518
          ball('Croissant | fold',(x+.163*sin(a),-.247+.153*(cos(a)-1),z+.137),
            (.084,.088-.015*abs(j-2),.091-.016*abs(j-2)),'croissant' if j%2 else 'bake',(0,0,-a),14)
      else:
        ball('Round loaf',(x,-.22,z+.164),(.21,.185,.161),'bread' if i%2 else 'croissant')
        for j in [-1,0,1]:
          ball('Floured score',(x+j*.077,-.292,z+.301-abs(j)*.017),(.016,.093,.018),'brie',(.42,0,.24),12)
  for x in [-1.442,-.022]:
    box('Shop window | stile',(x,-.48,1.506),(.048,.075,1.731),'oxblood')
  for x in [-1.917,-.963,-.01]:
    box('Price slate',(x,-.5,1.147),(.222,.043,.115),'ivory')
    letter('Price','2,50',(x,-.528,1.147),.059,'espresso',depth=.007,width=.17)
  for i in range(14):
    x=-.732+(i-6.5)*.211
    col='cream' if i%2 else 'red'
    box('Striped valance',(x,-.664,2.266),(.212,.558,.066),col,.009,(.314,0,0))
    cyl('Scallop',(x,-.927,2.164),.106,.06,col,.006,20,FRONT)

def upper():
  """Two French doors, ironwork, a zinc mansard with arched dormers and chimney pots."""
  box('Limestone wall',(0,1.529,4.042),(4.78,3.02,2.216),'limestone',.035)
  for z,w,y,h,m in [(2.979,5.105,-.602,.15,'stone'),(3.107,4.87,-.219,.126,'brie'),
                      (5.103,4.93,-.118,.192,'stone'),(5.229,5.122,-.198,.116,'ivory')]:
    cornice('Dressed limestone',z,w,3.191-y,y,h,m)
  for i in range(6):
    for x in [-2.267,2.267]:
      box('Corner quoin',(x,0,3.32+i*.294),(.327,.139,.269),'brie')
    box('Stone course',(0,.006,3.186+i*.296),(4.73,.042,.018),'marl',.003)
  for x in [-1.054,1.054]:
    window((x,.012,4.054),1.117,1.504,'ivory','darkglass',2,4,'stone',True)
    box('Hood moulding',(x,-.081,4.941),(1.438,.317,.116),'cream',.021)
    for j in [-1,1]:
      box('Shutter',(x+j*.806,-.061,4.042),(.311,.115,1.592),'duckegg')
      for k in range(14):
        box('Louver',(x+j*.806,-.132,3.347+k*.107),(.252,.055,.076),'celadon',.006,(.31,0,0))
    flowerbox((x,-.636,3.505),1.046,49+round(x),'wine')
  for z,r in [(3.128,.021),(3.597,.015),(3.741,.031)]:
    wire('Balustrade', [(-2.28,0,z),(-2.28,-.549,z),(2.28,-.549,z),(2.28,0,z)],r,'black',False)
  for j in range(25):
    x=(j-12)*.19
    rod('Forged upright',(x,-.549,3.043),(x,-.549,3.754),.014,'black',8)
    if j<24:
      ring('Iron scroll',(x+.095,-.549,3.382),.086,.012,'black','xz',20)
  for side in [-1]:
    with group('Limestone return',(2.396*side,1.53,0),side*pi/2):
      window((0,0,4.072),1.29,1.248,'cream','darkglass',3,3,'stone',True)
      flowerbox((0,-.201,3.347),1.28,6,'pine')
      window((0,0,1.472),1.808,1.352,'oxblood','haze',4,2,'cedar')
      box('Side | fascia',(0,-.058,2.58),(3.031,.172,.528),'oxblood')
      letter('Side | shop name','PAIN  •  CAFÉ',(0,-.165,2.599),.206,'brie',width=2.548,face='serif')
  prism('Mansard',[(-.159,5.281),(3.149,5.281),(2.661,6.671),(.376,6.671)],-2.471,2.471,'slate1','yz',.038)
  for j in range(13):
    x=(j-6)*.401
    rod('Standing seam',(x,-.166,5.275),(x,.376,6.672),.022,'steel')
    rod('Standing seam',(x,3.15,5.275),(x,2.656,6.672),.022,'steel')
  cornice('Lead coping',6.708,5.067,2.415,.302,.108,'gunmetal')
  for x in [-1.084,1.084]:
    arch('Dormer hood',x,.092,5.413,1.044,1.115,.708,'gunmetal')
    arch('Dormer face',x,-.261,5.452,.942,.994,.079,'cream')
    arch('Dormer glass',x,-.305,5.532,.757,.826,.047,'darkglass')
    box('Painted astragal',(x,-.34,5.933),(.049,.052,.842),'ivory')
    box('Painted astragal',(x,-.34,5.971),(.772,.052,.048),'ivory')
    box('Dormer ledge',(x,-.193,5.49),(1.078,.458,.106),'stone')
  for x in [-1.732,1.736]:
    box('Chimney',(x,2.229,6.939),(.662,.617,.684),'lightbrick',.024)
    box('Chimney cap',(x,2.229,7.289),(.742,.716,.117),'stone')
    for s in [-1,1]:
      turn('Chimney pot',(x+s*.157,2.226,7.32),[(0,.123),(.252,.103),(.268,.128),(.317,.128),(.317,.079),(.199,.078)],'pot')
  with group('Courtyard',(0,3.042,0),pi):
    for x in [-1.117,1.117]:
      window((x,0,4.123),1.092,1.29,'ivory','darkglass',2,3)
    window((1,0,1.479),1.34,1.296,'cream','haze')
    door((-1,0,.03),col='pine')

def build():
  """Place bread baskets, a menu and a potted geranium around the bakery."""
  with group('01 | Shop and display',folder=True):
    bakery()
  with group('01 | Apartment and roof',folder=True):
    upper()
    attic()
  with group('01 | Pavement',folder=True):
    for x,y,k in [(-2.215,-.948,1),(-1.661,-1.173,.832)]:
      with group('Baguette stand',(x,y,.015),scale=k):
        turn('Basket',XYZ,[(0,.221),(.561,.298),(.612,.306),(.612,.274),(.445,.258)],'cedar')
        for j in range(9):
          ring('Basket | weave',(0,0,.056+j*.067),.231+j*.009,.014,'bake' if j%2 else 'almond','xy',24)
        for j in range(7):
          a=TAU*j/7
          baguette((.203*cos(a),.193*sin(a),.884),(-.295*sin(a),.334*cos(a),a*.21),.95+.077*cos(j*25))
    sandwich((.392,-1.434,.016),'PAIN','du jour','cedar','midnight',.21)
    pot((2.613,-.802,.012),1.159,'pot',9,'red')


from street import *

def bouquet(p,col,seed,scale=1):
  """A galvanized flower bucket with blossoms at different heights."""
  with group('Market bouquet',p,scale=scale):
    turn('Zinc bucket',XYZ,[(0,.133),(.334,.199),(.354,.208),(.36,.19)],'steel')
    ring('Rolled rim',(0,0,.35),.199,.013,'nickel')
    foliage('Leaves',(0,0,.295),.247,.345,12,seed)
    for j in range(8):
      a=j*2.396+seed
      petal=(.16*cos(a),.165*sin(a),.59+.095*sin(j*3.223+seed)+.121*(j%3==0))
      rod('Stem',(0,0,.251),petal,.009,'frond',7)
      flower(petal,.092 if j%3 else .116,col,a)

def neighbor():
  """Flower shop and greenhouse with a steep glazed gable and curved iron cresting."""
  box('Greenhouse base',(0,1.546,1.545),(4.006,3.027,3.08),'racing',.052)
  for s in [-1,1]:
    x=1.926*s
    box('Column',(x,-.107,1.335),(.214,.34,2.673),'pine')
    for z in [.185,2.514]:
      box('Column foot',(x,-.117,z),(.289,.424,.204),'richTeal',.016)
  door((.911,-.096,.091),1.095,2.296,'richTeal','darkGreen','haze',2)
  box('Step',(.911,-.201,.049),(1.371,.654,.091),'stone')
  window((-.827,-.023,1.43),1.835,1.746,'jade','porch',4,3,'celadon')
  with group('Flower shop return',(2.008,1.478,0),pi/2):
    window((0,0,1.476),2.25,1.614,'pine','darkglass',5,3,'richTeal')
    flowerbox((0,-.21,.566),2.113,3,'wood',('pink','rose','berry'))
    for i in [-1,1]:
      sconce((i*1.296,-.061,2.384),'brass','milk',.81)
  cornice('Roof ledge',3.102,4.275,3.529,-.307,.157,'darkGreen')
  box('Name board',(0,-.151,2.785),(4.102,.477,.574),'pine',.051)
  for z in [2.542,3.025]:
    box('Rim',(0,-.402,z),(3.956,.028,.031),'brushed')
  letter('Florist','FLEURS',(0,-.414,2.801),.367,'chalk',face='serif',width=2.59,space=1.23)
  for x in [-1.56,1.56]:
    flower((x,-.444,2.798),.142,'sherbet')
  awning(-.017,2.476,3.844,14,'duckegg','ivory',-.191,.714)
  prism('Glasshouse',[(-2,3.172),(2,3.172),(0,4.687)],.025,3.096,'darkglass','xz',.021)
  for i in range(-5,6):
    x=i*.324
    height=1.465-abs(x)*.724
    box('Glazed fan',(x,-.008,3.17+height*.5),(.045,.086,height),'pine')
  for s in [-1,1]:
    for i in range(7):
      y=-.069+i*.487
      box('Greenhouse pane',(s*1.02,y+.235,3.937),(2.603,.469,.076),'glass'+str((i+2)%6),.01,(0,s*.642,0))
    for i in range(8):
      y=-.097+i*.489
      rod('Glazing bar',(s*2.083,y,3.196),(0,y,4.761),.047,'racing')
    for f in [.25,.5,.75]:
      rod('Truss',(s*2.049*f,-.108,4.761-f*1.561),(s*2.049*f,3.31,4.761-f*1.561),.026,'richTeal')
  rod('Ridge beam',(0,-.217,4.779),(0,3.377,4.779),.074,'darkGreen')
  for j in range(10):
    turn('Finial',(0,-.109+j*.367,4.789),[(0,.041),(.101,.049),(.181,.008)],'brass',12)
  crest('Bloom medallion',(0,-.176,3.778),.376,'racing','brass')
  flower((0,-.252,3.773),.251,'pinkish')
  with group('Rear wall',(0,3.057,0),pi):
    door((.723,0,.04),col='pine')
    window((-1,0,1.565),1.116,1.521,'jade','haze')
  for i in range(4):
    x=-1.639+i*.498
    box('Slatted stand',(x,-.538,.313),(.493,.523,.609),'wood')
    for j in range(4):
      box('Crate slat',(x,-.811,.109+j*.148),(.489,.049,.094),'cedar')
    bouquet((x,-.528,.619),['sherbet','lemon','milk','berry'][i],i,1.111)
    bouquet((x,-1.071,.016),['petal','magenta','poppy','saffron2'][i],i+12)
  for z in [0,.056,.102]:
    slab('Plant trolley',(1.769,-.706,z+.161),(.697,1.104,.053),.044,'walnut')
  for i in range(2):
    for j in range(2):
      cyl('Caster',(1.769+.274*(-1)**i,-.706+.391*(-1)**j,.097),.091,.084,'rubber',.005,16,RIGHT)
      bouquet((1.769+.342*(-1)**i,-.706+.326*(-1)**j,.291),'sherbet' if j==0 else 'cream',12+i+j,.892)
  for x in [-1.535,-.623,.214,1.389]:
    wire('Hanging hook',[(x,-.382,2.328),(x,-.663,2.14),(x,-.706,1.694)],.011,'iron')
    turn('Hanging pot',(x,-.705,1.646),[(0,.092),(.159,.185),(.208,.198)],'pot')
    foliage('Trailing vine',(x,-.705,1.829),.295,.344,21,round(x*6),hang=.4)

def street():
  """A tree well, lamp, delivery cycle and two regulars between the shops."""
  tree((-5.264,-.585,.009),.904,115)
  lamp((5.19,-1.847,.014),'racing')
  bike((2.011,-2.081,.012),-.052,'carmine')
  scooter((-2.435,-3.466,-.14),-.053,'glaze')
  figure('coat',(-.794,-1.579,.011),2.639,.954,'honey','lightSkin')
  figure('bar',(3.601,-1.095,.012),-.729,.924,'oat','skin','wood')
  cat((.563,-1.432,.012),.61)
  bouquet((3.363,-1.363,.943),'hibiscus',36,.478)
  pot((5.068,2.433,.01),1.429,'stone',18,'sherbet')
  for x in [-5.277,-3.753,.28,2.861]:
    turn('Street bollard',(x,-2.429,0),[(0,.107),(.091,.108),(.146,.077),(.627,.059),(.666,.088),(.72,.047)],'iron')
    ring('Bollard rim',(x,-2.429,.588),.068,.014,'brass')
  for j in range(48):
    a=2.397*j
    r=.86+(j%12)*.206
    x,y=-4.003+r*cos(a),-.671+r*sin(a)
    if -5.68<x<-.651 and -4.21<y<-.561:
      ball('Fallen leaf',(x,y,-.13 if y<-2.69 else .014),(.064,.026,.009),['olive2','green','ochre'][j%3],(0,0,a),10)


def attic():
  """Skylight, chimney flue, roof antenna and a zinc downpipe on the party wall."""
  box('Skylight rim',(0,1.346,6.849),(1.477,1.034,.186),'steel',.052)
  for j in range(3):
    box('Wired glass',((j-1)*.451,1.351,6.952),(.415,.895,.064),'glass0',.017)
  pipes(.642,2.18,6.747,.644,2)
  rod('Aerial mast',(-1.892,.829,6.716),(-1.892,.829,7.894),.023,'steel')
  rod('Aerial boom',(-2.484,.824,7.836),(-1.311,.824,7.836),.023,'steel')
  for j in range(6):
    q=.295-.032*j
    rod('Aerial dipole',(-2.471+.221*j,.824-q,7.836),(-2.471+.221*j,.824+q,7.836),.017,'steel')
  wire('Leader head',[(2.526,.242,5.244),(2.538,.242,5.013),(2.472,.242,4.916),(2.472,.242,3.125)],.048,'copper')
  for z in [3.501,4.666]:
    cyl('Clip',(2.472,.242,z),.062,.086,'brass')
  with group('Side light',(2.401,1.583,0),pi/2):
    window((0,0,4.477),.936,.602,'cream','darkglass',3,1,'stone')
