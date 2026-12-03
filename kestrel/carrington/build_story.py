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
js.write_text(text)
r=stage/"render.mjs"; st=r.read_text(); old="['house', 'box', 'crate', 'barrel', 'wall', 'tree', 'post', 'plane', 'model']"
assert old in st;r.write_text(st.replace(old,old[:-1]+", 'story']",1))
# Cinematic story palette: same ink and painted materials, but each event gets its own real set.
q.update(props=[],characters=[],shots=[],storySets=[],shadowMap=2048,end=60,fps=30,captions={"wordsPer":1})
q["ground"]["size"]=500
q["ground"]["repeat"]=[90,90]
q["lighting"]=[{"t":0,"mood":"day"},{"t":"say:You see","mood":"night","fade":.65},{"t":"say:Today a historical","mood":"day","fade":.7}]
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
def new(name):
    global X,Z,SID
    i=len(q["storySets"]);X=(i%5-2)*72;Z=(i//5-2)*72;SID=f"{i:02d}_{name}"
    q["storySets"].append(dict(id=SID,x=X,z=Z))
def building(x,z,w=4,h=4,d=4,collapse=None):
    parts=[box([0,h/2,0],[w,h,d],BRICK),box([0,h+.13,0],[w+.24,.26,d+.24],INK)]
    for yy in [1.4,2.8]:
        if yy>h-.3:continue
        for xx in [-w*.28,w*.28]:
            parts.extend([box([xx,yy,d/2+.025],[.85,.98,.09],CREAM),box([xx,yy,d/2+.08],[.68,.79,.06],BLUE),box([xx,yy,d/2+.13],[.06,.79,.04],INK)])
    parts.append(box([0,.72,d/2+.08],[.85,1.44,.13],WOOD))
    group("brick_warehouse",parts,(x,0,z),collapse)
def street(n=2):
    for i in range(n):
        building(-5-i*2,-5-i*4,4,4.2,4)
        building(5+i*2,-6-i*4,4,4.5,4)
    prop("crate",[-2,0,-2.6],size=.65)
    prop("barrel",[3,0,-3],r=.36,h=.9)
def tank(pos=(0,0,-4),r=4.0,h=4.55,broken=False,col=BROWN,open_top=False):
    # Proportional illustrative model; full tank dimensions named by narration.
    arc=math.pi*1.5 if broken else math.pi*2
    parts=[cyl([0,h/2,0],r,r,h,col,open=broken or open_top,theta=math.pi*.25,arc=arc)]
    for y in [.08,h*.32,h*.64,h-.1]:
        parts.append(cyl([0,y,0],r+.035,r+.035,.095,INK,open=broken or open_top,theta=math.pi*.25,arc=arc))
    if not broken and not open_top:parts.append(cyl([0,h+.08,0],r+.06,r+.06,.16,INK))
    if broken or open_top:parts.append(cyl([0,h*.46,0],r*.96,r*.96,h*.9,SYRUP))
    group("steel_tank",parts,pos)
def flood(pos,span=4,depth=3,crest=1.3,a=None):
    parts=[ball([0,.13,0],[span,.25,depth],SYRUP,rough=.34)]
    for i in range(-3,4):
        x=i*span/3.5;y=crest*(.52+.1*math.cos(i*2))
        parts.append(ball([x,y,depth*.55],[span*.31,y,depth*.42],BROWN,rough=.34))
        parts.append(ball([x,y*1.65,depth*.78],[span*.24,.14,depth*.2],LIGHT,rough=.45))
    group("moving_molasses_wave",parts,pos,a)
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
def bucket(pos,paint=False,a=None):
    parts=[cyl([0,.28,0],.32,.24,.56,STEEL,open=True),cyl([0,.47,0],.285,.285,.05,BROWN if paint else SYRUP),ring([0,.55,0],.32,.025,INK)]
    group("bucket",parts,pos,a)
def drips(x,z,top=2.5,start=12,end=17):
    for i in range(5):
        dx=x+(i-2)*.11
        group("leaking_syrup_drop",[ball([0,0,0],[.065,.15,.07],SYRUP,rough=.3)],(dx,top-i*.15,z),dict(t0=start+i*.18,t1=end,move=[0,-top+.17,0],linear=True))
    group("leak_trail",[box([0,top*.49,0],[.12,top*.97,.06],SYRUP)],(x,0,z))
def desk(pos):
    parts=[box([0,.86,0],[2.6,.15,1.1],WOOD)]
    for x in [-1.15,1.15]:
        for z in [-.42,.42]:parts.append(box([x,.4,z],[.13,.8,.13],INK))
    parts+=[box([.25,.96,.04],[1.1,.035,.66],CREAM),box([.24,.99,.04],[.9,.02,.055],BLUE),box([-.85,.98,-.1],[.22,.22,.2],STEEL)]
    group("engineer_desk",parts,pos)

# Carrington episode: separate scene for each narration event.
q["moods"]["aurora"]=json.loads(json.dumps(q["moods"]["night"]))
q["moods"]["aurora"]["sun"]["intensity"]=2.8
q["moods"]["aurora"]["sun"]["color"]="#bbdfff"
q["moods"]["aurora"]["fill"]["intensity"]=2.0
q["moods"]["aurora"]["exposure"]=1.25
q["lighting"]=[{"t":0,"mood":"day"},{"t":"say:Soon an enormous","mood":"night","fade":.7},{"t":"say:The night sky","mood":"aurora","fade":.15},{"t":"say:But inside","mood":"day","fade":.5},{"t":"say:You see","mood":"night","fade":.5}]
GOLD="#e9a74d"; COPPER="#ad693a"; CYAN="#54c7cd"; DARK="#182943"; RED="#e05745"; GREEN="#7cd8ae"; PAPER="#f4e0b9"
def model(name,pos,height):
    prop("model",pos,file="models/"+name+".glb",height=height)
def room():
    group("room_wall",[box([0,2.2,0],[8,4.4,.24],CREAM),box([0,.15,.16],[8,.3,.09],WOOD)],(0,0,-3.7))
    for x in [-2.8,2.8]:
        group("window",[box([0,1.65,0],[1.55,2.1,.09],BLUE),box([0,1.65,.08],[.08,2.1,.1],WOOD),box([0,1.65,.08],[1.55,.08,.1],WOOD)],(x,0,-3.49))
def machine(pos=(0,0,-.8)):
    desk(pos);model("telegraph",(pos[0],.95,pos[2]),.55)
def battery(pos,a=None):
    group("battery",[box([0,.18,0],[.9,.36,.55],INK),cyl([-.25,.42,0],.08,.08,.12,COPPER),cyl([.25,.42,0],.08,.08,.12,COPPER)],pos,a)
def darkwall(color=DARK):
    group("space_backdrop",[box([0,5,0],[24,10,.15],color)],(0,0,-5.8))
    for i in range(40):
        rng=random.Random(i+37)
        group("star",[ball([0,0,0],[.028,.028,.028],PAPER)],(rng.uniform(-9,9),rng.uniform(.3,9),-5.45))
def globe(pos,r=1.6):
    group("earth",[ball([0,r,0],[r,r,r],BLUE),ball([-.53,r+.38,r*.76],[.48,.55,.21],GREEN),ball([.47,r-.4,r*.79],[.48,.65,.17],GREEN),ball([.82,r+.66,r*.49],[.47,.31,.18],GREEN)],pos)
def sun(pos,r=1.4):
    group("sun",[ball([0,r,0],[r,r,r],GOLD,rough=.5)]+[ball([math.cos(i)*r*.63,r+math.sin(i)*r*.63,r*.65],[.18,.12,.12],RED) for i in range(10)],pos)
def spark(pos,a,b):
    for i in range(5):
        group("electric_spark",[box([0,.12,0],[.055,.45,.055],GOLD,rot=[0,0,i*40-80])],(pos[0]+.07*i,pos[1],pos[2]),anim(a,b,fromScale=[.25,.25,.25],toScale=[1,1,1],pulse=.12))
def wire(x0,x1,y,z,col=COPPER):
    group("wire",[box([(x0+x1)/2,y,0],[abs(x1-x0),.045,.045],col)],(0,0,z))
new("hook");room();machine();battery((1.8,.95,-.8),anim(0,"And the reason",move=[1.1,0,0]));spark((0,1.55,-.5),0,"And the reason")
h=actor("operator",(-1.7,0,.4),face="shocked")
shot(0,(0,1.45,-.5),8,pitch=10,actions=[action(h,0,pose={"armR":-95},shake=.5)])
new("mystery");room();machine();battery((2,.95,-.8));card("NO BATTERY POWER",(0,2.5,-3.4),3.8,.75);spark((0,1.5,-.5),"And the reason","On September first")
shot("And the reason",(0,1.5,-.8),7.8,pitch=10)
new("observatory");room();model("telescope",(0,0,-1.4),2.4);h=actor("astronomer",(-1.8,0,.2),face="neutral");card("SEPTEMBER 1 · 1859",(0,3.1,-3.4),4,.8)
shot("On September first",(0,1.5,-1),9.5,actions=[action(h,0,pose={"armR":-80,"head":-12})])
new("solar_flare");darkwall();sun((0,0,-1.7),1.65)
for i in range(7):
    group("solar_plasma",[ring([0,0,0],.35+i*.07,.075,RED,[0,0,i*8])],(.9+i*.12,2.75+i*.13,-.2),anim("when an exceptionally","Soon an enormous",move=[.5,.65,0],fromScale=[.15,.15,.15],toScale=[1,1,1]))
shot("when an exceptionally",(0,1.9,-.8),8.7,pitch=6)
new("space_storm");darkwall();sun((-2.2,0,-3),1.1);globe((2.3,0,-1.4),.95)
for i in range(10):
    group("solar_particles",[ball([0,0,0],[.16,.065,.065],GOLD)],(-1.6+i*.12,1.3+math.sin(i)*.45,-1.4),anim("Soon an enormous","The night sky",move=[3.2,0,0],linear=True))
shot("Soon an enormous",(0,1.25,-1.5),11,pitch=6)
new("aurora_city");darkwall("#506d91");street(2)
for i in range(12):
    x=-5+i*.9
    group("aurora_ribbon",[box([0,0,0],[.48,2.5,.13],GREEN if i%2 else RED,rot=[0,0,10*math.sin(i)])],(x,5.1+math.sin(i*.75)*.7,-5.3),anim("The night sky","But inside",move=[.2,math.sin(i)*.4,0],pulse=.22))
h=actor("witness",(0,0,.1),face="shocked");shot("The night sky",(0,3.2,-2.5),15,pitch=4,actions=[action(h,0,pose={"armL":80,"head":-15})])
new("telegraph_station");room();machine();h=actor("operator",(1.65,0,.2),face="confused");card("TELEGRAPH OFFICE",(0,3.1,-3.4),3.8,.7)
shot("But inside",(0,1.35,-.9),9.1,actions=[action(h,0,pose={"armL":70})])
new("sparks");room();machine();battery((1.8,.95,-.8));spark((0,1.5,-.5),"Electrical equipment","Two operators");h=actor("operator",(-1.7,0,.1),face="shocked")
shot("Electrical equipment",(0,1.4,-.7),7.6,actions=[action(h,0,pose={"armR":-85},shake=1.1)])
new("two_stations");room();desk((-1.6,0,-1));desk((1.6,0,-1));model("telegraph",(-1.6,.95,-1),.48);model("telegraph",(1.6,.95,-1),.48);card("BOSTON",(-1.7,2.7,-3.4),1.8,.7);card("PORTLAND",(1.7,2.7,-3.4),1.8,.7)
a=actor("boston",(-1.8,0,.2),face="neutral");b=actor("portland",(1.8,0,.2),face="neutral",flip=True)
shot("Two operators",(0,1.5,-1),11.5,actions=[action(a,0,pose={"armR":-75}),action(b,.5,pose={"armL":75})])
new("disconnect");room();machine();battery((1.3,.95,-.8),anim("decided to disconnect","But their machines",move=[1.45,0,0]));h=actor("operator",(-1.65,0,.2),face="nervous")
shot("decided to disconnect",(0,1.4,-.7),8.2,actions=[action(h,0,pose={"armR":-85})])
new("machine_works");room();machine();battery((2.5,.95,-.8));spark((0,1.5,-.5),"But their machines","You see");card("STILL WORKING",(0,2.65,-3.4),3.7,.72);h=actor("operator",(1.65,0,.1),face="happy")
shot("But their machines",(0,1.5,-.6),8.8,actions=[action(h,0,hop=.15,pose={"armL":85})])
new("magnetosphere");darkwall();globe((0,0,-1.8),1.5)
for i in range(4):
    group("field_loop",[ring([0,0,0],1.9+i*.26,.045,CYAN,[0,i*12,0])],(0,1.5,-1.6),anim("You see","inducing electrical",fromScale=[1,1,1],toScale=[1.4,.85,1],pulse=.08))
shot("You see",(0,1.6,-1.7),10.8,pitch=6)
new("induction");darkwall();globe((0,0,-3.5),1.25)
for x in [-3,-1,1,3]:
    prop("post",(x,0,-.3),h=2.1,color=WOOD)
wire(-3,3,1.95,-.3)
for i in range(6):
    group("induced_current",[ball([0,0,0],[.12,.08,.08],GOLD)],(-2.9+i*.38,1.95,-.25),anim("inducing electrical","For approximately",move=[3.1,0,0],linear=True))
card("INDUCED CURRENT",(0,3.1,-3),3.8,.65)
shot("inducing electrical",(0,1.75,-.7),10.5,pitch=8)
new("messages");room();machine();h=actor("operator",(-1.7,0,.2),face="happy");card("ABOUT TWO HOURS",(0,2.9,-3.4),4,.8)
for i in range(6):
    group("morse_pulse",[box([0,0,0],[.16 if i%2 else .42,.11,.10],GOLD)],(-2+i*.52,2.1,-1.5),anim("For approximately","Their machines had not",move=[.8,0,0],pulse=.06))
shot("For approximately",(0,1.6,-.8),9,actions=[action(h,0,pose={"armR":-90})])
new("final_reveal");darkwall();sun((0,0,-1.8),1.75);globe((2.6,0,.0),.6);card("THE SUN",(0,4.0,-2),3.6,.8)
shot("Their machines had not",(0,1.65,-1),9.7,pitch=4,zoom=5)
shot("Their new power",(0,2.0,-1.4),8.7,pitch=5,zoom=5)
manifest=[]
for i,s in enumerate(q["shots"]):
    manifest.append({"shot":i,"start":round(float(s["start"]),3),"phrase":s["storyPhrase"],"set":next(k["id"] for k in q["storySets"] if abs(k["x"]-s["anchor"][0])<30 and abs(k["z"]-s["anchor"][2])<30)})
assert len(q["storySets"])>=15 and len(q["shots"])>=16
assert all(a["start"]+.05<b["start"] for a,b in zip(manifest,manifest[1:])), manifest
(p/"short.json").write_text(json.dumps(q,indent=2))
(p/"story_coverage.json").write_text(json.dumps(manifest,indent=2))
print("STORY COVERAGE:",len(q["shots"]),"shots;",len(q["storySets"]),"sets")
