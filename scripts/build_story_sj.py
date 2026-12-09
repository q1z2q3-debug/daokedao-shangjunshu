# -*- coding: utf-8 -*-
"""故事图 v2 生成器：导读四格 + 分幕（场景/对白/后果/史源）+ 一线 + 余波 + 读法。
用法：python3 scripts/build_story_sj.py            # 生成 DATA 里全部
      python3 scripts/build_story_sj.py sj012a     # 只生成一张
"""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """html,body{margin:0;padding:0;background:#F7F4EE;color:#3A322A;
 font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;-webkit-font-smoothing:antialiased}
.page{max-width:880px;margin:0 auto;padding:42px 40px 52px;box-sizing:border-box}
.head{border-bottom:1px solid #DCD5C8;padding-bottom:16px}
.kicker{font-size:11.5px;letter-spacing:.26em;color:#9A4B2A}
h1{font-size:27px;margin:10px 0 6px;letter-spacing:.06em;font-weight:600}
.sub{font-size:13px;color:#7C6D5C;letter-spacing:.04em;line-height:1.7}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#E4DCCD;border:1px solid #E4DCCD;margin:20px 0 26px}
.meta div{background:#FBF8F1;padding:11px 13px}
.meta b{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A4B2A;font-weight:500;margin-bottom:5px}
.meta span{font-size:12.5px;color:#3A322A;line-height:1.6}
.act{position:relative;border:1px solid #E2D9C8;background:#FBF8F1;padding:20px 22px 18px;margin:0 0 18px}
.act:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#C9BFAC}
.act-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px dashed #E2D9C8;padding-bottom:10px;margin-bottom:12px}
.no{font-size:11px;letter-spacing:.16em;color:#9A4B2A;border:1px solid #D9B39C;padding:2px 7px;white-space:nowrap}
.act-hd h2{font-size:15.5px;margin:0;letter-spacing:.04em;font-weight:600;flex:1}
.when{font-size:11.5px;color:#8A7E6D;letter-spacing:.04em;white-space:nowrap}
.scene p{font-size:15px;line-height:1.98;margin:0 0 9px;text-align:justify;text-justify:inter-ideograph}
.dlg{margin:12px 0 4px;padding:0 0 0 14px;border-left:2px solid #C9BFAC}
.dlg .who{display:block;font-size:11.5px;letter-spacing:.1em;color:#9A4B2A;margin-bottom:3px}
.dlg .say{font-size:14.5px;line-height:1.85;color:#41382F;display:block}
.act.has-dlg .dlg{border-left-color:#D9B39C}
.step{margin:12px 0 4px;border:1px solid #E4DCCD;background:#F7F2E8}
.step div{padding:9px 13px;border-bottom:1px solid #EDE6DA;font-size:13.5px;line-height:1.8;color:#4A4038}
.step div:last-child{border-bottom:none}
.step em{font-style:normal;color:#9A4B2A;margin-right:10px;letter-spacing:.08em}
.effect{margin:14px 0 0;padding:9px 13px;background:#F2ECE0;font-size:13px;line-height:1.8;color:#5A4C3D}
.effect b{color:#9A4B2A;font-weight:600;letter-spacing:.08em;margin-right:8px}
.src{margin:11px 0 0;font-size:12px;line-height:1.8;color:#8A7E6D}
.src b{color:#6B6155;font-weight:600;letter-spacing:.08em;margin-right:8px}
.tl{margin:30px 0 26px;padding:0 6px}
.tl-h{font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:14px}
.tl-track{position:relative;display:flex;justify-content:space-between;padding-top:14px}
.tl-track:before{content:"";position:absolute;left:4%;right:4%;top:5px;height:1px;background:#DCD5C8}
.tl-item{position:relative;flex:1;text-align:center;padding:0 4px}
.tl-item:before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border-radius:50%;background:#9A4B2A}
.tl-item em{display:block;font-style:normal;font-size:11px;color:#9A4B2A;letter-spacing:.06em;margin-bottom:4px}
.tl-item span{font-size:12px;line-height:1.65;color:#5A4C3D}
.after{border-top:1px solid #DCD5C8;border-bottom:1px solid #DCD5C8;padding:16px 0;margin:0 0 22px}
.after b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:8px;font-weight:600}
.after p{font-size:14.5px;line-height:1.95;margin:0;text-align:justify}
.howto{background:#FBF8F1;border:1px solid #E2D9C8;padding:16px 20px}
.howto b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:9px;font-weight:600}
.howto ol{margin:0;padding-left:18px}
.howto li{font-size:13.5px;line-height:1.9;color:#4A4038;margin-bottom:5px}
.foot{margin-top:24px;font-size:11.5px;color:#8A7E6D;letter-spacing:.06em;line-height:1.8}
@media (max-width:640px){.page{padding:26px 20px 36px}.meta{grid-template-columns:repeat(2,1fr)}h1{font-size:22px}.tl-track{flex-direction:column;gap:18px;padding-top:0}.tl-track:before{display:none}.tl-item:before{display:none}.tl-item{text-align:left}}"""

