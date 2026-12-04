"""Story-first scene builder. Run in the authorized GitHub cloud runner."""
import json, math, random, sys, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
p=Path("output")
stage=Path("stage-source/ricksclips-short-style/scripts/stage")
q=json.loads((p/"short.json").read_text())
words=json.loads((p/"audio/words.json").read_text())["words"]
norm=lambda x: re.sub(r"[^a-z0-9']","",x.lower())
def at(phrase):
    want=[norm(w) for w in phrase.split()]
    for i in range(len(words)-len(want)+1):
        if [norm(w["w"]) for w in words[i:i+len(want)]]==want:return float(words[i]["t0"])
    raise ValueError("Phrase not found: "+phrase)
# Work with the original stage, but add real, editable animated prop groups.
js=stage/"stage.js"; text=js.read_text()
def patch(old,new):
    global text
    if old not in text: raise RuntimeError("Upstream stage changed: "+old[:100])
    text=text.replace(old,new,1)
patch("  if (p.type === 'house') {", """  if (p.type === 'story') {
    for (const a of p.pieces) {
      const d=a.dim||[1,1,1]; let g;
      if(a.shape==='cyl') g=new THREE.CylinderGeometry(d[0],d[1],d[2],48,1,!!a.open,a.theta||0,a.arc||Math.PI*2);
      else if(a.shape==='ball') g=new THREE.SphereGeometry(1,24,16);
      else if(a.shape==='ring') g=new THREE.TorusGeometry(d[0],d[1],10,48);
      else if(a.shape==='cone') g=new THREE.ConeGeometry(d[0],d[1],24);
      else g=new THREE.BoxGeometry(...d);
      const m=add(g,new THREE.MeshStandardMaterial({color:a.color||'#965936',roughness:a.rough??0.83,metalness:a.metal??0,side:THREE.DoubleSide}),0);
      m.position.set(...(a.pos||[0,0,0])); if(a.shape==='ball')m.scale.set(...d);
      if(a.rot)m.rotation.set(...a.rot.map(rad)); if(a.scale)m.scale.multiply(new THREE.Vector3(...a.scale));
    }
  } else if (p.type === 'house') {""")
patch("  grp.userData.prop = p;", """  grp.userData.prop = p;
  if(p.anim) {grp.userData.basePos=grp.position.clone();grp.userData.baseRot=grp.rotation.clone();}
""")
patch("const chars = {}, shots = [], anchors = [];", "const chars = {}, shots = [], anchors = []; const storyGroups=[];")
patch("  for (const p of (spec.props || [])) setRoot.add(await makeProp(p));","""  for (const p of (spec.props || [])) {const obj=await makeProp(p);setRoot.add(obj);storyGroups.push(obj);}
""")
patch("chars[c.id] = ch; scene.add(ch.mesh);","chars[c.id] = ch; ch.storySet=c.storySet; scene.add(ch.mesh);")
patch("  for (const ch of Object.values(chars)) ch.draw(t);","""  const active=new Set([plan.a.anchor,plan.b?.anchor].filter(Boolean).map(a=>S.storySets.reduce((best,k)=>Math.hypot(k.x-a.x,k.z-a.z)<Math.hypot(best.x-a.x,best.z-a.z)?k:best).id));
  for(const ch of Object.values(chars)){const on=!ch.storySet||active.has(ch.storySet);ch.mesh.visible=on;ch.blob.visible=on;if(on)ch.draw(t);}
  for(const g of storyGroups){
    const p=g.userData.prop;g.visible=!p.storySet||active.has(p.storySet);
    const a=p.anim;if(!a)continue;
    const u=clamp((t-a.t0)/Math.max(.001,a.t1-a.t0),0,1), e=a.linear?u:u*u*(3-2*u);
    g.position.copy(g.userData.basePos);g.rotation.copy(g.userData.baseRot);
    if(a.move)g.position.addScaledVector(new THREE.Vector3(...a.move),e);
    if(a.spin){g.rotation.x+=rad(a.spin[0])*e;g.rotation.y+=rad(a.spin[1])*e;g.rotation.z+=rad(a.spin[2])*e;}
    if(a.fromScale||a.toScale){const f=a.fromScale||[1,1,1],b=a.toScale||[1,1,1];g.scale.set(...f.map((v,i)=>lerp(v,b[i],e)));}
    if(a.pulse)g.position.y+=a.pulse*Math.sin(u*Math.PI*4);
    if(a.onlyDuring)g.visible=g.visible&&t>=a.t0&&t<=a.t1;
  }""")
