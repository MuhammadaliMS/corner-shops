"""Two neighboring canal houses with a bookdealer and a cheese merchant."""
from street import *

def canal_house(cheese=False):
  """Lay bonded brick courses and finish the gables one step at a time."""
  wall='oldblue' if cheese else 'brick'
  roof='brickRed' if cheese else 'slate1'
  basez=4.736 if cheese else 5.244
  box('Warehouse',(0,1.598,basez*.5),(3.968,2.916,basez),wall,.035)
  rng=Random(367 if cheese else 196)
  colors=['oldblue','gunmetal','inkBlue','blueSlate'] if cheese else ['brick','brickRed','burnt','lightbrick','brick']
  courses=[]
  for j in range(round((basez-2.8)/.149)):
    n=12+j%2
    for i in range(n):
      courses.append((((i+.5-n/2)*3.984/n,.134,2.871+j*.149),(3.984/n-.014,.067,.136),rng.choice(colors)))
  boxes('Fired brick',courses,.005)
  for x in [-1.954,1.954]:
    box('Corner trim',(x,.056,1.391),(.133,.298,2.778),'walnut' if cheese else 'racing')
  for i,x in enumerate([-.942,.942]):
    z=(basez+2.86)*.5
    window((x,.064,z),1.161,basez-3.449,'cream','porch',3,4,'stone',True)
    box('Lintel',(x,-.021,basez-.19),(1.454,.226,.116),'stone')
    flowerbox((x,-.204,3.083),1.31,10+i,'racing' if cheese else 'walnut',('lemon','red','ivory'))
  rise=1.574 if cheese else 2.356
  prism('Attic',[(-1.96,basez-.033),(1.96,basez-.033),(0,basez+rise)],.168,3.123,roof,'xz',.017)
  for s in [-1,1]:
    pitch=atan2(rise,1.994)
    box('Roof pitch',(s*.981,1.724,basez+rise*.5),(sqrt(4+rise*rise)+.157,3.112,.113),roof,.019,(0,s*pitch,0))
    for j in range(12):
      y=.371+.253*j
      rod('Seam',(0,y,basez+rise+.047),(s*2.031,y,basez+.039),.038,'pot' if cheese else 'steel')
  if cheese:
    left=[(-2.026,0),(-2.026,.186),(-1.738,.223),(-1.463,.29),(-1.238,.431),(-1.109,.639),(-1.021,.919),(-.919,1.237),(-.862,1.483),(-.737,1.591),(-.647,1.768),(0,1.874)]
    arch_points=left+[(-x,z) for x,z in reversed(left[:-1])]
    prism('Bell gable',arch_points,-.048,.338,wall,'xz',.026,(0,0,basez))
    wire('White scrollwork',[(x,-.089,basez+z) for x,z in arch_points],.081,'ivory',False)
    for s in [-1,1]:
      ring('Scroll',(s*1.286,-.109,basez+.679),.181,.046,'cream','xz')
    crest('Oculus',(0,-.125,basez+.787),.526,'darkglass','ivory')
    for a in [0,pi/2]:
      box('Round sash',(0,-.209,basez+.787),(.887,.037,.047),'cream',.01,(0,a,0))
    roofz=basez+1.954
  else:
    for j in range(5):
      w=4.027-j*.724
      z=basez+j*.501
      box('Gable step',(0,.093,z+.217),(w,.492,.561),wall,.019)
      box('Limestone cap',(0,.037,z+.478),(w+.116,.626,.089),'cream',.018)
    window((0,-.181,basez+.768),.871,1.202,'cream','porch',2,3,'stone')
    roofz=basez+2.497
  for s in [-1,1]:
    with group('Party wall',(1.987*s,1.621,0),s*pi/2):
      for z in [1.503,3.871]:
        window((0,0,z),1.573,1.333,'cream','darkglass' if z>2 else 'haze',3,3,'stone')
      box('Stringcourse',(0,-.052,2.784),(3.019,.129,.143),'cream')
      rod('Copper downpipe',(s*1.331,-.107,.22),(s*1.331,-.107,basez),.048,'copper')
      for z in [1.313,3.664]:
        cyl('Clip',(s*1.331,-.107,z),.065,.062,'iron')
  with group('Rear',(0,3.061,0),pi):
    window((0,0,3.831),1.764,1.178,'ivory','porch',4,3)
    door((.721,0,.023),1.261,2.329,'racing')
    window((-1.061,0,1.367),.945,1.254)
  box('Winch arm',(0,-.506,roofz-.307),(.148,1.289,.156),'walnut',.016)
  rod('Knee brace',(0,-.126,roofz-.739),(0,-.691,roofz-.337),.047,'clove')
  cyl('Pulley',(0,-1.012,roofz-.451),.1,.094,'iron',.005,20,RIGHT)
  wire('Hoist rope',[(.037,-.11,roofz-.229),(.037,-1.02,roofz-.29),(.037,-1.051,roofz-.839)],.016,'almond')
  wire('Hook',[(.037,-1.052,roofz-.811),(-.051,-1.051,roofz-.938),(.097,-1.051,roofz-.914)],.027,'iron')
  box('Chimney',(1.079,2.331,basez+rise*.412),(.567,.574,2.695),'brick',.031)
  box('Chimney coping',(1.079,2.331,basez+rise*.412+1.362),(.645,.643,.122),'stone')
  pipes(.946,2.311,basez+rise*.412+1.427,.386)

