# -*- coding: utf-8 -*-
"""LU005《第五回 斩宋义》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　釜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M92 244 Q94 276 118 280 L162 280 Q186 276 188 244" stroke-width="0.5"/>
      <path d="M92 244 L188 244" stroke-width="0.36"/>
      <path d="M88 240 L92 244 M192 240 L188 244" stroke-width="0.22"/>
      <path d="M96 250 L184 250" stroke-width="0.1"/>
      <path d="M118 280 L114 292 M162 280 L166 292 M140 282 L140 294" stroke-width="0.3"/>
      <path d="M100 258 Q140 264 180 258" stroke-width="0.08"/>
      <path d="M64 288 L82 288 M198 288 L216 288" stroke-width="0.2"/>
      <path d="M198 272 L206 268 L208 276 L200 280 Z" stroke-width="0.24"/>
      <path d="M206 273 L214 276" stroke-width="0.12"/>
    </g>
    <text x="204" y="248" font-size="7" fill="#8C2E23" stroke="none">一片</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「砸了，怎么做饭」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">铜的砸不破，陶的一砸就碎</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　舟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M314 232 L410 232 L426 262 Q400 272 372 270 Q340 268 322 260 Z" stroke-width="0.5"/>
      <path d="M322 240 L404 240" stroke-width="0.18"/>
      <path d="M336 250 L396 250" stroke-width="0.14"/>
      <path d="M348 232 L348 206 L354 206 L354 232" stroke-width="0.26"/>
      <path d="M404 226 L420 176" stroke-width="0.22"/>
      <path d="M404 226 L410 228" stroke-width="0.16"/>
      <path d="M420 176 L430 180 L426 196 L418 192 Z" stroke-width="0.24"/>
      <path d="M320 268 L306 276 M368 272 L364 280 M406 264 L412 274" stroke-width="0.2"/>
      <path d="M440 284 L456 284" stroke-width="0.16"/>
    </g>
    <text x="438" y="206" font-size="6.5" fill="#8C2E23" stroke="none">拔塞</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「回不去了」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">從船底拔掉一个塞子</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　粮囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M606 208 Q596 214 590 228 Q580 250 586 264 Q596 274 610 274 Q626 274 632 262 Q638 246 626 226 Q618 212 610 208 Z" stroke-width="0.5"/>
      <path d="M600 206 L616 206 M602 210 L618 210" stroke-width="0.28"/>
      <path d="M600 206 Q594 200 590 204 M616 206 Q622 200 626 205" stroke-width="0.2"/>
      <path d="M590 240 Q606 246 630 238" stroke-width="0.1"/>
      <path d="M588 256 Q606 262 632 254" stroke-width="0.1"/>
      <path d="M594 272 L598 276 M610 274 L610 278 M624 270 L620 275" stroke-width="0.14"/>
      <path d="M646 258 L664 258 L662 246" stroke-width="0.22"/>
      <path d="M646 258 L654 240" stroke-width="0.16"/>
    <text x="648" y="278" font-size="6.5" fill="#8C2E23" stroke="none">三日</text>
    <text x="614" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「三日不够」</text>
    <text x="614" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">够</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　名物三件：釜、舟、三日之粮
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M58 284 L104 200 L140 186 L176 200 L222 284" stroke-width="0.4"/>
      <path d="M104 200 L88 210 M176 200 L192 210" stroke-width="0.22"/>
      <path d="M140 186 L140 178 L142 182" stroke-width="0.2"/>
      <path d="M118 284 L118 240 L162 240 L162 284" stroke-width="0.26"/>
      <path d="M118 240 L120 236 L160 236 L162 240" stroke-width="0.18"/>
      <path d="M120 258 L160 258" stroke-width="0.1"/>
      <path d="M140 240 L140 284" stroke-width="0.12"/>
      <path d="M66 284 L70 274 M214 284 L210 274" stroke-width="0.12"/>
      <path d="M96 226 L110 226 M170 226 L184 226" stroke-width="0.1"/>
    </g>
    <text x="150" y="232" font-size="6.5" fill="#8C2E23" stroke="none">四十六日</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「你的将令，是坐在帐里等的将令」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">帐里点着灯，火苗不动</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　壁</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M292 284 L300 214 L428 214 L436 284" stroke-width="0.5"/>
      <path d="M300 250 L428 250 M300 268 L428 268" stroke-width="0.12"/>
      <path d="M300 214 L300 206 M312 214 L312 206 M324 214 L324 206 M416 214 L416 206 M428 214 L428 206" stroke-width="0.16"/>
      <path d="M348 214 L348 178" stroke-width="0.2"/>
      <path d="M348 180 L374 186 L348 196 Z" stroke-width="0.26"/>
      <path d="M406 214 L406 186" stroke-width="0.16"/>
      <path d="M406 188 L424 192 L406 200 Z" stroke-width="0.2"/>
      <path d="M360 284 L380 284" stroke-width="0.18"/>
    </g>
    <text x="382" y="172" font-size="6.5" fill="#8C2E23" stroke="none">壁上觀</text>
    <text x="364" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这样的兵，是怎么带的」</text>
    <text x="364" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">诸侯的兵都在壁上，不出来</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　河</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M520 246 L560 242 L600 246 L640 240 L684 244 L720 240" stroke-width="0.3"/>
      <path d="M520 258 L562 254 L602 258 L642 252 L686 256 L720 252" stroke-width="0.3"/>
      <path d="M524 270 L566 266 L606 270 L646 264 L690 268 L720 264" stroke-width="0.3"/>
      <path d="M536 232 L552 226 L556 234" stroke-width="0.18"/>
      <path d="M592 232 L608 226 L612 234" stroke-width="0.18"/>
      <path d="M652 228 L668 222 L672 230" stroke-width="0.18"/>
      <path d="M700 236 L700 208" stroke-width="0.2"/>
      <path d="M700 210 L720 216 L700 224 Z" stroke-width="0.24"/>
      <path d="M534 200 L544 200 M560 214 L570 214" stroke-width="0.1"/>
    </g>
    <text x="700" y="198" font-size="6.5" fill="#8C2E23" stroke="none">岸</text>
    <text x="620" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「岸上还有碎釜的片」</text>
    <text x="620" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">片被雪盖了一半</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　義理三事：按兵之帐、壁上之垒、渡口之河
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第五回　釜　舟　粮囊", A_HTML,
                height=600, tip="三格：釜·舟·粮囊")


def b():
    return page("三事", "卷一 鹿走　第五回　帐　壁　河", B_HTML,
                height=600, tip="三格：帐·壁·河")


FIGS = {"lu005-a-sanwu": a, "lu005-b-sanshi": b}
