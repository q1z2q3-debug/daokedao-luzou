# -*- coding: utf-8 -*-
"""LU003《第三回 项梁会薛》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　牧杖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M108 280 L122 162" stroke-width="0.42"/>
      <path d="M115 281 L129 163" stroke-width="0.42"/>
      <path d="M125.5 162 Q126 136 146 134 Q166 134 166 150" stroke-width="0.34"/>
      <path d="M132 164 Q133 142 148 141 Q160 142 160 152" stroke-width="0.2"/>
      <path d="M166 150 L166 156" stroke-width="0.24"/>
      <path d="M166 156 Q162 158 161 163" stroke-width="0.16"/>
      <path d="M154 163 Q161 160 168 163 L172 179 Q161 184 150 179 Z" stroke-width="0.44"/>
      <path d="M152 179 L170 179" stroke-width="0.18"/>
      <path d="M153 168 L169 168" stroke-width="0.1"/>
      <path d="M161 184 L161 188" stroke-width="0.16"/>
      <path d="M108 284 L110 284 M115 284 L117 284" stroke-width="0.14"/>
    </g>
    <text x="176" y="172" font-size="7" fill="#8C2E23" stroke="none">鈴</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「鈴是主家的」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">杖握得久，木上有油光</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　玉璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M338 280 L414 280 L414 246 L338 246 Z" stroke-width="0.62"/>
      <path d="M338 270 L414 270" stroke-width="0.36"/>
      <path d="M346 278 L346 264 M358 278 L358 262 M370 278 L370 261 M382 278 L382 261 M394 278 L394 262 M406 278 L406 264" stroke-width="0.22"/>
      <path d="M338 246 L414 246 L390 224 L362 224 Z" stroke-width="0.5"/>
      <path d="M362 224 L390 224 L384 214 L368 214 Z" stroke-width="0.34"/>
      <path d="M370 214 L382 214 L382 206 L370 206 Z" stroke-width="0.16"/>
      <path d="M344 254 L408 254" stroke-width="0.1"/>
      <path d="M338 280 L338 250 M414 280 L414 250" stroke-width="0.14"/>
    </g>
    <text x="392" y="202" font-size="6.5" fill="#8C2E23" stroke="none">方二寸</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「寡人……年少的很」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">捧璽的手，指節是白的</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <rect x="578" y="134" width="16" height="134" stroke-width="0.42"/>
      <rect x="602" y="128" width="16" height="140" stroke-width="0.42"/>
      <rect x="626" y="134" width="16" height="134" stroke-width="0.42"/>
      <path d="M574 166 L646 166" stroke-width="0.2"/>
      <path d="M574 240 L646 240" stroke-width="0.2"/>
      <path d="M584 178 L588 178 M584 190 L588 190 M584 202 L588 202" stroke-width="0.1"/>
      <path d="M608 174 L612 174 M608 186 L612 186 M608 198 L612 198 M608 210 L612 210" stroke-width="0.1"/>
      <path d="M632 182 L636 182 M632 194 L636 194" stroke-width="0.1"/>
      <circle cx="608" cy="226" r="2.8" stroke="#8C2E23" stroke-width="0.6"/>
      <circle cx="632" cy="212" r="2.5" stroke="#8C2E23" stroke-width="0.55"/>
      <circle cx="584" cy="232" r="2.2" stroke="#8C2E23" stroke-width="0.5"/>
      <circle cx="632" cy="250" r="2.2" stroke="#8C2E23" stroke-width="0.5"/>
    </g>
    <text x="614" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「開到第七次，他們就知道自己是韓人」</text>
    <text x="614" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">潁川的城，一座一座</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　名物三件：牧羊之杖、立王之璽、潁川之簡
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　壇</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M56 284 L72 262 L208 262 L224 284" stroke-width="0.4"/>
      <path d="M60 277 L76 262 M212 262 L220 277" stroke-width="0.1"/>
      <path d="M72 262 L86 238 L194 238 L208 262" stroke-width="0.34"/>
      <path d="M76 256 L88 238 M192 238 L202 256" stroke-width="0.1"/>
      <path d="M86 238 L98 214 L182 214 L194 238" stroke-width="0.28"/>
      <path d="M101 214 L109 200 L171 200 L179 214" stroke-width="0.18"/>
      <path d="M118 200 Q118 188 140 188 Q162 188 162 200 Q162 212 140 212 Q118 212 118 200 Z" stroke-width="0.4"/>
      <path d="M122 198 Q122 190 140 190 Q158 190 158 198" stroke-width="0.14"/>
      <path d="M126 206 L154 206" stroke-width="0.1"/>
      <path d="M140 188 L140 184" stroke-width="0.18"/>
      <path d="M132 210 L132 216 M140 212 L140 218 M148 210 L148 216" stroke-width="0.2"/>
    </g>
    <text x="170" y="196" font-size="6.5" fill="#8C2E23" stroke="none">封土</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「王不必多言」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">土築三層，高三尺</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　井</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M330 284 L344 262 L400 262 L414 284" stroke-width="0.4"/>
      <path d="M344 262 L400 262" stroke-width="0.2"/>
      <path d="M356 266 L388 266 L388 280 L356 280 Z" stroke-width="0.46"/>
      <path d="M356 266 L352 262 M388 266 L392 262 M356 280 L352 282 M388 280 L392 282" stroke-width="0.16"/>
      <path d="M362 268 L378 278 M370 266 L386 276 M358 272 L370 280 M374 266 L386 274" stroke-width="0.1"/>
      <path d="M402 276 Q412 274 412 280 Q412 286 402 284 Q396 282 396 278 Q396 275 402 276" stroke-width="0.24"/>
      <path d="M398 272 Q410 270 410 277 Q410 284 398 283 Q392 280 392 276 Q392 273 398 272" stroke-width="0.14"/>
    <text x="396" y="256" font-size="6.5" fill="#8C2E23" stroke="none">井口</text>
    <text x="374" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「三日之後，井沒有人打了」</text>
    <text x="374" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">繩盤在井台上，沒有解開</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　溝</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M520 272 L564 272" stroke-width="0.5"/>
      <path d="M652 272 L700 272" stroke-width="0.5"/>
      <path d="M564 272 L572 296 L640 296 L648 272" stroke-width="0.4"/>
      <path d="M570 272 L577 290 L635 290 L642 272" stroke-width="0.18"/>
      <path d="M577 290 L635 290" stroke-width="0.2"/>
      <path d="M584 296 L588 290 M600 296 L604 290 M616 296 L620 290" stroke-width="0.1"/>
      <path d="M540 270 L540 206" stroke-width="0.16"/>
      <path d="M540 208 L566 214 L540 226 Z" stroke-width="0.3"/>
      <path d="M670 270 L670 206" stroke-width="0.16"/>
      <path d="M670 208 L644 214 L670 226 Z" stroke-width="0.3"/>
    <text x="624" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「你的兵，為什麼聽你」</text>
    <text x="624" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">溝不深，人可以跳過去</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　義理三事：名之壇、屠後之井、兩軍之溝
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第三回　牧杖　玉璽　簡", A_HTML,
                height=600, tip="三格：牧杖·玉璽·簡")


def b():
    return page("三事", "卷一 鹿走　第三回　壇　井　溝", B_HTML,
                height=600, tip="三格：壇·井·溝")


FIGS = {"lu003-a-sanwu": a, "lu003-b-sanshi": b}
