# -*- coding: utf-8 -*-
"""LU009《第九回 夜驰》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　筆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M62 280 L236 280" stroke-width="0.14"/>
      <path d="M96 214 L170 272" stroke-width="0.44"/>
      <path d="M104 206 L178 264" stroke-width="0.44"/>
      <path d="M96 214 L104 206" stroke-width="0.24"/>
      <path d="M96 214 Q90 210 88 204 Q92 199 98 202" stroke-width="0.16"/>
      <path d="M104 204 L120 206" stroke-width="0.1"/>
      <path d="M170 272 L180 264 L198 288 Z" stroke-width="0.34"/>
      <path d="M198 288 L204 294" stroke-width="0.26"/>
      <path d="M120 220 L136 224 M132 230 L148 234" stroke-width="0.1"/>
      <path d="M190 282 Q192 288 194 292" stroke-width="0.2"/>
      <path d="M194 292 L196 296" stroke-width="0.26"/>
    </g>
    <text x="200" y="300" font-size="6.5" fill="#8C2E23" stroke="none">墨</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「笔在抖，写到『尽』就稳了」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">秦笔，兔毫，杆上两字看不清</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M306 216 L428 216 L428 272 L306 272 Z" stroke-width="0.44"/>
      <path d="M306 216 L292 210" stroke-width="0.14"/>
      <path d="M306 272 L292 278" stroke-width="0.14"/>
      <path d="M306 216 L306 272" stroke-width="0.08"/>
      <path d="M314 228 L356 228 M314 236 L392 236 M314 244 L372 244 M314 252 L400 252 M314 260 L344 260" stroke-width="0.12"/>
      <path d="M408 224 L408 264" stroke-width="0.16"/>
      <path d="M414 232 L414 254" stroke-width="0.1"/>
      <path d="M316 268 L360 268" stroke-width="0.1"/>
      <path d="M398 268 Q406 264 410 268" stroke-width="0.1"/>
    </g>
    <text x="372" y="204" font-size="6.5" fill="#8C2E23" stroke="none">三行</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「话是他的，字是我的」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一面削平，一面还留着削痕</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　封泥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 282 L728 282" stroke-width="0.14"/>
      <path d="M596 244 Q594 226 614 220 Q638 214 654 224 Q660 232 656 250 Q650 266 628 270 Q604 272 596 260 Z" stroke-width="0.44"/>
      <path d="M610 234 L630 232 L632 248 L612 250 Z" stroke-width="0.26"/>
      <path d="M616 238 L626 238 M616 244 L626 244" stroke-width="0.1"/>
      <path d="M600 268 L596 280" stroke-width="0.14"/>
      <path d="M652 268 L656 280" stroke-width="0.14"/>
      <path d="M604 268 L600 278 M650 268 L654 278" stroke-width="0.1"/>
    </g>
    <text x="620" y="216" font-size="6.5" fill="#8C2E23" stroke="none">印缺一角</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「缺在『伤』字上」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">用了全手的力，一压压到底</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第九回　名物三件：筆、牘、封泥
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 256 L238 256" stroke-width="0.2"/>
      <path d="M46 262 L238 262" stroke-width="0.1"/>
      <path d="M76 244 Q82 252 76 258 M94 242 Q100 252 94 258 M112 244 Q118 252 112 258 M130 242 Q136 252 130 258 M148 244 Q154 252 148 258" stroke-width="0.26"/>
      <path d="M78 268 Q80 276 86 276 Q92 276 92 268 M112 270 Q114 278 120 278 Q126 278 126 270 M146 268 Q148 276 154 276 Q160 276 160 268 M180 270 Q182 278 188 278 Q194 278 194 270" stroke-width="0.24"/>
      <path d="M162 268 L164 274 M166 268 L170 274" stroke-width="0.1"/>
      <path d="M186 236 L214 238 L216 254" stroke-width="0.1"/>
      <path d="M170 232 L196 234" stroke-width="0.1"/>
    </g>
    <text x="120" y="228" font-size="6.5" fill="#8C2E23" stroke="none">馬蹄</text>
    <text x="196" y="266" font-size="6.5" fill="#8C2E23" stroke="none">脚尖</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「露上一行印，往北去了」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">马蹄在后，脚尖在前，走得轻</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　燈</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M366 282 L366 276" stroke-width="0.22"/>
      <path d="M340 276 L392 276" stroke-width="0.28"/>
      <path d="M340 276 L348 270 L384 270 L392 276" stroke-width="0.24"/>
      <path d="M350 270 L350 232" stroke-width="0.22"/>
      <path d="M382 270 L382 232" stroke-width="0.22"/>
      <path d="M352 242 L380 242 M352 252 L380 252 M352 262 L380 262" stroke-width="0.08"/>
      <path d="M348 232 L384 232" stroke-width="0.26"/>
      <path d="M344 226 L388 226 L384 232 L348 232 Z" stroke-width="0.2"/>
      <path d="M366 226 L366 214" stroke-width="0.14"/>
      <path d="M356 218 Q356 206 366 206 Q376 206 376 218" stroke-width="0.2"/>
      <path d="M366 244 L366 258 M362 250 L370 250" stroke-width="0.1"/>
      <path d="M352 240 Q344 246 340 252 M380 240 Q388 246 392 252" stroke-width="0.08"/>
    <text x="392" y="240" font-size="6.5" fill="#8C2E23" stroke="none">紗</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「风吹过来，光就晃」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">帐外一盏，军营西边只这一盏</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　轡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 282 L728 282" stroke-width="0.14"/>
      <path d="M540 224 L672 272" stroke-width="0.34"/>
      <path d="M540 230 L670 278" stroke-width="0.18"/>
      <path d="M544 226 L674 274" stroke-width="0.1"/>
      <path d="M668 218 L548 268" stroke-width="0.34"/>
      <path d="M666 224 L546 274" stroke-width="0.18"/>
      <path d="M606 246 L614 246 L614 254 L606 254 Z" stroke-width="0.24"/>
      <path d="M700 232 L714 234 M700 240 L714 242" stroke-width="0.24"/>
      <path d="M700 236 L690 236" stroke-width="0.18"/>
      <path d="M538 220 L530 226 M538 274 L530 280" stroke-width="0.12"/>
    <text x="620" y="206" font-size="6.5" fill="#8C2E23" stroke="none">銜</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这马不烈，跑起来稳」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">跑到三十里，辔上全是汗</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第九回　義理三事：露上之印、帐外之燈、夜路之轡
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第九回　筆　牘　封泥", A_HTML,
                height=600, tip="三格：筆·牘·封泥")


def b():
    return page("三事", "卷一 鹿走　第九回　印　燈　轡", B_HTML,
                height=600, tip="三格：印·燈·轡")


FIGS = {"lu009-a-sanwu": a, "lu009-b-sanshi": b}
