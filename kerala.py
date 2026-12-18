"""An open-fronted tea stall beneath a coconut palm."""
from details import *

def coconut(p=(-2.921,1.875,0),scale=1):
  """Bend a ringed trunk toward a crown of individually cut, folded leaflets."""
  with group('Coconut palm',p,scale=scale):
    rng=Random(13)
    def spine(t):
      return Vector((-.504*t-.304*sin(pi*t),.125*sin(2.12*t),5.446*t))
    for j in range(24):
      a,b=spine(j/24),spine((j+1)/24)
      thick=.153-.0027*j
      rod('Bark',a,b,thick,'bark' if j<4 else 'walnut',14,r2=thick-.006)
      rod('Leaf scar',a,a+(b-a)*.148,thick+.012,'marl' if j%4 else 'cedar',14)
    top=spine(1)
    for j in range(13):
      angle=2.4*j
      v=Vector((cos(angle),sin(angle),0))
      side=Vector((-v.y,v.x,0))
      lift=.82 if j<7 else 1.52
      length=(2.285 if j<7 else 1.643)*rng.uniform(.87,1.09)
      def axis(t):
        return top+v*length*t+Vector((0,0,lift*t*1.84-2.23*t*t))
      wire('Palm rib',[axis(k/5) for k in range(6)],.022,'olive2')
      vs,fs,ids=[],[],[]
      for k in range(14):
        t=.062+k*.064
        for s in [-1,1]:
          wide=(.18+.357*sin(pi*t))*(1-.523*t)
          end=axis(t)+s*wide*side+v*(.292+.162*t)-Vector((0,0,.257+(.11 if j<7 else 0)))
          mid=axis(t).lerp(end,.495)+Vector((0,0,.092))
          i=len(vs)
          vs.extend([axis(t-.042),axis(t+.061),mid+v*.089,end,mid-v*.089,mid+Vector((0,0,.04))])
          fs.extend([(i,i+1,i+5),(i+1,i+2,i+5),(i+2,i+3,i+5),(i+3,i+4,i+5),(i+4,i,i+5)])
          ids.extend([j%3,j%3,j%3+1,j%3+1,j%3])
      mesh('Palm | cut frond',vs,fs,['leaf','frond','fern','olive2'],inds=ids)
    for i in range(7):
      a=i*TAU/7
      ball('Coconut',top+Vector((.206*cos(a),.21*sin(a),-.061-.107*sin(i*4))),(.145,.157,.198),'lime' if i%2 else 'olive2',(0,.36,a))

def tiles():
  """Stack baked pantiles in courses along both slopes, leaving the rafters visible."""
  rng=Random(27)
  prism('Gable',[(-.087,2.857),(3.052,2.857),(1.475,4.211)],-2.292,2.292,'fresco','yz',.014)
  for sign in [1,-1]:
    peak=Vector((0,1.422,4.34))
    eave=Vector((0,1.422+sign*2.048,2.911))
    direction=eave-peak
    pitch=-sign*atan2(1.429,2.048)
    box('Wooden roof deck',peak.lerp(eave,.5),(5.085,direction.length,.16),'clove',.033,(pitch,0,0))
    batches=[]
    for i in range(21):
      x=(i-10)*.25
      for course in range(7):
        center=peak.lerp(eave,(course+.5)/7)+Vector((x,0,.123))
        color=rng.choice(['kiln','brickRed','pot','brickRed','siena','lightbrick'])
        batches.append((tuple(center),(.255,.399,.065),color,(pitch-.039*sign,0,0)))
        top=center+Vector((.114,0,.022))
        rod('Terracotta | roll',top-direction*.081,top+direction*.081,.069,color,12,.006,.078)
      if i%2==0:
        x2=x*.96
        rod('Wooden rafter',peak+Vector((x2,0,-.152)),eave+Vector((x2,0,-.152)),.077,'walnut',8)
    boxes('Roof | terracotta pans',batches,.008)
    box('Carved bargeboard',eave-Vector((0,0,.045)),(5.305,.136,.223),'clove',.017)
  for i in range(12):
    cyl('Ridge roll',((i-5.5)*.448,1.422,4.468),.132,.444,'brickRed' if i%3 else 'pot',.013,24,RIGHT)

