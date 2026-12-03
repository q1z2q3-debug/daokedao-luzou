# -*- coding: utf-8 -*-
"""LU036《第三十六回 未央 新宫》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　版</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L240 282" stroke-width="0.14"/>
      <path d="M100 198 L210 198 L210 278 L100 278 Z" stroke-width="0.24"/>
      <path d="M100 198 L96 190 L214 190 L210 198" stroke-width="0.1"/>
      <path d="M108 190 Q126 180 144 190 M150 190 Q162 182 172 190" stroke-width="0.08"/>
      <path d="M88 168 L88 282 M222 168 L222 282" stroke-width="0.18"/>
      <path d="M84 206 L226 206 M84 252 L226 252" stroke-width="0.12"/>
      <path d="M84 210 L84 220 M226 210 L226 220 M84 256 L84 266 M226 256 L226 266" stroke-width="0.06"/>
      <path d="M112 214 L112 244 M196 214 L196 244" stroke-width="0.04"/>
    </g>
    <text x="126" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩版夾土　土在兩版之間</text>
    <text x="126" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">版高一節　土夯一寸一分實</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">版築</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">牆是夯的　牆上没有地方刻名字</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　礎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 284 L486 284" stroke-width="0.14"/>
      <polygon points="330,246 430,238 446,254 346,262" stroke-width="0.22"/>
      <path d="M330 246 L330 258 L346 274 L346 262" stroke-width="0.12"/>
      <path d="M430 238 L430 250 L446 266 L446 254" stroke-width="0.12"/>
      <path d="M346 262 L346 274 M446 254 L446 266" stroke-width="0.12"/>
      <path d="M374 246 L374 172 M392 244 L392 172" stroke-width="0.2"/>
      <ellipse cx="383" cy="172" rx="9" ry="3.4" stroke-width="0.14"/>
      <path d="M374 200 L392 200 M374 224 L392 224" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">礎方　四邊二尺　厚一尺</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">露出地面兩寸　柱脚不沾水</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">柱礎</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">礎是不說話的石　說話的是壓在上面的重</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　瓦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <circle cx="618" cy="212" r="46" stroke-width="0.22"/>
      <circle cx="618" cy="212" r="38" stroke-width="0.08"/>
      <rect x="596" y="190" width="44" height="44" stroke-width="0.16"/>
      <path d="M606 202 L630 202 M606 212 L630 212 M606 222 L622 222" stroke-width="0.1"/>
      <circle cx="618" cy="212" r="33" stroke-width="0.05"/>
      <path d="M584 262 L652 262 L652 278 L584 278 Z" stroke-width="0.16"/>
      <path d="M596 262 L596 278 M618 262 L618 278 M640 262 L640 278" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">瓦當是筒瓦的頭　圓面朝外</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上面的字是模子壓的　壓得深</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">瓦當</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">壓出來的字　邊上擠一道土　没有擦</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十六回　名物三事：两版夹的一垛土、一块承重的石、一枚压了字的瓦头
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　尺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M42 268 L240 268" stroke-width="0.14"/>
      <path d="M56 216 L224 216 L224 250 L56 250 Z" stroke-width="0.24"/>
      <path d="M64 216 L64 224 M80 216 L80 224 M96 216 L96 224 M112 216 L112 224 M128 216 L128 224 M144 216 L144 224 M160 216 L160 224 M176 216 L176 224 M192 216 L192 224 M208 216 L208 224" stroke-width="0.1"/>
      <path d="M72 216 L72 220 M88 216 L88 220 M104 216 L104 220 M120 216 L120 220 M136 216 L136 220 M152 216 L152 220 M168 216 L168 220 M184 216 L184 220 M200 216 L200 220" stroke-width="0.05"/>
      <path d="M64 250 L64 244 M80 250 L80 244 M96 250 L96 244 M112 250 L112 244 M128 250 L128 244 M144 250 L144 244 M160 250 L160 244 M176 250 L176 244 M192 250 L192 244 M208 250 L208 244" stroke-width="0.06"/>
      <circle cx="214" cy="224" r="3" stroke-width="0.1"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">尺是木的　没有上漆　也没有字</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上了漆　磨了就不准</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一把木尺</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">尺不必说话　尺说话的方式是量</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　闕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 282 L486 282" stroke-width="0.14"/>
      <polygon points="300,282 300,184 342,184 342,282" stroke-width="0.24"/>
      <polygon points="416,282 416,190 456,190 456,282" stroke-width="0.24"/>
      <path d="M296 178 L346 178 L346 186 L296 186 Z" stroke-width="0.14"/>
      <path d="M412 184 L460 184 L460 192 L412 192 Z" stroke-width="0.14"/>
      <path d="M294 274 L348 274 L348 282 L294 282 Z" stroke-width="0.12"/>
      <path d="M410 274 L462 274 L462 282 L410 282 Z" stroke-width="0.12"/>
      <path d="M310 200 L310 276 M330 200 L330 276 M428 206 L428 276 M446 206 L446 276" stroke-width="0.05"/>
      <path d="M348 282 L410 282" stroke-width="0.14"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">闕立在門的兩邊　台上没有頂</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">没有頂　是為了讓人看見它的高</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">闕</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">高的東西　不用說話</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　卮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M592 196 L648 196 L648 268 L592 268 Z" stroke-width="0.24"/>
      <ellipse cx="620" cy="196" rx="28" ry="7" stroke-width="0.14"/>
      <path d="M604 182 L636 182 L640 190 L600 190 Z" stroke-width="0.14"/>
      <ellipse cx="620" cy="182" rx="6" ry="2.6" stroke-width="0.1"/>
      <ellipse cx="620" cy="268" rx="28" ry="6" stroke-width="0.1"/>
      <path d="M648 208 Q666 214 664 228 Q662 240 646 240" stroke-width="0.14"/>
      <path d="M592 214 L648 214 M592 232 L648 232 M592 250 L648 250" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">玉卮　高六寸　有一耳</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">耳上穿孔　孔裏穿繩　繩繫在腕上</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一耳玉卮</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">繫繩是為了不掉　掉了就見血</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十六回　義理三事：一把不漆的尺、两个不封顶的台、一只系了绳的玉卮
</div>
</div>
"""


def a():
    return page("版礎瓦", "卷四 垓下　第三十六回　版　礎　瓦", A_HTML, height=600, tip="三格：版築·柱礎·瓦當")


def b():
    return page("尺闕卮", "卷四 垓下　第三十六回　尺　闕　卮", B_HTML, height=600, tip="三格：尺·闕·卮")


FIGS = {"lu036-a-sanwu": a, "lu036-b-sanshi": b}