DOC = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>图一 · 故事图 · %(title)s</title>
<style>
%(css)s
</style>
</head>
<body>
<div class="page">
  <div class="head">
    <div class="kicker">图一 · %(kind)s　SHANGJUNSHU</div>
    <h1>%(title)s</h1>
    <div class="sub">%(sub)s</div>
  </div>
%(meta)s
%(acts)s
%(tl)s
<div class="after"><b>余波</b><p>%(after)s</p></div>
<div class="howto"><b>读法</b><ol>%(howto)s</ol></div>
  <div class="foot">%(foot)s</div>
</div>
</body>
</html>
"""


def story(cid, title, sub, meta, acts, tl, after, howto, foot, kind="故事图", tlhead="一线 · 本年前后"):
    m = "".join('<div><b>%s</b><span>%s</span></div>' % (k, v) for k, v in meta)
    a_html = []
    for i, a in enumerate(acts, 1):
        cls = "act has-dlg" if a.get("dlg") else "act"
        parts = ['<div class="%s">' % cls,
                 '  <div class="act-hd"><span class="no">%02d</span><h2>%s</h2><span class="when">%s</span></div>'
                 % (i, a["h"], a.get("when", ""))]
        parts.append('  <div class="scene">')
        for p in a.get("ps", []):
            parts.append("    <p>%s</p>" % p)
        if a.get("steps"):
            parts.append('    <div class="step">')
            for k, v in a["steps"]:
                parts.append('      <div><em>%s</em>%s</div>' % (k, v))
            parts.append('    </div>')
        for who, say in a.get("dlg", []):
            parts.append('    <div class="dlg"><span class="who">%s</span><span class="say">「%s」</span></div>' % (who, say))
        parts.append("  </div>")
        if a.get("effect"):
            parts.append('  <div class="effect"><b>后果</b>%s</div>' % a["effect"])
        if a.get("src"):
            parts.append('  <div class="src"><b>史源</b>%s</div>' % a["src"])
        parts.append("</div>")
        a_html.append("\n".join(parts))

    t = "".join('<div class="tl-item"><em>%s</em><span>%s</span></div>' % (k, v) for k, v in tl)
    tl_html = ('<div class="tl"><div class="tl-h">%s</div><div class="tl-track">%s</div></div>' % (tlhead, t)) if tl else ""
    h = "".join("<li>%s</li>" % x for x in howto)

    doc = DOC % dict(kind=kind, title=title, css=CSS, sub=sub, meta='<div class="meta">%s</div>' % m,
                     acts="\n".join(a_html), tl=tl_html, after=after, howto=h, foot=foot)
    open(os.path.join(ROOT, "assets/story/%s.html" % cid), "w", encoding="utf-8").write(doc)
    return len(doc)


DATA = {}


DATA["sj001a"] = dict(
    title="更法廷议",
    sub="SJ001　卷一 更法垦令　述事体｜事见《史记·商君列传》《新序·善谋》，本篇为秦廷实录",
    meta=[("时", "秦孝公初年（前 361 后）"), ("地", "秦之朝堂"), ("人", "孝公、公孙鞅、甘龙、杜挚"), ("体", "四问四答")],
    acts=[
        dict(h="平画", when="议国大计", ps=[
            "孝公新即位。秦僻在雍州，不与中国诸侯之会盟，诸侯卑秦。孝公下令国中求贤，卫鞅自魏入秦，因景监求见，说以强国之术。",
            "这一日不议事，议「法」。孝公把三个人叫到跟前：虑世事之变，讨正法之本，求使民之道。",
        ], dlg=[("孝公", "代立不忘社稷，君之道也；错法务明主长，臣之行也。今吾欲变法以治，更礼以教百姓，恐天下之议我也。")],
           effect="问题一出口，就把「变不变」摆成了「敢不敢担议论」。",
           src="《商君书·更法》；《史记·商君列传》"),
        dict(h="商鞅立论", when="第一次对", ps=[
            "商鞅不劝他「别怕议论」，而是把「议论」从决策里划出去：疑行无成，疑事无功。",
            "他说了三层：行高于人者必见非于世；虑独于人者必见毁于民；民可与乐成，不可与虑始。末了引郭偃之法一句，把「不谋于众」变成古有之训。",
        ], dlg=[("公孙鞅", "法者，所以爱民也；礼者，所以便事也。是以圣人苟可以强国，不法其故；苟可以利民，不循其礼。")],
           effect="孝公应声曰「善」——第一次表态，尚未定案。",
           src="《商君书·更法》"),
        dict(h="甘龙之守", when="第二次对", ps=[
            "甘龙不驳「利民」，他驳「变」本身：圣人不易民而教，知者不变法而治。",
            "他的道理是「吏习而民安」——守成之论的核，不在古，在「不乱」。",
        ], dlg=[("甘龙", "今若变法，不循秦国之故，更礼以教民，臣恐天下之议君，愿孰察之。")],
           effect="把「议论」从君王的顾虑，抬成「臣恐」的忠告。",
           src="《商君书·更法》"),
        dict(h="商鞅再破", when="第三次对", ps=[
            "商鞅先给对手定位：你所说的是「世俗之言」；常人安于故习，学者溺于所闻。这两种人可以居官守法，不可以论法外之意。",
            "再举史：三代不同礼而王，五霸不同法而霸。于是推出分层——知者作法，愚者制焉；贤者更礼，不肖者拘焉。",
        ], dlg=[("公孙鞅", "拘礼之人不足与言事，制法之人不足与论变。君无疑矣。")],
           effect="对手被移出「议法」的资格，而不是被说服。",
           src="《商君书·更法》"),
        dict(h="杜挚之折", when="第四次对", ps=[
            "杜挚换了算法：不谈古今，谈成本。利不百，不变法；功不十，不易器。",
            "再补一句最稳的：法古无过，循礼无邪。这不是保守，这是把风险归零的说法。",
        ], dlg=[("杜挚", "臣闻法古无过，循礼无邪。君其图之。")],
           effect="守成论在此处最有力：不是不该变，是「变了未必更好」。",
           src="《商君书·更法》"),
        dict(h="以时破古", when="第五次对", ps=[
            "商鞅不问「古好不好」，只问「哪个古」：前世不同教，何古之法？帝王不相复，何礼之循？",
            "列伏羲神农、黄帝尧舜、文武三代，各当时而立法，因事而制礼。古既各不相同，「法古」便无从说起。",
        ], dlg=[("公孙鞅", "治世不一道，便国不法古。故汤武不循古而王，夏殷不易礼而亡。反古者不可非，而循礼者不足多。")],
           effect="守成论的支点被抽掉：它要法的「古」，本就不存在一个统一的古。",
           src="《商君书·更法》"),
    ],
    tl=[("前 361", "孝公即位，下令求贤"), ("前 359", "卫鞅入秦，说以强国之术"), ("是日", "四问四答，议定"), ("其后", "出垦草令，变法始")],
    tlhead="一线 · 议前议后",
    after="议毕，孝公不说「你们谁对」，只说一句「拘世以议，寡人不之疑矣」，随即出垦草令。道理说到这一步，剩下的是动作：法一出门，议论就不再是议论，而是「犯法」与「守法」。此篇因此成为全书的分水岭——前面是「说」，后面全是「做」。",
    howto=["先看四个人各在争什么：一个争「名」，一个争「断」，两个争「稳」。",
           "再看商鞅两次「换问题」：第一次把「天下议我」换成「疑与不疑」，第二次把「古可法否」换成「哪个古」。",
           "最后看孝公那句「不之疑矣」：它不是被说服，是自己下了决心——决策与论证，本是两件事。",
           "读毕自问：若我在场，我会站在哪一边？站的理由，是道理，还是安稳？"],
    foot="本书按：此篇无「术」，只有「议」与「断」；法家之初相，最直。　润泽说 道可道之商君书 · SJ001",
    kind="故事图",
)

DATA["sj002a"] = dict(
    title="垦令二十条",
    sub="SJ002　卷一 更法垦令　策式体｜非史事，为法令条列之结构",
    meta=[("体", "法令草案"), ("条", "二十条"), ("结", "条条以「草必垦矣」收"), ("法", "六路归一")],
    acts=[
        dict(h="治吏", when="第一条", ps=[
            "全篇第一条不写农，写官：无宿治。",
            "逻辑是一条链：政务不隔夜→奸官来不及谋私→百官不积压→农有余日→农不败→草必垦。",
        ], dlg=[("令", "无宿治，则邪官不及为私利于民，而百官之情不相稽。")],
           effect="先治执行者——这是全篇的次序，也是全书的次序。",
           src="《商君书·垦令》第一条"),
        dict(h="治税", when="第二条", ps=[
            "訾粟而税：按收成的粟量计税，不按顷亩。上壹则信，民平则慎。",
            "「慎则难变」四字是全篇枢纽：税公平，人才肯守业；肯守业，才不轻易改途。",
        ], steps=[("上壹","法令齐一，民信"),("民平","负担公平，民慎"),("难变","不轻易改业，壮民疾农")],
           effect="税制不是财政问题，是「人肯不肯留在田里」的问题。",
           src="《商君书·垦令》第二条"),
        dict(h="治途", when="第三至六条", ps=[
            "接下来四条，一条堵一路：不以外权爵任与官，堵请托；按食口之数赋而重使之，堵贵族食客；使商无得籴、农无得粜，堵商贾囤积；壹山泽，堵采捕之利。",
            "四条的句式相同：使某类人「无所于食」——断其食路，则必归于农。",
        ], effect="不劝导，只断粮；不改变想法，只改变处境。",
           src="《商君书·垦令》第三至六条"),
        dict(h="治刑", when="第十九条前后", ps=[
            "最后一闸是刑：重刑而连其罪。斗者、讼者、游者、费资者、巧谀恶心者，五民不生于境内。",
            "刑不是为罚，是为「不生」：让这五类人根本不出现。",
        ], dlg=[("令", "五民者不生于境内，则草必垦矣。")],
           effect="恐惧作最后一道闸；闸之后，才是那二十次「草必垦矣」。",
           src="《商君书·垦令》重刑条"),
        dict(h="验", when="二十条之后", ps=[
            "二十条，二十次「则草必垦矣」。同一句收尾，重复二十遍。",
            "这不是修辞，是验收标准：法有没有用，不看条文，看草有没有垦。",
        ], effect="把「法的效力」交给一个可数的结果——此亦全书之法的原型。",
           src="《商君书·垦令》全篇"),
    ],
    tl=[("前 359", "垦草令出"), ("数年", "秦地日辟"), ("其后", "农战并以爵禄为引"), ("始皇", "秦以农战并天下")],
    tlhead="一线 · 一条令的一生",
    after="垦令只用「堵」不用「引」。真正的农政要「引」，故有《农战》一篇以爵禄为饵。一逼一引，秦之农政才成全套；而逼者先立，引者后至——顺序里藏着法家的底色：先让人无路可走，再给他一条路。",
    howto=["数一数：二十条里，有几条在「治吏」，几条在「治民」，几条在「治商贾贵族」。",
           "看每条句法：条件、结果、验收三段。法令为何要写成这样？",
           "想一层：若你是秦吏，这二十条里哪一条最容易虚报？为什么？",
           "读毕自问：让人「无路可走」而务农，与让人「有利可图」而务农，哪一条能久？"],
    foot="本书按：垦令是全书最不可「读」而最可「用」的一篇——没有一句漂亮话，全是条件句。　润泽说 道可道之商君书 · SJ002",
    kind="策式图",
)

DATA["sj003a"] = dict(
    title="利出一孔",
    sub="SJ003　卷一 农战　论式体｜本篇非史事，为议论",
    meta=[("体", "论说"), ("纲", "利出一孔"), ("弊", "利出多孔，民避农战"), ("验", "百人农一人居者王")],
    acts=[
        dict(h="纲", when="开篇", ps=[
            "第一句立纲：君主劝民靠官爵，国家兴盛靠农战。",
            "立刻转折：今民求官爵，皆不以农战——纲立而弊现。",
        ], dlg=[("文", "国之所以兴者，农战也。"),("又", "今民求官爵，皆不以农战，而以巧言虚道。")],
           effect="纲一句，弊一句，全篇的张力就在这两句之间。",
           src="《商君书·农战》开篇"),
        dict(h="弊", when="中段", ps=[
            "多孔之弊，列举四路：学《诗》《书》求显、随从外权、事商贾、为技艺。",
            "四路的共同点：皆以避农战。豪杰走前两路，小民走后两路。",
        ], steps=[("谈说","得显"),("外权","得爵"),("商贾","得利"),("技艺","得食")],
           effect="路路皆通，则农战一路最苦——人不傻，必择其易。",
           src="《商君书·农战》「今境内之民皆曰」段"),
        dict(h="法", when="中段", ps=[
            "治之法：作壹。教民「皆作壹而得官爵」，不官无爵。",
            "国去言则民朴，民朴则不淫——先去言，后得朴。",
        ], dlg=[("文", "民见上利之从壹空出也，则作壹。")],
           effect="「壹空」是全书最形象的词：利只有一个孔，人只能往一处挤。",
           src="《商君书·农战》「善为国者」段"),
        dict(h="锋", when="「十者」段", ps=[
            "最锋利处：诗、书、礼、乐、善、修、仁、廉、辩、慧，国有十者，上无使守战。",
            "它不说这十样「不好」，只说这十样「换不来守战」。把文化直接换算成战力。",
        ], effect="换算是否成立是另一问题；换算本身，就是法家的思维。",
           src="《商君书·农战》十者段"),
        dict(h="本", when="末段", ps=[
            "最后一层归到君主：民之不农战，上好言而官失之也。",
            "法坏自上——君上先开一个口子，百孔随之而开。",
        ], dlg=[("文", "常官则国治，一务则国富。")],
           effect="把君主也放进法里，是法家难得的自我约束；而这约束只靠自觉。",
           src="《商君书·农战》「国待农战而安」段"),
    ],
    tl=[("前 359", "变法始，垦令先行"), ("数年", "农战授爵成制"), ("前 340", "河西之战，爵自战出"), ("后世", "科举一途，亦是一孔")],
    tlhead="一线 · 一孔之制的三百年",
    after="「利出一孔」不是一句口号，是一套工程：先把别的路堵死（垦令），再把唯一的路铺好（农战授爵），最后把君上自己也按在这条路上（上作壹）。三步缺一，法即虚设。三步俱全，其国无敌——而其民无路。",
    howto=["数一数：本篇列出「多孔」几路？每一路各得什么？",
           "「壹空」的「空」读作「孔」——这个比喻好在哪里？",
           "十者之论：他为什么把「仁」「廉」也算进去？",
           "想一想：一孔之制最怕什么变化？"],
    foot="本书按：本篇可与《垦令》对读——垦令以禁逼，农战以爵引；一逼一引，秦之农政乃全。　润泽说 道可道之商君书 · SJ003",
    kind="论式图",
)

DATA["sj004a"] = dict(
    title="断语成串",
    sub="SJ004　卷一 去强　格言体｜全篇无首尾，句句自立",
    meta=[("体", "断语／格言"), ("要", "削平其恃"), ("锋", "毒输于内"), ("反", "强力亦国力")],
    acts=[
        dict(h="总则", when="开篇", ps=[
            "第一句：以强去强者弱，以弱去强者强。",
            "「强」在此不是褒词，是「难制」——凡能不必靠国法而自立者，皆强。",
        ], dlg=[("文", "以强去强者弱，以弱去强者强。"),("又", "国为善，奸必多。")],
           effect="去强，不是削敌，是削平国内一切「不待法而自立」者。",
           src="《商君书·去强》开篇"),
        dict(h="财论", when="前段", ps=[
            "国富而贫治，曰重富，重富者强；国贫而富治，曰重贫，重贫者弱。",
            "富国须守俭法，贫国不可行奢政——同一句法，正反两面。",
        ], effect="法家视「奢」为国力之漏；富不是目的，富能守俭才是力量。",
           src="《商君书·去强》财论段"),
        dict(h="官论", when="中段", ps=[
            "农、商、官三者，国之常官；三官生虱官者六：岁、食、美、好、志、行。",
            "六虱之依托，不在民，在一人——在君主的欲。",
        ], steps=[("岁","岁计浮费"),("食","食禄冗滥"),("美","宫室美饰"),("好","玩好之供")],
           effect="国之蠹不在民而在上；这是全书少见的「向上问责」。",
           src="《商君书·去强》三官六虱段"),
        dict(h="毒论", when="末段", ps=[
            "国强而不战，毒输于内，礼乐虱官生，必削；国遂战，毒输于敌，必强。",
            "余力无出口，必转内耗；这是力学判断，不是道德判断。",
        ], effect="最精彩的洞见，也是最危险的洞见——它把战争当作社会压力的排泄口。",
           src="《商君书·去强》毒论段"),
        dict(h="十者", when="篇末", ps=[
            "礼、乐、《诗》、《书》、善、修、孝、悌、廉、辩——国有十者，上无使战，必削至亡。",
            "与《农战》同调，而语气更绝：把「去人之所以为人」推到极处。",
        ], effect="以战为唯一之验，则一切使人不肯战者，皆当去——包括羞耻与亲情。",
           src="《商君书·去强》篇末"),
    ],
    tl=[("前 359", "变法，宗室非军功不得属籍"), ("前 340", "河西大胜，强自战出"), ("前 221", "天下既一，无敌可输"), ("前 209", "戍卒叫，函谷举")],
    tlhead="一线 · 毒无所泄",
    after="「去强」削平了国内的每一个支点，只留下一个：国法与国家。「毒论」又把余力导向外面。两者合起来，是一台效率极高的机器，也是一台没有刹车的机器。天下既一，无敌可输，毒只能泄于内——徭役、宫室、刑戮，皆是它的形态。",
    howto=["「以强去强者弱」——两个「强」字，意思一样吗？",
           "六虱之中，「志」与「行」指什么？为什么也算蠹？",
           "「毒输于内」——找一个今天也成立的例子。",
           "若你是秦二世，天下已无敌人，你把这股「毒」往哪里放？"],
    foot="本书按：本篇格言体，宜一句一句咬，不宜求首尾一贯。　润泽说 道可道之商君书 · SJ004",
    kind="格言体",
)

DATA["sj005a"] = dict(
    title="七个阀门",
    sub="SJ005　卷二 说民　刻度体｜七组比值，一个算式",
    meta=[("体", "论说／刻度"), ("段", "七段"), ("数", "刑九赏一"), ("要", "不蓄力")],
    acts=[
        dict(h="八者", when="第一段", ps=[
            "辩慧是乱的帮手，礼乐是淫逸的凭据，慈仁是过失的母亲，任誉是奸邪的藏身处。",
            "四者各配一喻，合为八。八者成群，则民胜其政。",
        ], steps=[("赞","辩慧助乱"),("徵","礼乐为凭"),("母","慈仁生过"),("鼠","任誉藏奸")],
           effect="他把「好听的东西」一一指派了罪名——每一样都给出它助长的是什么。",
           src="《商君书·说民》第一段"),
        dict(h="善奸", when="第二段", ps=[
            "用善则民亲其亲，任奸则民亲其制。相合而回护者为善，相别而窥察者为奸。",
            "章善则过匿，任奸则罪诛——表彰善人，恶就被善人藏起来了。",
        ], dlg=[("文", "以良民治，必乱至削；以奸民治，必治至强。")],
           effect="全书最反直觉的一句：好人政治会亡国，因为好人互相回护。",
           src="《商君书·说民》第二段"),
        dict(h="难易", when="第三段", ps=[
            "国以难攻，起一取十；国以易攻，起十亡百。",
            "难，是耕战；易，是空言。国法驱民为难，力就聚；驱民为易，力就散。",
        ], effect="同一份人力，投在难处得十倍，投在易处失十倍——这是「刻度」的第一课。",
           src="《商君书·说民》第三段"),
        dict(h="刑赏", when="第四至五段", ps=[
            "罚重则爵尊，赏轻则刑威。刑九而赏一。",
            "重其轻者：轻罪重罚，轻者不生，则重者无从至——这叫治之于其治。",
        ], effect="轻罪重罚不是残忍，是「省刑」的算法：把小恶的成本抬到高于大恶的收益。",
           src="《商君书·说民》第四、五段"),
        dict(h="刑生德", when="第六至七段", ps=[
            "刑生力，力生强，强生威，威生德，德生于刑。",
            "国不蓄力，家不积粟：能生力又能杀力者，攻敌之国；只能生不能杀者，自攻之国。",
        ], dlg=[("文", "王者，国不蓄力，家不积粟。")],
           effect="把「德」的源头接到「刑」上；把「国富」定义为「力不留在国内」。",
           src="《商君书·说民》第六、七段"),
        dict(h="断", when="末段", ps=[
            "断家王，断官强，断君弱；日治者王，夜治者强，宿治者削。",
            "案子越在下面断越好——「治不听君，民不从官」：法自己会断。",
        ], effect="全书最「现代」的一条，也是全书最容易被忘的一条。",
           src="《商君书·说民》末段"),
    ],
    tl=[("变法初", "刑九赏一立"), ("秦律", "轻罪重刑入简"), ("秦并天下", "无处杀力"), ("二世", "力内转而溃")],
    tlhead="一线 · 力的收与放",
    after="七个阀门，问的是同一个问题：这个阀门开多大，力才不散？答案是一整套刻度：刑九赏一、重轻则刑去、令贫者富富者贫、断之于家。刻度之外，还有一个总开关：力要能放出去。放不出去，再准的刻度也只是延迟爆炸。",
    howto=["七段各对应一个「阀门」，你能给每个阀门起个名字吗？",
           "「以良民治，必乱至削」——他为什么说好人政治会亡国？",
           "「刑生力……德生于刑」——这条链子哪一环最容易断？",
           "「断家王，断君弱」——为什么案子越往下断越好？"],
    foot="本书按：本篇是全书最像操作手册的一篇——不问信不信，只问阀门开多大。　润泽说 道可道之商君书 · SJ005",
    kind="刻度体",
)

DATA["sj006a"] = dict(
    title="算地",
    sub="SJ006　卷二 算地　算数体｜先把地算清，再把人算清",
    meta=[("体", "算数／论说"), ("式", "民胜地→开；地胜民→徕"), ("要", "利出于地，名出于战"), ("末", "观俗立法")],
    acts=[
        dict(h="失衡", when="开篇", ps=[
            "世主之患：用兵不量力，治荒不度地。",
            "人与地是一对变量：民胜其地则务开，地胜其民则事徕。两种失衡，两个对策。",
        ], steps=[("民胜其地","务开"),("地胜其民","事徕")],
           effect="治国的第一步不是立法，是记账：地多少、人多少、差在哪一边。",
           src="《商君书·算地》开篇"),
        dict(h="任地", when="第二段", ps=[
            "任地之律：山林什一、薮泽什一、溪谷流水什一、都邑蹊道什四。",
            "待役之数：小亩五百足待一役；方土百里，出战卒万人。",
        ], effect="先秦最早的国土规划表；也是全书最容易被数字讹脱的一段。",
           src="《商君书·算地》任地段"),
        dict(h="名利", when="中段", ps=[
            "民之性：饥求食，劳求佚，苦索乐，辱求荣。名利所凑，则民道之。",
            "圣人不改人性，只改名利的出口：利出于地，名出于战。",
        ], dlg=[("文", "利出于地，则民尽力；名出于战，则民致死。")],
           effect="把「一孔」落成两条管道：利—地，名—战。此前的比喻，至此成了工程图。",
           src="《商君书·算地》名利段"),
        dict(h="五民", when="后段", ps=[
            "谈说之资在口，处士之资在意，勇士之资在气，技艺之资在手，商贾之资在身。",
            "五民加于国用，则田荒而兵弱——因为人人带着本钱，投靠外面的势家。",
        ], effect="他连「本钱」都分类算过：口、意、气、手、身。",
           src="《商君书·算地》五民段"),
        dict(h="俗本", when="末段", ps=[
            "度而取长，称而取重，权而索利：明君慎观此三者。",
            "观俗立法则治，察国事本则宜；不观时俗、不察国本，则法立而民乱。",
        ], dlg=[("文", "观俗立法则治，察国事本则宜。")],
           effect="法家少见的经验主义自白：法不可凭空立，须观俗、须察本。",
           src="《商君书·算地》末段"),
    ],
    tl=[("变法初", "垦草令出，开与徕并举"), ("数年", "地辟民聚"), ("秦昭王时", "巴蜀既入，地胜民"), ("始皇", "徙民实边，徕民之极")],
    tlhead="一线 · 开与徕",
    after="「算地」把治国变成了算术：地与人配不配，名利从哪出，五民各带什么本钱。算术的好处是可核查，坏处是可伪造——顷亩可虚报，功级可虚报，连「民数」也可虚报。秦制之精与秦制之弊，同在「以数为治」这四个字上。",
    howto=["民胜其地与地胜其民，各用什么对策？为什么对策不同？",
           "「利出于地，名出于战」——若改成「利出于商，名出于文」，秦会怎样？",
           "五民的「资」各在何处？他为什么要分类算这个？",
           "「观俗立法」与「不法古」矛盾吗？你怎么调和？"],
    foot="本书按：本篇是全书最「工程」的一篇；读时不妨把数字当草图看，不必当定论。　润泽说 道可道之商君书 · SJ006",
    kind="算数体",
)

DATA["sj007a"] = dict(
    title="三世一道",
    sub="SJ007　卷二 开塞　史论体｜上世中世下世，非退化，是换轨",
    meta=[("体", "史论／论说"), ("图", "三世"), ("硬语", "刑者义之本"), ("术", "藉刑以去刑")],
    acts=[
        dict(h="上世", when="第一世", ps=[
            "民知其母不知其父，其道亲亲而爱私。亲亲则别，爱私则险。",
            "民务胜而力征，争讼无正——贤者立中正，设无私，民乃说仁。",
        ], effect="上世的病是「别」与「险」；上世的药是「中正」。药到病除，也到了尽头。",
           src="《商君书·开塞》上世段"),
        dict(h="中世", when="第二世", ps=[
            "亲亲废，上贤立：贤者以相出为道，民多而无制，久而必乱。",
            "于是圣人作为土地、货财、男女之分——分定则立禁、立官、立君。",
        ], steps=[("分","土地货财男女"),("禁","立制"),("官","司禁"),("君","统一")],
           effect="全书的政治起源论就在这一句：先有「分」，才有「禁」，才有「官」，才有「君」。",
           src="《商君书·开塞》中世段"),
        dict(h="下世", when="第三世", ps=[
            "上贤废而贵贵立；贵贵者尊官。官既立，则一切归于一。",
            "三世并非彼此相反：民道弊而所重易，世事变而行道异。",
        ], dlg=[("文", "此三者非事相反也，民道弊而所重易也，世事变而行道异也。")],
           effect="不是前代错了，是前代的办法用到了尽头——这是全书最冷静的一句史观。",
           src="《商君书·开塞》三世总结"),
        dict(h="法", when="方法论", ps=[
            "圣人不法古，不脩今：法古则后于时，脩今则塞于势。",
            "两头都不许，只许「当时」；而变化之中有不变者，曰「绳」。",
        ], dlg=[("文", "圣人不法古，不脩今。")],
           effect="比《更法》更进一步：不只不学古，也不学「今」——只学「势」。",
           src="《商君书·开塞》「圣人不法古」段"),
        dict(h="倒置", when="中后段", ps=[
            "世俗所谓义，是立民所好、废其所恶；我所谓刑，是立民所恶、终得其好。",
            "「刑者，义之本也；而世所谓义者，暴之道也。」——次序彻底倒转。",
        ], effect="不是先有义再立刑，是刑立而后义生；世上便再无「不义之刑」可言。",
           src="《商君书·开塞》义刑段"),
        dict(h="术", when="末段", ps=[
            "刑九赏一；刑用于将过，则大邪不生；赏施于告奸，则细过不失。",
            "王者以赏禁，以刑劝；求过不求善，藉刑以去刑。",
        ], dlg=[("文", "藉刑以去刑。")],
           effect="全书最高、也最易被误用的一句：用刑的最终目的是不用刑。",
           src="《商君书·开塞》末段"),
    ],
    tl=[("上世", "亲亲爱私"), ("中世", "上贤说仁"), ("下世", "贵贵尊官"), ("秦", "以力为绳，终亦以力尽")],
    tlhead="一线 · 三世换轨",
    after="三世说的锋刃不在「变」，在「以何为绳」。商鞅答「绳」是准绳，而这条准绳在他手里最终只剩一条：力。以力为绳的世界，秩序随力的消长而消长——秦以力兴，亦以力尽。这是逻辑结论，不是道德判断。",
    howto=["三世各以什么立秩序？为什么每一世都会用到尽头？",
           "「不法古，不脩今」——两头都不学，学什么？",
           "「刑者，义之本也」——你同意吗？不同意的理由是什么？",
           "「藉刑以去刑」需要什么前提？缺了前提会怎样？"],
    foot="本书按：本篇是全书理论性最强的一篇——它给了秦制一套「历史哲学」。　润泽说 道可道之商君书 · SJ007",
    kind="史论体",
)

DATA["sj008a"] = dict(
    title="抟与杀",
    sub="SJ008　卷三 壹言　论式体｜聚得起，也放得出去",
    meta=[("体", "论说"), ("四不可", "制度治法国务事本"), ("二力", "抟力／杀力"), ("一归", "归心于壹")],
    acts=[
        dict(h="四不可", when="开篇", ps=[
            "制度不可不察，治法不可不慎，国务不可不谨，事本不可不抟。",
            "四者各有一效：化俗、官无邪、民应用、喜农乐战。",
        ], steps=[("制度时","化俗"),("治法明","官无邪"),("国务壹","民应用"),("事本抟","乐农战")],
           effect="立国的四根柱子，一根不齐，其余三根都立不稳。",
           src="《商君书·壹言》开篇"),
        dict(h="开塞", when="第二段", ps=[
            "上开公利而塞私门，以致民力；私劳不显于国，私门不请于君。",
            "开与塞是一对动作：开公利，塞私门——与垦令的堵、农战的引合用。",
        ], dlg=[("文", "上开公利而塞私门，以致民力。")],
           effect="三字诀至此齐备：开、塞、引。",
           src="《商君书·壹言》公利段"),
        dict(h="二力", when="第三段", ps=[
            "圣人治国，能抟力，能杀力。抟力以富国强兵，杀力以事敌劝民。",
            "聚而不化则不行，行而无富则生乱；塞而不开则民浑，浑而不用则力多而生虱。",
        ], effect="全书政治经济学的总纲：聚得起，也放得出去。",
           src="《商君书·壹言》二力段"),
        dict(h="齐", when="第四段", ps=[
            "能抟力而不能用者必乱，能杀力而不能抟者必亡；明君知齐二者则强。",
            "民壹则朴，朴则农，农则勤，勤则富；富者废之以爵，淫者废之以刑。",
        ], dlg=[("文", "能抟力而不能用者必乱，能杀力而不能抟者必亡。")],
           effect="「齐二者」是全书最危险的平衡术——一旦外无可散之处，聚即成内压。",
           src="《商君书·壹言》齐二者段"),
        dict(h="因世", when="末段", ps=[
            "不法古，不修今，因世而为之治，度俗而为之法。",
            "法不察民情而立之则不成；治宜于时而行之则不干。",
        ], dlg=[("文", "因世而为之治，度俗而为之法。")],
           effect="与「壹」相抵：民情万殊而法须一；秦制的解法是——度俗之大势，舍民之细情。",
           src="《商君书·壹言》末段"),
    ],
    tl=[("变法初", "垦草令，聚民力"), ("数年", "河西用兵，杀力于外"), ("前 221", "天下既一，无处杀力"), ("二世", "力内转而溃")],
    tlhead="一线 · 抟与杀的三十年",
    after="「壹言」写于秦国还在扩张的时候，故其言壮：聚起来，打出去。但它自己埋了一个扣子——「齐二者」。天下既一，无处可散，聚就成了内压。读此篇，最好把它当「扩张期的政治经济学」看：它的成立，有一个前提，外面还有地方。",
    howto=["四不可各对应什么效？缺一根会怎样？",
           "「抟力」与「杀力」分别靠什么手段？",
           "「开公利而塞私门」——先开还是先塞？为什么？",
           "「齐二者」在天下统一之后为什么失效？"],
    foot="本书按：本篇四不可、二力、一壹，皆可作图；是全书最「体系」的一篇。　润泽说 道可道之商君书 · SJ008",
    kind="论式图",
)

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
