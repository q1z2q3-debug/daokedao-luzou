# -*- coding: utf-8 -*-
"""LU040《第四十回 大风 四百年》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　筑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M88 228 L176 228 L176 252 L88 252 Z" stroke-width="0.24"/>
      <path d="M88 234 L176 234 M88 239 L176 239 M88 244 L176 244 M88 248 L176 248" stroke-width="0.05"/>
      <path d="M96 252 L96 274 M168 252 L168 274" stroke-width="0.14"/>
      <polygon points="186,196 214,214 209,222 181,204" stroke-width="0.16"/>
      <path d="M186 201 L210 218" stroke-width="0.05"/>
    </g>
    <text x="126" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">筑　五弦　身木弦絲</text>
    <text x="126" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">左按弦　右執竹尺</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">筑與竹尺</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">打下去　聲是悶的　悶是因為弦粗</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　酒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 282 L486 282" stroke-width="0.14"/>
      <path d="M350 208 L336 224 L328 244 L332 258 L344 266 L380 270 L416 266 L428 258 L432 244 L424 224 L410 208 Z" stroke-width="0.24"/>
      <path d="M346 206 L414 206 L414 212 L346 212 Z" stroke-width="0.1"/>
      <path d="M330 252 L430 252" stroke-width="0.04"/>
      <path d="M330 240 L430 240 M334 258 L426 258" stroke-width="0.04"/>
      <path d="M446 208 L468 208 L470 216 L468 240 L446 240 Z" stroke-width="0.16"/>
      <path d="M450 236 L452 248 M458 236 L460 248 M465 236 L467 248" stroke-width="0.1"/>
      <path d="M448 214 L468 214" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">置酒沛宮　縱酒不設量</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十餘日　日樂飲極歡</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一甕一卮</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">極歡是到頂了　到頂就不能再往上</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　復</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M570 222 L612 222 L612 227 L618 227 L618 233 L612 233 L612 239 L618 239 L618 245 L612 245 L612 251 L618 251 L618 257 L612 257 L612 266 L570 266 Z" stroke-width="0.2"/>
      <path d="M670 222 L628 222 L628 227 L622 227 L622 233 L628 233 L628 239 L622 239 L622 245 L628 245 L628 251 L622 251 L622 257 L628 257 L628 266 L670 266 Z" stroke-width="0.2"/>
      <path d="M584 222 L584 266 M656 222 L656 266" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">以沛為湯沐邑　復其民</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">世世無有所與　並復豐　比沛</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">合券</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一句話管到看不見的人</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四十回　名物三事：一张五弦的筑与一根竹尺、一只盛酒的大瓮、一副合得上的复除之券
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　邑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 284 L238 284" stroke-width="0.14"/>
      <path d="M92 278 L92 196 M186 278 L186 196" stroke-width="0.24"/>
      <path d="M84 196 L194 196" stroke-width="0.16"/>
      <path d="M84 190 L194 190" stroke-width="0.06"/>
      <path d="M92 202 L186 202" stroke-width="0.04"/>
      <path d="M92 214 L186 214" stroke-width="0.04"/>
      <path d="M100 208 L100 216 M110 208 L110 216 M120 208 L120 216 M132 208 L132 216 M142 208 L142 216 M152 208 L152 216 M162 208 L162 216 M172 208 L172 216" stroke-width="0.04"/>
      <circle cx="132" cy="228" r="5" stroke-width="0.1"/>
      <circle cx="146" cy="228" r="5" stroke-width="0.1"/>
      <circle cx="102" cy="228" r="4" stroke-width="0.08"/>
      <circle cx="176" cy="228" r="4" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">沛中空縣　皆之邑西</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">邑西有高地　高地能見車</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一縣之門</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">留不是歇　是把車停在一個地方　然後不走</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　三尺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 282 L486 282" stroke-width="0.14"/>
      <path d="M300 194 L448 194 L448 202 L300 202 Z" stroke-width="0.16"/>
      <path d="M308 194 L308 202 M320 194 L320 202 M332 194 L332 202 M344 194 L344 202 M356 194 L356 202 M368 194 L368 202 M380 194 L380 202 M392 194 L392 202 M404 194 L404 202 M416 194 L416 202 M428 194 L428 202 M440 194 L440 202" stroke-width="0.04"/>
      <path d="M306 234 L446 210 L452 212 L446 214 L306 238 Z" stroke-width="0.2"/>
      <path d="M298 232 L314 241" stroke-width="0.16"/>
      <path d="M300 242 L280 256" stroke-width="0.14"/>
      <circle cx="276" cy="259" r="4.2" stroke-width="0.1"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">吾以布衣提三尺劍取天下</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">量劍的尺　跟量布的尺　是同一把</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">尺與劍</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">三尺是常數　一步就是一步</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　塬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M532 258 L566 244 L600 250 L640 240 L676 246 L706 236" stroke-width="0.24"/>
      <path d="M532 258 L704 258" stroke-width="0.08"/>
      <path d="M532 258 L524 274 M704 258 L712 274" stroke-width="0.12"/>
      <path d="M583 252 L583 218 L588 210 L600 206 L612 210 L617 218 L617 252" stroke-width="0.2"/>
      <path d="M574 252 L626 252 L622 264 L578 264 Z" stroke-width="0.18"/>
      <path d="M583 222 L617 222" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">丙寅　葬　長陵之塬</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">塬高　風大</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一處塬</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">四百年這個數　是後來的人給的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四十回　義理三事：一座空了人的县门、一把尺与一柄剑、一处高塬连着长天
</div>
</div>
"""


def a():
    return page("筑酒券", "卷四 垓下　第四十回　筑　酒　復", A_HTML, height=600, tip="三格：筑與竹尺·一甕一卮·合券")


def b():
    return page("邑尺塬", "卷四 垓下　第四十回　邑　尺　塬", B_HTML, height=600, tip="三格：縣門·尺與劍·一處塬")


FIGS = {"lu040-a-sanwu": a, "lu040-b-sanshi": b}
