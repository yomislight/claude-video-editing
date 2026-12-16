"""Run with Blender 5.2 on train-A.blend. Writes a NEW practice project."""
import bpy
from pathlib import Path
scene = bpy.context.scene
folder = Path(bpy.data.filepath).parent
dest = folder / 'train-practice.blend'
if Path(bpy.data.filepath).name != "train-A.blend" or dest.exists():
    raise RuntimeError("Open train-A.blend and choose an unused output name before running.")
cars = [bpy.data.objects[f"E235 | {n:02d}"] for n in range(1,12)]
frames = round(2 * scene.render.fps / scene.render.fps_base)
for car in cars:
    anim = car.animation_data
    for layer in anim.action.layers:
        for strip in layer.strips:
            bag = strip.channelbag(anim.action_slot)
            if not bag:
                continue
            for curve in bag.fcurves:
                for point in curve.keyframe_points:
                    point.co.x += frames
                    point.handle_left.x += frames
                    point.handle_right.x += frames
                curve.update()
scene.timeline_markers['Full stop'].frame += frames
scene['train_delay_frames'] = frames
scene.frame_set(175)
scene.render.filepath='//frames/practice/'
bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True)
