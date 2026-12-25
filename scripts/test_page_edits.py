#!/usr/bin/env python3
"""Checks for page_edits.py: how edits made on the site and later updates to the same page are merged. Run: python3 scripts/test_page_edits.py"""
import sys

import page_edits as pe

bad = []


def t(name,b,e,c,want=None,clashes=0,contains=(),absent=()):
    h,cl=pe.merge(b,e,c)
    ok=(want is None or pe.key(pe.parse(h))==pe.key(pe.parse(want))) and len(cl)==clashes and all(x in h for x in contains) and not any(x in h for x in absent)
    print('ok ' if ok else 'BAD',name); 
    if not ok:
        print('   ', h, '\n   ', cl)
        bad.append(name)


B='<div class="mw-parser-output"><h2 id="a">Trials</h2><p>One 5-year OS 70%.</p><ul><li>Alpha trial<ul><li>arm 1</li><li>arm 2</li></ul></li><li>Beta trial</li></ul><p>Two.</p></div>'
r=lambda s,*p:[s:=s.replace(a,b) for a,b in p][-1]
t('no update',B,r(B,('Two.','Zwei.')),B,r(B,('Two.','Zwei.')))
box='</h2><aside class="neoro-update"><div class="neoro-update-label">NeoRO update · 2026-12-24</div><ul><li>New RCT</li></ul></aside>'
t('box added above edited passage',B,r(B,('One 5-year','A 5-year')),r(B,('</h2>',box)),r(B,('</h2>',box),('One 5-year','A 5-year')))
t('two edits same passage -> clash',B,r(B,('70%','71%')),r(B,('70%','68%')),r(B,('70%','71%')),1)
t('same change both',B,r(B,('70%','71%')),r(B,('70%','71%')),r(B,('70%','71%')))
t('nested arm edits',B,r(B,('arm 1','arm one')),r(B,('arm 2','arm two')),r(B,('arm 1','arm one'),('arm 2','arm two')))
t('delete vs untouched',B,r(B,('<li>Beta trial</li>','')),r(B,('Two.','Three.')),r(B,('<li>Beta trial</li>',''),('Two.','Three.')))
t('delete vs update -> clash',B,r(B,('<li>Beta trial</li>','')),r(B,('Beta trial','Beta trial, 10-year results')),r(B,('<li>Beta trial</li>','')),1)
t('edit vs update removed -> clash',B,r(B,('Beta trial','Beta trial (mine)')),r(B,('<li>Beta trial</li>','')),r(B,('Beta trial','Beta trial (mine)')),1)
t('both add li',B,r(B,('<li>Beta trial</li>','<li>Beta trial</li><li>Mine</li>')),r(B,('<li>Beta trial</li>','<li>Beta trial</li><li>Theirs</li>')),contains=['Mine','Theirs'])
G=r(B,('</h2>',box))
t('box date changes, box deleted by CD: no clash',G,B,G.replace('2026-12-24','2027-01-05'),B)
t('box date changes, li edited',G,G.replace('New RCT','New RCT 2'),G.replace('2026-12-24','2027-01-05'),G.replace('New RCT','New RCT 2').replace('2026-12-24','2027-01-05'))
t('link only update + text edit',B.replace('Two.','See <a href="x">Two</a> now.'),B.replace('Two.','See <a href="x">Two</a> right now.'),B.replace('Two.','See <a href="y">Two</a> now.'),B.replace('Two.','See <a href="y">Two</a> right now.'))
F='<figure class="neoro-img neoro-right" style="width: 300px"><img src="../assets/edits/1.jpg" alt=""><figcaption>c</figcaption></figure>'
t('image added, page updated',B,r(B,('<p>Two.',F+'<p>Two.')),r(B,('Two.','Two!'),('</h2>',box)),r(B,('<p>Two.',F+'<p>Two!'),('</h2>',box)))
W='<table class="wikitable"><tbody><tr><th>a</th><th>b</th></tr><tr><td>1</td><td>2</td></tr><tr><td>3</td><td>4</td></tr></tbody></table>'
t('table cells',W,W.replace('>1<','>1a<'),W.replace('>4<','>4b<').replace('</tbody>','<tr><td>5</td><td>6</td></tr></tbody>'),W.replace('>1<','>1a<').replace('>4<','>4b<').replace('</tbody>','<tr><td>5</td><td>6</td></tr></tbody>'))
t('resize figure vs caption update',B+F,B+F.replace('300px','500px'),B+F.replace('>c<','>caption<'),B+F.replace('300px','500px').replace('>c<','>caption<'))
assert pe.make_safe('<p onclick="x()">a<script>alert(1)</script> <a href="java\nscript:alert(1)">b</a></p>') == '<p>a <a>b</a></p>'
sys.exit(1 if bad else 0)
