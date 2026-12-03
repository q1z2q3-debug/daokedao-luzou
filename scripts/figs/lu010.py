# -*- coding: utf-8 -*-
"""LU010《第十回 鸿门》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　玦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M132 218 A40 40 0 1 0 160 218" stroke-width="0.55"/>
      <path d="M140 224 A28 28 0 1 0 152 224" stroke-width="0.3"/>
      <path d="M132 218 L140 224 M160 218 L152 224" stroke-width="0.28"/>
      <path d="M146 228 L146 234 M126 210 L128 216 M166 210 L164 216" stroke-width="0.1"/>
    </g>
    <text x="150" y="196" font-size="6.5" fill="#8C2E23" stroke="none">缺口向上</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「举到额，也举不动他」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">三次，一次比一次高</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斗卮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L464 284" stroke-width="0.14"/>
      <path d="M336 218 Q366 206 396 218" stroke-width="0.36"/>
      <path d="M336 218 L340 268 Q366 276 392 268" stroke-width="0.4"/>
      <path d="M396 218 L392 268" stroke-width="0.4"/>
      <path d="M340 268 Q366 276 392 268" stroke-width="0.34"/>
      <path d="M340 234 Q366 242 392 234" stroke-width="0.1"/>
      <path d="M396 228 Q414 232 414 248 Q414 262 396 262" stroke-width="0.26"/>
      <path d="M342 224 Q366 232 390 224" stroke-width="0.08"/>
      <path d="M356 246 L356 262 M376 246 L376 262" stroke-width="0.1"/>
    </g>
    <text x="418" y="240" font-size="6.5" fill="#8C2E23" stroke="none">耳</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「一滴也没有」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">捧的人要用两只手</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　盾</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.14"/>
      <path d="M588 288 L588 200 Q588 194 596 194 L648 194 Q656 194 656 200 L656 288" stroke-width="0.46"/>
      <path d="M594 288 L594 202 Q594 198 600 198 L644 198 Q650 198 650 202 L650 288" stroke-width="0.16"/>
      <path d="M616 196 Q620 242 616 286" stroke-width="0.18"/>
      <path d="M628 196 Q624 242 628 286" stroke-width="0.18"/>
      <path d="M596 226 L648 226 M596 250 L648 250 M596 272 L648 272" stroke-width="0.1"/>
      <circle cx="600" cy="210" r="2.5" stroke-width="0.2"/>
      <circle cx="644" cy="210" r="2.5" stroke-width="0.2"/>
      <circle cx="600" cy="280" r="2.5" stroke-width="0.2"/>
      <circle cx="644" cy="280" r="2.5" stroke-width="0.2"/>
      <path d="M606 232 L642 278" stroke-width="0.26"/>
      <path d="M608 236 L640 280" stroke-width="0.08"/>
      <path d="M598 288 L598 294 M646 288 L646 294" stroke-width="0.12"/>
    <text x="648" y="286" font-size="6.5" fill="#8C2E23" stroke="none">剑痕</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「覆在盾上切」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">皮面，边上钉铜钉</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　名物三件：玉玦、斗卮、盾
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　坐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.14"/>
      <path d="M78 200 L204 200 L204 214 L78 214 Z" stroke-width="0.3"/>
      <path d="M78 250 L204 250 L204 264 L78 264 Z" stroke-width="0.3"/>
      <path d="M62 226 L76 226 L76 240 L62 240 Z" stroke-width="0.3"/>
      <path d="M206 226 L220 226 L220 240 L206 240 Z" stroke-width="0.3"/>
      <path d="M110 246 Q140 252 170 246" stroke-width="0.12"/>
      <path d="M110 218 Q140 224 170 218" stroke-width="0.12"/>
      <path d="M140 200 L140 194 M140 264 L140 270" stroke-width="0.14"/>
      <path d="M76 220 L62 232 M206 220 L220 232" stroke-width="0.1"/>
      <path d="M130 226 L150 238 M150 226 L130 238" stroke-width="0.1"/>
    </g>
    <text x="136" y="238" font-size="6.5" fill="#8C2E23" stroke="none">案</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「四个方向，四种命」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">东向两姓项，南向一老人</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　璧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L464 284" stroke-width="0.14"/>
      <circle cx="366" cy="240" r="36" stroke-width="0.5"/>
      <circle cx="366" cy="240" r="30" stroke-width="0.14"/>
      <circle cx="366" cy="240" r="15" stroke-width="0.34"/>
      <circle cx="366" cy="216" r="2" stroke-width="0.14"/>
      <circle cx="366" cy="264" r="2" stroke-width="0.14"/>
      <circle cx="342" cy="240" r="2" stroke-width="0.14"/>
      <circle cx="390" cy="240" r="2" stroke-width="0.14"/>
      <path d="M352 228 Q358 232 352 236 M380 228 Q374 232 380 236 M352 250 Q358 246 352 242 M380 250 Q374 246 380 242" stroke-width="0.08"/>
      <path d="M356 276 L356 284 M376 276 L376 284" stroke-width="0.12"/>
    </g>
    <text x="400" y="238" font-size="6.5" fill="#8C2E23" stroke="none">谷纹</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「璧是凉的」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">白的，一对，孔边一圈光</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　破斗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.14"/>
      <path d="M592 214 Q616 208 640 214 L644 258 Q616 266 588 258 L592 214" stroke-width="0.4"/>
      <path d="M592 214 L588 258 M640 214 L644 258" stroke-width="0.26"/>
      <path d="M592 214 L600 210 M640 214 L632 210" stroke-width="0.24"/>
      <path d="M600 210 L632 210" stroke-width="0.2"/>
      <path d="M592 214 Q616 222 640 214" stroke-width="0.16"/>
      <path d="M600 226 L600 252 M612 230 L612 256" stroke-width="0.1"/>
      <path d="M624 206 L626 214" stroke-width="0.2"/>
      <path d="M622 236 L642 250 L628 262" stroke-width="0.3"/>
      <path d="M660 274 L676 270 L680 282 L664 286 Z" stroke-width="0.26"/>
      <path d="M690 262 L702 258 L704 268 L694 272 Z" stroke-width="0.2"/>
      <path d="M640 280 L652 284" stroke-width="0.1"/>
    </g>
    <text x="656" y="252" font-size="6.5" fill="#8C2E23" stroke="none">碎三块</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「竖子不足与谋」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">方口，四角，深</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　義理三事：四向之坐、一对白璧、破地之斗
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第十回　玦　斗卮　盾", A_HTML,
                height=600, tip="三格：玦·斗卮·盾")


def b():
    return page("三事", "卷一 鹿走　第十回　坐　璧　破斗", B_HTML,
                height=600, tip="三格：坐·璧·破斗")


FIGS = {"lu010-a-sanwu": a, "lu010-b-sanshi": b}
