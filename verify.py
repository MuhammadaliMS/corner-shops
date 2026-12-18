"""Run in a factory-startup Blender process. All checks are read-only on disk."""
from pathlib import Path
from math import isfinite
import os
from unittest.mock import patch
import struct
import sys
import unittest
import bpy
from mathutils import Vector

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from main import SHOPS,build,bounds
from kit import swatch,rod,group,stack,paint,letter,fonts,bake_type
from blocks import OFFSETS

def png_size(p):
  """Validate PNG header, image dimensions and complete closing chunk."""
  with p.open('rb') as f:
    header=f.read(24)
    f.seek(-12,2)
    tail=f.read()
  if header[:8]!=b'\x89PNG\r\n\x1a\n' or header[12:16]!=b'IHDR' or tail[4:8]!=b'IEND':
    raise ValueError('Incomplete PNG '+p.name)
  return struct.unpack('>II',header[16:])

class TestKit(unittest.TestCase):
  """Validate invalid input handling, grouping and color conversion."""
  def test_paint(self):
    self.assertEqual(swatch('ffffff'),(1.,1.,1.,1.))
    self.assertEqual(swatch('#000000'),(0.,0.,0.,1.))
    self.assertTrue(.21<swatch('808080')[0]<.22)
    for bad in ['zzz','notrgb','00112233']:
      with self.assertRaises(ValueError):
        swatch(bad)

  def test_invalid_shape(self):
    with self.assertRaises(ValueError):
      rod('Zero',(0,0,0),(0,0,0),.03,'iron')
    with self.assertRaises(ValueError):
      bounds(bpy.data.collections.new('Empty test collection'),0,.25)

  def test_group_restores_stack(self):
    with self.assertRaises(RuntimeError):
      with group('Scratch') as anchor:
        with group('Scratch child') as child:
          self.assertEqual(child.parent,anchor)
          raise RuntimeError('exercise cleanup')
    self.assertFalse(stack)

  def test_config(self):
    self.assertEqual(set(OFFSETS),{s[0] for s in SHOPS})
    with self.assertRaises(ValueError):
      build('invalid location',proof=True)
    with self.assertRaises(ValueError):
      png_size(ROOT/'main.py')

  def test_no_system_fonts(self):
    with patch.dict(os.environ,{'CORNER_SHOPS_FONT_DIR':str(ROOT/'no-fonts-for-this-test')}):
      paint('TestInk','1f3333')
      with group('Signs'):
        ob=letter('Test shop','ÉPICES',(0,0,0),.33,'TestInk',face='serif',width=2)
        self.assertTrue(ob.data.font)
        self.assertIsNone(fonts['serif'])
      bake_type()
      self.assertGreater(len(bpy.data.objects['Test shop'].data.polygons),0)
      self.assertEqual(bpy.data.objects['Test shop']['Inscription'],'ÉPICES')