# Preserve the mechanical checks: ignore *invisible* props, not visible failures.
patch("if (o.userData.prop && o.userData.prop.type !== 'plane')","if (o.visible && o.userData.prop && o.userData.prop.type !== 'plane')")
patch("ground.rotation.x = -Math.PI / 2;", "ground.userData.storyGround=true; ground.rotation.x = -Math.PI / 2;")
patch("  for(const ch of Object.values(chars)){", "  for(const o of setRoot.children)if(o.userData.storyGround)o.visible=S.storySets.some(k=>active.has(k.id)&&k.ground);\n  for(const ch of Object.values(chars)){")
patch("m.position.set(...(a.pos||[0,0,0]));", "if(a.texture){m.material.map=await texture(a.texture);m.material.color.set('#ffffff');} if(a.glow){m.material.emissive.set(a.color||'#ffffff');m.material.emissiveIntensity=a.glow;} m.position.set(...(a.pos||[0,0,0]));")
js.write_text(text)
r=stage/"render.mjs"; st=r.read_text(); old="['house', 'box', 'crate', 'barrel', 'wall', 'tree', 'post', 'plane', 'model']"
assert old in st;r.write_text(st.replace(old,old[:-1]+", 'story']",1))
# Cinematic story palette: same ink and painted materials, but each event gets its own real set.
q.update(props=[],characters=[],shots=[],storySets=[],shadowMap=2048,end=60,fps=30,captions={"wordsPer":1})
q["ground"]["size"]=500
q["ground"]["repeat"]=[90,90]
q["lighting"]=[{"t":0,"mood":"space"},{"t":"say:On April first","mood":"day","fade":.15},{"t":"say:In Earth orbit","mood":"space","fade":.3},{"t":"say:You see","mood":"night","fade":.5},{"t":"say:On April tenth","mood":"day","fade":.3}]
q["moods"]["space"]={"sun":{"azimuth":-25,"elevation":35,"color":"#fff4dc","intensity":2.8},"sky":{"top":"#475d82","horizon":"#596c89"},"fill":{"sky":"#b7d7ff","ground":"#73829d","intensity":1.7},"exposure":1.1}
q["moods"]["night"]["sky"]={"top":"#435779","horizon":"#526985"}
q.pop("backdrop",None)
q["moods"]["night"]["sun"]["intensity"]=2.1
q["moods"]["night"]["fill"]["intensity"]=1.4
INK="#382831"; BROWN="#8c4b2e"; SYRUP="#713217"; LIGHT="#c68841"; STEEL="#696d71"; CREAM="#ead5ad"; BRICK="#aa6954"; BLUE="#466b86"; WOOD="#a87842"
def box(pos,dim,col,rot=None):
    a=dict(shape="box",pos=pos,dim=dim,color=col)
    if rot:a["rot"]=rot
    return a
def cyl(pos,rt,rb,h,col,**kw):return dict(shape="cyl",pos=pos,dim=[rt,rb,h],color=col,**kw)
def ball(pos,dim,col,**kw):return dict(shape="ball",pos=pos,dim=dim,color=col,**kw)
def ring(pos,r,t,col,rot=[90,0,0]):return dict(shape="ring",pos=pos,dim=[r,t,1],color=col,rot=rot)
def world(x,y,z):return [X+x,y,Z+z]
def group(name,pieces,pos=(0,0,0),anim=None):
    d=dict(type="story",name=name,pieces=pieces,pos=world(*pos),storySet=SID)
    if anim:d["anim"]=anim
    q["props"].append(d)
