from pathlib import Path
import sys,re
page=Path(sys.argv[1])/'index.html'
s=page.read_text()
for a,b in [('一句话描述你的世界的slogan','每唱起一段古咒，旅人便会记起一段别人的人生。'),('把你的概念场景放进来，点击可放大查看。','沿山谷古道走进森林，寻找咏雾中的旧神殿。'),('角色立绘、三视图或设定稿都可以放这里。','巡迹人、提灯人和药师结伴前往北岭。'),('<a href="#video">宣传短片','<a href="#ui">界面设计</a>\n<a href="#video">宣传短片'),('class="num">04','class="num">05')]:
 s=s.replace(a,b)
cards=''
for i,title in enumerate(['主标题界面','探索界面','角色档案','世界档案','咏歌记录','物品图鉴','界面组件与配色'],1):
 cards+=f'<figure class="card lightbox-item"><img loading="lazy" src="assets/ui/0{i}.jpg" alt="{title}"/><figcaption><span>{title}</span></figcaption></figure>\n'
ui="""<section class="section" id="ui">
<div class="section-head"><div class="section-banner"><img src="assets/world/hero-forest.jpg" alt=""/><div class="banner-shade"></div>
<div class="banner-title"><span class="num">04</span><h2>界面设计</h2><p>在旅途中辨认方位，翻阅同伴档案，查找咏歌的来历。</p></div></div></div>
<div class="gallery" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">"""+cards+"</div></section>\n"
if 'id="ui"' not in s:s=s.replace('<section class="section" id="video">',ui+'<section class="section" id="video">')
page.write_text(s)
