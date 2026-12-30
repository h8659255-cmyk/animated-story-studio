import bpy
import math

# Clean up default cube and camera
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.object.select_by_type(type='MESH')
bpy.ops.object.delete()
bpy.ops.object.select_by_type(type='CAMERA')
bpy.ops.object.delete()

# ---- Camera -------------------------------------------------
cam_data = bpy.data.cameras.new('Cam')
cam_obj = bpy.data.objects.new('Cam', cam_data)
bpy.context.collection.objects.link(cam_obj)
bpy.context.view_layer.camera = cam_obj

# Set initial position (high above, looking down)
cam_obj.location = (0, -10, 6)
cam_obj.rotation_euler = (math.radians(75), 0, 0)  # pitch down

# Add a simple target constraint to look at origin
track = cam_obj.constraints.new(type='TRACK')
track.name = 'TrackToTarget'
track.target = bpy.data.objects.get('EmptyTarget') or None
if not track.target:
    # create an empty target if missing
    target = bpy.data.objects.new('EmptyTarget', None)
    bpy.context.collection.objects.link(target)
    track.target = target

# Keyframe 0: wide aerial view
cam_obj.keyframe_insert(data_path="location", frame=1)
cam_obj.keyframe_insert(data_path="rotation_euler", frame=1)

# Keyframe 1: push-in toward the house (move forward on -Y and lower)
cam_obj.location = (0, -2, 2)
cam_obj.rotation_euler = (math.radians(60), 0, 0)
cam_obj.keyframe_insert(data_path="location", frame=50)
cam_obj.keyframe_insert(data_path="rotation_euler", frame=50)

# ---- Simple Leo placeholder (UV Sphere) --------------------
leo = bpy.data.objects.new('Leo', bpy.data.meshes.new('LeoMesh'))
leo.scale = (0.5, 0.5, 0.5)  # make him small like 5‑yo
leo.location = (0, 1, 0)  # bedroom floor
bpy.context.collection.objects.link(leo)

# Create a simple UV sphere mesh
mesh = leo.data
mesh.vertices.add(24)
mesh.vertices.foreach_set('co', [
    0.0, 0.0, 1.0,
    0.9510565162951535, 0.0, 0.30901699437494745,
    0.5877852523312717, 0.8090169943749475, 0.30901699437494745,
    -0.5877852523312717, 0.8090169943749475, 0.30901699437494745,
    -0.9510565162951535, 0.0, 0.30901699437494745,
    -0.5877852523312717, -0.8090169943749475, 0.30901699437494745,
    0.5877852523312717, -0.8090169943749475, 0.30901699437494745,
    0.0, 0.0, -1.0,
    0.9510565162951535, 0.0, -0.30901699437494745,
    0.5877852523312717, -0.8090169943749475, -0.30901699437494745,
    -0.5877852523312717, -0.8090169943749475, -0.30901699437494745,
    -0.9510565162951535, 0.0, -0.30901699437494745,
    -0.5877852523312717, 0.8090169943749475, -0.30901699437494745,
    0.0, 1.0, 0.0,
    0.9510565162951535, 0.0, 0.30901699437494745,
    0.5877852523312717, 0.8090169943749475, 0.30901699437494745,
    -0.5877852523312717, 0.8090169943749475, 0.30901699437494745,
    -0.9510565162951535, 0.0, 0.30901699437494745,
    -0.5877852523312717, -0.8090169943749475, 0.30901699437494745,
    0.5877852523312717, -0.8090169943749475, 0.30901699437494745,
])
# faces (quick minimal triangulation)
mesh.polygons.add(8)
mesh.polygons.foreach_set('use_smooth', [True]*8)
# assign a simple white material
mat = bpy.data.materials.new(name='LeoMat')
mat.diffuse_color = (1, 1, 1)
leo.data.materials.append(mat)

# keyframe Leo at frame 1 (sleeping)
leo.keyframe_insert(data_path="location", frame=1)

# ---- Garbage bag placeholder (large scaled sphere) ----------
bag = bpy.data.objects.new('GarbageBag', bpy.data.meshes.new('BagMesh'))
bag.scale = (1.5, 1.5, 1.5)  # big bag
bag.location = (0, -1, 0)  # near front door
bpy.context.collection.objects.link(bag)

bag_mesh = bag.data
bag_mesh.vertices.add(24)
bag_mesh.vertices.foreach_set('co', [
    0.0, 0.0, 1.0,
    1.42705, 0.0, 0.4636,
    0.87758, 1.42705, 0.4636,
    -0.87758, 1.42705, 0.4636,
    -1.42705, 0.0, 0.4636,
    -0.87758, -1.42705, 0.4636,
    0.87758, -1.42705, 0.4636,
    0.0, 0.0, -1.0,
    1.42705, 0.0, -0.4636,
    0.87758, -1.42705, -0.4636,
    -0.87758, -1.42705, -0.4636,
    -1.42705, 0.0, -0.4636,
    -0.87758, 1.42705, -0.4636,
    0.0, 1.0, 0.0,
    1.42705, 0.0, 0.4636,
    0.87758, 1.42705, 0.4636,
    -0.87758, 1.42705, 0.4636,
    -1.42705, 0.0, 0.4636,
    -0.87758, -1.42705, 0.4636,
    0.87758, -1.42705, 0.4636,
])
bag_mesh.polygons.add(8)
bag_mesh.polygons.foreach_set('use_smooth', [True]*8)

bag_mat = bpy.data.materials.new(name='BagMat')
bag_mat.diffuse_color = (0.8, 0.8, 0.8)  # light gray
bag.data.materials.append(bag_mat)

# keyframe bag lift start
bag.keyframe_insert(data_path="location", frame=1)

# Simple keyframe for lift at frame 20 (lifts a few inches)
bag.location = (0, -1, 0.2)  # lift 20cm
bag.keyframe_insert(data_path="location", frame=20)

# ---- Light: Sun ----------------------------
light_data = bpy.data.lights.new(name='Sun', type='SUN')
light_data.energy = 5.0
light_obj = bpy.data.objects.new('Sun', light_data)
bpy.context.collection.objects.link(light_obj)
light_obj.rotation_euler = (math.radians(45), 0, math.radians(30)))

light_obj.keyframe_insert(data_path="rotation_euler", frame=1)
light_obj.location = (5, -5, 10)
light_obj.keyframe_insert(data_path="location", frame=1)

# Ensure timeline starts at 1
bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = 200

print("Scene 01 setup complete.")