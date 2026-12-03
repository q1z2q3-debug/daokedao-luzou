# -*- coding: utf-8 -*-
"""LU011《第十一回 拥盾》图"""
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
      <path d="M96 232 L188 216" stroke-width="0.18"/>
      <path d="M96 240 L188 224" stroke-width="0.18"/>
      <path d="M188 216 L200 214 L190 228 Z" stroke-width="0.26"/>
      <path d="M96 232 L96 240" stroke-width="0.16"/>
      <path d="M86 224 L86 244" stroke-width="0.34"/>
      <path d="M72 229 L86 231 M72 239 L86 237" stroke-width="0.16"/>
      <path d="M50 232 L72 231 M50 238 L72 237" stroke-width="0.2"/>
      <path d="M50 232 L50 238" stroke-width="0.14"/>
      <circle cx="46" cy="235" r="4" stroke-width="0.24"/>
      <path d="M104 233 L152 223 M104 239 L150 230" stroke-width="0.06"/>
    <text x="120" y="212" font-size="6.5" fill="#8C2E23" stroke="none">刃薄·格·柄·首</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「给人看的剑」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">舞了半个时辰，刃上没一滴东西</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　盾</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L464 284" stroke-width="0.14"/>
      <path d="M310 274 L310 206 Q310 198 320 198 L422 198 Q432 198 432 206 L432 274" stroke-width="0.44"/>
      <path d="M322 224 L420 224 M322 244 L420 244 M322 262 L420 262" stroke-width="0.1"/>
      <path d="M318 210 L318 274" stroke-width="0.12"/>
      <circle cx="326" cy="214" r="2.5" stroke-width="0.2"/>
      <circle cx="418" cy="214" r="2.5" stroke-width="0.2"/>
      <circle cx="326" cy="268" r="2.5" stroke-width="0.2"/>
      <circle cx="418" cy="268" r="2.5" stroke-width="0.2"/>
      <path d="M334 232 L404 234" stroke-width="0.16"/>
      <path d="M334 236 L402 238" stroke-width="0.06"/>
      <path d="M336 240 L400 242" stroke-width="0.06"/>
      <path d="M312 276 L312 284 M430 276 L430 284" stroke-width="0.12"/>
    </g>
    <text x="402" y="252" font-size="6.5" fill="#8C2E23" stroke="none">白痕</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「刮掉一层皮，痕还在」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">撞戟的时候划的，划在离尖一尺二</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　戟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 276 L728 276" stroke-width="0.2"/>
      <path d="M566 278 L640 182" stroke-width="0.3"/>
      <path d="M640 182 L652 166" stroke-width="0.24"/>
      <path d="M652 166 L658 172 L648 186 Z" stroke-width="0.26"/>
      <path d="M642 182 L666 194 L650 204 Z" stroke-width="0.24"/>
      <path d="M630 208 L638 200 M618 224 L626 216" stroke-width="0.1"/>
      <path d="M556 280 Q566 268 578 274 Q584 282 572 286" stroke-width="0.16"/>
      <path d="M560 286 L568 286 M576 282 L580 288" stroke-width="0.1"/>
    <text x="588" y="170" font-size="6.5" fill="#8C2E23" stroke="none">戟頭</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「刨了半个时辰」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">入土半尺，第二天才找到</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十一回　名物三件：舞劍、皮盾、落戟
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　膝痕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M64 244 L200 244 L212 274 L76 274 Z" stroke-width="0.4"/>
      <path d="M70 248 L196 248 M74 258 L200 258 M78 268 L204 268" stroke-width="0.1"/>
      <path d="M90 252 L90 270 M106 252 L106 270 M122 252 L122 270 M138 252 L138 270 M154 252 L154 270 M170 252 L170 270" stroke-width="0.08"/>
      <path d="M104 252 Q118 258 132 252 Q132 262 118 264 Q104 262 104 252" stroke-width="0.26"/>
      <path d="M150 256 Q162 262 174 256 Q174 266 162 268 Q150 266 150 256" stroke-width="0.2"/>
      <path d="M112 250 L108 246 M124 250 L128 246 M158 254 L154 250 M170 254 L174 250" stroke-width="0.1"/>
      <path d="M206 266 Q212 262 216 266" stroke-width="0.12"/>
    </g>
    <text x="120" y="242" font-size="6.5" fill="#8C2E23" stroke="none">两个坑</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这席压坏了」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">后来卷起来，坑对折成折痕</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M306 282 L306 198 L364 198 L364 282" stroke-width="0.4"/>
      <path d="M298 194 L372 194 L372 202 L298 202 Z" stroke-width="0.26"/>
      <circle cx="340" cy="228" r="5" stroke-width="0.24"/>
      <path d="M336 228 L344 228" stroke-width="0.1"/>
      <path d="M310 214 L360 214 M310 226 L360 226" stroke-width="0.1"/>
      <path d="M366 282 L366 206 L428 206 L428 282" stroke-width="0.24"/>
      <path d="M372 214 L422 214 M372 240 L422 240 M372 266 L422 266" stroke-width="0.08"/>
      <path d="M300 282 L440 282" stroke-width="0.34"/>
      <path d="M300 276 L440 276" stroke-width="0.1"/>
      <path d="M330 276 L330 282 M410 276 L410 282" stroke-width="0.1"/>
      <path d="M438 250 L450 252" stroke-width="0.1"/>
    </g>
    <text x="404" y="196" font-size="6.5" fill="#8C2E23" stroke="none">门槛高尺</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「站在两个地方」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">脚离门槛一寸，没跨进来也没退出去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　空席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 282 L728 282" stroke-width="0.14"/>
      <path d="M556 246 L690 246 L702 276 L568 276 Z" stroke-width="0.4"/>
      <path d="M562 250 L686 250 M566 260 L690 260 M570 270 L694 270" stroke-width="0.1"/>
      <path d="M586 254 Q600 258 614 254 Q614 264 600 266 Q586 264 586 254" stroke-width="0.2"/>
      <path d="M632 248 L654 246 L656 256 L634 258 Z" stroke-width="0.26"/>
      <path d="M656 254 L668 250 L670 256" stroke-width="0.18"/>
      <path d="M650 260 Q668 268 682 262" stroke-width="0.14"/>
      <path d="M644 264 L640 270 M672 262 L678 268" stroke-width="0.1"/>
      <path d="M556 262 L544 260" stroke-width="0.1"/>
    </g>
    <text x="660" y="272" font-size="6.5" fill="#8C2E23" stroke="none">酒洒了</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「席上还有一个坑」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">卮是沛公那只，喝了一半</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十一回　義理三事：席上膝痕、军中门槛、帐里空席
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第十一回　劍　盾　戟", A_HTML,
                height=600, tip="三格：劍·盾·戟")


def b():
    return page("三事", "卷一 鹿走　第十一回　膝痕　門　空席", B_HTML,
                height=600, tip="三格：膝痕·門·空席")


FIGS = {"lu011-a-sanwu": a, "lu011-b-sanshi": b}
