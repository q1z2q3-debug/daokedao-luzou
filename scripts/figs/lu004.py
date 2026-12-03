# -*- coding: utf-8 -*-
"""LU004《第四回 定陶》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　斷劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1" transform="translate(146,284) scale(1.3) translate(-146,-284)">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M147 258 L164 202 L171 204 L156 256 Z" stroke-width="0.46"/>
      <path d="M164 202 L165 194 L167 208 L169 202 L171 204" stroke-width="0.4"/>
      <path d="M152 244 L170 248" stroke-width="0.3"/>
      <path d="M141 262 L155 266 L158 258" stroke-width="0.28"/>
      <path d="M141 262 L136 270 L134 276" stroke-width="0.2"/>
      <path d="M104 282 L136 272 L140 278 L108 284" stroke-width="0.4"/>
      <path d="M136 272 L133 266 L137 274" stroke-width="0.28"/>
      <path d="M112 280 L130 275" stroke-width="0.1"/>
    <text x="196" y="228" font-size="7" fill="#8C2E23" stroke="none">斷在脊</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「断在剑脊，不是断在刃上」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">用戟的柲砸的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　火把</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M330 282 L378 190" stroke-width="0.4"/>
      <path d="M336 284 L384 192" stroke-width="0.4"/>
      <path d="M370 206 Q378 198 386 200 Q394 204 390 212" stroke-width="0.22"/>
      <path d="M374 216 Q382 208 390 210" stroke-width="0.16"/>
      <path d="M378 190 L380 184" stroke-width="0.2"/>
      <path d="M380 184 Q392 178 404 184 Q416 190 426 186" stroke-width="0.34"/>
      <path d="M380 184 Q394 170 410 176 Q422 182 434 176" stroke-width="0.22"/>
      <path d="M380 184 Q392 190 402 196 Q414 200 424 196" stroke-width="0.26"/>
      <path d="M404 184 Q410 178 416 182" stroke-width="0.14"/>
      <path d="M330 282 L326 284 M336 284 L332 286" stroke-width="0.14"/>
    </g>
    <text x="426" y="166" font-size="7" fill="#8C2E23" stroke="none">火橫著走</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「火苗横着走」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">雨把火压得很低</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M556 272 L656 272 L656 232 L556 232 Z" stroke-width="0.6"/>
      <path d="M552 262 L652 262" stroke-width="0.24"/>
      <path d="M556 232 L548 226 L648 226 L656 232" stroke-width="0.3"/>
      <path d="M548 226 L548 236" stroke-width="0.2"/>
      <path d="M582 226 Q582 208 598 206 Q614 208 614 226" stroke-width="0.42"/>
      <path d="M588 226 Q588 214 598 213 Q608 214 608 226" stroke-width="0.16"/>
      <path d="M562 272 L562 264 M574 272 L574 264 M586 272 L586 264 M598 272 L598 264 M610 272 L610 264 M622 272 L622 264 M634 272 L634 264 M646 272 L646 264" stroke-width="0.14"/>
    <text x="620" y="202" font-size="6.5" fill="#8C2E23" stroke="none">鼻鈕</text>
    <text x="606" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「看过了」</text>
    <text x="606" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">穿绳处还没磨光，摸着割手</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四回　名物三件：断剑、火把、新印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　雨</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M70 96 L64 148 M110 88 L104 140 M150 92 L144 144 M190 86 L184 138 M220 94 L214 146" stroke-width="0.2"/>
      <path d="M60 154 L54 206 M100 146 L94 198 M140 150 L134 202 M180 144 L174 196" stroke-width="0.2"/>
      <path d="M72 250 Q84 244 96 250 Q108 256 120 250" stroke-width="0.22"/>
      <path d="M124 262 Q136 256 148 262 Q160 268 172 262" stroke-width="0.22"/>
      <path d="M176 250 Q188 244 200 250" stroke-width="0.18"/>
      <path d="M88 272 Q100 266 112 272 Q124 278 136 272 Q148 266 160 272" stroke-width="0.18"/>
    </g>
    <text x="212" y="126" font-size="7" fill="#8C2E23" stroke="none">十日</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「等雨」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">瓦上有声，像豆子撒在瓦上</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M312 284 L320 190 L320 176 L352 176 L352 168 L372 168 L372 176 L404 176 L404 190 L412 284" stroke-width="0.5"/>
      <path d="M320 206 L404 206 M320 224 L404 224 M320 242 L404 242 M320 260 L404 260" stroke-width="0.12"/>
      <path d="M352 176 L352 190 L372 190 L372 176" stroke-width="0.2"/>
      <path d="M330 284 L330 272 L346 272 L346 284" stroke-width="0.2"/>
      <path d="M330 276 L346 276" stroke-width="0.1"/>
      <path d="M366 284 L366 272 L382 272 L382 284" stroke-width="0.2"/>
      <path d="M366 276 L382 276" stroke-width="0.1"/>
      <path d="M312 284 L312 276 M412 284 L412 276" stroke-width="0.12"/>
    </g>
    <text x="352" y="158" text-anchor="middle" font-size="6.5" fill="#8C2E23" stroke="none">無旗</text>
    <text x="374" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「城里粮尽，人相食」</text>
    <text x="374" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">夯层一层一层，远看像压扁的年糕</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　路</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M528 244 L716 232" stroke-width="0.3"/>
      <path d="M528 262 L716 250" stroke-width="0.3"/>
      <ellipse cx="548" cy="250" rx="4" ry="2.6" stroke-width="0.24"/>
      <ellipse cx="562" cy="256" rx="4" ry="2.6" stroke-width="0.2"/>
      <ellipse cx="586" cy="246" rx="4" ry="2.6" stroke-width="0.2"/>
      <ellipse cx="600" cy="252" rx="4" ry="2.6" stroke-width="0.2"/>
      <ellipse cx="640" cy="243" rx="4" ry="2.6" stroke-width="0.2"/>
      <ellipse cx="654" cy="249" rx="4" ry="2.6" stroke-width="0.2"/>
      <path d="M536 260 L700 248" stroke-width="0.08"/>
      <path d="M700 232 Q708 238 700 244" stroke-width="0.2"/>
      <path d="M534 250 Q528 256 534 262" stroke-width="0.18"/>
      <path d="M548 272 Q556 266 564 272 Q572 278 580 272" stroke-width="0.18"/>
      <path d="M600 276 Q608 270 616 276 Q624 282 632 276" stroke-width="0.18"/>
      <path d="M656 268 Q664 262 672 268" stroke-width="0.16"/>
      <path d="M536 254 Q544 250 552 254" stroke-width="0.12"/>
      <path d="M628 246 Q636 242 644 246" stroke-width="0.12"/>
    </g>
    <text x="612" y="222" font-size="7" fill="#8C2E23" stroke="none">前隊的腳印</text>
    <text x="612" y="314" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「泥里没有字」</text>
    <text x="612" y="334" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">后队踩着前队的脚印走</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四回　義理三事：雨、空城、泥路
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第四回　斷劍　火把　印", A_HTML,
                height=600, tip="三格：斷劍·火把·印")


def b():
    return page("三事", "卷一 鹿走　第四回　雨　城　路", B_HTML,
                height=600, tip="三格：雨·城·路")


FIGS = {"lu004-a-sanwu": a, "lu004-b-sanshi": b}
