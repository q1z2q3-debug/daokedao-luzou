# -*- coding: utf-8 -*-
"""LU016《第十六回 一纸挑齐赵》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M70 216 L122 210 L124 268 L72 274 Z" stroke-width="0.32"/>
      <path d="M78 226 L116 222 M78 238 L118 234 M78 250 L112 246 M78 262 L104 258" stroke-width="0.14"/>
      <path d="M124 210 Q138 208 140 218 Q138 228 126 230" stroke-width="0.2"/>
      <path d="M126 230 Q140 232 140 244 Q138 254 126 256" stroke-width="0.2"/>
      <path d="M140 218 L152 220 M140 244 L152 246" stroke-width="0.1"/>
      <path d="M132 268 L136 274" stroke-width="0.1"/>
      <path d="M156 232 L170 230" stroke-width="0.1"/>
      <path d="M172 224 L188 222 L188 246 L172 248 Z" stroke-width="0.14"/>
      <path d="M176 230 L184 229 M176 238 L184 237" stroke-width="0.06"/>
    </g>
    <text x="96" y="202" font-size="6.5" fill="#8C2E23" stroke="none">素帛二尺　墨有渣</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「如约即止，不敢东」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">他在「不敢东」停了停，又添一句</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　封泥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M334 238 L352 228 L376 232 L386 250 L374 268 L344 266 L330 252 Z" stroke-width="0.34"/>
      <path d="M352 240 L372 244 L374 258 L354 260 Z" stroke-width="0.2"/>
      <path d="M356 244 L368 247 M356 252 L368 254" stroke-width="0.08"/>
      <path d="M334 238 L322 232 L318 240 M386 250 L398 248 L400 256" stroke-width="0.12"/>
      <path d="M344 266 L340 276 M374 268 L380 278" stroke-width="0.12"/>
      <path d="M340 276 L336 280 L342 282" stroke-width="0.08"/>
      <path d="M380 278 L384 282 L378 284" stroke-width="0.08"/>
      <path d="M408 224 L440 220 L442 234 L410 238 Z" stroke-width="0.16"/>
      <path d="M414 228 L436 225 M414 233 L436 230" stroke-width="0.06"/>
      <path d="M320 250 L314 254" stroke-width="0.06"/>
    </g>
    <text x="358" y="220" font-size="6.5" fill="#8C2E23" stroke="none">印痕　「徒」缺一角</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「封泥掉在地上，碎了」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">两封一前一后，先递齐赵</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　烽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M572 282 L574 202 M648 282 L646 202" stroke-width="0.28"/>
      <path d="M574 202 L646 202" stroke-width="0.2"/>
      <path d="M566 202 L654 202" stroke-width="0.24"/>
      <path d="M566 202 L566 194 L654 194 L654 202" stroke-width="0.18"/>
      <path d="M580 282 L580 246 M600 282 L600 246 M620 282 L620 246 M640 282 L640 246" stroke-width="0.06"/>
      <path d="M598 194 Q602 184 606 194" stroke-width="0.14"/>
      <path d="M604 184 Q596 168 602 154 Q610 140 606 126" stroke-width="0.12"/>
      <path d="M616 182 Q624 166 620 152 Q614 138 620 124" stroke-width="0.1"/>
      <path d="M592 180 Q584 166 590 152 Q596 140 590 128" stroke-width="0.1"/>
      <path d="M624 176 Q632 166 636 154" stroke-width="0.06"/>
      <path d="M580 174 Q572 164 570 152" stroke-width="0.06"/>
      <path d="M574 214 L568 220 M646 214 L652 220" stroke-width="0.1"/>
    </g>
    <text x="604" y="114" font-size="6.5" fill="#8C2E23" stroke="none">烽火不點　怕人知</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「漢王之所以不敢東者」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">以大王在也——这一句是让他信</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　名物三件：帛、封泥、烽
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　兩封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M74 214 L162 208 L164 240 L76 246 Z" stroke-width="0.3"/>
      <path d="M80 222 L156 217 M80 232 L158 227" stroke-width="0.1"/>
      <path d="M88 214 L92 208 L98 214" stroke-width="0.1"/>
      <path d="M90 246 L160 241 L160 262 L90 267 Z" stroke-width="0.3"/>
      <path d="M96 254 L154 249" stroke-width="0.1"/>
      <path d="M92 267 L94 272 M156 262 L158 267" stroke-width="0.08"/>
      <path d="M170 228 L182 226 L182 244 L170 246 Z" stroke-width="0.14"/>
      <path d="M176 232 L180 232 M176 240 L180 240" stroke-width="0.06"/>
      <path d="M62 252 L60 264" stroke-width="0.06"/>
    </g>
    <text x="152" y="196" font-size="6.5" fill="#8C2E23" stroke="none">先递的一封　讓他怕</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「一封信让我放心，一封让我害怕」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">放心是假的，害怕是真的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　稱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M330 218 L424 208" stroke-width="0.3"/>
      <path d="M330 218 L330 228" stroke-width="0.12"/>
      <path d="M358 214 L358 232 M372 213 L372 231 M386 211 L386 229" stroke-width="0.08"/>
      <path d="M330 218 L326 226 L334 226" stroke-width="0.14"/>
      <path d="M330 226 L318 244" stroke-width="0.18"/>
      <path d="M306 244 L324 240 L328 258 L310 262 Z" stroke-width="0.24"/>
      <path d="M310 252 L324 249" stroke-width="0.06"/>
      <path d="M424 208 L424 232 M430 208 L430 232" stroke-width="0.16"/>
      <path d="M416 232 L440 232 L440 260 L416 260 Z" stroke-width="0.26"/>
      <path d="M422 240 L434 240" stroke-width="0.12"/>
      <path d="M376 214 L376 204" stroke-width="0.1"/>
      <path d="M368 204 L384 204" stroke-width="0.14"/>
      <path d="M376 204 L376 196 L392 190" stroke-width="0.1"/>
      <path d="M392 190 L396 196" stroke-width="0.08"/>
    </g>
    <text x="376" y="184" font-size="6.5" fill="#8C2E23" stroke="none">稱一文，量一石</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「他这个人，怕的时候不查」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">怒的时候才查。这封信是让他怕</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　轍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M560 278 Q598 262 604 232 Q610 200 616 178" stroke-width="0.2"/>
      <path d="M640 278 Q620 262 620 232 Q620 200 622 178" stroke-width="0.2"/>
      <path d="M566 268 L574 268 M576 246 L584 246 M586 224 L594 224 M594 202 L602 202" stroke-width="0.06"/>
      <path d="M634 268 L626 268 M628 246 L620 246 M620 224 L612 224 M612 202 L604 202" stroke-width="0.06"/>
      <path d="M608 196 L610 190 L614 196" stroke-width="0.14"/>
      <path d="M552 258 L556 254 M660 254 L656 250" stroke-width="0.05"/>
      <path d="M586 282 L590 278 M624 282 L620 278" stroke-width="0.05"/>
      <path d="M668 232 L672 228 M676 244 L680 240" stroke-width="0.04"/>
    </g>
    <text x="612" y="166" font-size="6.5" fill="#8C2E23" stroke="none">北去　十萬人</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「我北来，是为了齐」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">我来了，齐没有平，汉却东出了</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　義理三事：两封之挑、一称之量、北去之辙
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十六回　帛　封泥　烽", A_HTML, height=600, tip="三格：帛·封泥·烽")


def b():
    return page("三事", "卷二 鸿门　第十六回　兩封　稱　轍", B_HTML, height=600, tip="三格：兩封·稱·轍")


FIGS = {"lu016-a-sanwu": a, "lu016-b-sanshi": b}
