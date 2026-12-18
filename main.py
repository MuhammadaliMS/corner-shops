"""Build either a single shop or the whole collection in a fresh Blender process."""
import argparse
import importlib
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from details import *

# key, export stem, city, shop name, shot bearing, elevation
SHOPS=[
  ('paris','01-Paris','Paris','Bakery and florist',24,21),
  ('kerala','02-Kerala','Kerala','Tea stall and fruit market',25,21),
  ('miami','03-Miami','Miami','Ice cream and surfboards',23,21),
  ('amsterdam','04-Amsterdam','Amsterdam','Books and cheese',24,22),
  ('marrakech','05-Marrakech','Marrakech','Pottery and spices',25,22),
  ('mexico','06-Mexico-City','Mexico City','Records and tacos',23,21),
]
ORDER=['paris','amsterdam','mexico','kerala','miami','marrakech']

def bounds(collection,a,e):
  """Measure projected geometry before the collection is placed on the floor."""
  right=Vector((cos(a),sin(a),0))
  up=Vector((-sin(a)*sin(e),cos(a)*sin(e),cos(e)))
  x0=z0=1000
  x1=z1=-1000
  for obj in collection.all_objects:
    if obj.type not in ('MESH','CURVE'):
      continue
    for corner in obj.bound_box:
      point=obj.matrix_world @ Vector(corner)
      x,z=right.dot(point),up.dot(point)
      x0,x1=min(x0,x),max(x1,x)
      z0,z1=min(z0,z),max(z1,z)
  if not x1>x0 or not z1>z0:
    raise ValueError('No visible geometry in '+collection.name)
  return x0,x1,z0,z1

def configure(width,height,samples):
  """Configure a soft warm daylight studio and a neutral fill."""
  S.render.engine='CYCLES'
  S.render.resolution_x=width
  S.render.resolution_y=height
  S.render.resolution_percentage=100
  S.render.image_settings.file_format='PNG'
  S.render.image_settings.color_mode='RGB'
  S.render.image_settings.color_depth='8'
  S.render.film_transparent=False
  S.render.use_persistent_data=False
  S.cycles.samples=samples
  S.cycles.use_denoising=True
  S.cycles.max_bounces=6
  S.cycles.diffuse_bounces=3
  S.cycles.glossy_bounces=3
  S.cycles.sample_clamp_indirect=5
  S.cycles.adaptive_threshold=.018
  S.view_settings.view_transform='AgX'
  S.view_settings.look='AgX - Medium High Contrast'
  S.view_settings.exposure=-.34
  if S.world is None:
    S.world=bpy.data.worlds.new('Morning sky')
  S.world.use_nodes=True
  bg=S.world.node_tree.nodes.get('Background')
  bg.inputs['Color'].default_value=swatch('dce6ff')
  bg.inputs['Strength'].default_value=.72

def view(camera_obj,focus):
  """Open on the composed camera with the palette visible in Solid mode."""
  S.camera=camera_obj
  for screen in bpy.data.screens:
    for area in screen.areas:
      if area.type!='VIEW_3D':
        continue
      sp=area.spaces.active
      sp.overlay.show_overlays=False
      sp.shading.type='SOLID'
      sp.shading.color_type='MATERIAL'
      sp.shading.light='STUDIO'
      sp.shading.show_cavity=True
      sp.shading.cavity_type='WORLD'
      sp.shading.show_specular_highlight=True
      sp.camera=camera_obj
      sp.region_3d.view_location=focus
      sp.region_3d.view_rotation=camera_obj.rotation_euler.to_quaternion()
      sp.region_3d.view_distance=camera_obj.data.ortho_scale*.91
      sp.region_3d.view_perspective='CAMERA'
      sp.region_3d.view_camera_zoom=7 if S.render.resolution_x!=S.render.resolution_y else 12
  camera_obj.data.passepartout_alpha=1.0

def gpu():
  """Use Metal when present, always retain a CPU fallback."""
  prefs=C.preferences.addons['cycles'].preferences
  try:
    prefs.compute_device_type='METAL'
    prefs.get_devices()
    if any(d.type=='METAL' for d in prefs.devices):
      for d in prefs.devices:
        d.use=d.type=='METAL'
      S.cycles.device='GPU'
  except (TypeError,RuntimeError):
    S.cycles.device='CPU'
  print('Rendering on',S.cycles.device,flush=True)

