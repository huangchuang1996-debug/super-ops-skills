#!/usr/bin/env python3
"""Blender director stage for motion-v1 (run inside Blender).

Builds an editable, real-proportion 3D block previs for any number of
roles and any frame range / fps. Camera is parameterised, never baked
to one project. Missing joints stay missing (segments hide); hand, foot
and nose blocks are labelled ESTIMATE because motion-v1 source data may
only carry wrist/ankle/head joints.

Example:
  blender -b --python blender_director.py -- \
    --motion in.json --blend out.blend --render-dir frames \
    --render-sequence --key-frames 162,200,264,286 \
    --alternate-views front,side --width 640 --height 360
"""
import argparse
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Quaternion, Vector

# Canonical joint aliases -> motion-v1 names. Original data is untouched;
# aliases only help the preview find equivalent joints.
ALIASES = {
    "head": ("head", "neck_head", "skull"),
    "chest": ("chest", "spine_chest", "upper_spine", "thorax"),
    "waist": ("waist", "pelvis", "hips", "hip_center", "root"),
    "sh_l": ("sh_l", "shoulder_l", "left_shoulder", "shoulder_left"),
    "sh_r": ("sh_r", "shoulder_r", "right_shoulder", "shoulder_right"),
    "el_l": ("el_l", "elbow_l", "left_elbow", "elbow_left"),
    "el_r": ("el_r", "elbow_r", "right_elbow", "elbow_right"),
    "wr_l": ("wr_l", "wrist_l", "left_wrist", "wrist_left"),
    "wr_r": ("wr_r", "wrist_r", "right_wrist", "wrist_right"),
    "hip_l": ("hip_l", "left_hip", "hip_left"),
    "hip_r": ("hip_r", "right_hip", "hip_right"),
    "kn_l": ("kn_l", "knee_l", "left_knee", "knee_left"),
    "kn_r": ("kn_r", "knee_r", "right_knee", "knee_right"),
    "an_l": ("an_l", "ankle_l", "left_ankle", "ankle_left"),
    "an_r": ("an_r", "ankle_r", "right_ankle", "ankle_right"),
    "hand_l": ("hand_l", "left_hand", "hand_left"),
    "hand_r": ("hand_r", "right_hand", "hand_right"),
    "toe_l": ("toe_l", "left_toe", "toe_left", "foot_l"),
    "toe_r": ("toe_r", "right_toe", "toe_right", "foot_r"),
    "chest_marker": ("chest_marker", "front_marker"),
    "back_marker": ("back_marker", "rear_marker"),
}

# (joint_a, joint_b, radius_m) — adult proportions, not stick figures.
SEGMENTS = [
    ("waist", "chest", 0.105),
    ("chest", "head", 0.055),
    ("sh_l", "el_l", 0.052), ("el_l", "wr_l", 0.043),
    ("sh_r", "el_r", 0.052), ("el_r", "wr_r", 0.043),
    ("hip_l", "kn_l", 0.086), ("kn_l", "an_l", 0.060),
    ("hip_r", "kn_r", 0.086), ("kn_r", "an_r", 0.060),
    ("sh_l", "sh_r", 0.070), ("hip_l", "hip_r", 0.085),
    ("chest", "sh_l", 0.065), ("chest", "sh_r", 0.065),
    ("waist", "hip_l", 0.080), ("waist", "hip_r", 0.080),
]

PALETTE = [
    (0.92, 0.88, 0.80), (0.55, 0.72, 0.95), (0.95, 0.62, 0.45),
    (0.55, 0.85, 0.62), (0.85, 0.65, 0.95), (0.95, 0.85, 0.45),
]


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--motion", required=True)
    ap.add_argument("--blend", required=True)
    ap.add_argument("--render-dir", default="")
    ap.add_argument("--report", default="")
    ap.add_argument("--width", type=int, default=640)
    ap.add_argument("--height", type=int, default=360)
    ap.add_argument("--render-sequence", action="store_true")
    ap.add_argument("--key-frames", default="")
    ap.add_argument("--alternate-views", default="")
    ap.add_argument("--camera-azimuth", type=float, default=-14.0,
                    help="degrees; 0 = front (camera at -Y looking +Y)")
    ap.add_argument("--camera-elevation", type=float, default=7.0)
    ap.add_argument("--camera-distance", type=float, default=0.0,
                    help="metres; 0 = auto-fit from motion bounds")
    ap.add_argument("--camera-target", default="",
                    help="'x,y,z' metres; empty = auto from bounds")
    ap.add_argument("--lens", type=float, default=42.0)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--samples", type=int, default=4)
    ap.add_argument("--denoise", action="store_true")
    ap.add_argument("--resume", action="store_true", help="skip existing rendered PNGs")
    return ap.parse_args(argv)


