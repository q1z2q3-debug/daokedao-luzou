# -*- coding: utf-8 -*-
"""LU018《第十八回 汉王东出五诸侯 彭城一败》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M112 214 L112 268 L138 268 L138 214 Z" stroke-width="0.3"/>
      <path d="M116 220 L134 220 M116 228 L130 228 M116 236 L134 236 M116 244 L126 244 M116 252 L134 252 M116 260 L130 260" stroke-width="0.14"/>
      <path d="M144 214 L144 268 L170 268 L170 214 Z" stroke-width="0.3"/>
      <path d="M148 220 L166 220 M152 228 L166 228 M148 236 L166 236 M152 244 L166 244 M148 252 L166 252 M152 260 L166 260" stroke-width="0.14"/>
      <path d="M138 216 L144 216 M138 228 L144 228 M138 244 L144 244 M138 260 L144 260" stroke-width="0.12"/>
      <path d="M112 214 L108 208 M170 214 L174 208" stroke-width="0.08"/>
      <path d="M96 240 L104 236" stroke-width="0.06"/>
    </g>
    <text x="141" y="198" font-size="6.5" fill="#8C2E23" stroke="none">一剖為二　齒在合處</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「符传到，队伍才动」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">传符的人跑得急，铜齿磕出血</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　卮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M348 206 L352 262 Q378 268 404 262 L408 206" stroke-width="0.32"/>
      <path d="M348 206 L408 206" stroke-width="0.1"/>
      <path d="M346 202 L410 202" stroke-width="0.24"/>
      <path d="M350 198 L358 192 L400 192 L406 198 L410 202 L346 202 Z" stroke-width="0.2"/>
      <path d="M372 192 L372 184 L384 184 L384 192" stroke-width="0.14"/>
      <path d="M354 222 L402 222 M354 238 L402 238 M354 252 L400 252" stroke-width="0.1"/>
      <path d="M352 262 L350 268 M378 266 L378 272 M404 262 L406 268" stroke-width="0.14"/>
      <path d="M408 214 Q426 222 420 240 Q416 250 408 246" stroke-width="0.16"/>
      <path d="M358 230 Q366 236 374 232" stroke-width="0.06"/>
    </g>
    <text x="378" y="184" font-size="6.5" fill="#8C2E23" stroke="none">玉卮　兩手捧　仰頭喝</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「五十六万」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">他说了一遍，又喝一口</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鐘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M556 282 L556 216 M676 282 L676 216" stroke-width="0.28"/>
      <path d="M544 216 L688 216" stroke-width="0.3"/>
      <path d="M540 282 L572 282 M660 282 L692 282" stroke-width="0.16"/>
      <path d="M596 216 L596 232 M636 216 L636 232" stroke-width="0.14"/>
      <path d="M596 232 Q616 226 636 232 L640 248 Q616 254 592 248 Z" stroke-width="0.18"/>
      <path d="M592 248 L588 268 Q616 278 644 268 L640 248" stroke-width="0.3"/>
      <path d="M600 256 L600 264 M610 258 L610 268 M622 258 L622 268 M632 256 L632 264" stroke-width="0.1"/>
      <path d="M590 274 Q616 282 642 274" stroke-width="0.14"/>
      <path d="M578 240 L582 244 M652 240 L648 244" stroke-width="0.06"/>
      <path d="M616 232 L616 228" stroke-width="0.08"/>
    </g>
    <text x="616" y="206" font-size="6.5" fill="#8C2E23" stroke="none">舌被人取走了　推它不响</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「鼓响得灰都跳起来」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">钟不响，鼓响；鼓手一槌下去</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　名物三件：符、卮、鐘
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　水</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M46 216 L238 216" stroke-width="0.24"/>
      <path d="M52 228 L86 228 M96 230 L124 230 M134 227 L166 227 M176 229 L212 229 M220 231 L236 231" stroke-width="0.12"/>
      <path d="M60 244 L92 244 M104 246 L140 246 M152 243 L188 243" stroke-width="0.1"/>
      <path d="M72 258 L100 258 M114 260 L150 260" stroke-width="0.08"/>
      <path d="M126 216 L154 216 L154 224 L126 224 Z" stroke-width="0.12"/>
      <path d="M130 218 L146 218" stroke-width="0.06"/>
      <path d="M180 218 L196 218 L196 226 L180 226 Z" stroke-width="0.1"/>
      <path d="M166 232 L188 230 L192 238 L170 240 Z" stroke-width="0.1"/>
      <path d="M88 220 L110 218" stroke-width="0.06"/>
      <path d="M46 216 L46 208 M238 216 L238 208" stroke-width="0.1"/>
    </g>
    <text x="142" y="200" font-size="6.5" fill="#8C2E23" stroke="none">水面上一层一层　水过不去</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「睢水为之不流」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">沙洲上搁着车，轮子转两圈，停了</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　風</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M296 196 L340 214 M312 186 L356 204" stroke-width="0.16"/>
      <path d="M300 238 L336 250" stroke-width="0.1"/>
      <path d="M352 244 L396 232" stroke-width="0.14"/>
      <path d="M400 226 L430 214 M406 238 L436 226" stroke-width="0.12"/>
      <path d="M330 268 L358 232 L372 234 L348 270 Z" stroke-width="0.22"/>
      <path d="M344 262 L360 238" stroke-width="0.08"/>
      <path d="M390 268 L404 244" stroke-width="0.12"/>
      <path d="M396 246 L410 244" stroke-width="0.14"/>
      <path d="M310 262 L322 258 M300 254 L312 250" stroke-width="0.06"/>
      <path d="M420 250 Q432 244 440 250" stroke-width="0.08"/>
    </g>
    <text x="368" y="182" font-size="6.5" fill="#8C2E23" stroke="none">折木　發屋　揚沙　晝晦</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「天暗得像夜里」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">风把车辙盖住，盖成一条平路</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　綬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M582 212 L642 212 L642 250 L582 250 Z" stroke-width="0.3"/>
      <path d="M588 218 L636 218 M588 224 L632 224 M588 230 L636 230 M588 236 L628 236 M588 242 L636 242" stroke-width="0.14"/>
      <path d="M602 212 Q602 202 610 200 Q618 200 618 212" stroke-width="0.14"/>
      <path d="M590 212 L586 206 M634 212 L638 206" stroke-width="0.1"/>
      <path d="M590 250 Q588 264 584 278 M634 250 Q636 264 640 278" stroke-width="0.1"/>
      <path d="M584 274 Q590 278 588 282 M640 274 Q634 278 636 282" stroke-width="0.08"/>
      <path d="M604 250 L604 262 M616 250 L616 262" stroke-width="0.06"/>
    </g>
    <text x="610" y="198" font-size="6.5" fill="#8C2E23" stroke="none">螭虎鈕磕掉一角　綬一半埋在沙里</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「印揣进怀里，站起来，往西走」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">他在浅滩上看见了那条紫绶</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　義理三事：水不流、风昼晦、印落沙
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十八回　符　卮　鐘", A_HTML, height=600, tip="三格：符·卮·鐘")


def b():
    return page("三事", "卷二 鸿门　第十八回　水　風　綬", B_HTML, height=600, tip="三格：水·風·綬")


FIGS = {"lu018-a-sanwu": a, "lu018-b-sanshi": b}