def prop(kind,pos,**kw):
    q["props"].append(dict(type=kind,pos=world(*pos),storySet=SID,**kw))
def anim(a,b,**kw):return dict(t0=at(a) if isinstance(a,str) else a,t1=at(b) if isinstance(b,str) else b,**kw)
def actor(name,pos,height=1.8,face="neutral",flip=False):
    ident=SID+"_"+name
    q["characters"].append(dict(id=ident,puppet="puppets/official",pos=world(*pos),height=height,face=face,flip=flip,storySet=SID))
    return ident
def action(who,at0=0,**kw):return dict(who=who,at=at0,**kw)
def shot(start,anchor,distance,**kw):
    d=dict(start=0 if start==0 else at(start),storyPhrase=str(start),anchor=world(*anchor),distance=distance,frameY=0.04,yaw=kw.pop("yaw",0),pitch=kw.pop("pitch",8),zoom=kw.pop("zoom",3.0),out="dissolve",outDur=.25,**kw)
    q["shots"].append(d)
def new(name,ground=False):
    global X,Z,SID
    i=len(q["storySets"]);X=(i%5-2)*72;Z=(i//5-2)*72;SID=f"{i:02d}_{name}"
    q["storySets"].append(dict(id=SID,x=X,z=Z,ground=ground))
def card(label,pos,w=2.9,h=.72,bg="#f2d8a5",fg="#39272b"):
    # Real scene signage; no generic full-screen title slide.
    d=p/"story_cards";d.mkdir(exist_ok=True)
    file=f"{SID}_{len(list(d.glob('*.png'))):03d}.png"; im=Image.new("RGBA",(720,180),(0,0,0,0)); dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((7,7,713,173),radius=24,fill=bg,outline=fg,width=7)
    try:f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",58)
    except OSError:f=ImageFont.load_default()
    while dr.textbbox((0,0),label,font=f)[2]>680 and hasattr(f,"font_variant"):f=f.font_variant(size=f.size-2)
    dr.text((360,90),label,font=f,anchor="mm",fill=fg)
    im.save(d/file);prop("plane",pos,size=[w,h],image="story_cards/"+file)

# Original procedural models and textures. No paid AI calls.
WHITE="#e4e9f1"; ORANGE="#e77f39"; NAVY="#1c304b"; SILVER="#b4c4d2"; GOLD="#e9bd66"; RED="#d24b4c"; CYAN="#5dc6f0"
rng=random.Random(2026)
d=p/"space_textures";d.mkdir(exist_ok=True)
# Stylized geography, deliberately not a photograph or exact map.
im=Image.new("RGB",(1024,512),"#285c94");dr=ImageDraw.Draw(im)
for poly in [[(70,95),(156,68),(245,90),(283,166),(224,210),(186,190),(140,220),(100,150)],[(230,225),(320,245),(306,323),(263,416),(224,352),(212,270)],[(430,95),(492,65),(620,83),(735,102),(842,142),(790,216),(645,201),(600,175),(544,212),(460,168)],[(491,210),(570,201),(613,270),(568,365),(516,320),(486,260)],[(779,307),(856,289),(904,351),(849,382),(787,355)]]:
    dr.polygon(poly,fill="#72a56b")
for i in range(110):
    x=rng.randrange(1024);y=rng.randrange(512);r=rng.randrange(4,25)
    dr.arc((x-r*2,y-r,x+r*2,y+r),0,170,fill="#c5e0ed",width=3)
dr.rectangle((0,0,1024,15),fill="#e7f4ff");dr.rectangle((0,488,1024,512),fill="#e7f4ff")
im.save(d/"earth.png")
im=Image.new("RGB",(1024,512),"#b5b1ad");dr=ImageDraw.Draw(im)
for i in range(260):
    x=rng.randrange(1024);y=rng.randrange(512);r=rng.randrange(3,42)
    shade=rng.randrange(90,165);dr.ellipse((x-r,y-r,x+r,y+r),fill=(shade,shade,shade+3),outline="#d0cbc1",width=2)
im.save(d/"moon.png")
def planet(kind,pos,r,animation=None):
    group(kind,[ball([0,0,0],[r,r,r],WHITE,texture="space_textures/"+kind+".png",rough=1)],pos,animation)
def rocket(pos,scale=1,a=None,flame=False):
    pieces=[cyl([0,3.4,0],.53,.53,5.7,ORANGE),cyl([0,6.35,0],.33,.53,.45,WHITE),cyl([0,6.85,0],.34,.34,.55,WHITE),cyl([0,7.38,0],.08,.33,.55,WHITE),cyl([0,7.95,0],.045,.045,.65,WHITE)]
    for x in [-.83,.83]:
        pieces += [cyl([x,2.65,0],.24,.24,5.1,WHITE),cyl([x,5.35,0],.015,.24,.45,WHITE),cyl([x,.23,0],.24,.32,.4,NAVY)]
        for y in [1.3,3.2,4.8]:pieces.append(cyl([x,y,0],.245,.245,.12,NAVY))
    pieces += [cyl([0,.35,0],.51,.63,.5,NAVY),cyl([0,5.0,0],.54,.54,.13,WHITE)]
    if flame:
        for x in [-.83,0,.83]:
            pieces.append(dict(shape="cone",pos=[x,-1.1,0],dim=[.46,2.5,1],color=ORANGE,rot=[180,0,0],glow=.5))
            pieces.append(dict(shape="cone",pos=[x,-.7,.03],dim=[.23,1.6,1],color=GOLD,rot=[180,0,0],glow=.8))
    if scale!=1:
        for b in pieces:
            b["pos"]=[x*scale for x in b["pos"]];b["dim"]=[x*scale for x in b["dim"]]
    group("SLS_rocket",pieces,pos,a)
def orion(pos,animation=None,service=True,solar=True):
    pieces=[cyl([0,.3,0],.55,1.02,1.15,WHITE),cyl([0,-.32,0],1.025,1.025,.1,NAVY),cyl([0,.94,0],.38,.54,.14,SILVER)]
    for x in [-.32,.32]:pieces.append(box([x,.48,.75],[.32,.25,.13],NAVY,rot=[0,0,-12 if x>0 else 12]))
    if service:
        pieces += [cyl([0,-.91,0],.91,.91,1.1,SILVER),cyl([0,-1.55,0],.4,.57,.3,NAVY)]
        for x in [-1,1]:
            pieces.append(box([x*1.28,-.85,0],[.8,.06,.14],SILVER))
            if solar:
                for z in [-.65,.65]:
                    pieces.append(box([x*2.1,-.85,z],[1.65,.08,1.02],"#284b7c"))
                    for i in range(5):pieces.append(box([x*2.1-.68+i*.34,-.795,z],[.025,.016,1.02],CYAN))
    group("Orion_Integrity",pieces,pos,animation)
def astronaut(pos,accent=ORANGE,a=None):
    # A stylized, fully 3D suited figure; no claimed portrait likeness.
    pieces=[ball([0,1.77,0],[.39,.41,.38],WHITE),ball([0,1.78,.23],[.3,.25,.20],NAVY),box([0,1.08,0],[.65,.76,.45],WHITE),box([0,1.08,.25],[.30,.23,.10],accent),box([0,1.18,-.30],[.58,.65,.20],SILVER)]
    for x in [-1,1]:
        pieces += [cyl([x*.45,1.17,0],.145,.13,.62,WHITE,rot=[0,0,x*24]),ball([x*.59,.86,0],[.13,.15,.13],WHITE),cyl([x*.18,.43,0],.15,.135,.68,WHITE),box([x*.18,.10,.09],[.29,.23,.43],NAVY),box([x*.44,1.29,.12],[.18,.12,.12],accent)]
    group("suited_astronaut",pieces,pos,a)
def cabin():
    group("Orion_cabin",[box([0,1.8,-2.8],[5.5,3.6,.22],SILVER),box([0,.05,0],[5.5,.1,5.1],NAVY),box([-2.7,1.8,-.7],[.2,3.6,4.3],WHITE),box([2.7,1.8,-.7],[.2,3.6,4.3],WHITE)],(0,0,0))
    group("instrument_console",[box([0,1,-2.15],[4.5,.42,.60],NAVY)]+[box([i*.68,1.27,-1.96],[.51,.33,.12],CYAN) for i in range(-3,4)],(0,0,0))
    for x in [-1.65,-.55,.55,1.65]:
        group("crew_seat",[box([0,.6,0],[.62,.15,.65],NAVY),box([0,1.02,-.27],[.62,.88,.15],NAVY)],(x,0,-.55))
def space():
    # Sparse star points with muted stylized blue background.
    parts=[]
    for i in range(33):
        x=rng.uniform(-10,10);y=rng.uniform(.3,12);z=rng.uniform(-18,-13)
        parts.append(ball([x,y,z],[.035,.035,.035],WHITE,glow=.8))
    group("star_field",parts,(0,0,0))
def platform():
    group("launch_pad",[box([0,.16,0],[8,.32,7],SILVER),box([-2.9,3.5,-1.6],[.55,7,.65],NAVY)]+[box([-2.9,y,-1.6],[1.6,.16,.75],SILVER) for y in [1,2,3,4,5,6]],(0,0,-2))
def plume(start,end,pos=(0,0,0)):
    for i in range(9):
        group("exhaust_cloud",[ball([0,0,0],[.55+i*.09,.37,.62],CREAM)],(pos[0]+(i-4)*.32,pos[1]+.28,pos[2]),anim(start,end,move=[(i-4)*.27,-.2,1.1],fromScale=[.3,.3,.3],toScale=[1.6,1.1,1.6]))
def shotspace(start,anchor=(0,2,0),distance=12,**kw):shot(start,anchor,distance,**kw)
# Every phrase starts a new physical set.
new("record_hook");space();planet("moon",(-3,3,-5),3.1);planet("earth",(4,5,-10),1.5);orion((.8,2,0),anim(0,"On April first",move=[-.7,.4,-.6],spin=[0,30,8]));shotspace(0,(0,2.8,-1),15,pitch=5)
new("launch_day",True);platform();rocket((0,.3,-2));card("APRIL 1, 2026",(0,8.9,-3),4.8,.85);shot("On April first",(0,4.1,-1.7),22,pitch=4,yaw=8)
new("crew",True);cabin()
for i,x in enumerate([-1.8,-.6,.6,1.8]):astronaut((x,.25,.4),[ORANGE,BLUE,RED,GOLD][i],anim("Four astronauts","Their rocket",move=[0,.12,-.12],spin=[0,10*(i-1),0]))
shot("Four astronauts",(0,1.4,-.6),11,pitch=7)
new("liftoff",True);platform();rocket((0,1.0,-2),a=anim("Their rocket","In Earth orbit",move=[0,3.5,-.6]),flame=True);plume("Their rocket","In Earth orbit",(0,0,-1));shot("Their rocket",(0,4.7,-1.4),24,pitch=6,yaw=-7)
new("earth_orbit");space();planet("earth",(0,2,-6),4.4);orion((-1.3,3.1,0),anim("In Earth orbit","They tested",move=[2.0,.5,-.5],spin=[0,35,12]));shotspace("In Earth orbit",(0,3,-2.4),16)
new("systems_check");cabin();astronaut((-.8,.4,.1),ORANGE,anim("They tested","Then Orion",move=[.4,.35,-.3],spin=[0,20,10]));astronaut((1.0,.4,-.1),BLUE);card("SYSTEMS CHECK",(0,2.65,-2.5),3.5,.6);shot("They tested",(0,1.7,-.65),9.8,pitch=8)
new("departure_burn");space();planet("earth",(-3,2,-5),3.1);orion((1,2.5,0),anim("Then Orion","Earth shrank",move=[1.2,.6,-1],spin=[0,0,-15]));group("engine_burn",[dict(shape="cone",pos=[0,-2,0],dim=[.43,2.4,1],color=GOLD,rot=[180,0,0],glow=.8)],(1,2.5,0),anim("Then Orion","Earth shrank",move=[1.2,.6,-1],spin=[0,0,-15],fromScale=[1,.65,1],toScale=[1,1.3,1]));shotspace("Then Orion",(0,2.8,-1),15)
new("receding_earth");space();planet("earth",(0,3,-7),3.4,anim("Earth shrank","Inside the capsule",fromScale=[1,1,1],toScale=[.4,.4,.4]));orion((1.2,1.8,.5));shotspace("Earth shrank",(0,2.5,-1.5),13)
new("weightless");cabin()
for i,x in enumerate([-1.5,-.5,.5,1.5]):astronaut((x,.4,.0),[ORANGE,BLUE,RED,GOLD][i],anim("Inside the capsule","On April sixth",move=[.2*(-1)**i,.55,.25],spin=[0,0,(-1)**i*18]))
shot("Inside the capsule",(0,1.8,-.4),10.2,pitch=9)
new("lunar_arrival");space();planet("moon",(0,2.8,-5),4.5);orion((-1.4,3.5,1),anim("On April sixth","The far side",move=[2,.1,-.8],spin=[0,50,0]));card("APRIL 6",(0,6.8,-2.5),3,.65);shotspace("On April sixth",(0,3,-1.7),18)
new("far_side");space();planet("moon",(0,3,-7),5.6,anim("The far side","They photographed",spin=[0,36,0]));orion((1.6,3.2,1),anim("The far side","They photographed",move=[-1.5,.2,0]));shotspace("The far side",(0,3.1,-2),17)
new("lunar_science");space();planet("moon",(0,2.9,-5),4.5);group("camera",[box([0,0,0],[1.2,.85,.65],NAVY),cyl([0,0,-.45],.36,.36,.6,SILVER,rot=[90,0,0])],(0,2.1,.6),anim("They photographed","Then the Moon",spin=[0,-22,0]));shotspace("They photographed",(0,2.7,-1),13)
new("eclipse");space();group("sun",[ball([0,0,0],[3.2,3.2,3.2],GOLD,glow=1.0)],(0,3,-10));planet("moon",(-3,3,-5),2.6,anim("Then the Moon","They reached",move=[3.0,0,0]));shotspace("Then the Moon",(0,3,-2),14)
new("distance_record");space();planet("earth",(-3,2.5,-5),1.7);planet("moon",(3,3,-5),2.2);orion((1,3,0),anim("They reached","You see",move=[.7,.1,0]));card("252,756 MILES",(0,5.5,-1),5.2,.95);shotspace("They reached",(0,3,-1),16)
new("free_return_explainer");space();planet("earth",(-2.6,3,-4),1.6);planet("moon",(2.6,3,-4),1.1);group("trajectory",[ring([0,0,0],3.8,.045,CYAN,[0,0,0])],(0,3,-3.2));orion((1.5,5.1,-1),anim("You see","Instead of landing",move=[-3,-1.2,0],spin=[0,0,35]));shotspace("You see",(0,3,-1.8),17)
new("no_landing");space();planet("moon",(0,1,-6),5.0);orion((0,3.6,.5),anim("Instead of landing","As Orion headed",move=[1.6,.5,0],spin=[0,45,0]));shotspace("Instead of landing",(0,3,-1.7),15)
new("homeward");space();planet("earth",(0,3.1,-6),3,anim("As Orion headed","Before reentry",fromScale=[.6,.6,.6],toScale=[1.15,1.15,1.15]));orion((-1.7,2.3,1),anim("As Orion headed","Before reentry",move=[1.2,.4,-.9]));shotspace("As Orion headed",(0,2.8,-2),15)
new("module_separation");space();orion((0,3,0),anim("Before reentry","The heat shield",move=[-.7,.8,0]),service=False);group("discarded_service_module",[cyl([0,0,0],.91,.91,1.1,SILVER),cyl([0,-.7,0],.4,.57,.3,NAVY),box([-1.55,0,0],[1.4,.07,1],BLUE),box([1.55,0,0],[1.4,.07,1],BLUE)],(0,1.1,0),anim("Before reentry","The heat shield",move=[1.8,-.4,-1],spin=[0,0,30]));shotspace("Before reentry",(0,2.4,-.3),11)
new("reentry");space();planet("earth",(0,-.3,-6),5);orion((0,2.6,0),anim("The heat shield","On April tenth",move=[0,-.55,0],spin=[0,0,-12]),service=False);group("plasma_glow",[ball([0,0,0],[1.6,.45,.9],ORANGE,glow=.8),ball([0,.03,.3],[1.3,.28,.7],GOLD,glow=.7)],(0,1.85,0),anim("The heat shield","On April tenth",move=[0,-.5,0],fromScale=[.85,1,.8],toScale=[1.2,1,1.2]));shotspace("The heat shield",(0,2.6,-1),12)
new("parachutes");group("ocean",[box([0,.0,0],[30,.06,30],BLUE)],(0,0,-5));orion((0,2.4,0),anim("On April tenth","Recovery teams",move=[0,-1.6,0]),service=False)
for x in [-1.3,0,1.3]:
    group("main_parachute",[ball([0,0,0],[.83,.36,.8],WHITE),ball([0,.04,.1],[.42,.36,.7],RED),cyl([0,-.8,0],.016,.016,1.65,WHITE)],(x,4.2,-.1),anim("On April tenth","Recovery teams",move=[0,-1.6,0]))
shot("On April tenth",(0,2.7,-.6),13,pitch=5)
new("recovery");group("ocean",[box([0,0,0],[30,.06,30],BLUE)],(0,0,-5));orion((-.6,.75,.1),service=False);group("recovery_ship",[box([0,.45,0],[4.5,.85,1.75],NAVY),box([0,1.2,0],[3.8,.65,1.4],SILVER),box([-.8,2,0],[1.3,.9,1.3],WHITE)],(1.8,0,-4),anim("Recovery teams","Their mission",move=[-1.1,0,.8]));shot("Recovery teams",(0,1.4,-1),14,pitch=12)
new("final_crew",True);group("mission_backdrop",[box([0,1.8,-2],[6.8,3.6,.2],BLUE)],(0,0,0));card("ARTEMIS II",(0,3.1,-1.8),4,.8);card("APRIL 1–10, 2026",(0,2.4,-1.8),4,.62)
for i,x in enumerate([-1.65,-.55,.55,1.65]):astronaut((x,0,.1),[ORANGE,BLUE,RED,GOLD][i],anim("Their mission",60,move=[0,.05,.15],spin=[0,(-1)**i*10,0]))
shot("Their mission",(0,1.5,-.5),10.5,pitch=6)
manifest=[]
for i,s in enumerate(q["shots"]):
    t=float(s["start"])
    manifest.append({"shot":i,"start":round(t,3),"phrase":s["storyPhrase"],"set":next(k["id"] for k in q["storySets"] if abs(k["x"]-s["anchor"][0])<30 and abs(k["z"]-s["anchor"][2])<30)})
assert len(q["storySets"])>=20 and len(q["shots"])>=21
assert all(a["start"]<b["start"] for a,b in zip(manifest,manifest[1:]))
assert sum("anim" in x for x in q["props"])>=20
(p/"short.json").write_text(json.dumps(q,indent=2))
(p/"story_coverage.json").write_text(json.dumps(manifest,indent=2))
print("STORY COVERAGE:",len(q["shots"]),"shots;",len(q["storySets"]),"sets;",sum("anim" in x for x in q["props"]),"animated prop groups")
