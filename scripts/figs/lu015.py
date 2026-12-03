# -*- coding: utf-8 -*-
"""LU015《第十五回 还定三秦》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　板</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M64 280 L92 176" stroke-width="0.3"/>
      <path d="M64 280 L78 186" stroke-width="0.22"/>
      <path d="M74 190 L206 176 L212 196 L80 210 Z" stroke-width="0.36"/>
      <path d="M82 196 L208 182" stroke-width="0.1"/>
      <path d="M100 190 L100 206 M124 187 L124 203 M148 184 L148 200 M172 181 L172 197" stroke-width="0.1"/>
      <path d="M136 198 Q146 202 156 198" stroke-width="0.08"/>
      <path d="M96 214 L100 220 L104 214" stroke-width="0.08"/>
      <path d="M176 210 L182 216" stroke-width="0.08"/>
      <path d="M206 176 L216 170" stroke-width="0.12"/>
    </g>
    <text x="150" y="166" font-size="6.5" fill="#8C2E23" stroke="none">拆下来的第一块板</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「以后回汉中，把它铺回去」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">板上落了灰，我用袖子擦过两次</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M338 216 L414 216 L414 248 L338 248 Z" stroke-width="0.32"/>
      <path d="M338 222 L414 222 M338 232 L414 232 M338 242 L414 242" stroke-width="0.1"/>
      <path d="M356 216 L356 248 M376 216 L376 248 M396 216 L396 248" stroke-width="0.08"/>
      <path d="M414 232 L448 240" stroke-width="0.26"/>
      <path d="M414 240 L450 246" stroke-width="0.2"/>
      <path d="M448 240 L452 236 M450 246 L454 242" stroke-width="0.1"/>
      <circle cx="352" cy="262" r="18" stroke-width="0.3"/>
      <circle cx="352" cy="262" r="3" stroke-width="0.16"/>
      <path d="M352 244 L352 280 M334 262 L370 262 M340 250 L364 274 M364 250 L340 274" stroke-width="0.12"/>
      <circle cx="404" cy="262" r="18" stroke-width="0.3"/>
      <circle cx="404" cy="262" r="3" stroke-width="0.16"/>
      <path d="M404 244 L404 280 M386 262 L422 262 M392 250 L416 274 M416 250 L392 274" stroke-width="0.1"/>
      <path d="M338 218 L330 214" stroke-width="0.1"/>
    </g>
    <text x="392" y="204" font-size="6.5" fill="#8C2E23" stroke="none">一車二百石　一日三十里</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「绕十二里，多两个时辰」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">路上丢了两车，车要绕三段断栈</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　渠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M534 246 L700 246" stroke-width="0.2"/>
      <path d="M534 262 L700 262" stroke-width="0.2"/>
      <path d="M540 254 Q560 250 580 254 Q600 258 620 252 Q640 246 660 252 Q680 256 700 252" stroke-width="0.1"/>
      <path d="M604 246 L604 226 L654 226 L654 246" stroke-width="0.26"/>
      <path d="M604 246 L594 262 M654 246 L664 262" stroke-width="0.2"/>
      <path d="M610 232 L610 244 M620 232 L620 244 M630 232 L630 244 M640 232 L640 244" stroke-width="0.12"/>
      <path d="M600 226 L658 226" stroke-width="0.14"/>
      <path d="M558 268 L566 272 M576 266 L584 270 M594 268 L600 272" stroke-width="0.06"/>
      <path d="M660 268 L668 272 M676 266 L684 270" stroke-width="0.06"/>
    </g>
    <text x="628" y="216" font-size="6.5" fill="#8C2E23" stroke="none">堰堵渠口　水只够二十天</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「我忘了我自己也在这城里」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">堵渠是为了守，守到今天</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　名物三件：板、車、渠
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　塬</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M50 268 L64 252 L108 252 L120 240 L176 240 L188 250 L232 250 L238 264" stroke-width="0.3"/>
      <path d="M50 268 L238 268" stroke-width="0.1"/>
      <path d="M64 252 L108 252 M120 240 L176 240 M188 250 L232 250" stroke-width="0.1"/>
      <path d="M100 268 L124 268 L124 282 L100 282" stroke-width="0.24"/>
      <path d="M152 268 L176 268 L176 282 L152 282" stroke-width="0.24"/>
      <path d="M204 268 L228 268 L228 280 L204 280" stroke-width="0.2"/>
      <path d="M52 220 L60 210 M72 218 L80 208 M92 216 L100 206" stroke-width="0.08"/>
      <path d="M128 214 L136 204 M148 212 L156 202" stroke-width="0.08"/>
      <path d="M196 218 L204 208 M214 222 L222 212" stroke-width="0.08"/>
      <path d="M214 286 L228 286" stroke-width="0.06"/>
    </g>
    <text x="150" y="194" font-size="6.5" fill="#8C2E23" stroke="none">土黄　草黄　天也是黄的</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「等西边的日头落下去」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">三倍的影子，看不清脚</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　井</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M330 232 L426 232 L426 250 L330 250 Z" stroke-width="0.3"/>
      <path d="M340 240 L416 240 L416 246 L340 246 Z" stroke-width="0.16"/>
      <path d="M330 232 L338 240 M426 232 L418 240" stroke-width="0.12"/>
      <path d="M344 250 L336 282 M412 250 L420 282" stroke-width="0.22"/>
      <path d="M352 258 L368 258 M380 258 L396 258" stroke-width="0.08"/>
      <path d="M318 226 L330 232 M438 226 L426 232" stroke-width="0.14"/>
      <path d="M318 226 L318 214 M438 226 L438 214" stroke-width="0.16"/>
      <path d="M318 214 L438 214" stroke-width="0.22"/>
      <path d="M374 214 L374 244" stroke-width="0.14"/>
      <path d="M366 244 L382 244 L380 252 L368 252 Z" stroke-width="0.18"/>
      <path d="M348 220 L354 226 M416 220 L410 226" stroke-width="0.06"/>
      <path d="M354 282 L364 282 M396 282 L406 282" stroke-width="0.06"/>
    </g>
    <text x="378" y="204" font-size="6.5" fill="#8C2E23" stroke="none">三口干的　第四口浑</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这水，我十七岁的时候是清的」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一天要出一千桶</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　社</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M552 282 L560 254 L668 254 L676 282" stroke-width="0.28"/>
      <path d="M562 254 L568 232 L660 232 L666 254" stroke-width="0.24"/>
      <path d="M554 266 L674 266" stroke-width="0.08"/>
      <path d="M566 244 L660 244" stroke-width="0.08"/>
      <path d="M612 232 L612 190" stroke-width="0.26"/>
      <path d="M612 202 L596 186 L584 190 M612 198 L628 182 L642 188 M612 214 L592 204 M612 212 L634 200" stroke-width="0.2"/>
      <path d="M606 194 L598 190 M618 192 L626 188" stroke-width="0.08"/>
      <path d="M580 240 L580 252 L596 252 L596 240" stroke-width="0.16"/>
      <path d="M632 240 L632 252 L648 252 L648 240" stroke-width="0.16"/>
      <path d="M584 246 L592 246 M636 246 L644 246" stroke-width="0.08"/>
    </g>
    <text x="612" y="176" font-size="6.5" fill="#8C2E23" stroke="none">社树　坛夯三层</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「不干净的社，我不上」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">秦的社立了五百年，收了祭，没收罪</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　義理三事：塬上之影、井中之水、社树之罪
</div>
</div>
"""


def a():
    return page("三物", "卷二 鸿门　第十五回　板　車　渠", A_HTML, height=600, tip="三格：板·車·渠")


def b():
    return page("三事", "卷二 鸿门　第十五回　塬　井　社", B_HTML, height=600, tip="三格：塬·井·社")


FIGS = {"lu015-a-sanwu": a, "lu015-b-sanshi": b}