def snacks():
  """Lathe the brass boiler, tea glasses, kettle and banana fritters."""
  with group('Brass hot water boiler',(-1.369,-.132,1.151)):
    turn('Urn',XYZ,[(0,.208),(.05,.221),(.114,.169),(.222,.169),(.263,.247),
      (.65,.247),(.726,.218),(.753,.158),(.766,.212),(.796,.212),(.862,.058)],'brass',48,b=.012)
    for z in [.302,.591,.656]:
      ring('Urn rim',(0,0,z),.246,.013,'brushed')
    cyl('Lid pull',(0,0,.903),.053,.092,'black')
    rod('Tap',(0,-.22,.337),(0,-.382,.337),.026,'brass')
    cyl('Tap spout',(0,-.38,.306),.032,.072,'brass')
    box('Tap lever',(0,-.315,.406),(.046,.114,.036),'black')
    for s in [-1,1]:
      wire('Handle',[(s*.23,0,.621),(s*.355,0,.578),(s*.329,0,.455),(s*.238,0,.46)],.027,'black')
  with group('Aluminium teapot',(.713,-.137,1.154)):
    turn('Kettle',XYZ,[(0,.159),(.049,.211),(.212,.217),(.289,.134),(.309,.149),(.355,.054)],'nickel')
    ball('Knob',(0,0,.376),.049,'ink')
    wire('Spout',[(.135,0,.056),(.263,0,.168),(.341,0,.328),(.396,0,.329)],.051,'nickel')
    wire('Handle',[(-.193,0,.217),(-.217,0,.481),(0,0,.609),(.192,0,.469),(.173,0,.236)],.032,'black')
  for j in range(4):
    x=-.81+j*.192
    turn('Tea glass',(x,-.32,1.163),[(0,.054),(.033,.067),(.215,.086),(.22,.077),(.201,.071)],'brie')
    turn('Tea',(x,-.32,1.193),[(0,.07),(.151,.083)],'tea')
    cyl('Chai foam',(x,-.32,1.362),.075,.018,'almond')
  for j in range(3):
    x=1.238+j*.295
    cyl('Biscuit tin',(x,-.091,1.397),.133,.479,['saffron','carmine','jade'][j],.018)
    for z in [1.196,1.612]:
      cyl('Jar rim',(x,-.091,z),.139,.029,'silver')
    cyl('Tin label',(x,-.225,1.422),.086,.013,'paper',.003,20,FRONT)
  box('Snack tray',(.04,-.087,1.204),(.853,.429,.11),'nickel',.023)
  for i in range(7):
    ball('Pazham pori',(-.313+i*.103,-.09,1.279),(.063,.189,.066),'saffron2' if i%2 else 'croissant',(.07,.038,.15),14)
  wire('Twine',[(1.622,-.309,2.774),(1.622,-.309,2.428)],.015,'walnut')
  for j in range(3):
    for i in range(6):
      a=TAU*i/6+j
      with group('Banana',(1.622,-.309,2.43-j*.169),a,1-j*.117):
        wire('Banana | fruit',[(0,0,0),(.08,0,-.146),(.225,0,-.214),(.322,0,-.157)],.06,'lemon' if i%2 else 'honey')
        ball('Tip',(.332,0,-.146),.027,'bark',n=10)