def books(p,w,h,seed):
  """Randomized cloth bindings, paper edges and title foil."""
  rng=Random(seed)
  colors=['wine','jade','cobalt','lemon','pot','olive2','ivory','red','sky','navy','gum','ochre']
  x0,y,z=p
  x=-w/2
  batch=[]
  while x<w*.5-.073:
    thick=min(rng.uniform(.057,.11),w*.5-x)
    height=h*rng.uniform(.671,.955)
    xx=x0+x+thick/2
    batch.append(((xx,y,z+height*.5),(thick-.004,.226,height),rng.choice(colors)))
    for f in [.15,.729,.815]:
      batch.append(((xx,y-.114,z+height*f),(thick*.764,.009,.014),'paper' if f>.3 else 'brass'))
    x+=thick
  boxes('Shelf of books',batch,.003,1)

def build():
  """Bookshop, including a three-dimensional open-book crest and kerbside bookcase."""
  canal_house()
  box('Shopfront',(0,.088,1.361),(3.943,.342,2.73),'racing')
  door((1.216,-.176,.1),1.066,2.261,'racing','darkGreen','haze')
  box('Doorstep',(1.218,-.353,.061),(1.302,.661,.121),'stone')
  display((-.682,-.121,.403),2.314,1.987,'wood',4)
  for j in range(4):
    books((-.682,-.429,.441+.496*j),2.266,.457,j+14)
  box('Divider',(-.684,-.573,1.391),(.064,.065,2.031),'racing')
  box('Skirt',(-.681,-.321,.217),(2.461,.525,.394),'darkGreen')
  box('Name board',(0,-.174,2.632),(4.063,.708,.528),'racing',.036)
  letter('Shop sign','BOEKEN',(0,-.554,2.639),.339,'paper',face='serif',space=1.173,width=2.874)
  for x in [-1.732,1.732]:
    for s in [-1,1]:
      box('Book cover',(x+.094*s,-.561,2.657),(.204,.054,.202),'ochre',.012,(0,-.237*s,0))
      box('Book pages',(x+.091*s,-.587,2.688),(.174,.041,.174),'ivory',.011,(0,-.237*s,0))
    sconce((x,-.314,2.321),'iron','milk',.736)
  with group('Bargain books',(-1.572,-1.247,.016),.152):
    display((0,0,.126),1.123,.888,'cedar',2)
    for i in range(2):
      books((0,-.302,.161+i*.437),1.071,.399,i+28)
    for i in range(4):
      box('Book stack',(0,-.221,1.091+.062*i),(.443,.312,.061),['carmine','racing','paper','navy'][i],.007,(0,0,.173*i))
  sandwich((.558,-1.306,.011),'BOEK','5 euro','cedar','racing',.132)

def neighbor():
  """Cheesemonger with waxed wheels, samples and a red striped shade."""
  canal_house(True)
  box('Ochre fascia',(0,.018,1.387),(3.94,.304,2.768),'ochre')
  door((-1.21,-.168,.042),1.047,2.269,'red','wine','porch',2)
  display((.687,-.121,.544),2.267,1.748,'walnut',3)
  for j in range(3):
    for i in range(4):
      for k in range(2):
        x,y,z=-.142+i*.549,-.416,.695+.584*j+.214*k
        col=['saffron','lemonPaint','carmine','honey'][(j+i)%4]
        cyl('Cheese wheel',(x,y,z),.254,.207,col,.043,28)
        cyl('Wax label',(x,y-.243,z),.072,.021,'ivory',.003,16,FRONT)
  box('Fascia',(0,-.147,2.617),(4.013,.596,.547),'wine',.029)
  letter('Name','KAAS',(0,-.47,2.625),.366,'lemon',face='serif',space=1.198)
  for x in [-1.507,1.507]:
    crest('Seal',(x,-.468,2.624),.186,'honey','brass')
    for i in range(3):
      cyl('Hole',(x+.082*cos(i*2.09),-.529,2.624+.082*sin(i*2.09)),.033,.014,'crust',.004,12,FRONT)
  awning(.645,2.346,2.481,10,'red','ivory',-.324,.557)
  for i in range(2):
    x=.163+i*.957
    turn('Oak cask',(x,-1.027,.01),[(0,.29),(.163,.361),(.45,.386),(.738,.313),(.799,.299)],'cedar')
    for z,r in [(.123,.354),(.423,.39),(.691,.337)]:
      ring('Cask hoop',(x,-1.027,z),r,.026,'iron')
    for k in range(i+1):
      cyl('Gouda',(x,-1.027,.946+k*.236),.341,.242,'lemonPaint',.061)
  pot((1.989,-.64,.008),1.183,'pot',3,'red')

