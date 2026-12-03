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
# 1: paradox — immediate wave in street, no talking-head opening.
new("hook_flood");street();flood((0,0,-4),3.7,2.7,1.4,anim(0,"Imagine walking",move=[0,0,4.1]));h=actor("dockworker",(-1.65,0,1.0),face="shocked")
shot(0,(0,1.1,-.4),8.4,pitch=15,zoom=5,actions=[action(h,0,face="shocked",pose={"armR":-80,"armL":70},to=world(-2.7,0,2.4),walk=True,over=2.8)])
# 2: period street, actual town establishing shot, walking character.
new("boston_1919");street(3);h=actor("dockworker",(-1.5,0,0),face="happy");card("BOSTON · 1919",(0,3.2,-4.5),3.8,.8)
group("period_cart",[box([0,.7,0],[1.4,.35,.9],WOOD),box([0,1.02,-.32],[1.4,.46,.12],WOOD),ring([-.62,.38,.02],.35,.075,INK,[0,90,0]),ring([.62,.38,.02],.35,.075,INK,[0,90,0])],(2,0,-1.8),anim("Imagine walking","Beside the crowded",move=[-1.6,0,0]))
shot("Imagine walking",(0,1.9,-3.0),12,yaw=12,pitch=9,actions=[action(h,0,to=world(1.7,0,-.5),walk=True,over=2.4)])
# 3: wide view of entire tank, human scale.
new("tank_scale");tank((0,0,-5.2),5.2,5.9,col=STEEL);h=actor("dockworker",(-2.1,0,.7));card("50 FEET TALL",(0,6.2,-4.7),3.6,.82)
shot("Beside the crowded",(0,3.1,-3),26,pitch=6,yaw=-9,zoom=2,actions=[action(h,0,pose={"armR":-115})])
# 4: cutaway tank interior filled with molasses.
new("tank_cutaway");tank((0,0,-3.2),3.4,4.6,broken=True,col=STEEL);card("2.3 MILLION GALLONS",(0,4.9,-.5),4.3,.83)
group("measurement_gauge",[box([0,1.8,0],[.22,3.6,.16],CREAM)]+[box([-.18,.3+i*.5,.04],[.34,.07,.15],INK) for i in range(7)],(2.6,0,.1))
shot("Inside are",(0,2.5,-1.3),17.5,pitch=14,yaw=-8,zoom=4)
# 5: visibly leaking seam, no giant tank background.
new("leaks");group("close_steel_wall",[box([0,1.8,0],[5.6,3.6,.3],STEEL),box([0,1.8,.19],[.12,3.6,.12],INK),box([0,2.3,.23],[5.6,.09,.12],INK)],(0,0,-1.5))
drips(0,-1.28,2.5,at("The tank has"),at("Children reportedly"));group("syrup_puddle",[ball([0,.05,0],[.85,.07,.45],SYRUP)],(0,0,-.8),anim("The tank has","Children reportedly",fromScale=[.2,1,.2],toScale=[1,1,1]))
shot("The tank has",(0,1.55,-.9),6.8,pitch=6,zoom=5,yaw=6)
# 6: children gathering syrup and carrying it away.
new("children_collect");group("tank_edge",[box([0,1.6,0],[5.4,3.2,.3],STEEL)],(0,0,-2));drips(-.8,-1.78,2.4,at("Children reportedly"),at("The company paints"))
bucket((-.8,0,-1.2));h=actor("child",(-1.25,0,-.15),height=1.0,face="happy");c=actor("second_child",(1.35,0,.1),height=.94,face="happy",flip=True)
bucket((1.0,0,.6),a=anim("Children reportedly","The company paints",move=[2,0,1]))
shot("Children reportedly",(0,.95,-.3),8.2,pitch=10,actions=[action(h,.1,pose={"armR":-65,"body":14}),action(c,.3,to=world(3.0,0,1.0),walk=True,over=2.6,pose={"armL":-55})])
# 7: paint physically covers the leak.
new("paint_coverup");group("gray_steel",[box([0,1.65,0],[5.6,3.3,.28],STEEL),box([0,1.65,.17],[.1,3.3,.07],INK)],(0,0,-1.8))
group("dark_leak",[box([0,1.15,.0],[.13,2.2,.035],SYRUP)],(0,0,-1.59))
group("fresh_brown_paint",[box([0,1.65,0],[4.8,3.15,.06],BROWN)],(-2.35,0,-1.54),anim("The company paints","Then on January",move=[2.35,0,0],fromScale=[.025,1,1],toScale=[1,1,1]))
group("paint_roller",[cyl([0,1.4,0],.09,.09,1.0,CREAM,rot=[0,0,90]),box([0,.72,0],[.07,1.35,.07],WOOD)],(-1.5,0,-1.27),anim("The company paints","Then on January",move=[3.1,0,0],pulse=.48))
bucket((-1.7,0,-.5),True);h=actor("painter",(1.75,0,.1),face="neutral")
shot("The company paints",(0,1.6,-.8),8.2,pitch=4,actions=[action(h,0,pose={"armR":-95}),action(h,1.1,pose={"armR":-35})])
# 8: steel ruptures, debris springs outward.
new("rupture");tank((0,0,-5.1),3.5,4.3,broken=True)
for i in range(5):
    group("ripped_steel_panel",[box([0,.65,0],[.85,1.3,.12],STEEL,rot=[0,0,i*8-16])],((i-2)*.42,.7,-1.75),anim("Then on January","A massive brown wave",move=[(i-2)*1.1,.7,3.2],spin=[45,35,i*28-50]))
