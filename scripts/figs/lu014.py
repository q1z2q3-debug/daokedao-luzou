# -*- coding: utf-8 -*-
"""LU014《第十四回 夜追》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M104 232 L182 186" stroke-width="0.36"/>
      <path d="M110 238 L188 192" stroke-width="0.3"/>
      <path d="M107 235 L185 189" stroke-width="0.1"/>
      <path d="M182 186 L192 180 L188 192" stroke-width="0.18"/>
      <path d="M104 232 L112 238" stroke-width="0.16"/>
      <path d="M100 234 L86 240" stroke-width="0.4"/>
      <path d="M100 228 L84 236" stroke-width="0.3"/>
      <path d="M100 228 L104 232" stroke-width="0.16"/>
      <path d="M86 240 L62 252" stroke-width="0.3"/>
      <path d="M84 236 L60 248" stroke-width="0.26"/>
      <path d="M62 252 L66 258 L60 262 L56 254 Z" stroke-width="0.24"/>
      <path d="M74 244 L76 250 M80 242 L82 248" stroke-width="0.1"/>
      <path d="M126 218 L130 222 M146 208 L150 212 M166 198 L170 202" stroke-width="0.08"/>
    </g>
    <text x="130" y="172" font-size="6.5" fill="#8C2E23" stroke="none">鞘上裂一道，皮繩纏著</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「剑出鞘三寸」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守门的让开了</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M322 214 L404 208 L408 262 L326 268 Z" stroke-width="0.4"/>
      <path d="M328 226 L402 220" stroke-width="0.1"/>
      <path d="M330 236 L392 231 M330 246 L400 240 M330 256 L386 251" stroke-width="0.14"/>
      <path d="M404 216 L414 214 L416 260 L408 262" stroke-width="0.2"/>
      <path d="M334 216 L338 210 M350 214 L354 208 M366 212 L370 206" stroke-width="0.08"/>
      <path d="M342 272 L350 268 M360 270 L366 266" stroke-width="0.06"/>
      <path d="M378 250 L392 248 L393 254 L379 256 Z" stroke-width="0.1"/>
    </g>
    <text x="366" y="200" font-size="6.5" fill="#8C2E23" stroke="none">一斗少二升　四十七斗</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「上头看总数，我看戟」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">多写一行：柄断能接，柲断不能接</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M566 200 L636 200 L636 254 L566 254 Z" stroke-width="0.4"/>
      <path d="M601 200 L601 254" stroke-width="0.1"/>
      <path d="M570 212 L596 212 M570 222 L596 222 M606 212 L632 212 M606 222 L632 222" stroke-width="0.16"/>
      <path d="M570 236 L580 236 L580 244 L570 244 Z" stroke-width="0.12"/>
      <path d="M622 236 L632 236 L632 244 L622 244 Z" stroke-width="0.12"/>
      <path d="M566 206 L560 202 M636 206 L642 202" stroke-width="0.12"/>
      <path d="M580 258 L580 264 M620 258 L620 264" stroke-width="0.1"/>
      <path d="M566 236 L558 240 L566 244" stroke-width="0.14"/>
    </g>
    <text x="604" y="188" font-size="6.5" fill="#8C2E23" stroke="none">中分為二　合而後過</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「出去要符」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">我没有符。他拔剑，剑出鞘三寸</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　名物三件：劍、牘、符
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　月</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M144 196 L144 200" stroke-width="0.1"/>
      <path d="M144 146 C128 150 122 168 136 176 C144 180 150 176 154 172" stroke-width="0.34"/>
      <path d="M144 148 C137 156 137 168 144 174" stroke-width="0.1"/>
      <path d="M112 140 L104 132 M170 142 L180 136 M102 166 L92 162" stroke-width="0.1"/>
      <path d="M74 186 L214 186" stroke-width="0.12"/>
      <path d="M84 200 Q100 190 118 198 Q136 206 152 196 Q172 186 200 198" stroke-width="0.14"/>
      <path d="M88 216 Q104 208 122 214 Q142 220 160 212 Q180 204 202 214" stroke-width="0.12"/>
      <path d="M96 232 L104 228 M116 234 L124 230 M140 232 L148 228" stroke-width="0.08"/>
      <path d="M132 262 Q150 274 168 264" stroke-width="0.1"/>
      <path d="M160 282 L162 274" stroke-width="0.06"/>
    </g>
    <text x="176" y="172" font-size="6.5" fill="#8C2E23" stroke="none">月圆　白得发亮</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「山道上没有灯，只有月」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">月照在石头上，石头上是灰的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　蹄印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M292 216 Q330 204 372 214 Q414 224 458 212" stroke-width="0.2"/>
      <path d="M300 240 Q340 228 384 238 Q428 248 456 236" stroke-width="0.14"/>
      <path d="M308 208 L308 214 Q315 222 322 214 L322 208" stroke-width="0.14"/>
      <path d="M326 216 L326 222 Q333 230 340 222 L340 216" stroke-width="0.14"/>
      <path d="M344 208 L344 214 Q351 222 358 214 L358 208" stroke-width="0.14"/>
      <path d="M362 216 L362 222 Q369 230 376 222 L376 216" stroke-width="0.14"/>
      <path d="M380 208 L380 214 Q387 222 394 214 L394 208" stroke-width="0.14"/>
      <path d="M398 216 L398 222 Q405 230 412 222 L412 216" stroke-width="0.14"/>
      <path d="M416 208 L416 214 Q423 222 430 214 L430 208" stroke-width="0.14"/>
      <path d="M434 216 L434 222 Q441 230 448 222 L448 216" stroke-width="0.14"/>
      <path d="M340 264 L346 268 M360 260 L366 264 M382 268 L388 272" stroke-width="0.08"/>
      <path d="M420 262 L428 266" stroke-width="0.06"/>
    </g>
    <text x="372" y="188" font-size="6.5" fill="#8C2E23" stroke="none">一走一回　脚印两行</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「蹄声在山里响，比白天远」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">跑到半夜，第二匹马的腿软了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　斗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M572 200 L636 200 L630 246 L578 246 Z" stroke-width="0.42"/>
      <path d="M572 200 L566 208 L578 208" stroke-width="0.16"/>
      <path d="M636 200 L642 208 L630 208" stroke-width="0.16"/>
      <path d="M578 208 L630 208 L630 214 L578 214 Z" stroke-width="0.14"/>
      <path d="M578 226 L630 226 M578 236 L630 236" stroke-width="0.1"/>
      <path d="M572 196 Q600 184 632 194" stroke-width="0.2"/>
      <path d="M566 254 L528 258 L524 250 L562 246 Z" stroke-width="0.24"/>
      <path d="M642 232 Q654 226 664 232" stroke-width="0.14"/>
      <path d="M660 226 L668 222" stroke-width="0.1"/>
      <path d="M664 232 L670 236" stroke-width="0.1"/>
    </g>
    <text x="652" y="212" font-size="6.5" fill="#8C2E23" stroke="none">底厚一指　一斗少二升</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「换斗，一次花四百石」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不换，一年丢四万石</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　義理三事：月下之道、蹄印之远、斗中之亏
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十四回　劍　牘　符", A_HTML,
                height=600, tip="三格：劍·牘·符")


def b():
    return page("三事", "卷二 鸿门　第十四回　月　蹄印　斗", B_HTML,
                height=600, tip="三格：月·蹄印·斗")


FIGS = {"lu014-a-sanwu": a, "lu014-b-sanshi": b}