def street():
  """Exchange the road for a little canal, skiff, mooring lines and chain fencing."""
  tree((-5.014,-.056,.012),.981,39,True)
  bike((2.537,-2.064,.014),.084,'racing')
  figure('coat',(-2.489,-1.299,.011),-2.589,.966,'skyBlue','lightSkin','wood')
  figure('bar',(1.045,-1.216,.017),.591,.938,'ivory','skin')
  lamp((4.835,-1.392,.014))
  cat((-.364,-1.536,.008),.944)
  for i in range(3):
    with group('Gull',[(4.595,-2.038,.016),(-3.921,-2.086,.01),(-2.267,-.15,7.776)][i],-1.042 if i!=0 else .736):
      for s in [-1,1]:
        rod('Leg',(s*.039,0,0),(s*.039,0,.109),.01,'saffron')
        ball('Wing',(.06*s,.043,.147),(.038,.138,.047),'grey',(.31,0,0),12)
      ball('Body',(0,0,.139),(.079,.147,.074),'ivory')
      ball('Head',(0,-.102,.229),.077,'ivory')
      rod('Beak',(0,-.151,.222),(0,-.244,.214),.023,'saffron',8,r2=.003)
      for s in [-1,1]:
        ball('Eye',(s*.053,-.156,.243),.011,'black',n=10)
  flowerbox((4.379,.825,.416),.452,18,'greenpot',('satsuma','red','lemon'))
  box('Flower stand',(4.379,.825,.177),(.506,.329,.348),'cedar')
  pot((4.551,1.296,.007),1.264,'pot',8,'red')
  for j in range(18):
    box('Quay | stone',((j-8.5)*.608,-2.534,-.062),(.594,.267,.149),'concrete')
  for x in [-5.192,-3.764,-.169,1.232,3.865,5.274]:
    cyl('Bollard',(x,-2.422,.289),.066,.59,'iron')
    ball('Knob',(x,-2.422,.583),.098,'black')
  for x in [-5.192,-.169,3.865]:
    wire('Chain',[(x,-2.422,.539),(x+.711,-2.427,.276),(x+1.41,-2.422,.539)],.018,'iron')
  for x in [-4.347,-.212,4.495]:
    cyl('Mooring pile',(x,-2.962,.104),.132,.529,'walnut')
    cyl('Cap',(x,-2.962,.383),.143,.092,'cream')
  with group('Canal boat',(-2.07,-3.621,-.14),-.051):
    outline=[(-1.476,-.289),(-1.094,-.473),(.456,-.518),(1.107,-.321),(1.736,0),(1.107,.321),(.456,.518),(-1.094,.473),(-1.476,.289)]
    prism('Hull',outline,0,.371,'racing','xy',.087)
    wire('Gunwale',[(x,y,.371) for x,y in outline],.048,'ivory',False,True)
    prism('Inner well',[(x*.935,y*.901) for x,y in outline],.363,.389,'walnut','xy',.008)
    for x in [-.996,-.152,.674]:
      box('Thwart',(x,0,.436),(.209,.887,.087),'cedar')
    ring('Life ring',(-.596,.021,.507),.23,.069,'vermilion')
    for j in range(4):
      ball('Life ring | tape',(-.596+.23*cos(j*pi/2),.021+.23*sin(j*pi/2),.507),.077,'ivory')
    rod('Oar',(-.811,-.383,.514),(1.141,.279,.521),.029,'almond')
    ball('Blade',(1.223,.313,.521),(.294,.091,.025),'cedar',(0,0,.311))
  wire('Mooring line',[(-3.483,-3.352,.274),(-3.854,-3.124,.102),(-4.347,-2.973,.292)],.017,'birch')
  rng=Random(3193)
  for i in range(35):
    x=rng.uniform(-5.38,5.38)
    if -3.831<x<0:
      continue
    slab('Reflection',(x,rng.uniform(-4.29,-2.829),-.134),(rng.uniform(.117,.626),.029,.009),.014,'waterLine' if i%3==0 else 'glass0',.002)
