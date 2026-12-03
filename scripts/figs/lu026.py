# -*- coding: utf-8 -*-
"""LU026《第二十六回 广武 一杯羹》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　俎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M94 236 L186 230 L190 240 L98 246 Z" stroke-width="0.26"/>
      <path d="M104 230 L176 226 L180 234 L108 238 Z" stroke-width="0.12"/>
      <path d="M98 246 L98 276 M186 230 L186 260 M104 246 L104 274 M180 234 L180 262" stroke-width="0.16"/>
      <path d="M98 262 L186 256" stroke-width="0.1"/>
      <path d="M108 236 L116 234 M124 235 L132 233 M140 234 L148 232 M156 233 L164 231" stroke-width="0.06"/>
      <path d="M110 250 L116 250 M170 244 L176 244" stroke-width="0.06"/>
      <path d="M78 280 L86 276 M196 278 L204 274" stroke-width="0.06"/>
    </g>
    <text x="140" y="220" font-size="6.5" fill="#8C2E23" stroke="none">面一木刨三遍　漆两道　高三尺</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「为高俎　置太公其上」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">四足垫石　不晃；俎下一根绳</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M318 220 L318 228 Q320 214 334 214 L410 214 Q424 214 426 228 L426 220" stroke-width="0.2"/>
      <path d="M320 228 L326 254 Q366 262 408 254 L420 228 Q366 220 320 228" stroke-width="0.3"/>
      <path d="M322 234 Q366 226 418 234" stroke-width="0.1"/>
      <path d="M340 242 Q346 246 352 242 M382 242 Q388 246 394 242" stroke-width="0.08"/>
      <path d="M346 256 L340 278 M366 260 L366 282 M398 256 L404 278" stroke-width="0.24"/>
      <path d="M318 246 Q306 238 306 222 M426 246 Q438 238 438 222" stroke-width="0.14"/>
      <path d="M314 262 L300 268 L298 264 M430 262 L444 268 L446 264" stroke-width="0.1"/>
      <path d="M312 274 L312 282 M320 274 L320 282 M440 272 L440 280" stroke-width="0.08"/>
      <path d="M328 268 L338 266 M392 266 L402 264" stroke-width="0.06"/>
    </g>
    <text x="366" y="200" font-size="6.5" fill="#8C2E23" stroke="none">腹深二尺　水七分　灶口朝西</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「火没有点」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">柴架井字，中间空处放引火的草</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　弩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M576 254 L576 196 L648 196 L648 254 Z" stroke-width="0.3"/>
      <path d="M574 196 L574 190 L650 190 L650 196" stroke-width="0.1"/>
      <path d="M598 196 L598 176 L610 176 L610 196" stroke-width="0.16"/>
      <path d="M598 186 L610 182 M598 182 L610 178" stroke-width="0.06"/>
      <path d="M600 254 L600 274 L612 274 L612 254" stroke-width="0.16"/>
      <path d="M600 262 L612 260" stroke-width="0.06"/>
      <path d="M576 214 Q600 206 612 218 L612 238 Q600 246 590 240" stroke-width="0.14"/>
      <path d="M540 226 L690 220" stroke-width="0.18"/>
      <path d="M542 226 L542 232 M688 220 L688 226" stroke-width="0.08"/>
      <path d="M556 244 L584 242 M650 238 L676 236" stroke-width="0.06"/>
      <path d="M624 218 L688 214" stroke-width="0.12"/>
      <path d="M688 214 L696 212 L690 218" stroke-width="0.1"/>
      <path d="M560 270 L568 266 M660 266 L668 262" stroke-width="0.06"/>
      <path d="M576 240 L584 240 M640 236 L648 236" stroke-width="0.06"/>
    </g>
    <text x="612" y="208" font-size="6.5" fill="#8C2E23" stroke="none">郭铜鑄　望山有刻　弦上結薄霜</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「伏弩」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">悬刀一按，牙松，先听见箭，后听见弦</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十六回　名物三件：高俎、鼎、伏弩
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　柴</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M76 282 L86 258 L196 258 L206 282" stroke-width="0.24"/>
      <path d="M86 258 L196 258" stroke-width="0.10"/>
      <path d="M104 276 L172 250" stroke-width="0.16"/>
      <path d="M104 250 L172 276" stroke-width="0.16"/>
      <path d="M120 276 L120 252 M140 276 L140 250 M160 276 L160 252" stroke-width="0.08"/>
      <path d="M112 262 L166 262" stroke-width="0.1"/>
      <path d="M126 254 L132 268 M148 254 L154 268" stroke-width="0.06"/>
      <path d="M96 246 Q108 238 120 246 M150 244 Q164 236 178 244" stroke-width="0.06"/>
      <path d="M60 280 L68 276 M212 278 L220 274" stroke-width="0.06"/>
    </g>
    <text x="142" y="234" font-size="6.5" fill="#8C2E23" stroke="none">井字架　干柴上一层灰　灰是上一回的</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「火没有点」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">灶垒三层　灶口朝西　朝着汉的营</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　涧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M296 200 L312 282" stroke-width="0.3"/>
      <path d="M440 196 L428 282" stroke-width="0.3"/>
      <path d="M310 214 L322 214 M318 226 L330 226 M324 240 L336 240 M328 254 L340 254 M332 268 L344 268" stroke-width="0.08"/>
      <path d="M424 210 L412 210 M418 224 L406 224 M414 238 L402 238 M410 252 L398 252 M406 266 L394 266" stroke-width="0.08"/>
      <path d="M336 274 L400 272" stroke-width="0.1"/>
      <path d="M344 268 Q356 262 368 268 Q380 274 392 268" stroke-width="0.08"/>
      <path d="M348 250 L392 246 L394 258 L348 262 Z" stroke-width="0.14"/>
      <path d="M352 252 L374 250 M356 258 L378 256" stroke-width="0.06"/>
      <path d="M348 262 L352 268 M392 258 L396 264" stroke-width="0.06"/>
      <path d="M324 280 L332 276 M404 278 L412 274" stroke-width="0.06"/>
    </g>
    <text x="366" y="188" font-size="6.5" fill="#8C2E23" stroke="none">宽一百步　石上有横痕　涧底一只破车箱</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「涧宽一百步」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">绳从东壁扔到西壁，短一丈</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　血布</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M544 246 L690 240 L692 258 L546 264 Z" stroke-width="0.16"/>
      <path d="M552 264 L700 258 L700 272 L554 278 Z" stroke-width="0.14"/>
      <path d="M548 234 L688 228 L688 240 L550 246 Z" stroke-width="0.12"/>
      <path d="M604 244 Q610 234 622 236 Q632 240 630 250 Q626 258 616 258 Q606 256 604 244 Z" stroke-width="0.1"/>
      <path d="M608 248 L616 246 M610 252 L618 250 M622 242 L626 244" stroke-width="0.06"/>
      <path d="M560 260 L570 258 M576 268 L586 266" stroke-width="0.06"/>
      <path d="M560 236 L572 234 M664 250 L676 248" stroke-width="0.06"/>
      <path d="M536 280 L544 274 M692 274 L700 268" stroke-width="0.06"/>
    </g>
    <text x="614" y="216" font-size="6.5" fill="#8C2E23" stroke="none">白布煮过　三道：横胸、过肩下、绕背后</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「虏中吾指」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">血在布上洇开，边淡，中间深</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十六回　義理三事：未点的柴、分水的涧、透血的布
</div>
</div>
"""


def a():
    return page("俎鼎弩", "卷三 荥阳　第二十六回　俎　鼎　弩", A_HTML, height=600, tip="三格：俎·鼎·弩")


def b():
    return page("柴涧布", "卷三 荥阳　第二十六回　柴　涧　布", B_HTML, height=600, tip="三格：柴·涧·血布")


FIGS = {"lu026-a-sanwu": a, "lu026-b-sanshi": b}
