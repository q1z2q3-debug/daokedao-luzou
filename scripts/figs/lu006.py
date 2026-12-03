# -*- coding: utf-8 -*-
"""LU006《第六回 高阳》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　盆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M84 246 Q86 268 106 272 L174 272 Q194 268 196 246" stroke-width="0.5"/>
      <path d="M84 246 L196 246" stroke-width="0.34"/>
      <path d="M80 242 L84 246 M200 242 L196 246" stroke-width="0.2"/>
      <path d="M88 254 Q140 260 192 254" stroke-width="0.14"/>
      <path d="M100 266 Q140 270 180 266" stroke-width="0.1"/>
      <path d="M104 246 L106 252 M132 246 L132 254 M168 246 L166 252" stroke-width="0.1"/>
      <path d="M118 258 Q126 254 134 258" stroke-width="0.1"/>
      <path d="M148 256 Q156 252 164 256" stroke-width="0.1"/>
      <path d="M126 268 L124 282 M154 268 L156 282" stroke-width="0.08"/>
    </g>
    <text x="200" y="250" font-size="6.5" fill="#8C2E23" stroke="none">溫水</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「水从脚上流下来，滴在席上」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">他没有擦</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <rect x="330" y="196" width="76" height="80" stroke-width="0.44"/>
      <path d="M338 210 L400 210 M338 222 L392 222 M338 234 L398 234 M338 246 L384 246 M338 258 L370 258" stroke-width="0.1"/>
      <path d="M382 210 L382 258" stroke-width="0.14"/>
      <path d="M330 262 L406 262" stroke-width="0.1"/>
      <path d="M340 190 L340 186 M396 190 L396 186" stroke-width="0.16"/>
      <path d="M352 186 L352 196 M372 186 L372 196" stroke-width="0.14"/>
      <path d="M352 184 Q362 180 372 184" stroke-width="0.18"/>
    </g>
    <text x="360" y="176" font-size="6.5" fill="#8C2E23" stroke="none">名　籍　書</text>
    <text x="374" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「高阳贱民郦食其」</text>
    <text x="374" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">木牍上写着自己的名字</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　仓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M548 284 L556 214 L620 214 L628 284" stroke-width="0.44"/>
      <path d="M556 214 Q588 186 620 214" stroke-width="0.36"/>
      <path d="M560 210 Q588 190 616 210" stroke-width="0.12"/>
      <path d="M560 224 L560 284 M616 224 L616 284" stroke-width="0.12"/>
      <rect x="574" y="238" width="46" height="46" stroke-width="0.3"/>
      <path d="M574 252 L620 252" stroke-width="0.1"/>
      <path d="M586 238 L586 284 M606 238 L606 284" stroke-width="0.1"/>
      <path d="M578 246 L616 246" stroke-width="0.26"/>
      <rect x="590" y="240" width="14" height="12" stroke-width="0.22"/>
      <path d="M592 246 L600 242 M600 242 L606 248" stroke-width="0.12"/>
      <path d="M662 284 L670 260 L676 260 L684 284" stroke-width="0.2"/>
      <path d="M666 268 L682 268 M668 276 L680 276" stroke-width="0.1"/>
    </g>
    <text x="606" y="234" font-size="6.5" fill="#8C2E23" stroke="none">封泥</text>
    <text x="614" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「印文是：陈留仓」</text>
    <text x="614" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一共有十二座</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　名物三件：洗足之盆、名刺之牍、封泥之仓
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　床</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M64 232 L216 232 L216 244 L64 244 Z" stroke-width="0.44"/>
      <path d="M72 244 L72 274 M208 244 L208 274" stroke-width="0.26"/>
      <path d="M72 268 L208 268" stroke-width="0.12"/>
      <path d="M72 250 L208 250" stroke-width="0.08"/>
      <path d="M96 240 L92 250 M208 240 L212 250" stroke-width="0.14"/>
    </g>
    <text x="196" y="228" font-size="6.5" fill="#8C2E23" stroke="none">踞</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「方踞床，使两女子洗足」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">床很矮，腿是伸着的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　门</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M316 284 L316 200 L430 200 L430 284" stroke-width="0.4"/>
      <path d="M340 284 L340 210 L360 210 L360 284" stroke-width="0.3"/>
      <path d="M386 284 L386 210 L406 210 L406 284" stroke-width="0.3"/>
      <path d="M344 220 L344 280 M348 218 L348 280 M392 218 L392 280 M396 220 L396 280" stroke-width="0.1"/>
      <path d="M366 226 L366 284 M370 226 L370 284" stroke-width="0.26"/>
      <path d="M366 240 L370 240 M366 252 L370 252 M366 264 L370 264" stroke-width="0.12"/>
      <path d="M358 248 Q366 244 374 248" stroke-width="0.14"/>
      <path d="M304 276 L328 276 M418 276 L442 276" stroke-width="0.14"/>
    </g>
    <text x="346" y="194" font-size="6.5" fill="#8C2E23" stroke="none">四更</text>
    <text x="364" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「门开了一条缝，缝里有风」</text>
    <text x="364" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">开门的不是守卒，是令的家人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　粟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M538 284 Q560 226 600 214 Q640 226 662 284" stroke-width="0.45"/>
      <path d="M548 284 Q568 240 600 230" stroke-width="0.14"/>
      <path d="M654 284 Q640 244 622 232" stroke-width="0.12"/>
      <path d="M566 268 L572 264 M584 256 L590 252 M604 248 L610 244 M624 254 L630 250 M640 266 L646 262" stroke-width="0.12"/>
      <path d="M556 280 L562 276 M596 274 L602 270 M618 278 L624 274 M648 278 L654 274" stroke-width="0.1"/>
      <path d="M688 284 L688 244 L714 244 L714 284" stroke-width="0.26"/>
      <path d="M690 250 L712 250 M690 258 L712 258 M690 266 L712 266 M690 274 L712 274" stroke-width="0.1"/>
      <path d="M688 244 L694 240 L720 240 L714 244" stroke-width="0.18"/>
    </g>
    <text x="700" y="234" font-size="6.5" fill="#8C2E23" stroke="none">斛</text>
    <text x="620" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「干的，也是好的」</text>
    <text x="620" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十二座圆仓，量到第三日不量了</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　義理三事：踞床、西門、粟廩
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第六回　盆　牘　倉", A_HTML,
                height=600, tip="三格：盆·牘·倉")


def b():
    return page("三事", "卷一 鹿走　第六回　床　門　粟", B_HTML,
                height=600, tip="三格：床·門·粟")


FIGS = {"lu006-a-sanwu": a, "lu006-b-sanshi": b}
