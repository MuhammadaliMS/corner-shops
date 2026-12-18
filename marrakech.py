"""Pottery and spice souk on a shared sandstone plaza."""
from street import *
from kerala import coconut

def mosaic(p,w,n):
  """Diamond inlays and white corner stars across a band of green tiles."""
  with group('Zellige',p):
    step=w/n
    box('Tile ground',XYZ,(w,.067,step*1.236),'inkglaze')
    batch=[]
    for i in range(n):
      x=(i+.5-n/2)*step
      for z in [-.48,.48]:
        batch.append(((x,-.043,z*step),(step*.962,.027,step*.194),'tile'))
      for d,m,y in [(.61,'ivory',-.051),(.45,'turq' if i%2 else 'mango',-.072),(.23,'atlas',-.093)]:
        batch.append(((x,y,0),(step*d,.025,step*d),m,(0,pi/4,0)))
      batch.append(((x+.486*step,-.059,0),(step*.177,.022,step*.177),'oat',(0,pi/4,0)))
    boxes('Tile | lozenges',batch,.003)

def horseshoe(p,w,h,colors):
  """Nested horseshoe arches, returning to a narrow pair of jambs."""
  x,y,z=p
  for i,color in enumerate(colors):
    radius=w*.5-i*.109
    angle=.518
    zc=h-w*.5
    outline=[(-radius*cos(angle),0),(radius*cos(angle),0)]
    outline.extend((radius*cos(a),zc+radius*sin(a)) for a in [-angle+k*(pi+angle*2)/36 for k in range(37)])
    prism('Horseshoe portal',outline,-.073,.073,color,'xz',.016,(x,y-.092*i,z))

def vase(p,size,color,accent,shape=0):
  """Spun clay amphora, bowl or jug with a recessed mouth and painted rings."""
  with group('Hand-thrown ceramic',p,scale=size):
    profile=[[(0,.144),(.054,.169),(.186,.232),(.327,.249),(.438,.203),(.518,.113),(.666,.104),(.689,.135),(.722,.129),(.723,.092),(.602,.084)],
             [(0,.124),(.046,.132),(.127,.264),(.206,.313),(.272,.332),(.292,.324),(.298,.292),(.251,.287),(.132,.197),(.079,.054)],
             [(0,.137),(.042,.155),(.298,.193),(.455,.194),(.543,.124),(.65,.117),(.708,.169),(.752,.174),(.756,.151),(.651,.096)]][shape]
    turn('Glazed ceramic',XYZ,profile,color,32,b=.004)
    for k in ([2,3,7] if shape==0 else [2,4] if shape==1 else [2,3,6]):
      z,r=profile[k]
      ring('Painted rim',(0,0,z),r,.014,accent,'xy',28)
    if shape!=1:
      cyl('Recess',(0,0,.656),.092,.012,'espresso')
      for s in [-1,1]:
        wire('Ear handle',[(s*.107,0,.567),(s*.293,0,.53),(s*.265,0,.391),(s*.189,0,.348)],.027,color)

def rug(p,w,h,c1,c2,c3,floor=False):
  """Woven kilim with stepped diamonds, borders and individual tassels."""
  with group('Kilim',p) as cloth:
    if floor:
      cloth.rotation_euler=(-pi/2,0,.082)
    box('Wool',XYZ,(w,.031,h),c1)
    batch=[]
    for s in [-1,1]:
      for j,col in enumerate([c2,c3,c2]):
        batch.append(((s*(w*.471-j*.043),-.022,0),(.023,.016,h-.071),col))
        batch.append(((0,-.025,s*(h*.463-j*.043)),(w-.085,.015,.024),col))
      for j in range(21):
        batch.append((((j-10)*w*.046,0,s*(.5*h+.07)),(.023,.026,.153),'paper'))
    for i in range(3):
      z=(i-1)*h*.302
      for j,col in enumerate([c2,c3,c1,c2]):
        d=min(w*.446,h*.188)*(1-.234*j)
        batch.append(((0,-.031-.012*j,z),(d,.012,d),col,(0,pi/4,0)))
      for s in [-1,1]:
        batch.append(((s*w*.309,-.032,z),(.078,.017,.078),c3,(0,pi/4,0)))
    boxes('Tufts',batch,.003)

def lantern(p,scale=1):
  """A faceted hanging brass lantern with rods enclosing amber glass."""
  with group('Lantern',p,scale=scale):
    cyl('Chain',(0,0,-.166),.014,.354,'brass')
    turn('Cap',XYZ,[(-.459,.186),(-.411,.189),(-.339,.088),(-.267,.024)],'brass',8)
    turn('Glass',XYZ,[(-.846,.105),(-.769,.177),(-.444,.178)],'candle',8)
    turn('Foot',XYZ,[(-.981,.026),(-.838,.171),(-.781,.173)],'brass',8)
    for i in range(8):
      a=i*TAU/8
      rod('Brass rib',(.18*cos(a),.18*sin(a),-.432),(.18*cos(a),.18*sin(a),-.804),.014,'brass',8)