def build(piece,proof=False,reverse=False,save_only=False):
  """Assemble shops as movable collection assets with independent model coordinates."""
  is_set=piece=='all'
  spec=[entry for entry in SHOPS if is_set or entry[0]==piece]
  if not spec:
    raise ValueError('Unknown shop '+piece)
  reset()
  finishes()
  for folder in ['shops','renders','work']:
    (ROOT/folder).mkdir(exist_ok=True)
  stem='Corner-Shops' if is_set else spec[0][1]
  file=ROOT/'Corner Shops.blend' if is_set else ROOT/'shops'/(stem+'.blend')
  target=ROOT/'renders'/(stem+'.png')
  if proof or reverse:
    target=ROOT/'work'/(piece+('-back' if reverse else '')+'.png')
  if is_set and reverse and not proof:
    target=ROOT/'renders'/'Courtyards.png'
  az,el=(23,21) if is_set else spec[0][-2:]
  if reverse:
    az+=176
  a,e=radians(az),radians(el)
  right=Vector((cos(a),sin(a),0))
  back=Vector((-sin(a),cos(a),0))
  shops={}
  for key,slug,city,style,_,_ in spec:
    label=slug[:2]+' • '+city+' | '+style
    with group(label) as root:
      importlib.import_module('blocks').make(key,style)
      root['City or region']=city
      root['Business']=style
      root['Move this parent']='All architecture, stock and paving move with this object.'
      root.empty_display_size=.88
    shops[key]=(root,bpy.data.collections[label],slug,city,style)
  bake_type()
  C.view_layer.update()
  extents={key:bounds(entry[1],a,e) for key,entry in shops.items()}
  print('Bounds', {k:[round(t,3) for t in v] for k,v in extents.items()},flush=True)
  if is_set:
    width=4800
    dx=max(x1-x0 for x0,x1,_,_ in extents.values())+.58
    rows=[max(extents[k][3]-extents[k][2] for k in ORDER[i:i+3]) for i in (0,3)]
    gap=.46
    span=3*dx+.65
    height=2*round((sum(rows)+gap+1.1)*width/span/2)
    center=Vector((0,0,3))
  else:
    width,height=2400,1920
    x0,x1,z0,z1=extents[piece]
    span=max(x1-x0,(z1-z0)*width/height)*1.069
    center=(x0+x1)*.5*right+Vector((0,0,(z0+z1)*.5/cos(e)))
  for key,(root,col,slug,city,style) in shops.items():
    if is_set:
      row,column=divmod(ORDER.index(key),3)
      x0,x1,z0,z1=extents[key]
      x=(column-1)*dx-(x1+x0)*.5
      baseline=-(sum(rows)+gap)*.5+(rows[1]+gap if row==0 else 0)
      v=baseline+(rows[row]-(z1-z0))*.32
      root.location=x*right+((3*cos(e)+v-z0)/sin(e))*back
    col.instance_offset=root.location+Vector((0,0,-.3055))
    col.asset_mark()
    col.asset_data.description=style+' inspired by '+city+'. Self-contained miniature with pavement and merchandise.'
    for tag in ['Storefront',city,style,'Miniature']:
      col.asset_data.tags.new(tag)
    preview=ROOT/'renders'/(slug+'.png')
    if preview.exists() and not proof and not reverse and (is_set or save_only):
      with C.temp_override(id=col):
        bpy.ops.ed.lib_id_load_custom_preview(filepath=str(preview))
  configure(width,height,64 if is_set else 80)
  with group('Studio | camera and lighting'):
    box('Studio floor',(0,0,-.416),(178,178,.22),'whiteRoom',0)
    k=2.7 if is_set else 1
    light('Sun | warm',(-10,-7,15),'fff2dd',5.05,.126,XYZ,'SUN')
    for name,p,col,power,size in [
      ('Key',(-5,-6,10),'ffeddb',875,7),('Fill',(5,-2,9),'d3e7ff',624,8),
      ('Rim',(2,6,10),'fff0dc',920,6)]:
      light(name,Vector(p)*k,col,power*k*k,size*k,XYZ)
    hero=camera('Shopfront | orthographic',center,az,el,span)
    if not is_set:
      rear=az+176
      angle=radians(rear)
      side=Vector((cos(angle),sin(angle),0))
      x0,x1,z0,z1=bounds(next(iter(shops.values()))[1],angle,e)
      aim=(x0+x1)*.5*side+Vector((0,0,(z0+z1)*.5/cos(e)))
      camera('Courtyard | orthographic',aim,rear,el,max(x1-x0,(z1-z0)*width/height)*1.073)
  view(hero,center)
  bpy.data.orphans_purge(do_recursive=True)
  C.view_layer.update()
  S['Shop count']=2*len(shops)
  S['Street count']=len(shops)
  S.render.filepath=('//renders/' if is_set else '//../renders/')+stem+'.png'
  relative_path=S.render.filepath
  if not save_only:
    gpu()
    if proof or (reverse and not is_set):
      S.cycles.samples=8
      S.render.resolution_percentage=36 if is_set else 46
    S.render.filepath=str(target)
    bpy.ops.render.render(write_still=True)
  if not (proof or reverse):
    if not is_set and not save_only:
      with C.temp_override(id=next(iter(shops.values()))[1]):
        bpy.ops.ed.lib_id_load_custom_preview(filepath=str(target))
    S.cycles.device='CPU'
    S.render.filepath=relative_path
    C.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True,relative_remap=False)
  print('Finished',stem,len(bpy.data.objects),'objects',flush=True)

if __name__=='__main__':
  parser=argparse.ArgumentParser()
  parser.add_argument('piece',choices=['all']+[s[0] for s in SHOPS])
  parser.add_argument('--proof',action='store_true')
  parser.add_argument('--reverse',action='store_true')
  parser.add_argument('--save-only',action='store_true')
  args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
  build(args.piece,args.proof,args.reverse,args.save_only)
