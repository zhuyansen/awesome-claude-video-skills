import bpy, math, pathlib
from mathutils import Vector
out=pathlib.Path.cwd()/"output/models"
out.mkdir(parents=True,exist_ok=True)
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(name,color,metal=0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    n=m.node_tree.nodes.get("Principled BSDF")
    n.inputs["Base Color"].default_value=(*color,1);n.inputs["Metallic"].default_value=metal;n.inputs["Roughness"].default_value=.38 if metal else .65
    return m
def assign(name,m):
    o=bpy.context.object;o.name=name;o.data.materials.append(m);return o
def box(name,p,s,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=assign(name,m);o.dimensions=s
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new("Rounded edges","BEVEL");b.width=min(s)*.12;b.segments=3
    return o
def rod(name,a,b,r,m):
    a,b=Vector(a),Vector(b);v=b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=v.length,location=(a+b)/2)
    o=assign(name,m);o.rotation_euler=v.to_track_quat("Z","Y").to_euler();return o
def export(name):
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+".blend")))
    bpy.ops.export_scene.gltf(filepath=str(out/(name+".glb")),export_format="GLB",export_draco_mesh_compression_enable=False)
    assert (out/(name+".glb")).stat().st_size>1000
clear()
wood=mat("Walnut",(.23,.09,.035));brass=mat("Brass",(.8,.46,.11),.6);steel=mat("Steel",(.22,.25,.27),.6);black=mat("Bakelite",(.035,.025,.02));copper=mat("Copper coil",(.52,.16,.055),.5)
box("Walnut base",(0,0,.08),(1.8,1.05,.16),wood)
for x in [-.64,.64]:
    rod("Binding terminal",(x,.32,.16),(x,.32,.35),.07,brass)
for x in [-.32,.32]:
    rod("Coil core",(x,-.12,.16),(x,-.12,.52),.15,black)
    for i in range(9):
        rod("Coil winding",(x,-.12,.19+i*.031),(x,-.12,.207+i*.031),.16,copper)
box("Key support",(0,.13,.25),(.22,.3,.2),brass)
rod("Key lever",(0,.24,.38),(0,-.55,.36),.055,brass)
rod("Key button stem",(0,-.56,.35),(0,-.56,.46),.065,steel)
rod("Operator knob",(0,-.56,.46),(0,-.56,.54),.15,black)
export("telegraph")
clear()
wood=mat("Tripod mahogany",(.25,.09,.04));brass=mat("Polished brass",(.7,.39,.09),.6);steel=mat("Iron",(.17,.19,.21),.45);lens=mat("Blue optical glass",(.08,.25,.38),.25)
for i in range(3):
    a=i*math.tau/3
    rod("Tripod leg",(math.cos(a)*.83,math.sin(a)*.83,.04),(0,0,1.45),.075,wood)
    rod("Tripod brace",(math.cos(a)*.5,math.sin(a)*.5,.6),(0,0,.8),.035,steel)
rod("Mount",(0,0,1.38),(0,0,1.75),.14,brass)
a=Vector((0,-.76,1.55));b=Vector((0,1.1,2.35));v=(b-a).normalized()
rod("Optical tube",a,b,.17,brass)
rod("Objective rim",b-v*.06,b+v*.055,.22,steel)
rod("Objective glass",b+v*.055,b+v*.064,.17,lens)
rod("Eyepiece",a-v*.23,a,.09,steel)
export("telescope")
