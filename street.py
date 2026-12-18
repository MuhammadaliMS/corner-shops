"""Common roadbed and fittings for contiguous miniature high streets."""
from details import *
from people import figure,scooter,cat

def boulevard(city,top='curb',surface='road',canal=False):
  """One continuous rounded curb and lower street, with a removable sewer cover."""
  with group('Public works | '+city,folder=True):
    slab('Shared street base',(0,-.301,-.223),(11.842,8.446,.165),.427,'canal' if canal else ('dune' if city=='marrakech' else surface),.036)
    slab('Pedestrian island',(0,.554,-.091),(11.67,6.498,.179),.462,top,.031)
    if canal:
      return
    if city=='marrakech':
      slab('Market plaza',(0,-.342,-.084),(11.801,8.252,.163),.415,'marl',.021)
      floor=[]
      rng=Random(191)
      for j in range(14):
        n=18+j%2
        for i in range(n):
          floor.append((((i+.5-n/2)*11.224/n,-4.178+.314*j,-.008),(11.224/n-.016,.302,.029),rng.choice(['dune','pebbles','marl','dune','stone'])))
      boxes('Market paving',floor,.009)
      return
    bricks=[]
    rng=Random(220)
    for j in range(6):
      n=18+j%2
      w=11.31/n
      for i in range(n):
        bricks.append((((i+.5-n/2)*w,-2.304+.42*j,-.011),(w-.014,.407,.036),rng.choice([top,top,top,'sidewalk' if top=='curb' else 'pebbles'])))
    for j in range(17):
      bricks.append((((j-8)*.639,-2.589,-.068),(.63,.189,.147),top))
    boxes('Flagstones and kerb',bricks,.009)
    for x in [-3.441,2.264]:
      box('Drain grate',(x,-2.832,-.135),(.759,.211,.014),'iron',.003)
      for k in range(13):
        box('Drain slot',(x+.054*(k-6),-2.832,-.127),(.032,.157,.012),'black',.002)
    for j in range(6):
      box('Crossing',(3.354+.367*j,-3.581,-.135),(.257,1.51,.01),'cream',.003)
    for i in range(9):
      box('Lane mark',(-5.134+i*.958,-4.288,-.135),(.625,.048,.01),'ivory',.003)
    cyl('Manhole',(.719,-3.744,-.133),.312,.017,'iron',.004,40)
    for r in [.116,.25,.294]:
      ring('Cast lid',(.719,-3.744,-.12),r,.009,'steel')
    for j in range(12):
      a=j*TAU/12
      box('Cover slots',(.183*cos(a)+.719,-3.744+.183*sin(a),-.122),(.066,.021,.014),'rubber',.003,(0,0,a))

def tank(p,scale=1,finish='nickel',trim='steel'):
  """A ribbed header tank on an angle-iron stand with filler, valve and copper pipe."""
  with group('Roof | water storage',p,scale=scale):
    for x in [-.392,.392]:
      for y in [-.392,.392]:
        box('Stand',(x,y,.283),(.077,.077,.574),'iron')
      rod('Brace',(-x,-.393,.092),(x,-.393,.462),.022,'iron')
    box('Stand | deck',(0,0,.597),(1.153,1.16,.116),'steel')
    turn('Tank',XYZ,[(.645,.478),(.716,.565),(.805,.582),(1.621,.582),(1.71,.536),(1.861,.211),(1.912,.211)],finish,48,b=.019)
    for z in [.74,.943,1.19,1.446,1.659]:
      ring('Strap',(0,0,z),.578,.028,trim)
    cyl('Filler neck',(0,0,1.931),.237,.083,trim,.014)
    wire('Overflow',[(.531,0,1.56),(.758,0,1.552),(.849,0,1.316),(.849,0,.141),(.921,0,.046)],.045,'copper')
    for z in [.224,.914]:
      cyl('Pipe clip',(.849,0,z),.063,.047,'steel')
    ring('Valve',(.848,-.087,.574),.096,.021,'red','xz')
    rod('Valve stem',(.848,-.107,.574),(.848,.012,.574),.024,'iron')

def ac(p,scale=1,shade='ceramic'):
  """Separate condenser unit with fan blades, vent slots and guard."""
  with group('Air conditioner',p,scale=scale):
    for x in [-.31,.31]:
      box('Rubber feet',(x,0,.055),(.093,.533,.113),'rubber')
    box('Enclosure',(0,0,.417),(1.007,.543,.653),shade,.048)
    cyl('Fan well',(-.132,-.278,.431),.251,.044,'midnight',.009,32,FRONT)
    for i in range(7):
      a=i*TAU/7
      ball('Impeller',(-.132+.137*cos(a),-.313,.431+.137*sin(a)),(.111,.018,.051),'grey',(0,.341-a,0),12)
    for i in range(5):
      ring('Wire guard',(-.132,-.336,.431),.049+i*.049,.008,'steel','xz',28)
    for i in range(8):
      box('Louver',(.321,-.277,.187+.049*i),(.182,.026,.023),'metalPaint',.005)
    box('Sticker',(.333,-.283,.638),(.132,.018,.064),'jade')