def build():
  """A roadside counter with open shelving, a worn bench and an enamel shop sign."""
  with group('02 | Tea stall',folder=True):
    box('Rear wall',(0,2.009,1.515),(4.549,2.137,3.028),'fresco',.055)
    box('Rear teal dado',(0,2.013,.628),(4.617,2.173,1.24),'richTeal',.019)
    box('Teak shelf back',(0,.937,1.957),(4.15,.178,2.229),'clove')
    for z in [1.331,1.825,2.357]:
      box('Tea shelf',(0,.654,z),(4.007,.52,.069),'cedar')
      for j in range(12):
        col=['celadon','ruby','lemon','paper','pot','jade'][j%6]
        cyl('Tea tin',((j-5.5)*.313,.634,z+.222),.112,.351,col,.014,16)
        cyl('Tin lid',((j-5.5)*.313,.634,z+.399),.126,.035,'brass',.006,16)
    box('Bar',(0,.286,.574),(4.557,1.355,1.076),'richTeal')
    for i in range(22):
      box('Counter plank',((i-10.5)*.201,-.408,.602),(.188,.071,.886),'jade' if i%3 else 'pine',.009)
    box('Teak slab',(0,.141,1.105),(4.801,1.37,.097),'cedar',.025)
    for z in [.125,.936]:
      box('Teak trim',(0,-.457,z),(4.612,.086,.096),'walnut')
    for s in [-1,1]:
      for y in [-.272,.842,2.939]:
        box('Verandah post',(2.187*s,y,1.496),(.212,.207,2.947),'greenwall',.019)
        for z in [.139,1.081,2.746]:
          box('Post | trim',(2.187*s,y,z),(.255,.252,.114),'cedar')
      with group('Side veranda',(2.281*s,1.905,0),s*pi/2):
        window((0,0,1.933),1.267,1.016,'walnut','porch',4,2,'cedar')
        box('Top rail',(-s*.437,0,2.873),(3.58,.138,.159),'walnut')
        crest('Tea emblem',(-s*.434,-.024,3.477),.325,'pine','saffron2')
        letter('Tea emblem','T',(-s*.434,-.108,3.479),.292,'paper',face='serif')
    with group('Yard',(0,3.082,0),pi):
      door((-.672,0,.012),1,2.295,'richTeal','clove','darkglass')
      window((.985,0,1.935),.896,.867,'walnut')
    tiles()
    for x in [-1.639,1.639]:
      rod('Sign post',(x,-.447,2.781),(x,.187,3.615),.046,'walnut')
    slab('Enamel surround',(0,-.678,3.109),(3.925,.173,.926),.115,'richTeal',.016,'xz')
    slab('Enamel field',(0,-.781,3.109),(3.804,.074,.811),.089,'saffron2',.014,'xz')
    letter('Shop name','CHAYA',(0,-.829,3.126),.515,'richTeal',face='heavy',width=2.834,space=1.102)
    for x in [-1.634,1.634]:
      flower((x,-.865,3.115),.142,'carmine')
      sconce((x*1.332,-.353,2.505),'clove','milk',.72)
  with group('02 | Tea and snacks',folder=True):
    snacks()
  with group('02 | Under the palm',folder=True):
    coconut()
    for x in [-1.662,.116]:
      for y in [-1.899,-1.556]:
        box('Bench | leg',(x,y,.296),(.111,.113,.561),'clove')
      box('Brace',(x,-1.721,.402),(.145,.563,.112),'greenwall')
    for y in [-1.849,-1.595]:
      box('Bench | seat',(-.772,y,.588),(2.314,.234,.097),'cedar',.023)
    sandwich((1.913,-1.318,.012),'TEA','& snacks','wood','richTeal',.235)
    pot((-2.606,-.576,.012),1.21,'pot',8,'lemon')

    pot((2.547,-.558,.012),.799,'pot',21,'red')

from street import *

def produce(p,index,scale=1):
  """Slatted crates of mangoes, melons, apples and oranges."""
  with group('Fruit crate',p,scale=scale):
    box('Bottom',(0,0,.043),(.821,.624,.082),'clove')
    for s in [-1,1]:
      for z in [.112,.241]:
        box('Plank',(0,s*.291,z),(.844,.051,.092),'woodlight')
        box('End',(s*.382,0,z),(.049,.636,.094),'cedar')
      for y in [-.261,.261]:
        box('Post',(s*.389,y,.163),(.068,.066,.316),'walnut')
    rng=Random(index+11)
    color=['mango','lime','carmine','leaf','saffron2','tangerine'][index%6]
    for j in range(3):
      for i in range(4):
        q=Vector(((i-1.5)*.184,(j-1)*.164,.318+rng.uniform(-.034,.025)))
        ball('Harvest',q,(.103,.098,.104 if index!=3 else .162),color,(.11,rng.uniform(-.36,.36),.27),14)
        if index!=3:
          ball('Leaf',q+Vector((.031,0,.108)),(.052,.026,.013),'frond',(0,-.345,i*.6),10)
    box('Card',(0,-.351,.163),(.239,.024,.117),'brie')
    letter('Price',str(30+10*index),(0,-.374,.169),.076,'espresso',width=.174)

