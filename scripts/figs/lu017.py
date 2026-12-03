# -*- coding: utf-8 -*-
"""LU017《第十七回 巨野泽》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M340 226" stroke-width="0.01"/>
      <path d="M110 220 L166 220 L166 272 L110 272 Z" stroke-width="0.48"/>
      <path d="M116 228 L160 228 M116 266 L160 266" stroke-width="0.08"/>
      <path d="M120 234 L150 234 M120 244 L144 244 M120 254 L150 254 M120 262 L138 262" stroke-width="0.16"/>
      <path d="M134 234 L134 240 M146 246 L146 250" stroke-width="0.08"/>
      <path d="M138 220 Q138 212 144 212 Q150 212 150 220" stroke-width="0.22"/>
      <path d="M166 246 Q176 256 172 270" stroke-width="0.16"/>
      <path d="M86 236 L96 232 L96 246 L86 250 Z" stroke-width="0.1"/>
      <path d="M184 236 L192 232" stroke-width="0.06"/>
      <path d="M138 196 L142 198" stroke-width="0.06"/>
    </g>
    <text x="138" y="196" font-size="6.5" fill="#8C2E23" stroke="none">三印其一　「東」缺一角</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这印是齐的印」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">印是齐的，不跟着人去</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　網</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M304 212 L310 262 M430 212 L424 262" stroke-width="0.24"/>
      <path d="M310 262 Q368 278 424 262" stroke-width="0.22"/>
      <path d="M318 214 L324 258 M336 214 L340 260 M354 214 L356 262 M372 214 L372 264 M390 214 L388 262 M408 214 L404 260" stroke-width="0.1"/>
      <path d="M304 228 L430 228 M306 244 L428 244 M308 256 L424 256" stroke-width="0.1"/>
      <path d="M318 214 L354 228 M336 214 L372 228 M354 214 L390 228 M372 214 L408 228 M390 214 L428 228" stroke-width="0.08"/>
      <path d="M304 212 L286 202 M430 212 L448 202" stroke-width="0.16"/>
      <path d="M286 202 Q278 214 286 226 M448 202 Q456 214 448 226" stroke-width="0.14"/>
      <path d="M310 262 L316 268 M424 262 L418 268" stroke-width="0.08"/>
      <path d="M366 268 L366 274" stroke-width="0.08"/>
      <path d="M338 272 L342 276 M392 274 L396 278" stroke-width="0.06"/>
    </g>
    <text x="366" y="200" font-size="6.5" fill="#8C2E23" stroke="none">三丈　兩人拉</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「鱼小了，明年就没有鱼」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">他把三条小鱼放回水里</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M556 258 L574 240 L638 236 L658 252 L648 268 L568 270 Z" stroke-width="0.36"/>
      <path d="M566 252 L640 248" stroke-width="0.08"/>
      <path d="M590 262 Q600 266 612 262 Q624 258 636 262" stroke-width="0.14"/>
      <path d="M596 258 L602 264 M616 258 L620 262" stroke-width="0.08"/>
      <path d="M540 272 L532 278 M664 268 L674 274" stroke-width="0.08"/>
      <path d="M556 258 L560 250 M658 252 L654 244" stroke-width="0.1"/>
      <path d="M676 232 L690 240 L688 248 L674 242 Z" stroke-width="0.12"/>
      <path d="M682 240 L684 246" stroke-width="0.06"/>
    </g>
    <text x="606" y="228" font-size="6.5" fill="#8C2E23" stroke="none">石是平的　血在石上摊开</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「明日午时，后到的，斩」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">那一百二十人，后来没有一个人迟到</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十七回　名物三件：印、網、石
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　澤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M46 240 L238 236" stroke-width="0.16"/>
      <path d="M50 252 Q70 246 90 252 Q110 258 132 250 Q156 242 180 252 Q208 260 234 250" stroke-width="0.12"/>
      <path d="M60 226 L62 180 M62 200 L54 190 M62 206 L70 196" stroke-width="0.12"/>
      <path d="M92 230 L94 176 M94 198 L86 188 M94 204 L102 192" stroke-width="0.12"/>
      <path d="M124 228 L126 182 M126 202 L118 192 M126 208 L134 196" stroke-width="0.12"/>
      <path d="M158 226 L160 178 M160 200 L152 190 M160 206 L168 194" stroke-width="0.12"/>
      <path d="M190 228 L192 184 M192 204 L184 194 M192 210 L200 198" stroke-width="0.12"/>
      <path d="M218 232 L220 190 M220 208 L212 198 M220 214 L228 202" stroke-width="0.12"/>
      <path d="M46 240 L46 232 M238 236 L238 228" stroke-width="0.1"/>
      <path d="M108 264 L116 268 M150 268 L158 272" stroke-width="0.06"/>
    </g>
    <text x="142" y="170" font-size="6.5" fill="#8C2E23" stroke="none">葦葉有鋸齒　手一划就破</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「水涨，往高地搬」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">带三样东西：网、锅、刀</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　晷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M312 244 Q376 226 440 244 Q376 264 312 244" stroke-width="0.32"/>
      <path d="M322 244 Q376 232 430 244" stroke-width="0.1"/>
      <path d="M376 238 L376 200" stroke-width="0.2"/>
      <path d="M370 200 L382 200" stroke-width="0.12"/>
      <path d="M376 238 L430 226" stroke-width="0.16"/>
      <path d="M376 238 L422 250" stroke-width="0.08"/>
      <path d="M352 232 L356 236 M400 256 L404 260 M414 234 L418 238 M344 250 L348 254 M420 254 L424 258" stroke-width="0.08"/>
      <path d="M330 244 L412 244" stroke-width="0.06"/>
    </g>
    <text x="376" y="190" font-size="6.5" fill="#8C2E23" stroke="none">晷影到午　後到的斬</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「一亩，和一条规矩，哪个重」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">杀自己人的规矩，比杀敌人的狠</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鹽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M566 282 L580 240 L608 226 L640 238 L654 282" stroke-width="0.34"/>
      <path d="M580 240 L608 226" stroke-width="0.1"/>
      <path d="M592 258 Q600 252 610 258 Q620 264 630 258" stroke-width="0.08"/>
      <path d="M588 268 L592 272 M602 266 L606 270 M616 268 L620 272 M632 264 L636 268" stroke-width="0.06"/>
      <path d="M546 276 L538 280 M668 274 L676 280" stroke-width="0.06"/>
      <path d="M600 226 L604 218 L610 226" stroke-width="0.12"/>
      <path d="M570 250 L576 254 M640 248 L646 252" stroke-width="0.06"/>
      <path d="M676 236 L690 232 L692 246 L678 250 Z" stroke-width="0.12"/>
    </g>
    <text x="606" y="212" font-size="6.5" fill="#8C2E23" stroke="none">一斗鹽　換一斗粟</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「人不吃盐，腿会软」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">你只贩盐，一边贩一边看</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十七回　義理三事：泽中之藏、晷影之约、盐中之探
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十七回　印　網　石", A_HTML, height=600, tip="三格：印·網·石")


def b():
    return page("三事", "卷二 鸿门　第十七回　澤　晷　鹽", B_HTML, height=600, tip="三格：澤·晷·鹽")


FIGS = {"lu017-a-sanwu": a, "lu017-b-sanshi": b}
