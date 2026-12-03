# -*- coding: utf-8 -*-
"""LU034《第三十四回 白登 七日》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　弓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 286 L244 286" stroke-width="0.14"/>
      <path d="M74 158 Q40 222 74 286" stroke-width="0.3"/>
      <path d="M74 158 L74 286" stroke-width="0.16"/>
      <path d="M60 158 L88 158 M60 286 L88 286" stroke-width="0.08"/>
      <path d="M64 222 L188 222" stroke-width="0.18"/>
      <polygon points="188,216 204,222 188,228" stroke-width="0.14"/>
      <path d="M64 218 L56 214 M64 226 L56 230 M76 218 L70 212 M76 226 L70 232" stroke-width="0.1"/>
      <path d="M68 222 L72 218 M68 222 L72 226" stroke-width="0.06"/>
    </g>
    <text x="126" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">持滿　傅矢　外鄉</text>
    <text x="126" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">弓是滿的　箭是扣著的　鏃朝外</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">滿弦</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">天寒弦硬　拉滿會響　幾千張一起響</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　臺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M272 286 L486 286" stroke-width="0.14"/>
      <polygon points="292,286 466,286 434,210 324,210" stroke-width="0.26"/>
      <path d="M324 210 L434 210" stroke-width="0.16"/>
      <path d="M292 286 L324 210 M466 286 L434 210" stroke-width="0.06"/>
      <path d="M318 232 L400 232 M306 258 L412 258" stroke-width="0.04"/>
      <path d="M340 210 L338 190 M350 210 L350 192 M360 210 L362 190" stroke-width="0.1"/>
      <path d="M338 196 Q342 192 346 196 M350 198 Q354 194 358 198" stroke-width="0.05"/>
      <path d="M300 286 Q316 276 332 286 M420 286 Q436 278 452 286" stroke-width="0.08"/>
    </g>
    <text x="380" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">臺在平城東七里　臺不高</text>
    <text x="380" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">土是白的　白的是鹼</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">白登臺</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">占了高　就下不來</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　帛</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M572 218 L668 218 L668 254 L572 254 Z" stroke-width="0.22"/>
      <ellipse cx="572" cy="236" rx="9" ry="18" stroke-width="0.18"/>
      <ellipse cx="668" cy="236" rx="9" ry="18" stroke-width="0.18"/>
      <path d="M586 236 L654 236" stroke-width="0.04"/>
      <path d="M596 218 L596 254 M644 218 L644 254" stroke-width="0.1"/>
      <path d="M588 226 L604 226 M636 246 L652 246" stroke-width="0.05"/>
      <path d="M604 214 Q612 204 620 214 Q628 224 636 214" stroke-width="0.1"/>
      <path d="M620 208 L620 220" stroke-width="0.05"/>
      <path d="M566 262 L674 262" stroke-width="0.06"/>
    </g>
    <text x="618" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帛一匹　捲成筒　絲繩繫兩道</text>
    <text x="618" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">厚遺　厚到什麼樣　不寫</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一匹帛</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">六個人抬一隻匣　夜裡出去　沒有舉火</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十四回　名物三事：一張拉滿的弓、一座白色的臺、一匹捲成筒的帛
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　雪</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 278 L238 278" stroke-width="0.14"/>
      <path d="M62 278 Q92 264 122 278" stroke-width="0.12"/>
      <path d="M140 278 Q172 262 204 278" stroke-width="0.12"/>
      <path d="M76 278 Q88 270 100 278" stroke-width="0.05"/>
      <path d="M152 278 Q166 270 180 278" stroke-width="0.05"/>
      <path d="M56 240 L56 278 M64 246 L64 278 M48 250 L48 278" stroke-width="0.08"/>
      <path d="M70 240 Q74 234 80 238 M62 252 Q68 248 72 254" stroke-width="0.05"/>
      <path d="M214 244 L214 278 M222 250 L222 278" stroke-width="0.08"/>
      <path d="M208 252 Q212 246 218 250" stroke-width="0.05"/>
    </g>
    <text x="141" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">雪停了三天　天還是灰的</text>
    <text x="141" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">灰的天不壓雪　只壓著</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">七天</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">七天不是七個日子　是七次天亮</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　角</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 284 L484 284" stroke-width="0.14"/>
      <path d="M348 182 Q302 198 300 232 Q300 268 348 282" stroke-width="0.24"/>
      <path d="M348 282 Q392 296 432 282 Q468 262 468 228" stroke-width="0.24"/>
      <path d="M468 228 Q466 204 446 192" stroke-width="0.24"/>
      <path d="M404 240 L470 200" stroke-width="0.18"/>
      <polygon points="470,192 484,200 468,210" stroke-width="0.14"/>
      <path d="M372 244 L372 254 M384 246 L384 256 M396 246 L396 254" stroke-width="0.05"/>
    </g>
    <text x="380" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">圍是圓的　圓開了一角</text>
    <text x="380" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">開的那一段　沒有馬</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一角</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">馬退了一箭之地　空出來　夠走出去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 284 L724 284" stroke-width="0.14"/>
      <path d="M600 148 L650 148 L650 206 L646 208 L650 214 L644 216 L648 222 L600 222 Z" stroke-width="0.22"/>
      <path d="M596 230 L646 230 L646 288 L640 286 L644 280 L638 278 L642 272 L596 272 Z" stroke-width="0.22"/>
      <path d="M608 160 L642 160 M608 176 L642 176 M608 192 L632 192" stroke-width="0.06"/>
      <path d="M604 242 L638 242 M604 258 L638 258" stroke-width="0.06"/>
      <path d="M580 148 L580 288" stroke-width="0.03"/>
    </g>
    <text x="618" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牘折了　斷口錯開</text>
    <text x="618" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">折的是那一句「不可擊」</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">斷牘</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">欄住水的人　在水看是錯的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十四回　義理三事：一場停了的雪、圓上開的一角、折成兩截的牘
</div>
</div>
"""


def a():
    return page("弓臺帛", "卷四 垓下　第三十四回　弓　臺　帛", A_HTML, height=600, tip="三格：滿弦·白登臺·帛")


def b():
    return page("雪角牘", "卷四 垓下　第三十四回　雪　角　牘", B_HTML, height=600, tip="三格：雪·一角·斷牘")


FIGS = {"lu034-a-sanwu": a, "lu034-b-sanshi": b}