def auto():
  """Three-wheeled taxi with a yellow brow, open bench and meter."""
  with group('Auto rickshaw',(-.343,-3.525,-.138),-.093,.971):
    for x,y in [(-.794,-.518),(-.794,.518),(.985,0)]:
      cyl('Tire',(x,y,.298),.295,.173,'rubber',.054,36,FRONT)
      for s in [-1,1]:
        cyl('Hub',(x,y+.093*s,.298),.169,.031,'nickel',.016,20,FRONT)
        cyl('Cap',(x,y+.117*s,.298),.081,.041,'iron',.005,12,FRONT)
    slab('Chassis',(-.24,0,.467),(2.024,1.111,.224),.174,'black',.061)
    slab('Rear body',(-.905,0,.748),(.822,1.221,.693),.114,'rubber',.062)
    slab('Rear band',(-.905,0,1.026),(.864,1.248,.216),.109,'lemonPaint',.021)
    slab('Passenger seat',(-.589,0,.787),(.483,1.174,.143),.098,'espresso',.051)
    box('Seat back',(-.84,0,1.016),(.151,1.136,.374),'walnut',.074)
    slab('Driver seat',(.183,0,.798),(.481,.646,.144),.087,'bark',.041)
    slab('Driver back',(-.009,0,.994),(.123,.625,.424),.073,'chocolate',.033,'yz')
    slab('Front cowl',(.898,0,.886),(.403,1.127,.676),.192,'lemonPaint',.083)
    slab('Mudguard',(1.057,0,.589),(.537,.427,.152),.183,'black',.023)
    for s in [-1,1]:
      rod('Screen pillar',(.941,s*.466,1.157),(.687,s*.491,1.849),.051,'honey')
      rod('Stanchion',(-.174,s*.528,.517),(-.174,s*.541,1.826),.027,'silver')
      rod('Grab rail',(-.531,s*.555,.959),(-.201,s*.568,.958),.022,'silver')
      box('Indicator',(1.107,.343*s,.891),(.057,.156,.105),'vermilion',.023)
      wire('Mirror',[(.941,.465*s,1.226),(.919,.703*s,1.377),(.851,.736*s,1.471)],.017,'steel')
      ball('Glass',(.851,.736*s,1.471),(.042,.059,.096),'rubber')
    slab('Windscreen',(.855,0,1.48),(.081,.971,.712),.126,'darkglass',.016,'yz',(0,-.357,0))
    for i in [-1,1]:
      box('Reflected sky',(.905,.281*i,1.485),(.025,.031,.524),'glacier',.004,(.211,-.357,0))
    slab('Rear hood',(-1.041,0,1.493),(.479,1.231,.851),.149,'black',.049)
    slab('Roof',(-.249,0,1.901),(2.334,1.321,.234),.223,'black',.088)
    slab('Yellow piping',(-.249,0,1.816),(2.349,1.337,.048),.227,'honey',.012)
    slab('Taxi sign',(.542,0,2.092),(.121,.472,.198),.052,'lemon',.015,'yz')
    letter('Cab','TAXI',(.621,0,2.095),.091,'black',pi/2,width=.387,face='heavy')
    cyl('Headlight',(1.127,0,.953),.157,.139,'silver',.01,28,RIGHT)
    cyl('Lens',(1.201,0,.953),.131,.049,'milk',.01,28,RIGHT)
    box('Plate',(1.142,0,.736),(.047,.351,.099),'honey')
    letter('Registration','KL 07',(1.177,0,.735),.063,'black',pi/2,width=.292)
    for i in range(4):
      box('Grille',(-.963,-.611,.728+.059*i),(.411,.041,.033),'iron')
    box('Meter',(.615,-.422,1.107),(.122,.148,.162),'iron')
    rod('Controls',(.554,-.223,1.08),(.554,.223,1.08),.022,'steel')

