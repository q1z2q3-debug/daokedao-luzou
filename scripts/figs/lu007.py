# -*- coding: utf-8 -*-
"""LU007《第七回 峣关》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　組</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <ellipse cx="106" cy="230" rx="28" ry="18" stroke-width="0.4"/>
      <ellipse cx="154" cy="230" rx="28" ry="18" stroke-width="0.4"/>
      <ellipse cx="106" cy="230" rx="21" ry="11" stroke-width="0.12"/>
      <ellipse cx="154" cy="230" rx="21" ry="11" stroke-width="0.12"/>
      <path d="M130 214 L130 246 M124 220 L136 220 M124 240 L136 240" stroke-width="0.3"/>
      <path d="M130 246 Q126 262 118 274 Q114 280 110 282" stroke-width="0.36"/>
      <path d="M130 246 Q136 260 142 272 Q148 280 154 282" stroke-width="0.36"/>
      <path d="M118 274 L112 276 M142 272 L150 274" stroke-width="0.14"/>
      <path d="M118 232 L142 232" stroke-width="0.1"/>
    <text x="176" y="214" font-size="6.5" fill="#8C2E23" stroke="none">系颈</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「组是丝带，白的，很宽」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">系得不紧，也不松</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　玺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M340 276 L420 276 L420 240 L340 240 Z" stroke-width="0.56"/>
      <path d="M334 234 L426 234 L420 240 L340 240 Z" stroke-width="0.34"/>
      <path d="M340 276 L340 240 M420 276 L420 240" stroke-width="0.16"/>
      <path d="M344 250 L344 272 M356 250 L356 254 M382 250 L382 254 M406 250 L406 272" stroke-width="0.16"/>
      <path d="M340 262 L420 262" stroke-width="0.1"/>
      <path d="M354 234 L368 212 L392 212 L406 234" stroke-width="0.4"/>
      <path d="M368 212 L392 212 L392 204 L368 204 Z" stroke-width="0.28"/>
      <path d="M378 212 L378 218" stroke-width="0.1"/>
      <path d="M406 234 L414 238" stroke-width="0.12"/>
    <text x="428" y="240" font-size="6.5" fill="#8C2E23" stroke="none">缺一角</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「上天把命给了谁」</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">缺的地方已经被摸得滑了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M600 276 L600 196" stroke-width="0.3"/>
      <path d="M614 276 L614 196" stroke-width="0.3"/>
      <path d="M600 276 L614 276" stroke-width="0.18"/>
      <path d="M600 262 L614 262 M600 246 L614 246 M600 232 L614 232" stroke-width="0.14"/>
      <path d="M600 208 L614 208" stroke-width="0.14"/>
      <path d="M604 196 L604 186 M610 196 L610 186" stroke-width="0.16"/>
      <path d="M604 186 Q600 176 592 178 M610 186 Q616 176 626 180" stroke-width="0.2"/>
      <path d="M592 178 Q604 170 616 176 Q626 182 634 178" stroke-width="0.16"/>
      <path d="M606 186 L606 192" stroke-width="0.1"/>
    </g>
    <text x="638" y="184" font-size="6.5" fill="#8C2E23" stroke="none">缨</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「符节是竹的，上端有缨」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">落在玺的旁边，响了一下</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　名物三件：系颈之组、缺角之玺、竹节之符
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M64 284 L72 208 L212 208 L220 284" stroke-width="0.5"/>
      <path d="M88 284 L88 216 L104 216 L104 284" stroke-width="0.24"/>
      <path d="M182 284 L182 216 L198 216 L198 284" stroke-width="0.24"/>
      <path d="M104 226 L104 280 M182 226 L182 280" stroke-width="0.12"/>
      <path d="M108 232 L178 232 M108 244 L178 244 M108 256 L178 256 M108 268 L178 268" stroke-width="0.1"/>
      <path d="M108 238 L178 238" stroke-width="0.3"/>
      <path d="M72 208 L72 200 M212 208 L212 200" stroke-width="0.16"/>
      <path d="M64 220 L48 220 M220 220 L236 220" stroke-width="0.12"/>
      <path d="M120 200 L124 190 M160 200 L156 190" stroke-width="0.14"/>
    </g>
    <text x="132" y="186" font-size="6.5" fill="#8C2E23" stroke="none">兩山之間</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「关只有一道门」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">石头缝里长着草，草在秋天黄了</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　山</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M296 284 L326 214 L344 240 L364 196 L386 236 L406 206 L436 284" stroke-width="0.44"/>
      <path d="M320 226 L320 190" stroke-width="0.16"/>
      <path d="M320 192 L344 198 L320 208 Z" stroke-width="0.26"/>
      <path d="M362 208 L362 172" stroke-width="0.16"/>
      <path d="M362 174 L386 180 L362 190 Z" stroke-width="0.26"/>
      <path d="M406 216 L406 184" stroke-width="0.16"/>
      <path d="M406 186 L428 192 L406 202 Z" stroke-width="0.24"/>
      <path d="M338 262 L338 240" stroke-width="0.12"/>
      <path d="M338 242 L354 246 L338 252 Z" stroke-width="0.18"/>
      <path d="M392 250 L392 232" stroke-width="0.12"/>
      <path d="M392 234 L408 238 L392 244 Z" stroke-width="0.18"/>
      <path d="M312 284 L316 276 M420 284 L416 276" stroke-width="0.1"/>
    </g>
    <text x="404" y="170" font-size="6.5" fill="#8C2E23" stroke="none">三百面</text>
    <text x="366" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「山上也有兵」</text>
    <text x="366" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">旗插在山脊、树丛后面、石头缝里</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　道</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M534 250 L716 240" stroke-width="0.34"/>
      <path d="M534 262 L716 252" stroke-width="0.34"/>
      <path d="M560 248 L560 258 M600 246 L600 256 M640 244 L640 254 M680 242 L680 252" stroke-width="0.14"/>
      <path d="M572 284 L580 272 L620 272 L628 284 Z" stroke-width="0.3"/>
      <path d="M580 272 L620 272" stroke-width="0.16"/>
      <path d="M596 272 L596 258 L602 258 L602 272" stroke-width="0.2"/>
      <path d="M599 258 L599 252" stroke-width="0.12"/>
      <path d="M592 284 L594 278 M620 284 L618 278" stroke-width="0.1"/>
      <path d="M552 250 L548 244 M716 240 L720 234" stroke-width="0.1"/>
      <path d="M650 232 L658 226 M666 230 L672 224" stroke-width="0.14"/>
    </g>
    <text x="636" y="266" font-size="6.5" fill="#8C2E23" stroke="none">土台</text>
    <text x="620" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「车停在那条路上，没有再往前」</text>
    <text x="620" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">轵道是咸阳东门外的一条土路</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　義理三事：峣关之门、山上之旗、轵道之土
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第七回　組　璽　節", A_HTML,
                height=600, tip="三格：組·璽·節")


def b():
    return page("三事", "卷一 鹿走　第七回　關　山　道", B_HTML,
                height=600, tip="三格：關·山·道")


FIGS = {"lu007-a-sanwu": a, "lu007-b-sanshi": b}