class TestDelivery(unittest.TestCase):
  """Reopen each saved file and check native object structure and coverage."""
  def check_file(self,path,expected):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    scene=bpy.context.scene
    self.assertEqual(scene['Street count'],len(expected))
    self.assertEqual(scene['Shop count'],len(expected)*2)
    self.assertFalse(list(bpy.data.libraries))
    self.assertFalse([f.name for f in bpy.data.fonts if f.filepath and f.users])
    self.assertFalse([im.name for im in bpy.data.images if im.source=='FILE' and im.users and not im.packed_file])
    self.assertTrue(scene.camera and scene.camera.data.type=='ORTHO')
    self.assertTrue(scene.camera.name.startswith('Shopfront'))
    self.assertEqual(scene.render.fps,60)
    self.assertEqual(scene.render.fps_base,1)
    self.assertEqual(scene.render.resolution_percentage,100)
    self.assertEqual(scene.render.engine,'CYCLES')
    self.assertTrue(scene.render.filepath.startswith('//'))
    target=Path(bpy.path.abspath(scene.render.filepath)).resolve()
    self.assertTrue(target.is_file(),str(target))
    self.assertEqual(png_size(target),(scene.render.resolution_x,scene.render.resolution_y))
    cameras=[o for o in scene.objects if o.type=='CAMERA']
    self.assertEqual(len(cameras),2 if len(expected)==1 else 1)
    cols=[col for col in bpy.data.collections if col.asset_data is not None]
    self.assertEqual(len(cols),len(expected))
    seen=set()
    projected={cam:[] for cam in cameras}
    for key,slug,city,style,_,_ in expected:
      col=next(c for c in cols if c.name.startswith(slug[:2]+' • '))
      self.assertTrue(col.preview and col.preview.image_size[0]>0,'No preview on '+city)
      root=next(o for o in col.objects if o.get('Business'))
      self.assertEqual(root['City or region'],city)
      self.assertEqual(root['Business'],style)
      self.assertLess((col.instance_offset-root.location-Vector((0,0,-.3055))).length,.0001)
      members=list(col.all_objects)
      storefronts=sorted([o for o in members if 'Storefront' in o],key=lambda o:o.location.x)
      self.assertEqual([o.get('Storefront') for o in storefronts], [s.title() for s in style.split(' and ')])
      for i,anchor in enumerate(storefronts):
        self.assertEqual(anchor.parent,root)
        self.assertAlmostEqual(anchor.location.x,OFFSETS[key][i],places=4)
        self.assertGreater(len(anchor.children_recursive),50)
      self.assertGreater(len(members),900)
      self.assertGreaterEqual(sum('Inscription' in o for o in members),2)
      self.assertTrue(any(o.name.startswith('Shared street base') for o in members))
      self.assertFalse(any(o.type in ('LIGHT','CAMERA','FONT') for o in members))
      self.assertFalse(seen.intersection(members))
      seen.update(members)
      for ob in members:
        top=ob
        while top.parent:
          top=top.parent
        if top!=root:
          self.fail('Detached object '+ob.name)
        if ob.type=='MESH' and (not ob.data.polygons or not len(ob.data.materials)):
          self.fail('Unfinished mesh '+ob.name)
        if not all(isfinite(v) for row in ob.matrix_world for v in row):
          self.fail('Invalid transform '+ob.name)
      for cam in cameras:
        inv=cam.matrix_world.inverted()
        frame=cam.data.view_frame(scene=scene)
        half_x=max(v.x for v in frame)
        half_y=max(v.y for v in frame)
        points=[inv @ (o.matrix_world @ Vector(corner)) for o in members if o.type in {'MESH','CURVE'} for corner in o.bound_box]
        rect=(min(v.x for v in points),max(v.x for v in points),min(v.y for v in points),max(v.y for v in points))
        self.assertTrue(-half_x<rect[0]<rect[1]<half_x and -half_y<rect[2]<rect[3]<half_y,(city,cam.name,rect,half_x,half_y))
        self.assertTrue(all(cam.data.clip_start<-v.z<cam.data.clip_end for v in points))
        for a,b,c,d in projected[cam]:
          self.assertTrue(rect[1]<a or rect[0]>b or rect[3]<c or rect[2]>d,'Projected assets overlap at '+city)
        projected[cam].append(rect)
    print('PASS',path.name,len(seen),'model objects',len(cols)*2,'shops',png_size(target),flush=True)

  def test_delivery(self):
    selected=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    for spec in SHOPS:
      if not selected or spec[0] in selected:
        with self.subTest(city=spec[2]):
          self.check_file(ROOT/'shops'/(spec[1]+'.blend'),[spec])
    if not selected or 'all' in selected:
      self.check_file(ROOT/'Corner Shops.blend',SHOPS)
      self.assertEqual(png_size(ROOT/'renders'/'Courtyards.png')[0],4800)

if __name__=='__main__':
  tests=unittest.TestSuite()
  for suite in [TestKit,TestDelivery]:
    tests.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(suite))
  result=unittest.TextTestRunner(verbosity=2).run(tests)
  if not result.wasSuccessful():
    raise RuntimeError('Delivery validation failed')