def shell(w,h,col):
  """A sunbaked stone riad with a crenellated terrace."""
  box('Stucco',(0,1.632,h/2),(w,3.063,h),col,.071)
  cornice('Parapet ledge',h,w+.176,3.339,-.04,.132,'stone')
  for s in [-1,1]:
    box('Parapet',(0,1.636+s*1.477,h+.181),(w,.177,.291),col,.036)
    box('Parapet',(s*(w/2-.079),1.634,h+.181),(.168,3.046,.291),col,.038)
    for j in range(8):
      x=(j-3.5)*(w-.298)/7
      box('Merlon',(x,1.634+s*1.477,h+.444),(.262,.213,.306),col,.031)
  with group('Courtyard',(0,3.184,0),pi):
    door((.894,0,.04),col='richTeal')
    window((-1.024,0,1.465),1.129,1.297,'ocean','porch')
    if h>4:
      window((0,0,3.967),1.703,1.271,'ocean','porch')
  for s in [-1,1]:
    with group('Side',(w*.5*s,1.538,0),s*pi/2):
      mosaic((0,-.046,.733),2.994,11)
      horseshoe((0,-.051,1.263),1.732,1.687,['stone','atlas','porch'])
      for j in range(5):
        box('Screen',((j-2)*.224,-.321,1.957),(.039,.049,1.293),'brass')
      if h>4:
        window((0,0,3.979),1.143,1.194,'richTeal','darkglass',2,2)
        shutters((0,0,3.972),1.126,1.205)

def build():
  """A pottery studio with a carved turquoise entrance and a roof terrace."""
  shell(4.491,5.144,'stucco')
  horseshoe((-1.369,-.009,.025),1.647,2.967,['stone','biscuit','atlas','turq'])
  for j in range(7):
    x=-1.369+(j-3)*.116
    box('Door carving',(x,-.363,1.14),(.093,.078,2.202),'jade',.013)
    for k in range(6):
      ball('Stud',(x,-.406,.24+k*.331),.019,'brushed',n=10)
  for x in [-1.581,-1.142]:
    ring('Door knocker',(x,-.441,1.241),.067,.015,'brass','xz')
  horseshoe((.821,-.059,.211),2.556,2.891,['stone','inkglaze','espresso'])
  display((.829,-.344,.411),1.864,1.694,'cedar',3)
  colors=['turq','mango','inkglaze','biscuit','pot','greenpot']
  for j in range(3):
    for i in range(5):
      vase((.096+.369*i,-.659,.453+j*.564),.579,colors[(i+2*j)%6],'ivory' if i%2 else 'saffron',j%3)
  vase((.818,-.686,2.149),.772,'biscuit','atlas')
  for x in [-.381,2.037]:
    lantern((x,-.661,3.037),.896)
  mosaic((0,-.048,3.317),4.463,14)
  box('Sign',(.682,-.398,2.922),(2.369,.184,.454),'richTeal',.041)
  letter('Studio','TERRE',(.681,-.507,2.938),.274,'paper',face='serif',space=1.162)
  for x in [-1.314,0,1.314]:
    horseshoe((x,.01,3.632),1.169,1.482,['stone','richTeal','porch'])
    for i in range(4):
      box('Screen',(x+(i-1.5)*.174,-.251,4.111),(.019,.052,.931),'brass',.004)
  box('Balcony',(0,-.283,3.584),(4.272,.838,.139),'walnut',.028)
  for j in range(19):
    x=(j-9)*.221
    turn('Baluster',(x,-.626,3.645),[(0,.049),(.175,.036),(.264,.073),(.428,.035),(.531,.044)],'cedar',12)
  box('Rail',(0,-.627,4.206),(4.234,.093,.082),'walnut')
  rug((-1.018,-.716,3.665),1.141,1.191,'wine','saffron2','ivory')
  rug((.346,-.714,3.813),.925,.858,'atlas','mint','ivory')
  pot((1.57,-.341,3.675),.926,'tile',12,'rose')
  cyl('Dome | drum',(-.31,1.749,5.457),1.164,.642,'pinkClay',.026,48)
  turn('Workshop dome',(-.31,1.749,5.724),[(1.047*sin(j*pi/34),max(.019,1.153*cos(j*pi/34))) for j in range(18)],'turq',56)
  for j in range(16):
    a=j*pi/8
    wire('Dome seam',[(-.31+1.157*cos(j*pi/20)*cos(a),1.749+1.157*cos(j*pi/20)*sin(a),5.719+1.057*sin(j*pi/20)) for j in range(11)],.015,'greenpot')
  turn('Finial',(-.31,1.749,6.739),[(0,.12),(.134,.054),(.416,.019)],'brass')
  for j in range(2):
    ball('Brass bead',(-.31,1.749,6.949+.147*j),.083-.023*j,'brushed')
  pipes(1.312,2.353,5.224,.743)
  for i in range(5):
    vase((-.306+i*.586,-1.146,.018),[1.421,1.12,.972,.83,1.29][i],colors[i],'paper' if i!=3 else 'atlas',[2,0,1,1,0][i])