flood((0,0,-1.6),2.2,1.4,1.1,anim("Then on January","A massive brown wave",move=[0,0,2.4],fromScale=[.12,.18,.12],toScale=[1,1,1]))
card("JAN 15 · 1919",(0,4.55,-2.0),3.5,.72)
shot("Then on January",(0,2.2,-1.4),14,pitch=9,zoom=6,yaw=5)
# 9: large wave travels down a new street.
new("wave_street");street(3);flood((0,0,-8),4.3,3.6,2.0,anim("A massive brown wave","Buildings collapse",move=[0,0,7.0]));h=actor("runner",(1.3,0,-.6),face="shouting")
shot("A massive brown wave",(0,1.6,-2.5),13,pitch=17,zoom=5,actions=[action(h,0,to=world(2.8,0,3.4),walk=True,over=1.45,pose={"armL":70,"armR":-80})])
# 10: actual building destruction and debris.
new("building_collapse");building(-2.2,-4.0,4,4.1,3.6,anim("Buildings collapse","Vehicles are swept",move=[-.25,-.6,.8],spin=[22,0,-22]));building(3.5,-5,3.5,4,3.5)
for i in range(8):
    group("falling_masonry",[box([0,.2,0],[.55,.4,.43],BRICK)],(-2+(i%4)*.4,2.2+(i//4)*.3,-2.7),anim("Buildings collapse","Vehicles are swept",move=[(i%4-1.5)*.7,-2.3,i*.26],spin=[i*36,10,i*22]))
flood((0,0,-3),3.6,2.8,1.3,anim("Buildings collapse","Vehicles are swept",move=[0,0,2.1]))
shot("Buildings collapse",(-.5,2,-2.4),12,pitch=12,yaw=8,zoom=3)
# 11: cart swept away, damaged elevated tracks.
new("railway_damage");street(1)
for x in [-3.5,3.5]:
    group("rail_support",[box([0,1.8,0],[.3,3.6,.3],INK)],(x,0,-3))
group("elevated_railway",[box([0,3.6,0],[8,.28,1.6],INK),box([0,3.82,.52],[8,.13,.1],STEEL),box([0,3.82,-.52],[8,.13,.1],STEEL)],(0,0,-3),anim("Even the elevated","People desperately",spin=[0,0,8],move=[.1,-.22,0]))
group("swept_cart",[box([0,.68,0],[1.6,.45,1.1],WOOD),ring([-.65,.34,0],.38,.075,INK,[0,90,0]),ring([.65,.34,0],.38,.075,INK,[0,90,0])],(-1,0,-.5),anim("Vehicles are swept","People desperately",move=[3,.3,2.5],spin=[15,28,-27]))
flood((0,0,-2),4.1,3,1.1)
shot("Vehicles are swept",(0,2.1,-1.1),14,pitch=10,yaw=-9)
# 12: people flee through a distinctly different alley.
new("escape");building(-4,-3,3,4,3);building(4,-4,3,4.4,3)
flood((0,0,-5),3,2.5,1.25,anim("People desperately","You see",move=[0,0,2.4]))
a=actor("runner1",(-1.2,0,.0),face="shouting");b=actor("runner2",(1.0,0,-.4),face="shocked",height=1.65)
shot("People desperately",(0,1.1,1.0),8.5,pitch=10,actions=[action(a,0,to=world(-2,0,2.5),walk=True,over=1.0,pose={"armL":60,"armR":-70}),action(b,0,to=world(2,0,2.3),walk=True,over=1.0,pose={"armL":55,"armR":-80})])
# 13: science demonstration. Two real channels, syrup travels different distances.
new("viscosity_lab");group("lab_bench",[box([0,.8,0],[5.6,.22,2],WOOD),box([-2.5,.35,0],[.2,.7,1.8],INK),box([2.5,.35,0],[.2,.7,1.8],INK)],(0,0,-1.8))
for x in [-1.45,1.45]:
    group("inclined_test_tray",[box([0,.18,0],[1.5,.12,2.1],CREAM,rot=[-12,0,0]),box([-.75,.29,0],[.09,.22,2.1],STEEL,rot=[-12,0,0]),box([.75,.29,0],[.09,.22,2.1],STEEL,rot=[-12,0,0])],(x,1.0,-1.8))
card("WARM",(-1.45,2.25,-2.4),1.6,.55,bg="#f9c58c");card("COLD",(1.45,2.25,-2.4),1.6,.55,bg="#c2dafa")
group("warm_fast_syrup",[ball([0,.04,0],[.53,.12,.38],SYRUP)],(-1.45,1.36,-2.4),anim("You see","As the syrup cools",move=[0,-.24,1.2],linear=True))
group("cold_slow_syrup",[ball([0,.04,0],[.47,.24,.38],SYRUP)],(1.45,1.36,-2.4),anim("You see","Emergency workers",move=[0,-.05,.28],linear=True))
shot("You see",(0,1.35,-1.5),9.0,pitch=24,yaw=0,zoom=2)
# 14: close-up of thickening material, footprint stuck.
new("sticky_syrup");group("thick_syrup",[ball([0,.05,0],[2.5,.15,2.2],SYRUP),ball([-.1,.18,.3],[1.05,.3,1.05],BROWN)],(0,0,-1))
h=actor("struggling_worker",(0,.15,-.5),face="nervous")
group("sticky_strands",[ball([-.3,.16,0],[.13,.35,.13],SYRUP),ball([.3,.12,0],[.16,.25,.15],SYRUP)],(0,0,-.5),anim("As the syrup cools","Emergency workers",fromScale=[1,.4,1],toScale=[1,1.7,1]))
card("VISCOSITY INCREASES",(0,2.65,-1.6),3.6,.65)
shot("As the syrup cools",(0,1.3,-.5),7.9,pitch=8,actions=[action(h,0,shake=2.4,pose={"body":12,"armR":-70,"legL":-22}),action(h,1.8,pose={"legL":12,"body":-7})])
# 15: rescue workers, rope and plank crossing.
new("rescue");street(1);flood((0,0,-3),3.5,2.8,.4)
group("rescue_plank",[box([0,.16,0],[.7,.18,5.3],WOOD)],(-1.0,0,-.1))
group("rescue_rope",[cyl([0,.95,0],.035,.035,3.0,CREAM,rot=[0,0,90])],(0,0,.7),anim("Emergency workers","Twenty-one people",move=[-.7,.1,0]))
a=actor("rescuer",(-1.45,.25,.5),face="neutral");b=actor("survivor",(1.3,.12,-.4),face="nervous")
shot("Emergency workers",(0,1.0,-.2),10.2,pitch=13,actions=[action(a,0,pose={"armR":-85,"body":-12}),action(b,.1,to=world(.1,.13,.6),walk=True,over=1.5,pose={"armL":75})])
# 16: respectful memorial count, no invented injury imagery.
new("human_cost");group("memorial_wall",[box([0,1.6,0],[5.8,3.2,.34],BLUE),box([0,.12,.1],[6.1,.24,.75],INK)],(0,0,-2.1))
card("21 LIVES LOST",(0,2.0,-1.87),4.0,.78);card("ABOUT 150 INJURED",(0,.85,-1.87),4.0,.78)
for i in range(7):
    group("memorial_light",[cyl([0,.16,0],.085,.085,.32,CREAM),ball([0,.36,0],[.035,.09,.035],"#ffb942")],(-1.5+i*.5,0,-1.0))
shot("Twenty-one people",(0,1.5,-1.4),10.3,pitch=4,zoom=2)
# 17: cleanup using shovels and carts.
new("cleanup");street(1);group("remaining_sludge",[ball([0,.05,0],[3.2,.13,2.1],SYRUP)],(0,0,-1.6),anim("Cleaning the neighborhood","Investigators eventually",fromScale=[1,1,1],toScale=[.45,.7,.45]))
h=actor("cleaner",(-.8,0,.4),face="neutral");group("moving_shovel",[box([0,.8,0],[.055,1.6,.055],WOOD,rot=[0,0,-24]),box([-.33,.11,0],[.42,.33,.14],STEEL)],(-.3,0,.3),anim("Cleaning the neighborhood","Investigators eventually",move=[.8,.2,-.25],spin=[0,0,-48],pulse=.18))
shot("Cleaning the neighborhood",(0,1.0,-.5),8.3,pitch=12,actions=[action(h,0,pose={"body":12,"armR":-65}),action(h,.8,pose={"body":-10,"armR":-105})])
# 18: investigators inspect rivets, then engineering desk.
new("investigation");group("steel_sample",[box([0,1.55,0],[3.5,3.1,.24],STEEL),box([0,1.55,.16],[.15,3.0,.09],INK)],(0,0,-2))
for j in range(8):group("steel_rivet",[ball([0,0,0],[.085,.085,.06],INK)],(.16,.35+j*.34,-1.81))
desk((1.8,0,.15));h=actor("inspector",(-1.3,0,.1),face="confused")
group("magnifier",[ring([0,1.2,0],.24,.045,CREAM,[0,0,0]),box([.17,.86,0],[.07,.5,.07],WOOD,rot=[0,0,30])],(-.5,0,-1.55),anim("Investigators eventually","The disaster becomes",move=[.7,.65,0]))
shot("Investigators eventually",(0,1.55,-.8),9.0,pitch=6,actions=[action(h,0,pose={"armR":-85,"head":8})])
new("engineering_lesson");desk((0,0,-.7));group("blueprint_board",[box([0,1.75,0],[4.4,2.5,.17],BLUE),box([0,1.75,.11],[3.6,1.75,.04],CREAM)],(0,0,-3.5))
card("DESIGN · INSPECT · VERIFY",(0,2.65,-3.33),3.8,.65)
for i in range(3):group("drawing_rivet",[ring([0,0,0],.15,.025,BLUE,[0,0,0])],(-.8+i*.8,1.5,-3.36))
h=actor("engineer",(1.6,0,-.2),face="neutral")
shot("The disaster becomes",(0,1.65,-1.4),9.5,pitch=5,actions=[action(h,0,pose={"armL":70}),action(h,1.4,pose={"armL":25})])
# 20: contemporary waterfront plaque.
new("modern_marker");group("waterfront",[box([0,.02,-6],[12,.05,9],BLUE),box([0,.15,-1.7],[12,.3,.55],STEEL)],(0,0,0))
for x in [-4,3]:group("modern_building",[box([0,2.2,0],[2.6,4.4,3],BLUE),box([0,2.2,1.52],[2.2,3.9,.05],"#97b3c3")],(x,0,-7))
group("historical_marker",[box([0,.72,0],[.16,1.44,.16],STEEL),box([0,1.55,0],[2.6,1.1,.14],WOOD)],(0,0,.2));card("GREAT MOLASSES FLOOD",(0,1.43,.3),2.5,.64)
shot("Today a historical",(0,1.2,-.6),9.0,pitch=4,yaw=-7,zoom=4)
# 21: reveal past warning signs, return to a different close-up; final paint twist.
new("final_reveal");group("warning_steel",[box([0,1.8,0],[5.6,3.6,.28],STEEL),box([0,1.8,.18],[.13,3.6,.07],INK)],(0,0,-1.8))
drips(0,-1.56,2.7,at("But the most"),at("Someone had simply"))
group("paint_cover_final",[box([0,1.8,0],[5.5,3.6,.07],BROWN)],(-2.72,0,-1.49),anim("Someone had simply",60,move=[2.72,0,0],fromScale=[.015,1,1],toScale=[1,1,1]))
group("final_paint_roller",[cyl([0,1.5,0],.12,.12,1.4,CREAM,rot=[0,0,90]),box([0,.75,0],[.09,1.5,.09],WOOD)],(-2,0,-1.27),anim("Someone had simply",60,move=[4,0,0],pulse=.25))
shot("But the most",(0,1.7,-1.0),8.0,pitch=4,zoom=4)
shot("The danger",(0,1.65,-1.0),6.6,pitch=3,zoom=3)
# Explicit story coverage manifest and validation, not merely camera brightness.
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
