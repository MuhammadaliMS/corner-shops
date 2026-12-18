"""Painted miniature residents, a shop cat and a step-through delivery scooter."""
from kit import *

def scooter(p,yaw=0,paint='lemonPaint'):
  """Assemble a distinctly rounded post-war delivery bike facing local +X."""
  with group('Delivery scooter',p,yaw):
    for x in [-.612,.612]:
      with group('Spoked wheel',(x,0,.274)):
        ring('Tyre | sidewall',XYZ,.211,.064,'rubber','xz')
        cyl('Wheel | web',XYZ,.165,.087,'steel',.008,40,FRONT)
        for s in [-1,1]:
          ring('Wheel | white wall',(0,.051*s,0),.208,.012,'cream','xz')
          ring('Wheel | rim',(0,.058*s,0),.153,.014,'silver','xz')
          for j in range(10):
            a=j*pi/5
            rod('Wheel | spoke',(.027*cos(a),.057*s,.027*sin(a)),(.143*cos(a+.13),.057*s,
                .143*sin(a+.13)),.007,'nickel',8)
          cyl('Hubcap',(0,s*.072,0),.074,.06,'steel',.009,20,FRONT)
          cyl('Wheel | hex nut',(0,s*.105,0),.034,.025,'brass',.005,6,FRONT)
    for j in [-1,1]:
      rod('Suspension',(.628,.11*j,.279),(.483,j*.106,.783),.036,'silver',16)
      rod('Fork boots',(.573,j*.108,.448),(.463,j*.106,.836),.055,paint,20)
      rod('Trailing arm',(-.624,j*.11,.269),(-.26,j*.11,.373),.041,'steel',16)
    pts=[(.618-.305*cos(a*.133),.274+.301*sin(a*.133)) for a in range(3,22)]
    pts.extend([(.618-.276*cos(a*.133),.274+.271*sin(a*.133)) for a in reversed(range(3,22))])
    prism('Front mudguard',pts,-.131,.131,paint,'xz',.012)
    box('Footboard',(.062,0,.306),(.776,.42,.078),paint,.028)
    box('Anti-slip rubber',(.045,0,.352),(.536,.384,.029),'band',.01)
    for j in range(5):
      box('Tread strip',(.064,.069*(j-2),.37),(.424,.015,.016),'nickel',.004)
    ball('Rear engine housing',(-.505,0,.498),(.477,.249,.234),paint,n=40)
    ball('Engine cowl',(-.55,-.173,.482),(.363,.124,.172),paint,n=36)
    for j in range(4):
      box('Engine | intake',(-.68+j*.052,-.29,.48),(.022,.021,.137),'copper',.008,(0,.256,0))
    ball('Side | badge',(-.389,-.292,.527),(.079,.018,.039),'emerald',(0,-.104,0))
    ball('Running gear',(-.297,0,.557),(.223,.222,.236),paint,n=32)
    box('Saddle support',(-.423,0,.713),(.512,.352,.139),'porcelain',.055)
    slab('Saddle | piping',(-.423,0,.777),(.655,.426,.058),.151,'cream',.019)
    slab('Saddle | leather',(-.421,0,.816),(.668,.424,.117),.155,'chocolate',.041)
    for s in [-1,1]:
      wire('Luggage | rail',[(-.63,.154*s,.617),(-.841,.158*s,.792),
             (-1.027,.158*s,.792),(-1.049,.158*s,.657)],.017,'nickel')
    slab('Rear rack',(-.947,0,.782),(.375,.396,.051),.066,'steel',.012)
    slab('Delivery case',(-.964,0,.953),(.386,.443,.326),.069,'sea',.028)
    slab('Case | lid',(-.964,0,1.119),(.409,.462,.059),.062,'cream',.012)
    box('Case | catch',(-.957,-.233,1.045),(.067,.024,.076),'brass')
    cyl('Case | fruit',(-.964,-.23,.934),.071,.019,paint,.004,24,FRONT)
    ball('Case | leaf',(-.934,-.24,1.016),(.041,.009,.019),'celadon',(0,-.342,0))
    ball('Tail light',(-.966,0,.541),(.052,.122,.067),'red')
    rod('Exhaust',(-.923,-.188,.228),(-.334,-.194,.289),.055,'steel',20,.011)
    rod('Exhaust lip',(-.951,-.186,.223),(-.856,-.188,.235),.058,'silver',20,.007)
    # Curved one-piece enamel leg shield
    vv,ff=[],[]
    for i,(x,z,r) in enumerate([(.239,.311,.17),(.313,.389,.211),(.333,.543,.252),
        (.358,.718,.261),(.431,.834,.243),(.521,.933,.164),(.514,.971,.127)]):
      for j in range(17):
        a=(j-8)*pi/18
        vv.append((x+.129*cos(a),r*sin(a),z))
        if i and j:
          k=i*17+j
          ff.append((k-18,k-17,k,k-1))
    shield=mesh('Leg shield',vv,ff,'porcelain',smooth=True)
    shield.modifiers.new('Enamel thickness','SOLIDIFY').thickness=.028
    soften(shield,.009,2)
    for j in [0,16]:
      wire('Shield | trim',[vv[i*17+j] for i in range(7)],.013,'silver')
    ball('Horn cover',(.543,0,.74),(.126,.101,.249),paint,(0,.141,0))
    for z in [.724,.769,.814]:
      box('Horn | louvre',(.663,0,z),(.025,.118,.016),'walnut',.006)
    rod('Steering',(.537,0,.891),(.483,0,1.108),.077,paint,24)
    rod('Handlebar',(.483,-.336,1.101),(.483,.336,1.101),.027,'silver',20)
    ball('Headlamp | cowl',(.546,0,1.081),(.163,.179,.142),paint,n=32)
    cyl('Headlamp | rim',(.675,0,1.091),.127,.061,'silver',.009,40,RIGHT)
    ball('Headlamp | lens',(.706,0,1.091),(.044,.104,.104),'milk',n=24)
    for s in [-1,1]:
      rod('Handlebar | grip',(.485,.253*s,1.1),(.451,.406*s,1.1),.037,'rubber',16,.01)
      ball('Turn indicator',(.559,.196*s,1.051),(.041,.065,.042),'lightRed')
      wire('Mirror | stalk',[(.497,.217*s,1.113),(.493,.239*s,1.258),(.461,.304*s,1.315)],.012,'silver')
      ball('Wing mirror',(.454,.322*s,1.348),(.036,.078,.069),'nickel')
    rod('Kickstand',(-.19,-.023,.303),(-.209,-.253,.013),.019,'iron')
    box('Kickstand | foot',(-.209,-.253,.016),(.116,.061,.028),'rubber')