def material(name, color, roughness=0.65):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    mat.diffuse_color = (*color, 1.0)
    return mat


def link(obj, collection):
    collection.objects.link(obj)
    return obj


def add_cylinder(name, collection, mat):
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=1.0, depth=2.0)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    for coll in list(obj.users_collection):
        coll.objects.unlink(obj)
    link(obj, collection)
    obj.rotation_mode = "QUATERNION"
    return obj


def add_ellipsoid(name, collection, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=12, radius=1.0)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    for coll in list(obj.users_collection):
        coll.objects.unlink(obj)
    link(obj, collection)
    obj.rotation_mode = "QUATERNION"
    return obj


def add_cone(name, collection, mat):
    bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=1.0, radius2=0.0, depth=2.0)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    for coll in list(obj.users_collection):
        coll.objects.unlink(obj)
    link(obj, collection)
    obj.rotation_mode = "QUATERNION"
    return obj


def key(obj, frame, location=None, quaternion=None, scale=None, hidden=None):
    if location is not None:
        obj.location = location
        obj.keyframe_insert("location", frame=frame)
    if quaternion is not None:
        obj.rotation_quaternion = quaternion
        obj.keyframe_insert("rotation_quaternion", frame=frame)
    if scale is not None:
        obj.scale = scale
        obj.keyframe_insert("scale", frame=frame)
    if hidden is not None:
        obj.hide_render = hidden
        obj.hide_viewport = hidden
        obj.keyframe_insert("hide_render", frame=frame)
        obj.keyframe_insert("hide_viewport", frame=frame)


def joint(payload, canonical):
    joints = (payload or {}).get("joints") or {}
    for name in ALIASES.get(canonical, (canonical,)):
        xyz = joints.get(name)
        if xyz is not None:
            return Vector((float(xyz[0]), float(xyz[1]), float(xyz[2])))
    return None


def forward_from_yaw(yaw_deg):
    rad = math.radians(yaw_deg)
    return Vector((math.sin(rad), -math.cos(rad), 0.0))


def estimate_yaw(payload):
    """Preview-only yaw estimate; source yaw remains missing."""
    chest = joint(payload, "chest")
    marker = joint(payload, "chest_marker")
    if chest is not None and marker is not None:
        fwd = marker - chest
        if fwd.length > 1e-6:
            return math.degrees(math.atan2(fwd.x, -fwd.y)), "chest_marker"
    sh_l, sh_r = joint(payload, "sh_l"), joint(payload, "sh_r")
    if sh_l is not None and sh_r is not None:
        axis = sh_l - sh_r  # person's left direction
        if axis.length > 1e-6:
            fwd = Vector((-axis.y, axis.x, 0.0))
            return math.degrees(math.atan2(fwd.x, -fwd.y)), "shoulder_axis"
    return 0.0, "neutral_fallback"


def basis_quaternion(side, forward, up_hint=Vector((0, 0, 1))):
    z_axis = up_hint.normalized() if up_hint.length > 1e-6 else Vector((0, 0, 1))
    x_axis = side - z_axis * side.dot(z_axis)
    if x_axis.length < 1e-6:
        x_axis = Vector((1, 0, 0)) - z_axis * z_axis.x
    x_axis.normalize()
    y_axis = z_axis.cross(x_axis).normalized()
    if y_axis.dot(forward) < 0:
        y_axis = -y_axis
        x_axis = -x_axis
    mat = Matrix((x_axis, y_axis, z_axis)).transposed()
    return mat.to_quaternion()


