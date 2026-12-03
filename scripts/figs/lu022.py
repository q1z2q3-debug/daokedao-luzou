# -*- coding: utf-8 -*-
"""LU022《第二十二回 背水 一万人》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　赤幟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M104 268 L104 196" stroke-width="0.14"/>
      <path d="M104 200 L186 190 L186 244 L104 236" stroke-width="0.24"/>
      <path d="M110 204 L180 196 M110 214 L180 206 M110 224 L176 216 M110 234 L166 226" stroke-width="0.06"/>
      <path d="M104 200 L100 194 M104 236 L100 240" stroke-width="0.08"/>
      <path d="M128 216 L150 216 M128 224 L142 224" stroke-width="0.08"/>
      <path d="M186 190 L196 188" stroke-width="0.06"/>
      <path d="M96 268 L112 268" stroke-width="0.1"/>
      <path d="M60 240 L68 232" stroke-width="0.06"/>
    </g>
    <text x="140" y="182" font-size="6.5" fill="#8C2E23" stroke="none">帛染三遍　色深　上邊斜切</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「二千面，一面不留」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">杆插进原来那个孔</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鼓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M320 282 L320 226 M418 282 L418 226" stroke-width="0.24"/>
      <path d="M312 226 L426 226" stroke-width="0.26"/>
      <path d="M330 226 L330 238 M400 226 L400 238" stroke-width="0.12"/>
      <path d="M334 238 Q334 232 340 232 L392 232 Q398 232 398 238 L398 268 Q374 276 334 268 Z" stroke-width="0.3"/>
      <path d="M334 244 L398 244" stroke-width="0.1"/>
      <path d="M336 258 L336 266 M368 262 L368 270 M396 258 L396 266" stroke-width="0.08"/>
      <path d="M404 250 L430 224" stroke-width="0.14"/>
      <path d="M430 224 L436 218 L440 224 L434 230 Z" stroke-width="0.12"/>
      <path d="M356 214 L368 210 M382 214 L394 210" stroke-width="0.06"/>
      <path d="M316 274 L308 278 M422 274 L430 278" stroke-width="0.06"/>
    </g>
    <text x="378" y="204" font-size="6.5" fill="#8C2E23" stroke="none">鼓架兩柱一梁　鼓漆紅</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「鼓一停，他们就以为败了」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一响一步，响到底</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　箸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M552 250 L700 250 L694 272 L546 272 Z" stroke-width="0.16"/>
      <path d="M556 254 L694 254" stroke-width="0.06"/>
      <path d="M560 206 L688 206" stroke-width="0.16"/>
      <path d="M560 220 L688 220" stroke-width="0.14"/>
      <path d="M560 236 L688 234" stroke-width="0.14"/>
      <path d="M556 204 L560 206 M684 204 L688 206 M556 218 L560 220 M684 218 L688 220 M556 234 L560 236" stroke-width="0.08"/>
      <path d="M570 262 L620 262 M580 266 L610 266" stroke-width="0.08"/>
      <path d="M552 250 L552 244 M700 250 L700 244" stroke-width="0.06"/>
    </g>
    <text x="606" y="206" font-size="6.5" fill="#8C2E23" stroke="none">一根在口　一根在壁　一根在水</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「死地，人才肯打」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">摆完，把案上的图卷起来</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十二回　名物三件：赤幟、鼓、箸
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　道</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M62 282 L62 196 L92 190 L92 282" stroke-width="0.16"/>
      <path d="M62 210 L92 204 M62 224 L92 218 M62 238 L92 232 M62 252 L92 246 M62 266 L92 262" stroke-width="0.08"/>
      <path d="M92 282 L150 282 L150 236 L92 236" stroke-width="0.2"/>
      <path d="M158 282 L214 272 L214 226 L158 236" stroke-width="0.2"/>
      <path d="M120 244 L140 244 M120 254 L136 254" stroke-width="0.08"/>
      <path d="M168 244 L204 238 M168 256 L200 250" stroke-width="0.08"/>
      <path d="M150 268 L158 268" stroke-width="0.1"/>
      <path d="M228 282 L228 236" stroke-width="0.1"/>
    </g>
    <text x="140" y="182" font-size="6.5" fill="#8C2E23" stroke="none">道寬一車　崖根有凹　退一車</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「车不得方轨，骑不得成列」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一里让二十次，三十里让六百次</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　水</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M288 232 L464 232" stroke-width="0.2"/>
      <path d="M292 240 L320 238 M330 242 L360 240 M370 244 L400 242 M410 246 L440 244 M450 248 L462 246" stroke-width="0.08"/>
      <path d="M296 254 L326 252 M336 256 L368 254 M378 258 L408 256 M418 260 L448 258" stroke-width="0.06"/>
      <path d="M310 228 L318 222 M332 228 L340 222 M354 228 L362 222" stroke-width="0.08"/>
      <path d="M380 228 L388 224 L396 228 L404 224" stroke-width="0.06"/>
      <path d="M300 268 L336 268 M348 270 L384 270" stroke-width="0.1"/>
      <path d="M420 262 Q430 254 444 258" stroke-width="0.08"/>
      <path d="M288 232 L288 224 M464 232 L464 224" stroke-width="0.08"/>
    </g>
    <text x="378" y="212" font-size="6.5" fill="#8C2E23" stroke="none">綿蔓水　水寬　水淺　底是石</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「退就是死，不退也是死」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">水边窄，赵兵展不开</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　紅</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M540 282 L540 214 M572 282 L572 210 M604 282 L604 214 M636 282 L636 208 M668 282 L668 212 M698 282 L698 214" stroke-width="0.12"/>
      <path d="M540 218 L566 214 L566 240 L540 242 M572 214 L598 210 L598 236 L572 238" stroke-width="0.1"/>
      <path d="M604 218 L630 214 L630 240 L604 242 M636 212 L662 208 L662 234 L636 236" stroke-width="0.1"/>
      <path d="M668 216 L694 212 L694 238 L668 240" stroke-width="0.1"/>
      <path d="M524 246 L530 242 M700 246 L706 242" stroke-width="0.06"/>
      <path d="M556 254 Q574 262 592 254 Q610 246 628 254 Q646 262 664 254" stroke-width="0.06"/>
      <path d="M532 268 L548 268 M660 268 L676 268" stroke-width="0.06"/>
    </g>
    <text x="616" y="196" font-size="6.5" fill="#8C2E23" stroke="none">壁上換成赤　紅成一片</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「我回头的时候，已经红了」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">赵兵看见壁红，就把兵器丢了</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十二回　義理三事：窄道、背水、壁上之红
</div>
</div>
"""


def a():
    return page("三物", "卷三 荥阳　第二十二回　赤幟　鼓　箸", A_HTML, height=600, tip="三格：赤幟·鼓·箸")


def b():
    return page("三事", "卷三 荥阳　第二十二回　道　水　紅", B_HTML, height=600, tip="三格：道·水·紅")


FIGS = {"lu022-a-sanwu": a, "lu022-b-sanshi": b}
