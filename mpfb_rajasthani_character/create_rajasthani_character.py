# Blender 4.2+ / MPFB2
# Creates a Rajasthani village character with MPFB2's Mixamo rig.
import bpy, sys, importlib, os
from mathutils import Vector

OUT = os.path.abspath("output")
os.makedirs(OUT, exist_ok=True)

def dynamic_import(package_suffix, symbol):
    for module_name in list(sys.modules.keys()):
        if module_name.endswith(package_suffix):
            module = importlib.import_module(module_name)
            if hasattr(module, symbol):
                return getattr(module, symbol)
    raise RuntimeError("MPFB2 module not found. Install and enable MPFB2 first.")

HumanService = dynamic_import("mpfb.services.humanservice", "HumanService")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

body = HumanService.create_human()
body.name = "Rajasthani_Villager_Body"
rig = HumanService.add_builtin_rig(body, "mixamo")
rig.name = "Rajasthani_Mixamo_Rig"

def mat(name, color, roughness=0.78):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1)
        bsdf.inputs["Roughness"].default_value = roughness
    return m

skin = mat("Warm_Sun_Browned_Skin", (0.36, 0.17, 0.09))
cloth = mat("Ivory_Cotton_Kurta", (0.78, 0.72, 0.58))
dhoti_mat = mat("White_Dhoti_Cotton", (0.88, 0.86, 0.78))
turban_mat = mat("Rajasthani_Safa_Saffron_Red", (0.58, 0.075, 0.035))
trim_mat = mat("Safa_Gold_Trim", (0.78, 0.42, 0.08))
moustache_mat = mat("Black_Moustache", (0.035, 0.018, 0.012))
sandal_mat = mat("Leather_Sandals", (0.12, 0.055, 0.025))

if body.data.materials:
    body.data.materials[0] = skin
else:
    body.data.materials.append(skin)

def uv(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    return obj

parts = [
    uv("Kurta_Torso", (0, 0, 1.18), (0.34, 0.22, 0.52), cloth),
    uv("Kurta_Hem", (0, 0, 0.78), (0.37, 0.235, 0.12), cloth),
    uv("Kurta_Sleeve_L", (-0.39, 0, 1.36), (0.13, 0.14, 0.38), cloth),
    uv("Kurta_Sleeve_R", (0.39, 0, 1.36), (0.13, 0.14, 0.38), cloth),
    uv("Dhoti_Left", (-0.13, 0.015, 0.40), (0.17, 0.19, 0.42), dhoti_mat),
    uv("Dhoti_Right", (0.13, 0.015, 0.40), (0.17, 0.19, 0.42), dhoti_mat),
    uv("Dhoti_Waist_Fold", (0, 0, 0.73), (0.31, 0.21, 0.13), dhoti_mat),
    uv("Safa_Base", (0, 0, 1.78), (0.23, 0.22, 0.17), turban_mat),
    uv("Safa_Wrap", (0, -0.015, 1.83), (0.245, 0.225, 0.10), turban_mat),
    uv("Safa_Top_Fold", (0.02, 0.015, 1.91), (0.15, 0.15, 0.07), trim_mat),
    uv("Moustache_Left", (-0.065, -0.185, 1.58), (0.09, 0.035, 0.035), moustache_mat),
    uv("Moustache_Right", (0.065, -0.185, 1.58), (0.09, 0.035, 0.035), moustache_mat),
    uv("Sandal_Left", (-0.13, -0.035, 0.035), (0.13, 0.23, 0.045), sandal_mat),
    uv("Sandal_Right", (0.13, -0.035, 0.035), (0.13, 0.23, 0.045), sandal_mat),
]

for obj in parts:
    bpy.ops.object.select_all(action="DESELECT")
    rig.select_set(True)
    obj.select_set(True)
    bpy.context.view_layer.objects.active = rig
    try:
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    except Exception as exc:
        print("Auto-weight warning:", obj.name, exc)
        obj.parent = rig

world = bpy.context.scene.world
if world:
    world.color = (0.16, 0.16, 0.16)

bpy.ops.object.light_add(type="AREA", location=(3, -4, 4))
key = bpy.context.object
key.name = "Studio_Key"
key.data.energy = 650
key.data.shape = "DISK"
key.data.size = 4

bpy.ops.object.camera_add(location=(3.2, -6.5, 2.4))
cam = bpy.context.object
cam.name = "Character_Camera"
cam.rotation_euler = (Vector((0, 0, 0.95)) - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 55

scene = bpy.context.scene
scene.camera = cam
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 900
scene.render.resolution_y = 1200
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(OUT, "rajasthani_character_preview.png")

blend_path = os.path.join(OUT, "rajasthani_villager_mixamo.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)

bpy.ops.object.select_all(action="DESELECT")
for obj in [body, rig] + parts:
    if obj and obj.name in bpy.data.objects:
        obj.select_set(True)
bpy.context.view_layer.objects.active = rig
fbx_path = os.path.join(OUT, "rajasthani_villager_mixamo.fbx")
bpy.ops.export_scene.fbx(filepath=fbx_path, use_selection=True, add_leaf_bones=False, bake_anim=False)
bpy.ops.render.render(write_still=True)
print("OUTPUT:", blend_path, fbx_path, scene.render.filepath)
