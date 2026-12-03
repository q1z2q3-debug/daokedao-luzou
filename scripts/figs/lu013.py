# -*- coding: utf-8 -*-
"""LU013《第十三回 烧栈道》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　棧板</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M74 266 L74 214 M198 266 L198 214" stroke-width="0.22"/>
      <path d="M62 214 L210 214 L206 198 L66 198 Z" stroke-width="0.34"/>
      <path d="M92 200 L88 214 M120 200 L117 214 M148 200 L146 214 M176 200 L175 214" stroke-width="0.1"/>
      <path d="M66 198 L70 192 L214 192 L206 198" stroke-width="0.2"/>
      <path d="M74 214 L70 192 M198 214 L214 192" stroke-width="0.14"/>
      <path d="M96 206 L120 206 M140 208 L166 208" stroke-width="0.08"/>
      <path d="M62 244 L210 244" stroke-width="0.08"/>
      <path d="M80 252 L84 258 L88 252" stroke-width="0.08"/>
      <path d="M150 254 L156 260" stroke-width="0.08"/>
      <path d="M46 232 L58 232 M224 226 L236 226" stroke-width="0.06"/>
    </g>
    <text x="140" y="186" font-size="6.5" fill="#8C2E23" stroke="none">一尺二寬　二寸厚</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「板还能用」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">能用，也不能留</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鋸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M316 206 L436 194 L440 208 L320 220 Z" stroke-width="0.4"/>
      <path d="M320 220 L324 226 L328 219 L332 225 L336 218 L340 224 L344 217 L348 223 L352 216 L356 222 L360 215 L364 221 L368 214 L372 220 L376 213 L380 219 L384 212 L388 218 L392 211 L396 217 L400 210 L404 216 L408 209 L412 215 L416 208 L420 214 L424 207 L428 213 L432 206 L436 212 L440 208" stroke-width="0.2"/>
      <path d="M436 194 L452 186 L456 196 L440 208" stroke-width="0.3"/>
      <path d="M322 208 L430 198" stroke-width="0.08"/>
      <path d="M340 212 L342 208 M368 210 L370 206 M396 208 L398 204" stroke-width="0.06"/>
    </g>

      <path d="M336 186 L330 190" stroke-width="0.1"/>
    </g>
    <text x="366" y="160" font-size="6.5" fill="#8C2E23" stroke="none">銎</text>
    <text x="392" y="192" font-size="6.5" fill="#8C2E23" stroke="none">刃</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「拔不出来的，锯平」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">锯平了拿土掩，青苔长不上去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　圖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M540 226 L676 226 L676 202 L540 202 Z" stroke-width="0.32"/>
      <path d="M540 226 Q554 232 570 226" stroke-width="0.14"/>
      <path d="M640 202 Q660 194 676 198 Q684 200 680 206" stroke-width="0.2"/>
      <path d="M552 220 L664 220" stroke-width="0.1"/>
      <path d="M562 216 L562 208 M582 216 L582 208 M602 216 L602 208 M622 216 L622 208 M642 216 L642 208" stroke-width="0.16"/>
      <path d="M552 210 Q576 200 600 210 Q624 218 648 208 Q664 202 672 208" stroke-width="0.1"/>
      <path d="M588 232 Q596 240 606 234" stroke-width="0.1"/>
      <path d="M676 226 L690 230 L690 206 L676 202" stroke-width="0.2"/>
      <path d="M660 198 L664 192" stroke-width="0.1"/>
    </g>
    <text x="610" y="196" font-size="6.5" fill="#8C2E23" stroke="none">帛　一道一棧</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这些，都没有了」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">没有了还有别的：走故道，出陈仓</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　名物三件：棧板、鋸、圖
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　谷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M52 282 L58 160 L74 120 L90 158 L100 282" stroke-width="0.3"/>
      <path d="M232 282 L226 160 L210 122 L194 158 L184 282" stroke-width="0.3"/>
      <path d="M62 214 L66 196 L80 190" stroke-width="0.12"/>
      <path d="M218 206 L214 190" stroke-width="0.1"/>
      <path d="M100 250 L184 250" stroke-width="0.2"/>
      <path d="M108 250 L108 262 M124 250 L124 262 M140 250 L140 262 M156 250 L156 262 M172 250 L172 262" stroke-width="0.12"/>
      <path d="M64 250 Q80 244 96 248 Q100 250 100 250" stroke-width="0.1"/>
      <path d="M104 244 Q120 234 140 244 Q158 254 176 240" stroke-width="0.14"/>
      <path d="M112 238 Q128 228 146 236" stroke-width="0.1"/>
      <path d="M124 258 L128 262 L132 258" stroke-width="0.08"/>
      <path d="M150 260 L156 264 M156 260 L150 264" stroke-width="0.08"/>
    </g>
    <text x="142" y="230" font-size="6.5" fill="#8C2E23" stroke="none">白烟贴谷底走</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「谷底看不见火」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">只见壁上一道红，从东往西推</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　壇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M306 282 L312 268 L442 268 L448 282" stroke-width="0.24"/>
      <path d="M322 268 L328 252 L428 252 L434 268" stroke-width="0.22"/>
      <path d="M338 252 L344 236 L412 236 L418 252" stroke-width="0.2"/>
      <path d="M320 270 L434 270 M334 254 L420 254" stroke-width="0.08"/>
      <path d="M346 236 L346 168 M410 236 L410 168" stroke-width="0.2"/>
      <path d="M346 168 L346 200 M410 168 L410 200" stroke-width="0.26"/>
      <path d="M346 166 L332 172 L336 196 L346 196 Z" stroke-width="0.24"/>
      <path d="M410 166 L424 172 L420 196 L410 196 Z" stroke-width="0.24"/>
      <path d="M338 178 L338 190 M418 178 L418 190" stroke-width="0.06"/>
      <path d="M348 200 L352 212 M408 198 L404 210" stroke-width="0.08"/>
      <path d="M360 236 L356 240 M396 236 L400 240" stroke-width="0.08"/>
      <path d="M378 214 L378 200" stroke-width="0.1"/>
      <path d="M372 206 Q378 200 384 206" stroke-width="0.1"/>
    </g>
    <text x="378" y="160" font-size="6.5" fill="#8C2E23" stroke="none">旗　黑，不写字</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「拜要多大」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">夯三层，一层比一层小</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　月</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M572 158 C552 166 552 190 570 194" stroke-width="0.34"/>
      <path d="M572 158 C562 170 562 186 570 194" stroke-width="0.3"/>
      <path d="M550 164 L542 158 M584 164 L592 158 M556 154 L552 146" stroke-width="0.08"/>
      <path d="M540 282 Q560 268 580 276 Q600 282 620 270 Q644 258 670 272 Q690 280 700 274" stroke-width="0.2"/>
      <path d="M548 250 L556 236 M560 244 L568 230 M572 240 L580 226 M584 236 L592 222" stroke-width="0.1"/>
      <path d="M600 246 L608 234 M612 242 L620 228 M624 238 L632 224" stroke-width="0.1"/>
      <path d="M660 252 L668 240 M672 248 L680 236" stroke-width="0.1"/>
      <path d="M570 282 Q590 272 610 280 Q632 288 660 278 Q684 270 700 280" stroke-width="0.1"/>
      <path d="M596 264 L600 268 L604 264 L600 260 Z" stroke-width="0.08"/>
      <path d="M624 258 L628 262 L632 258 L628 254 Z" stroke-width="0.08"/>
      <path d="M648 268 L652 272 L656 268 L652 264 Z" stroke-width="0.08"/>
    </g>
    <text x="596" y="204" font-size="6.5" fill="#8C2E23" stroke="none">草長到腰</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「走了七天，出陈仓」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">草里有蛇，前头的兵用长戟拨草</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　義理三事：谷中之烟、壇上之旗、故道之月
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十三回　棧板　鋸　圖", A_HTML,
                height=600, tip="三格：棧板·鋸·圖")


def b():
    return page("三事", "卷二 鸿门　第十三回　谷　壇　月", B_HTML,
                height=600, tip="三格：谷·壇·月")


FIGS = {"lu013-a-sanwu": a, "lu013-b-sanshi": b}