def loft(name,layers,mat,n=28):
  """Smooth ovals through a tailored figure. Layers hold z, radii and centre."""
  verts=[]
  for z,rx,ry,x,y in layers:
    verts.extend((x+rx*cos(i*TAU/n),y+ry*sin(i*TAU/n),z) for i in range(n))
  end=len(verts)
  faces=[(j+i,j+(i+1)%n,j+(i+1)%n+n,j+i+n) for j in range(0,end-n,n) for i in range(n)]
  faces += [tuple(reversed(range(n))),tuple(range(end-n,end))]
  return mesh(name,verts,faces,mat,smooth=True)

def limb(a,b,r1,r2,col):
  """Taper sleeves and trousers and round the stitched seams."""
  rod('Tailoring',a,b,r1,col,20,.009,r2)
  ball('Seam',b,r2,col,n=16)

def face(style,skin,hair):
  """Hand-painted figurine with sculpted hair, ears, nose and eyes."""
  ball('Head',(0,-.016,1.493),(.166,.16,.196),skin,n=32)
  for s in [-1,1]:
    ball('Ear',(s*.151,-.025,1.471),(.037,.033,.054),skin)
    ball('Eyes',(s*.061,-.167,1.489),(.011,.009,.016),'espresso')
    ball('Blush',(s*.091,-.146,1.448),(.021,.011,.011),'blush')
  ball('Nose',(0,-.174,1.451),(.019,.014,.016),skin)
  wire('Smile',[(-.021,-.16,1.41),(0,-.161,1.406),(.021,-.16,1.411)],.004,'cocoa')
  ball('Hair | crown',(0,.012,1.577),(.181,.171,.148),hair,n=32)
  ball('Hair | fringe',(-.077,-.133,1.59),(.11,.043,.063),hair,(0,-.451,0))
  ball('Hair | side',(.1,-.108,1.581),(.071,.049,.093),hair,(0,-.378,0))
  ball('Hair | nape',(0,.079,1.503),(.16,.099,.158),hair)
  if style=='coat':
    ball('Bob',(0,.069,1.463),(.197,.155,.206),hair)
    for s in [-1,1]:
      ball('Bob | curl',(s*.152,-.031,1.48),(.052,.107,.157),hair)
    ball('Pin',(.178,-.093,1.479),(.018,.044,.016),'honey')
    ball('Bun',(-.064,.156,1.663),(.111,.103,.111),hair)
  elif style=='bar':
    turn('Soda jerk | cap',(0,0,1.606),[(0,.186),(.058,.186),(.119,.155),(.135,.132)],'cream')
    cyl('Cap | stripe',(0,0,1.649),.187,.024,'red')
    ball('Cap | peak',(0,-.154,1.612),(.144,.101,.022),'cream')
  else:
    ball('Cotton cap',(0,.01,1.624),(.195,.195,.131),'red')
    ball('Cap peak',(0,-.176,1.616),(.156,.101,.026),'vermilion')
    ball('Cap button',(0,.008,1.752),.026,'honey')
    wire('Cap | seam',[(-.18,.012,1.637),(-.103,.008,1.732),(0,.008,1.754),(.103,.008,1.732),
                        (.18,.012,1.637)],.004,'ruby')

