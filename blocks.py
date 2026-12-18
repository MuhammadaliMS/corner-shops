"""Paired businesses, coordinated pavement props, and figures for each street."""
from street import *
import importlib

OFFSETS={'paris':(-2.068,2.616),'kerala':(-2.113,2.685),'miami':(-2.102,2.928),
         'amsterdam':(-2.035,2.089),'marrakech':(-2.059,2.473),'mexico':(-2.143,2.536)}

def make(key,style):
  """Place two independently movable businesses on a shared sidewalk."""
  module=importlib.import_module(key)
  left,right=OFFSETS[key]
  names=style.split(' and ')
  if len(names)!=2:
    raise ValueError('Two store names required for '+key)
  boulevard(key,{'kerala':'pebbles','marrakech':'dune','mexico':'stone',
                  'amsterdam':'roadstone'}.get(key,'curb'),canal=key=='amsterdam')
  for i,(x,fn) in enumerate([(left,module.build),(right,module.neighbor)]):
    with group(('West | ' if not i else 'East | ')+names[i].title(),(x,0,0),folder=True) as unit:
      unit['Storefront']=names[i].title()
      fn()
      back_lane(key,i)
  with group('Life on the street | '+key,folder=True):
    module.street()

def back_lane(key,east):
  """Furnish service entrances for an orbit without intruding into the shops."""
  width={'paris':[4.78,4.006],'kerala':[4.549,4.101],'miami':[5.201,3.964],
    'amsterdam':[3.968,3.968],'marrakech':[4.491,4.254],'mexico':[4.433,4.494]}[key][east]
  wall={'paris':[3.043,3.057],'kerala':[3.09,3.154],'miami':[3.118,3.041],
        'amsterdam':[3.061,3.061],'marrakech':[3.184,3.184],'mexico':[3.119,3.125]}[key][east]
  height={'paris':[5.135,3.142],'kerala':[2.899,4.824],'miami':[2.671,3.304],
          'amsterdam':[5.196,4.694],'marrakech':[5.162,3.561],'mexico':[4.421,3.29]}[key][east]
  accent={'paris':'wine','kerala':'pine','amsterdam':'racing','miami':'turq','mexico':'oceanBlue','marrakech':'clove'}[key]
  x=width*.5-.222
  with group('Service lane | '+key,(0,wall,0),pi,folder=True):
    side=1 if (east and key=='kerala') or (not east and key=='mexico') else -1
    dx=x*side
    wire('Rainwater pipe',[(dx,0,height-.051),(dx,-.154,height-.154),
      (dx,-.176,.414),(dx,-.269,.176),(dx,-.396,.147)],.049,'copper' if key in ('paris','amsterdam') else 'steel',False)
    for i in range(4):
      cyl('Pipe band',(dx,-.174,.396+i*(height-.678)/3),.065,.061,'iron')
    box('Pipe shoe',(dx,-.309,.041),(.246,.329,.079),'gravel',.016)
    if key!='kerala' or not east:
      box('Service box',(-dx,-.113,.884),(.303,.198,.474),'metalPaint',.023)
      for j in range(4):
        box('Vent',(-dx,-.214,.75+.04*j),(.186,.021,.016),'iron',.003)
      wire('Conduit',[(-dx,-.122,1.101),(-dx,-.125,2.391),(-dx*.92,-.126,2.497),(-dx*.61,-.128,2.5)],.017,'iron')
    if key not in ('miami','kerala') or east:
      box('Lintel',(0,-.145,2.511),(width-.275,.284,.102),accent)
    if key=='paris':
      if not east:
        awning(1,2.413,1.517,8,'cream','wine',-.052,.483)
        flowerbox((1,-.286,.707),1.38,39,'wine')
        flowerbox((1.105,-.241,3.426),1.281,81,'pine')
        sconce((-1.799,-.094,2.193),'iron','milk',.819)
        crest('Baker seal',(0,-.092,4.133),.362,'wine','brass')
        letter('Baker seal','B',(0,-.164,4.148),.341,'brie',face='serif')
      else:
        flowerbox((-.997,-.23,.715),1.133,46,'pine',('pink','cream','berry'))
        for j in range(3):
          importlib.import_module('paris').bouquet((-1.272+j*.466,-.315,.014),['satsuma','pinkish','ivory'][j],5+j,.858)
        letter('Goods in','FLEURS',(0,-.046,2.812),.187,'paper',face='serif',space=1.217)
    if key=='kerala':
      if east:
        for i in range(3):
          importlib.import_module('kerala').produce((.203+.629*i,-.271,.009),i+2,.704)
        window((.788,-.095,1.749),1.157,1.028,'ocean','porch',3,2)
        wire('Clothesline',[(-1.284,-.361,4.298),(-.36,-.408,4.144),(1.516,-.362,4.266)],.012,'walnut')
        for j in range(4):
          xx=-1.101+j*.404
          box('Sun-drying towel',(xx,-.409,3.9+.044*cos(j)),(.347,.057,.637),['jade','paper','carmine','duckegg'][j],.017)
          for s in [-1,1]:
            box('Pin',(xx+.108*s,-.434,4.205+.044*cos(j)),(.029,.041,.105),'cedar')
      else:
        for j in range(3):
          cyl('Milk churn',(.464+j*.408,-.286,.291),.162,.537,'silver',.021)
          cyl('Milk churn lid',(.464+j*.408,-.286,.557),.18,.061,'steel')
          wire('Handle',[(.361+j*.408,-.286,.568),(.464+j*.408,-.286,.674),(.567+j*.408,-.286,.568)],.016,'iron')
        sconce((.098,-.06,2.318),'clove','pearl',.803)
    if key=='amsterdam':
      flowerbox((0,-.223,3.137),1.764,20+east,accent,('red','lemon','ivory'))
      box('Canal-house eaves',(0,-.063,height),(width+.049,.195,.145),'cream')
      crest('Attic light',(0,-.059,height+.485),.324,'darkglass','cream')
      for a in [0,pi/2]:
        box('Mullion',(0,-.137,height+.482),(.573,.035,.028),'ivory',.005,(0,a,0))
      sconce((-.104,-.047,2.21),'black','pearl',.871)
      pot((-1.132,-.317,.014),.917,'pot',54+east,'satsuma' if east else 'red')
      for j in range(2):
        box('Brick red shutter',((j*2-1)*1.269,-.073,3.823),(.402,.072,1.243),'wine' if east else 'racing')
        for z in [3.437,4.23]:
          box('Strap',((j*2-1)*1.269,-.119,z),(.365,.053,.043),'iron')
    if key=='miami':
      for j in range(3):
        box('Deco fins',(0,-.138,2.491+j*.109),(width-.412,.361,.043),'ivory' if j==1 else 'turq',.011)
      if east:
        for j in range(3):
          importlib.import_module('miami').board((.48+.411*j,-.34,.017),['honey','cherry','mint'][j],'oat',(j-1)*.105,.81)
      else:
        pot((-.262,-.278,.013),1.075,'carmine',72,'sherbet')
        box('Storage',(-1.263,-.238,.294),(.943,.426,.551),'turq',.049)
        box('Storage lid',(-1.267,-.238,.59),(.994,.469,.083),'oat',.022)
        letter('Cold storage','ICE',(-1.267,-.465,.322),.225,'ivory',face='heavy')
    if key=='marrakech':
      kiln=importlib.import_module('marrakech')
      kiln.mosaic((0,-.022,2.798),width-.152,13)
      if east:
        for x in [-1.302,-.449,.436,1.221]:
          kiln.lantern((x,-.312,3.651),.661)
          rod('Bracket',(x,-.312,3.651),(x,.016,3.651),.019,'brass')
      else:
        kiln.rug((-.993,-.282,4.014),1.11,1.62,'spice','honey','ivory')
        kiln.rug((.391,-.282,4.104),1.282,1.417,'richTeal','ivory','saffron')
        rod('Rug rail',(-1.669,-.264,4.839),(1.269,-.264,4.839),.034,'walnut')
      for j in range(4):
        kiln.vase((-1.528+.451*j,-.291,.019),[.834,.604,.821,1.076][j],'pot' if j%2 else 'tile','ivory',j%3)
    if key=='mexico':
      if east:
        for j in range(3):
          x=-1.701+.527*j
          box('Soda crate',(x,-.268,.191),(.497,.438,.368),'carmine',.029)
          for k in range(3):
            turn('Bottle',(x-.143+.144*k,-.271,.274),[(0,.064),(.201,.064),(.271,.032),(.331,.032)],'greenpot',14)
        letter('Kitchen sign','COCINA',(0,-.056,2.841),.202,'spice',face='heavy',space=1.277)
      else:
        lp=importlib.import_module('mexico').record
        lp((1.641,-.062,3.608),.463,'honey')
        lp((-1.619,-.062,3.608),.481,'cherry')
        window((.719,0,1.692),1.362,1.112,'lemon','porch',2,2)
        flowerbox((.711,-.248,1.038),1.216,22,'skyBlue',('magenta','rose','hibiscus'))
