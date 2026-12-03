# -*- coding: utf-8 -*-
"""LU012《第十二回 戏下》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　殘火</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M72 276 Q92 262 118 266 Q144 262 164 276" stroke-width="0.28"/>
      <path d="M80 274 Q100 268 120 272" stroke-width="0.12"/>
      <path d="M104 264 L150 246 L160 254 L118 272" stroke-width="0.34"/>
      <path d="M96 274 L134 258 L142 264 L106 278" stroke-width="0.24"/>
      <path d="M132 254 L170 268 L164 274 L128 262" stroke-width="0.22"/>
      <path d="M150 246 L156 240" stroke-width="0.14"/>
      <path d="M118 250 Q122 236 116 224 Q124 214 120 202" stroke-width="0.1"/>
      <path d="M126 254 Q132 240 128 228" stroke-width="0.08"/>
    <text x="112" y="196" font-size="6.5" fill="#8C2E23" stroke="none">烟</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「柴的一头有火」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">漆一碰火就起，弦断得像话说了一半</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　王印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M338 222 L394 222 L394 274 L338 274 Z" stroke-width="0.5"/>
      <path d="M341 226 L391 226 M341 270 L391 270" stroke-width="0.08"/>
      <path d="M346 232 L386 232 M346 240 L380 240 M346 248 L386 248 M346 256 L376 256 M346 264 L386 264" stroke-width="0.18"/>
      <path d="M354 234 L354 238 M366 234 L366 240 M378 234 L378 238 M352 256 L352 262 M364 258 L364 262 M376 260 L376 264" stroke-width="0.1"/>
      <path d="M362 222 Q366 214 370 222" stroke-width="0.22"/>
      <path d="M394 246 Q404 258 398 272" stroke-width="0.18"/>
    <text x="366" y="208" font-size="6.5" fill="#8C2E23" stroke="none">鼻鈕</text>
    <text x="404" y="286" font-size="6.5" fill="#8C2E23" stroke="none">綬</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「一寸二分，方」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">印小一半的，是三个县</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　箱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 282 L728 282" stroke-width="0.14"/>
      <path d="M566 232 L690 232 L690 278 L566 278 Z" stroke-width="0.44"/>
      <path d="M566 232 L576 224 L700 224 L690 232" stroke-width="0.26"/>
      <path d="M690 232 L700 224 L700 270 L690 278" stroke-width="0.18"/>
      <path d="M572 240 L684 240" stroke-width="0.1"/>
      <path d="M612 244 L646 244 L646 260 L612 260 Z" stroke-width="0.24"/>
      <path d="M618 249 L640 249 M618 254 L636 254" stroke-width="0.1"/>
      <path d="M566 254 L690 254" stroke-width="0.24"/>
      <path d="M566 258 L690 258" stroke-width="0.1"/>
      <path d="M580 266 L600 266 M576 272 L604 272" stroke-width="0.08"/>
      <path d="M700 236 L710 238 M700 250 L710 252" stroke-width="0.1"/>
    </g>
    <text x="630" y="216" font-size="6.5" fill="#8C2E23" stroke="none">貼紙：玉</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「写到两百箱，笔没墨了」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">车排了两里，辕上系两道绳</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　名物三件：殘火、王印、漆箱
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　灰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M70 282 L70 214 L160 214 L160 282" stroke-width="0.4"/>
      <path d="M78 218 L86 218 L86 232 L78 232 Z" stroke-width="0.16"/>
      <path d="M148 220 L154 220 L154 240 L148 240 Z" stroke-width="0.14"/>
      <path d="M70 234 L96 234 M70 250 L96 250 M134 234 L160 234" stroke-width="0.1"/>
      <path d="M70 214 L74 200 L84 208 L92 194 L104 204 L114 192 L126 202 L138 196 L148 206 L160 214" stroke-width="0.22"/>
      <path d="M104 204 L112 232 L108 252" stroke-width="0.12"/>
      <path d="M82 206 Q96 200 110 204" stroke-width="0.1"/>
      <path d="M58 282 Q76 262 100 264 Q126 260 148 272 Q168 276 186 282" stroke-width="0.3"/>
      <path d="M66 280 Q86 268 106 270 Q130 266 150 276" stroke-width="0.12"/>
      <path d="M72 278 Q90 272 108 274" stroke-width="0.08"/>
      <path d="M76 274 Q100 266 126 270" stroke-width="0.1"/>
      <path d="M162 264 Q176 268 186 274" stroke-width="0.1"/>
      <path d="M170 240 L184 238 M174 252 L190 250" stroke-width="0.1"/>
    </g>
    <text x="104" y="196" font-size="6.5" fill="#8C2E23" stroke="none">窗裡有天</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「一半的墙上有一个窗」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">梁断墙半，灰落到城外二十里</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　綬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M322 206 L434 206" stroke-width="0.32"/>
      <path d="M330 208 L330 214 L336 214 L336 208" stroke-width="0.12"/>
      <path d="M348 208 L348 214 L354 214 L354 208" stroke-width="0.12"/>
      <path d="M378 208 L378 214 L384 214 L384 208" stroke-width="0.12"/>
      <path d="M332 214 L334 262 M338 214 L340 258 M350 214 L352 264 M354 214 L356 260" stroke-width="0.14"/>
      <path d="M380 214 L382 260 M386 214 L388 264" stroke-width="0.14"/>
      <path d="M334 262 Q330 268 334 272 Q338 268 336 262" stroke-width="0.16"/>
      <path d="M340 258 Q336 264 340 268 Q344 264 342 258" stroke-width="0.14"/>
      <path d="M352 264 L348 274 M356 260 L358 272 M382 260 L378 272 M388 264 L390 276" stroke-width="0.1"/>
    <text x="378" y="200" font-size="6.5" fill="#8C2E23" stroke="none">赤　青　黑</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「腰上有一条颜色」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一条一条，从台上下来</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.14"/>
      <path d="M590 230 Q616 222 642 230 L646 250 Q616 268 592 250 Z" stroke-width="0.44"/>
      <path d="M592 250 L596 266 M616 268 L616 268" stroke-width="0.12"/>
      <path d="M592 240 Q616 246 640 240" stroke-width="0.12"/>
      <path d="M600 250 L600 266 M612 252 L612 268 M632 252 L632 268" stroke-width="0.1"/>
      <path d="M598 226 Q590 214 594 206 Q602 206 602 216 M634 226 Q642 214 638 206 Q630 206 630 216" stroke-width="0.24"/>
      <path d="M588 230 L578 224 L582 240 M644 230 L654 224 L650 240" stroke-width="0.16"/>
      <path d="M590 222 L646 222 L650 228 L586 228 Z" stroke-width="0.3"/>
      <path d="M612 218 L620 218 L622 222 L610 222 Z" stroke-width="0.16"/>
      <path d="M616 214 L616 208" stroke-width="0.1"/>
      <path d="M616 220 L616 214 Q624 212 626 218" stroke-width="0.18"/>
      <path d="M598 258 L588 284 M616 264 L616 286 M636 258 L646 284" stroke-width="0.24"/>
      <path d="M600 280 Q616 284 632 280" stroke-width="0.1"/>
    </g>
    <text x="628" y="206" font-size="6.5" fill="#8C2E23" stroke="none">蓋邊有水氣</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「鼎下生火，火不高」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">第二日火灭了，鼎上有盖</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　義理三事：燒餘之灰、分地之綬、院中之鼎
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十二回　殘火　王印　箱", A_HTML,
                height=600, tip="三格：殘火·王印·箱")


def b():
    return page("三事", "卷二 鸿门　第十二回　灰　綬　鼎", B_HTML,
                height=600, tip="三格：灰·綬·鼎")


FIGS = {"lu012-a-sanwu": a, "lu012-b-sanshi": b}
