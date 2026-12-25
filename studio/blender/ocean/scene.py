from dataclasses import dataclass

import bpy
import numpy as np

from creature.surface import smoothstep

SNOW_COUNT = 900


@dataclass(frozen=True)
class Placement:
    length: float
    origin: tuple
    phase_offset: float = 0.0


def reset_scene(width, height, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.eevee.taa_render_samples = samples
    scene.view_settings.view_transform = "AgX"
    scene.render.image_settings.compression = 5
    return scene


def link_object(name, data):
    created = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(created)
    return created


def surface_to_object(name, surface, material):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(surface.vertices.tolist(), [], surface.faces.tolist())
    mesh.shade_smooth()
    for attribute_name, values in (("shade", surface.shade), ("dark", surface.dark)):
        mesh.attributes.new(attribute_name, "FLOAT", "POINT").data.foreach_set("value", values.astype(np.float32))
    rest = mesh.attributes.new("rest", "FLOAT_VECTOR", "POINT")
    rest.data.foreach_set("vector", surface.vertices.astype(np.float32).ravel())
    mesh.materials.append(material)
    return link_object(name, mesh)


def move_vertices(target, vertices):
    target.data.vertices.foreach_set("co", vertices.astype(np.float32).ravel())
    target.data.update()


def place(vertices, placement):
    return vertices * placement.length + np.asarray(placement.origin)


def add_marine_snow(material, bounds, seed=7):
    generator = np.random.default_rng(seed)
    low, high = (np.asarray(corner, dtype=float) for corner in bounds)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1)
    flake = bpy.context.object
    flake.data.materials.append(material)
    flake.hide_render = True
    flakes = []
    for number in range(SNOW_COUNT):
        copy = link_object(f"snow_{number}", flake.data)
        copy.location = generator.uniform(low, high)
        copy.scale = [float(generator.uniform(0.004, 0.012))] * 3
        flakes.append(copy)
    return flakes


def drift_marine_snow(flakes, start_locations, seconds):
    for number, (flake, start) in enumerate(zip(flakes, start_locations)):
        flake.location = start + np.array([0.35 * seconds, 0.05 * np.sin(seconds + number), -0.06 * seconds])


def blend(start, end, fraction):
    eased = smoothstep(0.0, 1.0, fraction)
    return np.asarray(start) * (1 - eased) + np.asarray(end) * eased
