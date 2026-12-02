# -*- coding: utf-8 -*-
"""LU002《第二回 雍齿据丰》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　雲梯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M72 280 L150 116" stroke-width="0.4"/>
      <path d="M94 280 L172 116" stroke-width="0.4"/>
      <path d="M80 258 L102 258 M88 236 L110 236 M96 214 L118 214 M104 192 L126 192 M112 170 L134 170 M120 148 L142 148" stroke-width="0.28"/>
      <path d="M150 116 Q160 106 170 114" stroke-width="0.34"/>
      <path d="M150 116 L158 124" stroke-width="0.2"/>
      <path d="M172 116 L180 124" stroke-width="0.2"/>
      <circle cx="74" cy="278" r="5" stroke-width="0.3"/>
      <circle cx="96" cy="278" r="5" stroke-width="0.3"/>
      <path d="M66 284 L104 284" stroke-width="0.2"/>
    </g>
    <text x="178" y="112" font-size="6.5" fill="#8C2E23" stroke="none">鈎</text>
    <text x="142" y="304" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「木是社樹的」</text>
    <text x="142" y="324" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十八段，做了梯子</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M336 280 L386 158" stroke-width="0.42"/>
      <path d="M344 282 L394 160" stroke-width="0.42"/>
      <path d="M336 280 L344 282" stroke-width="0.22"/>
      <rect x="376" y="132" width="24" height="22" stroke-width="0.4"/>
      <path d="M376 154 L400 154 L408 186 Q392 202 374 190 Z" stroke-width="0.46"/>
      <path d="M374 190 Q392 202 408 186" stroke-width="0.24"/>
      <path d="M390 154 L390 190" stroke-width="0.1"/>
      <path d="M380 166 L398 166" stroke-width="0.1"/>
    </g>
    <text x="414" y="180" font-size="6.5" fill="#8C2E23" stroke="none">刃</text>
    <text x="366" y="304" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「砍了三日，砍倒了」</text>
    <text x="366" y="324" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">兩人合抱，鋸成十八段</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <rect x="596" y="146" width="22" height="118" stroke-width="0.42"/>
      <path d="M618 158 L626 162 L618 166" stroke-width="0.22"/>
      <path d="M618 186 L626 190 L618 194" stroke-width="0.22"/>
      <path d="M618 214 L626 218 L618 222" stroke-width="0.22"/>
      <path d="M604 166 L612 166 M604 178 L612 178 M604 196 L612 196 M604 208 L612 208 M604 226 L612 226" stroke-width="0.12"/>
      <path d="M596 146 L618 146 M596 264 L618 264" stroke-width="0.2"/>
      <rect x="636" y="146" width="22" height="118" stroke-width="0.3" stroke-dasharray="4 3"/>
      <path d="M632 190 L636 190 M632 206 L636 206" stroke-width="0.14"/>
      <path d="M664 200 L684 200" stroke-width="0.2"/>
      <path d="M680 196 L686 200 L680 204" stroke-width="0.2"/>
    </g>
    <text x="607" y="140" text-anchor="middle" font-size="6.5" fill="#8C2E23" stroke="none">右</text>
    <text x="647" y="140" text-anchor="middle" font-size="6.5" fill="#8C2E23" stroke="none">左</text>
    <text x="620" y="304" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「五千，另與五大夫將十人」</text>
    <text x="620" y="324" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">兵是借的，符要合</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二回　名物三件：攻豐之梯、伐社之斧、借兵之符
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帶皮之肉</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <rect x="58" y="250" width="128" height="8" stroke-width="0.36"/>
      <path d="M70 258 L70 282 M156 258 L156 282" stroke-width="0.28"/>
      <path d="M86 240 Q84 224 92 210 Q96 200 108 198 L150 196 Q164 198 168 210 L170 240 Q166 250 152 250 L104 250 Q90 250 86 240 Z" stroke-width="0.44"/>
      <path d="M88 214 Q92 204 104 202 L152 200 Q164 202 168 212" stroke-width="0.26"/>
      <path d="M90 222 L166 220" stroke-width="0.14"/>
      <path d="M92 232 L164 230" stroke-width="0.1"/>
      <path d="M96 242 L162 240" stroke-width="0.1"/>
      <path d="M118 200 L120 216 L128 218" stroke-width="0.14"/>
      <path d="M186 250 L214 196" stroke-width="0.3"/>
      <path d="M190 252 L218 198" stroke-width="0.3"/>
      <path d="M214 196 L222 190" stroke-width="0.26"/>
      <path d="M186 250 L218 198" stroke-width="0.12"/>
    </g>
    <text x="176" y="212" font-size="6.5" fill="#8C2E23" stroke="none">皮</text>
    <text x="142" y="304" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「這塊肉，我家出的錢比他們多」</text>
    <text x="142" y="324" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">對的話，比錯的話傷人</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　門洞之塞</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <rect x="304" y="180" width="12" height="104" stroke-width="0.4"/>
      <rect x="440" y="180" width="12" height="104" stroke-width="0.4"/>
      <rect x="296" y="170" width="164" height="12" stroke-width="0.34"/>
      <path d="M300 176 L456 176" stroke-width="0.16"/>
      <path d="M304 182 L304 284 M452 182 L452 284" stroke-width="0.16"/>
      <path d="M318 216 L438 216" stroke-width="0.08"/>
      <path d="M318 244 L438 244" stroke-width="0.08"/>
      <path d="M320 232 L356 226 M320 252 L356 246 M320 272 L356 266" stroke-width="0.12"/>
      <path d="M402 232 L438 226 M402 252 L438 246 M402 272 L438 266" stroke-width="0.12"/>
      <circle cx="336" cy="240" r="3" stroke-width="0.2"/>
      <circle cx="416" cy="236" r="2.6" stroke-width="0.2"/>
      <circle cx="352" cy="262" r="2.2" stroke-width="0.16"/>
      <circle cx="404" cy="264" r="2.4" stroke-width="0.16"/>
      <path d="M362 282 L362 214" stroke-width="0.42"/>
      <path d="M388 282 L388 214" stroke-width="0.42"/>
      <path d="M356 208 L358 282 M392 208 L394 282 M374 206 L376 282" stroke-width="0.34"/>
      <path d="M356 208 L392 208" stroke-width="0.2"/>
    </g>
    <text x="376" y="164" text-anchor="middle" font-size="6.5" fill="#8C2E23" stroke="none">窄口</text>
    <text x="376" y="304" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「你攻下來，裏中的人也死完了」</text>
    <text x="376" y="324" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">門卸了，土石填了半邊</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　社樹之樁</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M592 284 L596 240 L600 230 L606 234 L612 226 L618 234 L624 230 L628 238 L632 284" stroke-width="0.44"/>
      <ellipse cx="611" cy="232" rx="16" ry="5.5" style="stroke-width:0.55"/>
      <path d="M598 232 Q611 228 624 232" stroke-width="0.14"/>
      <path d="M603 231 Q611 229 619 231" stroke-width="0.1"/>
      <path d="M605 232 L601 238 M611 230 L611 238 M617 232 L621 238" stroke-width="0.12"/>
      <path d="M596 244 L600 244 M595 256 L599 256 M594 268 L598 268" stroke-width="0.14"/>
      <path d="M626 242 L630 242 M627 254 L631 254 M628 266 L632 266" stroke-width="0.14"/>
      <path d="M596 282 Q584 284 576 284 M630 282 Q642 284 650 284" stroke-width="0.18"/>
      <path d="M600 240 L602 280 M620 240 L618 280" stroke-width="0.08"/>
    </g>
    <text x="648" y="222" font-size="6.5" fill="#8C2E23" stroke="none">十八道</text>
    <text x="616" y="304" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「這樹，是我爺爺種的」</text>
    <text x="616" y="324" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">樁上十八道斧痕</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二回　義理三事：怨之起、守之術、根之斷
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第二回　雲梯　斧　符", A_HTML,
                height=600, tip="三格：雲梯·斧·符")


def b():
    return page("三事", "卷一 鹿走　第二回　帶皮之肉　門洞之塞　社樹之樁", B_HTML,
                height=600, tip="三格：帶皮之肉·門洞之塞·社樹之樁")


FIGS = {"lu002-a-sanwu": a, "lu002-b-sanshi": b}
