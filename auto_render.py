import bpy
import os

# Ruta base donde están tus rodillos
base_path = r"E:\rodillos"

# Nombre del material
material_name = "cobre_PLA"

# Configuración de render
bpy.context.scene.render.engine = 'CYCLES'
bpy.context.scene.cycles.samples = 10   # ajustá según calidad
bpy.context.scene.render.resolution_x = 1920
bpy.context.scene.render.resolution_y = 1920
bpy.context.scene.render.film_transparent = True

# Recorre cada subcarpeta
for folder in os.listdir(base_path):
    folder_path = os.path.join(base_path, folder)
    if os.path.isdir(folder_path):
        # Buscar el único STL
        stl_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".stl")]
        if not stl_files:
            continue

        stl_path = os.path.join(folder_path, stl_files[0])

        # Importar STL
        bpy.ops.import_mesh.stl(filepath=stl_path)
        obj = bpy.context.selected_objects[0]

        # Escalar y aplicar transformaciones
        obj.scale = (0.02, 0.02, 0.02)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS')
        obj.location = (0, 0, 0)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        print("objeto listo")
        # Asignar material
        if material_name in bpy.data.materials:
            mat = bpy.data.materials[material_name]
            if obj.data.materials:
                obj.data.materials[0] = mat
            else:
                obj.data.materials.append(mat)

        # Renderizar y guardar en la carpeta del rodillo
        output_path = os.path.join(folder_path, f"{folder}.png")

        if not os.path.exists(output_path):
            # Renderizar y guardar
            bpy.context.scene.render.filepath = output_path
            bpy.ops.render.render(write_still=True)
        else:
            print(f"Ya existe: {output_path}, se saltea.")


        # Limpiar objeto y mesh
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.delete()
        print("borrado")