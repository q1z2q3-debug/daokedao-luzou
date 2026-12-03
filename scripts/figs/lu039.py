# -*- coding: utf-8 -*-
"""LU039《第三十九回 英布 番阳》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　墨</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M92 190 L170 190 L178 202 L170 214 L92 214 Z" stroke-width="0.24"/>
      <path d="M100 196 L164 196 M100 208 L164 208" stroke-width="0.05"/>
      <ellipse cx="134" cy="252" rx="46" ry="17" stroke-width="0.2"/>
      <ellipse cx="134" cy="252" rx="36" ry="10" stroke-width="0.06"/>
      <path d="M186 176 L206 226" stroke-width="0.14"/>
      <circle cx="186" cy="176" r="4.5" stroke-width="0.1"/>
      <path d="M196 206 L214 200" stroke-width="0.06"/>
    </g>
    <text x="126" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">墨是松煙　針是銅的</text>
    <text x="126" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">墨進了皮　就不出來</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">墨與針</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">痂掉了　字還在　顏色淡一點</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　布</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 280 L486 280" stroke-width="0.14"/>
      <path d="M104 200 L80 200 L80 224 L104 224" stroke-width="0.2" transform="translate(286,0)"/>
      <path d="M176 200 L200 200 L200 224 L176 224" stroke-width="0.2" transform="translate(286,0)"/>
      <path d="M104 196 L176 196 L186 276 L94 276 Z" stroke-width="0.24" transform="translate(286,0)"/>
      <path d="M118 176 L141 206 L164 176" stroke-width="0.16" transform="translate(286,0)"/>
      <path d="M104 236 L176 236" stroke-width="0.08" transform="translate(286,0)"/>
      <path d="M112 196 L112 236 M168 196 L168 236" stroke-width="0.04" transform="translate(286,0)"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">布衣是麻的　麻布磨皮</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">肩上起一層光　才是穿慣的</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一件布衣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">寫的是衣服　說的是身份</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <polygon points="582,222 650,222 658,214 590,214" stroke-width="0.2"/>
      <path d="M582 222 L650 222 L650 262 L582 262 Z" stroke-width="0.24"/>
      <path d="M650 222 L658 214 L658 254 L650 262" stroke-width="0.16"/>
      <polygon points="604,214 632,214 628,200 608,200" stroke-width="0.16"/>
      <path d="M582 262 L650 262" stroke-width="0.08"/>
      <path d="M596 232 L616 232 M620 232 L638 232" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">新印　字口還沒磨圓</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">第一次按下去　會看一眼</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">王印</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">看那一眼　是看那個字像不像自己的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十九回　名物三事：一块松烟墨与一根铜针、一件磨出光的麻衣、一枚新刻的王印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　計</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 286 L238 286" stroke-width="0.14"/>
      <path d="M141 278 L92 190" stroke-width="0.2"/>
      <path d="M141 278 L141 184" stroke-width="0.2"/>
      <path d="M141 278 L192 200" stroke-width="0.2"/>
      <circle cx="141" cy="278" r="5" stroke-width="0.12"/>
      <circle cx="92" cy="190" r="5" stroke-width="0.12"/>
      <circle cx="141" cy="184" r="5" stroke-width="0.12"/>
      <circle cx="192" cy="200" r="5" stroke-width="0.12"/>
      <path d="M92 178 L92 190 M141 172 L141 184 M192 188 L192 200" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三計　一條路上分三條</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">為自己的人　走最近的那一條</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">薛公三計</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">遠的人想天下　近的人想自己</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　陳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 286 L486 286" stroke-width="0.14"/>
      <rect x="316" y="196" width="14" height="10" stroke-width="0.1"/>
      <rect x="346" y="196" width="14" height="10" stroke-width="0.1"/>
      <rect x="376" y="196" width="14" height="10" stroke-width="0.1"/>
      <rect x="406" y="196" width="14" height="10" stroke-width="0.1"/>
      <rect x="436" y="196" width="14" height="10" stroke-width="0.1"/>
      <rect x="316" y="222" width="14" height="10" stroke-width="0.1"/>
      <rect x="346" y="222" width="14" height="10" stroke-width="0.1"/>
      <rect x="376" y="222" width="14" height="10" stroke-width="0.1"/>
      <rect x="406" y="222" width="14" height="10" stroke-width="0.1"/>
      <rect x="436" y="222" width="14" height="10" stroke-width="0.1"/>
      <rect x="316" y="248" width="14" height="10" stroke-width="0.1"/>
      <rect x="346" y="248" width="14" height="10" stroke-width="0.1"/>
      <rect x="376" y="248" width="14" height="10" stroke-width="0.1"/>
      <rect x="406" y="248" width="14" height="10" stroke-width="0.1"/>
      <rect x="436" y="248" width="14" height="10" stroke-width="0.1"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">置陳如項籍軍</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兵没換　換的是旗</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">布陣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">怕過的東西　不會因為過去了就不再怕</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　舍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 286 L724 286" stroke-width="0.14"/>
      <path d="M560 274 L560 208 L680 208 L680 274" stroke-width="0.24"/>
      <path d="M552 208 L620 176 L688 208" stroke-width="0.24"/>
      <path d="M600 274 L600 236 L624 236 L624 274" stroke-width="0.16"/>
      <path d="M560 214 L560 274 M680 214 L680 274" stroke-width="0.04"/>
      <path d="M530 284 L530 292 M552 284 L552 292 M578 284 L578 292 M604 284 L604 292 M630 284 L630 292 M656 284 L656 292 M684 284 L684 292 M710 284 L710 292" stroke-width="0.06"/>
      <path d="M534 300 L706 300 M534 310 L706 310" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兹鄉民田舍　屋矮　牆不過肩</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">過了肩翻不過　不過肩一步就跨</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一舍</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">完的時候　没有鼓　没有旗</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十九回　義理三事：一条分作三条的道、一片排得齐整的阵、一处矮屋连着田
</div>
</div>
"""


def a():
    return page("墨布印", "卷四 垓下　第三十九回　墨　布　印", A_HTML, height=600, tip="三格：墨與針·布衣·王印")


def b():
    return page("計陳舍", "卷四 垓下　第三十九回　計　陳　舍", B_HTML, height=600, tip="三格：三計·布陣·田舍")


FIGS = {"lu039-a-sanwu": a, "lu039-b-sanshi": b}