def figure(style,p,yaw,scale=1,shirt=None,tone='skin',hair='espresso'):
  """Build one posed miniature in the local frame with its feet on grade."""
  coat=style=='coat'
  seat=style=='seat'
  top='taxi' if coat else ('denim' if seat else 'ivory')
  pants='navy' if coat else ('cream' if seat else 'walnut')
  top=shirt or top
  skin=tone
  shift=-.156 if seat else 0
  with group({'coat':'Morning shopper','seat':'Customer','bar':'Shopkeeper'}[style],p,yaw,scale):
    for s in [-1,1]:
      if seat:
        a=(s*.101,0,.773)
        b=(s*.124,-.283,.719)
        end=(s*.146,-.166,.333)
      else:
        a=(s*.09,0,.802)
        b=(s*.103,s*.069 if coat else 0,.486)
        end=(s*.137,s*.148 if coat else s*.055,.136)
      x,y,z=end
      limb(a,b,.099,.086,pants)
      limb(b,end,.084,.063,pants)
      cyl('Socks',end,.06,.123,'milk' if coat else 'chalk')
      ball('Loafer',(x,y-.033,z-.061),(.076,.146,.062),'walnut' if coat else 'ink',n=20)
      slab('Sole',(x,y-.033,z-.11),(.159,.29,.043),.063,'cream',.009)
    with group('Torso',(0,0,shift)):
      loft('Jacket',[(.62 if coat else .851,.206,.139,0,0),(.688 if coat else .89,.215,.143,0,0),
          (.989,.176,.121,0,0),(1.224,.219,.137,0,-.007),(1.285,.194,.119,0,-.009),
          (1.339,.108,.079,0,-.01)],top)
      cyl('Neck',(0,-.017,1.343),.079,.17,skin)
      if coat:
        ball('Hood',(0,.089,1.239),(.198,.139,.127),'satsuma')
        ring('Woven scarf',(0,-.012,1.316),.102,.053,'ruby')
        for z in [.838,.961,1.092,1.212]:
          ball('Fastener',(0,-.142,z),.015,'walnut')
        wire('Satchel | strap',[(-.154,.078,1.301),(-.052,.147,1.127),(.113,.137,.964),
             (.211,.073,.849)],.02,'chocolate')
        slab('Satchel',(.221,.091,.81),(.143,.269,.253),.057,'walnut',.019,'yz')
        box('Satchel | flap',(.292,.091,.868),(.029,.264,.104),'wood')
        cyl('Fastener',(.309,.091,.849),.019,.011,'brass',.003,16,RIGHT)
      elif seat:
        box('Collar',(0,.089,1.271),(.237,.096,.078),'pool',.025)
        wire('Backpack | strap',[(-.179,.026,1.266),(-.143,.143,1.194),(-.087,.139,.969)],.023,'ink')
        wire('Backpack | strap',[(.179,.026,1.266),(.143,.143,1.194),(.087,.139,.969)],.023,'ink')
        slab('Backpack',(0,.152,1.062),(.299,.179,.371),.073,'teal',.032,'xz')
        slab('Pouch',(0,.248,1.008),(.239,.062,.158),.044,'sea',.014,'xz')
        box('Patch',(0,.283,1.031),(.09,.014,.038),'almond')
      else:
        box('Work apron',(0,-.129,1.022),(.264,.047,.416),'pine',.021)
        for s in [-1,1]:
          rod('Apron strap',(s*.131,-.134,1.213),(s*.149,-.039,1.31),.022,'pine')
        ball('Pocket',(0,-.163,1.107),(.052,.014,.049),'chalk')
      for s in [-1,1]:
        shoulder=(.18*s,-.012,1.224)
        if coat:
          elbow=(s*.229,-.006+s*.051,.991)
          hand=(s*.265,-.161+s*.135,.803)
        elif seat:
          elbow=(s*.252,-.125,1.022)
          hand=(s*.196,-.339,1.227)
        else:
          elbow=(s*.263,-.136,1.062)
          hand=(s*.166,-.346,1.192)
        ball('Shoulder',shoulder,.088,top)
        limb(shoulder,elbow,.09,.071,top)
        limb(elbow,hand,.073,.054,top)
        ball('Hand',Vector(hand)+Vector((0,-.03,-.036 if coat else .014)),(.052,.057,.064),skin)
      if coat:
        with group('Market basket',(-.281,-.324,.461)):
          wire('Handle',[(-.062,-.112,.095),(-.062,-.042,.306),(0,0,.327),(.059,.116,.096)],
              .013,'cedar')
          slab('Basket',XYZ,(.214,.339,.226),.042,'almond',.02)
          for z in [-.065,-.005,.06,.115]:
            slab('Basket | weave',(0,0,z),(.226,.354,.019),.051,'cedar',.005)
          ball('Produce',(0,.059,.14),.082,'red')
          ball('Produce',(.021,-.083,.157),.074,'lime')
      face(style,skin,hair)

def cat(p,yaw):
  """A little calico cat resting in a loaf pose."""
  with group('Doorstep cat',p,yaw):
    ball('Cat | body',(0,.107,.126),(.165,.287,.127),'cream',n=28)
    ball('Cat | spot',(.076,.137,.193),(.093,.137,.063),'satsuma',n=18)
    ball('Cat | face',(0,-.091,.213),(.159,.132,.134),'porcelain',n=24)
    for s in [-1,1]:
      turn('Cat | ear',(s*.094,-.085,.295),[(0,.063),(.122,.01)],'satsuma' if s<0 else 'coal',
          12,(0,s*.232,0))
      wire('Cat | eyes',[(s*.032,-.219,.226),(s*.059,-.219,.213),(s*.087,-.203,.224)],.007,'ink')
      ball('Cat | paw',(s*.064,-.152,.048),(.064,.091,.046),'porcelain')
    ball('Cat | nose',(0,-.231,.191),(.016,.014,.012),'gum')
    wire('Cat | tail',[(-.079,.274,.106),(-.194,.24,.051),(-.214,.124,.051),(-.172,-.009,.062)],
         .036,'satsuma')