def pipes(x,y,z,h,n=2):
  """Rain caps and stove flues with bands around the flashing."""
  for j in range(n):
    q=h*(1-j*.294)
    with group('Chimney',(x+.361*j,y,z)):
      cyl('Flashing',(0,0,.081),.181,.168,'steel')
      cyl('Chimney',(0,0,q/2),.113,q,'zinc')
      for t in [.194,q-.143]:
        ring('Joint',(0,0,t),.116,.017,'iron')
      cyl('Smoke slot',(0,0,q+.033),.097,.09,'midnight')
      turn('Hood',(0,0,q+.061),[(0,.174),(.038,.177),(.123,.043)],'steel')

def cables(x0,x1,y,h):
  """Crossarms, ceramic insulators and gently drooping telephone lines."""
  with group('Local service'):
    for x in [x0,x1]:
      rod('Utility pole',(x,y,0),(x,y,h),.099,'walnut',16,r2=.069)
      for z in [h-.794,h-.164]:
        box('Crossarm',(x,y,z),(.122,.73,.092),'iron')
        for s in [-1,1]:
          cyl('Insulator',(x,y+s*.289,z+.119),.056,.162,'porcelain',.014)
      cyl('Transformer',(x+.184,y-.136,h-1.303),.166,.559,'steel',.016)
      for t in [.62,1.358,2.105]:
        cyl('Clamp',(x,y,h-t),.104,.054,'iron')
    for i in range(3):
      z=h-.63*(i//2)
      a=y+(-.29 if i%2 else .29)
      wire('Telephone wire',[(x0,a,z),((x0+x1)*.5,a,z-.42-i*.168),(x1,a,z)],.013,'rubber')

def tree(p,size=1,seed=12,fall=False):
  """A forked trunk bearing a crown of small faceted clusters and cut leaves."""
  with group('Street tree',p,scale=size):
    rng=Random(seed)
    palette=['moss','frond','green','fern','olive2','lime'] if not fall else ['brick','crust','satsuma','ochre','honey','lemon']
    cyl('Tree pit',(0,0,.012),.524,.043,'espresso')
    ring('Cast surround',(0,0,.061),.512,.041,'stone')
    for i in range(12):
      a=TAU*i/12
      rod('Guard',(.179*cos(a),.179*sin(a),.067),(.481*cos(a),.481*sin(a),.067),.017,'iron')
    trunk=[Vector((0,0,0)),Vector((-.119,.071,1.29)),Vector((.044,.11,2.48)),Vector((-.133,0,3.438))]
    for j in range(3):
      rod('Trunk',trunk[j],trunk[j+1],.162-j*.022,'bark',13,r2=.146-j*.03)
    clusters=[]
    for k in range(12):
      a=k*2.39
      length=.956 if k<7 else .552
      limb=Vector((length*cos(a)-.371,length*sin(a),3.786+rng.uniform(-.37,.51)+.842*(k>=7)))
      mid=trunk[2].lerp(limb,.643)-Vector((0,0,.31))
      rod('Bough',trunk[1 if k%3==0 else 2],mid,.076,'bark',9,r2=.051)
      rod('Twig',mid,limb,.052,'bark',8,r2=.02)
      for j in range(7):
        b=j*2.4
        off=Vector((.439*cos(b),.398*sin(b),.284*rng.uniform(-1,1)))
        c=limb+off
        col=palette[min(5,max(0,int((c.z-2.394)*1.36+rng.uniform(.22,1.821))))]
        clusters.append(c)
        ball('Leaf cluster',c,(.396,.404,.381),col,(0,rng.random(),b),10)
    vs,fs,indices=[],[],[]
    for j in range(1220):
      a,b=rng.random()*TAU,rng.uniform(-.924,1.477)
      d=rng.uniform(.392,.445)
      center=rng.choice(clusters)+Vector((d*cos(b)*cos(a),d*cos(b)*sin(a),d*sin(b)))
      v=Vector((cos(a),sin(a),rng.uniform(-.857,1.13)))*rng.uniform(.061,.119)
      w=Vector((-sin(a),cos(a),.294))*.055
      idx=len(vs)
      vs.extend([center-v,center+w,center+v,center-w,center+Vector((0,0,.027))])
      fs.extend([(idx+k,idx+(k+1)%4,idx+4) for k in range(4)])
      indices.extend([min(5,max(0,round(2.7+sin(b)*1.74+rng.uniform(-1.4,1.4))))]*4)
    mesh('Scattered leaves',vs,fs,palette,inds=indices)

def lamp(p,col='racing',scale=1):
  """Enamel street lamp with a flared cast base and lantern cage."""
  with group('Streetlamp',p,scale=scale):
    turn('Lamp post',XYZ,[(0,.175),(.12,.172),(.166,.127),(.565,.103),(.686,.069),(2.666,.047),(2.764,.111)],col)
    for z,r in [(.19,.134),(.664,.092),(2.629,.079)]:
      cyl('Cast detail',(0,0,z),r,.072,'brass')
    turn('Glass',XYZ,[(2.753,.136),(3.309,.218)],'pearl',6)
    turn('Hood',XYZ,[(3.308,.26),(3.369,.267),(3.51,.084),(3.564,.049)],col,6)
    for k in range(6):
      a=TAU*k/6
      rod('Frame',(.14*cos(a),.14*sin(a),2.745),(.223*cos(a),.223*sin(a),3.333),.014,col,8)
    ball('Finial',(0,0,3.568),.061,col)

def bike(p,yaw=.04,col='carmine'):
  """City bicycle with mudguards, spokes, pedals, saddle and front pannier."""
  with group('Roadster',p,yaw):
    for x in [-.644,.644]:
      ring('Tyre',(x,0,.391),.352,.039,'rubber','xz')
      ring('Rim',(x,0,.391),.319,.016,'silver','xz')
      cyl('Hub',(x,0,.391),.044,.136,'steel',.004,12,FRONT)
      for i in range(16):
        a=i*pi/8
        rod('Spoke',(x,(-1)**i*.044,.391),(x+.317*cos(a),0,.391+.317*sin(a)),.005,'nickel',6)
      wire('Fender',[(x+.416*cos(i*.28+.378),0,.39+.416*sin(i*.28+.378)) for i in range(10)],.026,col)
    a,b,c,d,e=(-.644,0,.391),(-.081,0,.333),(-.248,0,.962),(.411,0,.883),(.644,0,.391)
    for u,v in [(a,b),(b,c),(c,a),(b,d),(c,d),(d,e),(d,(.316,0,1.177))]:
      rod('Bicycle frame',u,v,.029,col)
    ball('Seat',(-.24,0,.988),(.149,.109,.051),'chocolate')
    wire('Roadster bars',[(.224,-.279,1.23),(.341,-.183,1.17),(.325,.189,1.17),(.224,.279,1.23)],.024,'silver')
    ring('Chainring',(-.081,-.055,.333),.119,.019,'iron','xz')
    for s in [-1,1]:
      rod('Crank',(-.081,.082*s,.333),(-.081,.082*s,.333+.135*s),.014,'silver')
      box('Pedal',(-.081,.133*s,.333+.135*s),(.081,.117,.037),'ink')
    box('Basket',(.63,0,.991),(.353,.371,.289),'cedar',.046)
    for z in [.886,.953,1.025,1.114]:
      slab('Basket piping',(.63,0,z),(.367,.383,.027),.035,'almond')
    foliage('Shopping',(.631,0,1.115),.24,.221,14,2)

def awning(x,z,w,n,c1,c2,front=-.214,depth=.86):
  """Canvas bands with scalloped edging and two supporting arms."""
  for i in range(n):
    c=c1 if i%2==0 else c2
    xx=x+w*((i+.5)/n-.5)
    box('Canvas',(xx,front-depth*.5,z-.164),(w/n+.001,sqrt(depth*depth+.108),.066),c,.009,(atan2(.328,depth),0,0))
    cyl('Valance',(xx,front-depth,z-.353),w/n*.5,.056,c,.006,20,FRONT)
  for s in [-1,1]:
    xx=x+s*(w*.5-.052)
    rod('Arm',(xx,front,z-.769),(xx,front-depth,z-.353),.026,'brass')

def display(p,w,h,col='walnut',shelves=3):
  """A wall cabinet with a projecting sill and adjustable shelf count."""
  x,y,z=p
  box('Cabinet interior',(x,y,z+h/2),(w,.08,h),'espresso')
  for sign in [-1,1]:
    box('Side',(x+sign*w*.5,y-.201,z+h*.5),(.081,.473,h),col)
  for i in range(shelves+1):
    box('Shelf',(x,y-.176,z+h*i/shelves),(w,.526,.066),col)
    box('Brass edge',(x,y-.444,z+h*i/shelves),(w,.022,.035),'brass',.005)
