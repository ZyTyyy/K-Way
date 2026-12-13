"""Run with factory startup in background. No film assets, no saved preferences."""
from pathlib import Path
import bpy
import sys
import time
import json
import statistics
import math
import platform

root = Path(__file__).resolve().parents[1]
out = root / '15_CACHE' / 'bench'
out.mkdir(parents=True, exist_ok=True)
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
targets = args or ['CPU', 'CUDA', 'OPTIX']
if not set(targets).issubset({'CUDA','CPU','OPTIX'}):
    raise ValueError('CPU CUDA OPTIX only')
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.render.resolution_x = 640
sc.render.resolution_y = 360
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'OPEN_EXR'
sc.render.image_settings.color_depth = '16'
sc.render.image_settings.color_mode = 'RGBA'
sc.render.image_settings.exr_codec = 'ZIP'
sc.cycles.samples = 32
sc.cycles.seed = 1988
sc.cycles.use_denoising = False
sc.cycles.use_adaptive_sampling = False
sc.cycles.max_bounces = 6
sc.render.use_persistent_data = False
# Existing factory cube, point and camera. Neutral floor for indirect light.
cube = bpy.data.objects['Cube']
cube.rotation_euler.z = math.radians(13)
bevel = cube.modifiers.new('Edges', 'BEVEL')
bevel.width, bevel.segments = .09, 6
bpy.ops.mesh.primitive_plane_add(size=70, location=(0,0,-1.01))
prefs = bpy.context.preferences.addons['cycles'].preferences
for target in targets:
    sc.cycles.device = 'CPU' if target == 'CPU' else 'GPU'
    devices = [platform.processor()]
    if target != 'CPU':
        prefs.compute_device_type = target
        prefs.get_devices_for_type(target)
        devices = []
        for d in prefs.devices:
            d.use = d.type == target
            if d.use:
                devices.append(d.name)
        if not devices:
            raise RuntimeError('No device for ' + target)
    times = []
    dest = out / (target + '.exr')
    sc.render.filepath = str(dest)
    for i in range(4):
        t = time.perf_counter()
        if 'FINISHED' not in bpy.ops.render.render(write_still=True):
            raise RuntimeError('Render failed')
        times.append(round(time.perf_counter()-t,4))
    pic = bpy.data.images.load(str(dest),check_existing=False)
    if list(pic.size) != [640,360] or max(pic.pixels[::400]) < .02:
        raise RuntimeError('Unexpected dark or invalid EXR')
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_depth = '8'
    pic.save_render(str(dest.with_suffix('.png')), scene=sc)
    sc.render.image_settings.file_format = 'OPEN_EXR'
    sc.render.image_settings.color_depth = '16'
    bpy.data.images.remove(pic)
    data = dict(blender=bpy.app.version_string, build=bpy.app.build_hash.decode(),
                python=sys.version.split()[0], target=target, devices=devices,
                resolution=[640,360],samples=32, bounces=6, denoise=False,
                exr_bytes=dest.stat().st_size, first_s=times[0],
                next_s=times[1:],median_next_s=statistics.median(times[1:]))
    (out / (target+'.json')).write_text(json.dumps(data,indent=2),encoding='utf-8')
    print('KSL_RESULT', json.dumps(data))