def segment_transform(a, b, radius):
    delta = b - a
    length = max(delta.length, 1e-5)
    quat = Vector((0, 0, 1)).rotation_difference(delta.normalized())
    return (a + b) / 2.0, quat, Vector((radius, radius, length / 2.0))


def look_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def main():
    args = parse_args()
    with open(args.motion, encoding="utf-8") as f:
        motion = json.load(f)
    fps = float(motion["fps"])
    start = int(motion["start_frame"])
    frames = int(motion["frames"])
    end = start + frames - 1
    roles = []
    for item in motion["data"]:
        for key_name in item:
            if key_name != "frame" and key_name not in roles:
                roles.append(key_name)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.frame_start = start
    scene.frame_end = end
    fps_int = max(1, int(round(fps)))
    scene.render.fps = fps_int
    scene.render.fps_base = fps_int / fps
    scene.render.resolution_x = args.width
    scene.render.resolution_y = args.height
    scene.render.resolution_percentage = 100
    scene.render.engine = "CYCLES"  # CPU path: Workbench needs EGL/OpenGL, absent on this cloud host
    scene.cycles.device = "CPU"
    scene.cycles.samples = max(1, args.samples)
    scene.cycles.use_denoising = bool(args.denoise)
    scene.cycles.max_bounces = 2
    scene.cycles.transparent_max_bounces = 1
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.08
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "BOTH"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_object_outline = True
    scene.render.film_transparent = False
    scene.world = bpy.data.worlds.new("CINE_World")
    scene.world.color = (0.055, 0.065, 0.08)
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.055, 0.065, 0.08, 1.0)
    bg.inputs[1].default_value = 0.55
    scene.render.threads_mode = "FIXED"
    scene.render.threads = max(1, args.threads)
    scene["motion_format"] = "motion-v1"
    scene["motion_fps"] = fps
    scene["motion_start_frame"] = start
    scene["motion_frames"] = frames
    scene["estimate_policy"] = "ESTIMATE objects are preview-only; source missing joints remain missing"

    # Bounds for camera auto-fit and floor.
    points = []
    for item in motion["data"]:
        for role in roles:
            payload = item.get(role) or {}
            for xyz in (payload.get("joints") or {}).values():
                if xyz is not None:
                    points.append(Vector((float(xyz[0]), float(xyz[1]), float(xyz[2]))))
    if not points:
        raise RuntimeError("motion has no joint coordinates")
    mins = Vector((min(p.x for p in points), min(p.y for p in points), min(p.z for p in points)))
    maxs = Vector((max(p.x for p in points), max(p.y for p in points), max(p.z for p in points)))
    center = (mins + maxs) / 2.0

    stage = bpy.data.collections.new("CINE_Stage")
    scene.collection.children.link(stage)
    floor_mat = material("CINE_Floor", (0.16, 0.18, 0.21), 0.9)
    grid_mat = material("CINE_Grid", (0.35, 0.42, 0.50), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=1.0)
    floor = bpy.context.object
    floor.name = "CINE_Floor"
    floor.scale = (max(4.0, maxs.x - mins.x + 2.0), max(3.0, maxs.y - mins.y + 2.0), 1.0)
    floor.location = (center.x, center.y, 0.0)
    floor.data.materials.append(floor_mat)
    for coll in list(floor.users_collection):
        coll.objects.unlink(floor)
    link(floor, stage)
    # 0.5 m grid lines as thin boxes (editable, cheap).
    x0 = math.floor(mins.x - 1.0)
    x1 = math.ceil(maxs.x + 1.0)
    y0 = math.floor(mins.y - 1.0)
    y1 = math.ceil(maxs.y + 1.0)
    for gx in [x0 + i * 0.5 for i in range(int((x1 - x0) / 0.5) + 1)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0)
        line = bpy.context.object
        line.name = f"CINE_GridX_{gx:+.1f}"
        line.scale = (0.006, (y1 - y0) / 2.0, 0.004)
        line.location = (gx, (y0 + y1) / 2.0, 0.004)
        line.data.materials.append(grid_mat)
        for coll in list(line.users_collection):
            coll.objects.unlink(line)
        link(line, stage)
    for gy in [y0 + i * 0.5 for i in range(int((y1 - y0) / 0.5) + 1)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0)
        line = bpy.context.object
        line.name = f"CINE_GridY_{gy:+.1f}"
        line.scale = ((x1 - x0) / 2.0, 0.006, 0.004)
        line.location = ((x0 + x1) / 2.0, gy, 0.004)
        line.data.materials.append(grid_mat)
        for coll in list(line.users_collection):
            coll.objects.unlink(line)
        link(line, stage)

    estimate_mat = material("CINE_ESTIMATE_orange", (1.0, 0.45, 0.08), 0.55)
    chest_mat = material("CINE_ChestMarker_red", (0.95, 0.12, 0.10), 0.5)
    back_mat = material("CINE_BackMarker_blue", (0.10, 0.30, 0.95), 0.5)

    estimate_counts = {}
    missing_segment_frames = {}
    yaw_estimate_frames = {}

    for role_index, role in enumerate(roles):
        collection = bpy.data.collections.new(f"ROLE_{role}")
        scene.collection.children.link(collection)
        body_mat = material(f"ROLE_{role}_body", PALETTE[role_index % len(PALETTE)], 0.62)
        dark_mat = material(f"ROLE_{role}_dark",
                            tuple(c * 0.55 for c in PALETTE[role_index % len(PALETTE)]), 0.7)

        root = bpy.data.objects.new(f"{role}_ROOT_yaw", None)
        root.empty_display_type = "ARROWS"
        root.empty_display_size = 0.28
        link(root, collection)
        root["role_id"] = role
        root["yaw_convention"] = "yaw_deg 0 faces -Y; forward=(sin(yaw),-cos(yaw),0); independent per role"

        joint_empties = {}
        for canonical in ALIASES:
            empty = bpy.data.objects.new(f"{role}_JOINT_{canonical}", None)
            empty.empty_display_type = "SPHERE"
            empty.empty_display_size = 0.025
            link(empty, collection)
            joint_empties[canonical] = empty

        segment_objs = {}
        for a, b, radius in SEGMENTS:
            segment_objs[(a, b)] = add_cylinder(f"{role}_SEG_{a}_{b}", collection, body_mat)
        torso = add_ellipsoid(f"{role}_TORSO_block", collection, body_mat)
        pelvis = add_ellipsoid(f"{role}_PELVIS_block", collection, dark_mat)
        head_obj = add_ellipsoid(f"{role}_HEAD_block", collection, body_mat)
        nose = add_cone(f"{role}_ESTIMATE_nose", collection, estimate_mat)
        nose["estimate"] = True
        nose["estimate_reason"] = "no face landmark in motion-v1 source"
        hands = {}
        feet = {}
        for side in ("l", "r"):
            hands[side] = add_ellipsoid(f"{role}_ESTIMATE_hand_{side}", collection, estimate_mat)
            hands[side]["estimate"] = True
            hands[side]["estimate_reason"] = "source has wrist only; hand centre extended from forearm"
            feet[side] = add_ellipsoid(f"{role}_ESTIMATE_foot_{side}", collection, estimate_mat)
            feet[side]["estimate"] = True
            feet[side]["estimate_reason"] = "source has ankle only; foot forward follows role yaw"
        markers = {
            "chest_marker": add_ellipsoid(f"{role}_MARKER_chest", collection, chest_mat),
            "back_marker": add_ellipsoid(f"{role}_MARKER_back", collection, back_mat),
        }
        estimate_counts[role] = {"nose": 0, "hand_l": 0, "hand_r": 0, "foot_l": 0, "foot_r": 0}
        missing_segment_frames[role] = 0
        yaw_estimate_frames[role] = 0
        last_pos = {}

        for item in motion["data"]:
            frame = int(item["frame"])
            payload = item.get(role)
            if not isinstance(payload, dict):
                payload = {}
            yaw = payload.get("yaw_deg")
            yaw_is_estimate = yaw is None
            if yaw_is_estimate:
                yaw, _method = estimate_yaw(payload)
                yaw_estimate_frames[role] += 1
            yaw = float(yaw)
            forward = forward_from_yaw(yaw)
            side_axis = Vector((math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0.0))
            pos = {name: joint(payload, name) for name in ALIASES}
            root_base = pos["waist"] or pos["chest"] or Vector((center.x, center.y, 0.0))
            root.location = (root_base.x, root_base.y, 0.02)
            root.rotation_mode = "XYZ"
            root.rotation_euler = (0.0, 0.0, math.radians(yaw))
            root.keyframe_insert("location", frame=frame)
            root.keyframe_insert("rotation_euler", frame=frame)
            root["yaw_is_estimate"] = bool(yaw_is_estimate)

            for name, empty in joint_empties.items():
                p = pos[name]
                if p is None:
                    fallback = last_pos.get(name, Vector((center.x, center.y, 0.0)))
                    key(empty, frame, location=fallback, hidden=True)
                else:
                    last_pos[name] = p.copy()
                    key(empty, frame, location=p, hidden=False)

            for (a, b, radius), obj in zip(SEGMENTS, segment_objs.values()):
                pa, pb = pos[a], pos[b]
                if pa is None or pb is None:
                    missing_segment_frames[role] += 1
                    key(obj, frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)
                else:
                    loc, quat, scale = segment_transform(pa, pb, radius)
                    key(obj, frame, location=loc, quaternion=quat, scale=scale, hidden=False)

            chest, waist, head = pos["chest"], pos["waist"], pos["head"]
            sh_l, sh_r = pos["sh_l"], pos["sh_r"]
            hip_l, hip_r = pos["hip_l"], pos["hip_r"]
            shoulder_axis = (sh_l - sh_r) if sh_l is not None and sh_r is not None else side_axis
            hip_axis = (hip_l - hip_r) if hip_l is not None and hip_r is not None else side_axis

            if chest is not None and waist is not None:
                torso_center = waist.lerp(chest, 0.50)
                up = (chest - waist).normalized() if (chest - waist).length > 1e-6 else Vector((0, 0, 1))
                quat = basis_quaternion(shoulder_axis, forward, up)
                key(torso, frame, location=torso_center, quaternion=quat,
                    scale=Vector((0.205, 0.125, max(0.27, (chest - waist).length * 0.62))), hidden=False)
            else:
                key(torso, frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)
            if waist is not None:
                quat = basis_quaternion(hip_axis, forward)
                key(pelvis, frame, location=waist, quaternion=quat,
                    scale=Vector((0.175, 0.115, 0.145)), hidden=False)
            else:
                key(pelvis, frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)
            if head is not None:
                head_up = Vector((0, 0, 1))
                if chest is not None and (head - chest).length > 1e-6:
                    head_up = (head - chest).normalized()
                quat = basis_quaternion(side_axis, forward, head_up)
                head_center = head + head_up * 0.035
                key(head_obj, frame, location=head_center, quaternion=quat,
                    scale=Vector((0.105, 0.125, 0.155)), hidden=False)
                # Nose wedge: estimate only, makes independent yaw readable.
                nose_dir = (forward + head_up * 0.08).normalized()
                nose_loc = head_center + forward * 0.135 + head_up * 0.005
                nose_quat = Vector((0, 0, 1)).rotation_difference(nose_dir)
                key(nose, frame, location=nose_loc, quaternion=nose_quat,
                    scale=Vector((0.028, 0.028, 0.045)), hidden=False)
                estimate_counts[role]["nose"] += 1
            else:
                key(head_obj, frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)
                key(nose, frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)

            for side in ("l", "r"):
                wrist, elbow = pos[f"wr_{side}"], pos[f"el_{side}"]
                real_hand = pos[f"hand_{side}"]
                if real_hand is not None:
                    key(hands[side], frame, location=real_hand,
                        scale=Vector((0.045, 0.075, 0.035)), hidden=False)
                    hands[side]["estimate"] = False
                elif wrist is not None:
                    direction = (wrist - elbow) if elbow is not None and (wrist - elbow).length > 1e-6 else forward
                    direction = direction.normalized()
                    quat = Vector((0, 1, 0)).rotation_difference(direction)
                    key(hands[side], frame, location=wrist + direction * 0.085,
                        quaternion=quat, scale=Vector((0.042, 0.085, 0.030)), hidden=False)
                    estimate_counts[role][f"hand_{side}"] += 1
                else:
                    key(hands[side], frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)

                ankle, toe = pos[f"an_{side}"], pos[f"toe_{side}"]
                if toe is not None and ankle is not None:
                    loc, quat, scale = segment_transform(ankle, toe, 0.045)
                    key(feet[side], frame, location=loc, quaternion=quat,
                        scale=Vector((0.055, 0.055, scale.z)), hidden=False)
                    feet[side]["estimate"] = False
                elif ankle is not None:
                    foot_center = ankle + forward * 0.075
                    foot_center.z = max(0.035, min(ankle.z, 0.09))
                    quat = basis_quaternion(side_axis, forward)
                    key(feet[side], frame, location=foot_center, quaternion=quat,
                        scale=Vector((0.052, 0.135, 0.035)), hidden=False)
                    estimate_counts[role][f"foot_{side}"] += 1
                else:
                    key(feet[side], frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)

            for marker_name, obj in markers.items():
                p = pos[marker_name]
                if p is None:
                    key(obj, frame, scale=Vector((0.001, 0.001, 0.001)), hidden=True)
                else:
                    key(obj, frame, location=p, scale=Vector((0.038, 0.038, 0.038)), hidden=False)

    # Cameras: main is parameterised; front/side/top are editable alternates.
    if args.camera_target:
        target = Vector(tuple(float(v) for v in args.camera_target.split(",")))
    else:
        target = Vector((center.x, center.y, (min(0.0, mins.z) + maxs.z) / 2.0))
    aspect = args.width / max(1, args.height)
    # Blender default 36 mm horizontal sensor, sensor_fit=AUTO.
    hfov = 2.0 * math.atan(18.0 / args.lens)
    vfov = 2.0 * math.atan(18.0 / (aspect * args.lens))

    def auto_fit_distance(azimuth_deg, elevation_deg):
        """Distance so every motion point projects inside the frame."""
        az = math.radians(azimuth_deg)
        el = math.radians(elevation_deg)
        toward_camera = Vector((math.sin(az) * math.cos(el),
                                -math.cos(az) * math.cos(el),
                                math.sin(el)))
        right = Vector((math.cos(az), math.sin(az), 0.0))
        up = toward_camera.cross(right).normalized()
        required = 3.0
        for point in points:
            rel = point - target
            depth_toward = rel.dot(toward_camera)
            required = max(
                required,
                (abs(rel.dot(right)) + 0.22) / (math.tan(hfov / 2.0) * 0.92) + depth_toward,
                (abs(rel.dot(up)) + 0.22) / (math.tan(vfov / 2.0) * 0.92) + depth_toward,
            )
        return required  # 0.22 m block-radius margin included above

    def make_camera(name, azimuth_deg, elevation_deg, dist=None):
        if dist is None:
            dist = args.camera_distance if args.camera_distance > 0 else auto_fit_distance(azimuth_deg, elevation_deg)
        cam_data = bpy.data.cameras.new(name)
        cam_data.lens = args.lens
        cam_data.clip_start = 0.05
        cam_data.clip_end = 100.0
        cam = bpy.data.objects.new(name, cam_data)
        stage.objects.link(cam)
        az = math.radians(azimuth_deg)
        el = math.radians(elevation_deg)
        offset = Vector((math.sin(az) * math.cos(el),
                         -math.cos(az) * math.cos(el),
                         math.sin(el))) * dist
        cam.location = target + offset
        look_at(cam, target)
        cam["azimuth_deg"] = azimuth_deg
        cam["elevation_deg"] = elevation_deg
        cam["distance_m"] = dist
        cam["target_m"] = [target.x, target.y, target.z]
        return cam

    cameras = {
        "main": make_camera("CAM_Main", args.camera_azimuth, args.camera_elevation),
        "front": make_camera("CAM_Front", 0.0, 4.0),
        "side": make_camera("CAM_Side", 90.0, 6.0),
        "back": make_camera("CAM_Back", 180.0, 6.0),
        "top": make_camera("CAM_Top", args.camera_azimuth, 72.0),
    }
    scene.camera = cameras["main"]

    sun_data = bpy.data.lights.new("CINE_Sun", "SUN")
    sun_data.energy = 3.0
    sun = bpy.data.objects.new("CINE_Sun", sun_data)
    stage.objects.link(sun)
    sun.location = (target.x - 2.0, target.y - 3.0, 5.0)
    sun.rotation_euler = (math.radians(48), 0.0, math.radians(-28))

    # Linear interpolation everywhere: no invented easing between source frames.
    for obj in bpy.data.objects:
        if obj.animation_data and obj.animation_data.action:
            for fcurve in obj.animation_data.action.fcurves:
                for point in fcurve.keyframe_points:
                    point.interpolation = "LINEAR"

    note = bpy.data.texts.new("README_CINE_MOTION")
    note.write(
        "CINE motion-v1 Blender director stage\n"
        f"fps={fps} frames={frames} start_frame={start} end_frame={end} roles={roles}\n"
        "Coordinates: metres, x right, y depth away from front camera, z up.\n"
        "Yaw: 0 faces -Y; forward=(sin(yaw),-cos(yaw),0); each role independent.\n"
        "Red marker=chest/front, blue marker=back. Orange ESTIMATE objects are preview-only.\n"
        "Missing source joints remain missing; their segments hide instead of being invented.\n"
        "Cameras CAM_Main/CAM_Front/CAM_Side/CAM_Back/CAM_Top are editable.\n"
    )

    os.makedirs(os.path.dirname(os.path.abspath(args.blend)), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args.blend))

    rendered = []
    if args.render_dir:
        os.makedirs(args.render_dir, exist_ok=True)
        scene.render.image_settings.file_format = "PNG"
        scene.render.image_settings.color_mode = "RGB"
        scene.render.image_settings.compression = 25

        def render_one(frame, camera_name, filename):
            existing = os.path.join(os.path.abspath(args.render_dir), filename)
            if args.resume and os.path.isfile(existing) and os.path.getsize(existing) > 0:
                rendered.append({"frame": frame, "camera": camera_name,
                                 "path": existing, "resumed_skip": True})
                return
            scene.camera = cameras[camera_name]
            scene.frame_set(frame)
            scene.render.filepath = os.path.join(os.path.abspath(args.render_dir), filename)
            bpy.ops.render.render(write_still=True)
            rendered.append({"frame": frame, "camera": camera_name,
                             "path": scene.render.filepath})

        if args.render_sequence:
            for item in motion["data"]:
                frame = int(item["frame"])
                render_one(frame, "main", f"frame_{frame:06d}.png")
        key_frames = [int(v) for v in args.key_frames.split(",") if v.strip()]
        for frame in key_frames:
            if not (start <= frame <= end):
                raise ValueError(f"key frame {frame} outside {start}-{end}")
            if not args.render_sequence:
                render_one(frame, "main", f"key_{frame:06d}_main.png")
            for view in [v.strip() for v in args.alternate_views.split(",") if v.strip()]:
                if view not in cameras:
                    raise ValueError(f"unknown camera view {view!r}")
                render_one(frame, view, f"key_{frame:06d}_{view}.png")
        scene.camera = cameras["main"]
        scene.frame_set(start)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args.blend))

    report = {
        "blend": os.path.abspath(args.blend),
        "fps": fps,
        "blender_fps": scene.render.fps,
        "blender_fps_base": scene.render.fps_base,
        "effective_fps": scene.render.fps / scene.render.fps_base,
        "frame_start": start,
        "frame_end": end,
        "frames": frames,
        "roles": roles,
        "objects": len(bpy.data.objects),
        "cameras": {name: {"azimuth_deg": cam["azimuth_deg"],
                           "elevation_deg": cam["elevation_deg"],
                           "distance_m": cam["distance_m"],
                           "target_m": list(cam["target_m"])}
                    for name, cam in cameras.items()},
        "bounds_m": {"min": [mins.x, mins.y, mins.z], "max": [maxs.x, maxs.y, maxs.z]},
        "estimate_object_frames": estimate_counts,
        "missing_segment_frames": missing_segment_frames,
        "yaw_estimate_frames": yaw_estimate_frames,
        "rendered": rendered,
        "render_engine": scene.render.engine,
        "resolution": [args.width, args.height],
    }
    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print("CINE_BLENDER_REPORT " + json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