def neighbor():
  """Canopied spice merchant with a brass balance and pyramids of powdered spices."""
  shell(4.254,3.532,'fresco')
  display((-.596,-.043,.381),2.749,1.975,'walnut',3)
  spices=['spice','honey','fawn','saffron','red','olive2','clove','siena']
  for i in range(8):
    for j in range(3):
      with group('Spice jar',(-1.751+i*.329,-.325,.419+.656*j)):
        cyl('Jar',(0,0,.249),.146,.473,spices[(i+3*j)%8],.027)
        cyl('Stopper',(0,0,.507),.156,.073,'brass',.012)
        box('Label',(0,-.145,.271),(.154,.025,.108),'brie')
  horseshoe((1.417,-.066,.01),1.273,2.601,['stone','pot','clove'])
  for i in range(4):
    x=1.417+(i-1.5)*.168
    box('Strip',(x,-.313,1.019),(.137,.029,2.006),'walnut')
  mosaic((0,-.066,3.294),4.211,16)
  slab('Spice board',(0,-.192,2.931),(3.213,.136,.544),.189,'spice',.022,'xz')
  letter('Spice sign','ÉPICES',(0,-.281,2.953),.373,'ivory',face='serif',space=1.244)
  for x in [-1.951,1.932]:
    cyl('Cedar column',(x,-1.596,1.272),.079,2.552,'walnut',.009)
    lantern((x*.808,-1.45,2.416),.839)
  for j in range(22):
    box('Reed shade',((j-10.5)*.198,-.824,2.562),(.17,1.96,.077),'cedar' if j%3 else 'almond',.015,(.142,0,0))
  box('Beam',(0,-1.601,2.417),(4.336,.172,.151),'walnut')
  for i in range(5):
    for j in range(2):
      with group('Spices',(-1.579+i*.616,-.733-.634*j,.014),scale=1.016-j*.116):
        h=.824-.317*j
        turn('Basket',XYZ,[(0,.199),(.133,.261),(h,.302)],'cedar')
        for k in range(5):
          ring('Weave',(0,0,h*(.261+k*.171)),.274+k*.01,.018,'almond','xy',24)
        turn('Ground spices',(0,0,h),[(0,.299),(.094,.249),(.436 if i%2 else .385,.04)],spices[(i+5*j)%8],28,b=.021)
        box('Price tag',(0,-.292,h-.177),(.196,.032,.109),'ivory')
        letter('Weight',str(12+3*i),(0,-.315,h-.178),.073,'walnut')
  for j in range(4):
    vase((-.951+.524*j,.743,3.628),.84+.121*(j%2),'pot','ivory',2)
  tank((.753,2.183,3.61),.802,'copper','brass')
  pot((-1.277,2.196,3.609),1.458,'greenpot',2,'red')

def street():
  """Palm-shaded plaza with rugs, pottery cart and a trail of lanterns."""
  coconut((-5.219,1.732,.009),1.105)
  coconut((5.163,2.496,.007),.85)
  rug((1.863,-3.116,.033),2.459,1.661,'wine','ochre','ivory',True)
  rug((4.174,-3.121,.032),1.785,1.618,'atlas','ivory','mango',True)
  for j in range(4):
    vase((3.063+.528*j,-2.741,.118),1.011 if j!=3 else 1.436,['inkglaze','tile','saffron','pot'][j],'biscuit',j%3)
  with group('Ceramic handcart',(-2.992,-3.006,0),.14):
    for s in [-1,1]:
      ring('Wood wheel',(0,.494*s,.398),.359,.041,'clove','xz')
      for j in range(8):
        rod('Spoke',(0,.494*s,.398),(.357*cos(j*pi/4),.494*s,.398+.357*sin(j*pi/4)),.015,'cedar')
      rod('Handle',(-.953,.307*s,.466),(1.92,.307*s,.611),.049,'clove')
      rod('Rest',(1.626,.307*s,.573),(1.549,.307*s,.021),.033,'clove')
    box('Tray',(0,0,.606),(1.936,.917,.157),'cedar')
    for i in range(4):
      vase((-.715+.477*i,0,.691),.83,['atlas','biscuit','greenpot','saffron'][i],'paper' if i!=1 else 'tile',i%3)
  figure('coat',(-3.984,-.813,.018),2.145,.954,'jade','sandal')
  figure('bar',(4.535,-1.939,.02),-.783,.932,'paper','fawn')
  cat((-.162,-2.355,.018),.193)
  for i in range(2):
    x=1.237+i*.698
    cyl('Tray',(x,-3.073,.136),.29,.053,'brass',.023,32)
    turn('Tagine',(x,-3.073,.16),[(0,.246),(.066,.248),(.269,.081),(.321,.069),(.373,.096)],'turq' if i else 'saffron',32)
    ring('Painted rim',(x,-3.073,.223),.242,.016,'ivory')
  for x in [-5.03,5.211]:
    pot((x,-.395,.012),1.356,'tile',46,'magenta')
    pot((x+.119,-1.111,.012),.991,'pot',68)