def neighbor():
  """Fruit seller below an occupied upper storey, with an accessible roof."""
  box('Masonry',(0,1.627,2.41),(4.101,2.914,4.823),'duckegg',.036)
  box('Market',(0,1.58,1.458),(4.146,3.149,2.91),'greenwall',.031)
  cornice('Upper slab',2.926,4.303,3.674,-.476,.179,'plaster')
  for i,x in enumerate([-.969,.932]):
    window((x,.097,3.884),1.049,1.123,'cream','porch',2,3,'stone',True)
    shutters((x,.008,3.887),1.032,1.245,'ocean','denim')
    flowerbox((x,-.183,3.247),1.189,30+i,'pot',('lemon','pink','cream'))
  with group('Side',(2.073,1.523,0),pi/2):
    for z in [1.401,3.973]:
      window((0,0,z),1.36,1.014,'ivory','porch',3,2,'stone')
    ac((.101,-.28,2.429),.801)
    box('Bracket',(0,-.203,2.412),(1.213,.47,.079),'iron')
    wire('Drainpipe',[(1.239,-.148,4.844),(1.239,-.148,.38),(1.226,-.272,.19)],.06,'steel')
  with group('Rear',(0,3.154,0),pi):
    door((-.68,0,.012),col='ocean')
    window((.903,0,3.924),1.24,1.129)
    for x in [-1.884,-1.412]:
      rod('Ladder',(x,-.145,.098),(x,-.145,5.497),.023,'iron')
    for j in range(17):
      rod('Rung',(-1.884,-.145,.244+j*.314),(-1.412,-.145,.244+j*.314),.018,'iron')
  cornice('Eaves',4.864,4.339,3.44,-.172,.15,'plaster')
  cornice('Roof',4.966,4.433,3.504,-.199,.098,'petrol')
  for s in [-1,1]:
    box('Parapet',(s*2.04,1.586,5.152),(.155,3.177,.286),'duckegg')
    box('Parapet',(0,1.558+s*1.519,5.152),(4.106,.151,.286),'duckegg')
  tank((.732,1.588,4.999),1.037,'gunmetal','iron')
  pipes(-1.254,2.264,5.01,.941)
  ac((-1.146,.752,5.012))
  door((1.386,-.072,.022),.935,2.257,'cedar','walnut','porch')
  display((-.612,-.071,.548),2.668,1.667,'clove',3)
  for j in range(3):
    for i in range(3):
      produce((-1.448+i*.843,-.331,.583+j*.556),(i+j*3)%6,.921)
  box('Trim',(0,-.194,2.596),(4.132,.494,.521),'ocean',.027)
  letter('Fruit seller','FRESH FRUIT',(0,-.456,2.601),.329,'lemon',face='heavy',width=3.731)
  awning(-.072,2.368,4.096,16,'coral','cream',-.261,1.002)
  for i in range(4):
    x=-1.711+i*.784
    box('Stand',(x,-1.02,.251),(.742,.671,.476),'wood',.026)
    produce((x,-1.031,.496),i+1,.919)
    produce((x,-1.657,.011),i+3,.913)
  pot((1.962,-.523,.014),1.146,'pot',61,'saffron2')

def street():
  """Street-level scale comes from the taxi, two customers and the fruit seller."""
  cables(-4.102,5.214,3.394,5.762)
  auto()
  figure('seat',(-3.448,-1.698,-.012),.324,.891,'teal','sandal')
  figure('coat',(.601,-1.474,.01),2.321,.974,'cherry','sandal')
  figure('bar',(4.012,-1.348,.011),-.594,1,'chalk','fawn')
  cat((4.833,-.994,.014),.549)
  for j in range(3):
    pot((5.149+.13*sin(j*4),.291+j*.623,.011),[1.239,.881,1.775][j],'pot',23+j)
  coconut((5.398,2.923,0),.725)
