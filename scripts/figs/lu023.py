# -*- coding: utf-8 -*-
"""LU023《第二十三回 下齐 郦生》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　軾</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M70 268 L70 210 L104 204 L104 268" stroke-width="0.14"/>
      <path d="M104 210 L200 202" stroke-width="0.16"/>
      <path d="M104 224 L196 218" stroke-width="0.12"/>
      <path d="M118 224 L118 206 M148 222 L148 204 M178 220 L178 202" stroke-width="0.1"/>
      <path d="M196 218 L196 258 L104 262" stroke-width="0.14"/>
      <path d="M112 250 L188 246" stroke-width="0.08"/>
      <path d="M200 202 L208 198 M104 204 L104 198" stroke-width="0.08"/>
      <path d="M136 214 L136 210 M166 212 L166 208" stroke-width="0.06"/>
      <path d="M82 258 L92 254" stroke-width="0.06"/>
    </g>
    <text x="140" y="190" font-size="6.5" fill="#8C2E23" stroke="none">車前橫木　伏在上面　手按著</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「伏轼掉三寸之舌」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">轼要平，坐在车上不能颠</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M368 268 L368 196" stroke-width="0.16"/>
      <path d="M362 204 L374 204 M362 210 L374 210 M362 216 L374 216" stroke-width="0.12"/>
      <path d="M368 200 Q368 190 374 188 Q380 190 380 200" stroke-width="0.12"/>
      <path d="M374 188 Q386 178 396 182 Q404 186 400 196 Q396 204 386 202 Q378 198 380 190" stroke-width="0.12"/>
      <path d="M374 188 L378 180 M390 200 L392 208 M396 184 L402 178" stroke-width="0.08"/>
      <path d="M360 268 L376 268" stroke-width="0.1"/>
      <path d="M338 240 L346 236 M398 238 L406 234" stroke-width="0.06"/>
      <path d="M352 256 L356 252" stroke-width="0.06"/>
    </g>
    <text x="378" y="174" font-size="6.5" fill="#8C2E23" stroke="none">竹節為節　節上旄　使者持之</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「一个人，一张嘴」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">使者带一封书，书长一尺</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M556 208 L556 216 Q558 206 570 206 L654 206 Q666 206 668 216 L668 208" stroke-width="0.2"/>
      <path d="M558 216 L564 248 Q612 258 660 248 L666 216 Q612 210 558 216" stroke-width="0.32"/>
      <path d="M560 222 Q612 214 664 222" stroke-width="0.1"/>
      <path d="M576 232 Q582 236 588 232 M636 232 Q642 236 648 232" stroke-width="0.08"/>
      <path d="M582 250 L576 278 M612 254 L612 282 M650 250 L656 278" stroke-width="0.26"/>
      <path d="M556 240 Q544 232 544 216 M668 240 Q680 232 680 216" stroke-width="0.14"/>
      <path d="M604 206 Q610 196 616 206 M624 206 Q630 196 636 206" stroke-width="0.08"/>
      <path d="M536 280 L552 274 M672 280 L688 274" stroke-width="0.1"/>
      <path d="M540 274 L546 278 M686 276 L692 280" stroke-width="0.06"/>
    </g>
    <text x="616" y="192" font-size="6.5" fill="#8C2E23" stroke="none">齊的鼎　三足　足上獸面</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「举大事不细谨，盛德不辞让」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">鼎边案上，还剩半卮酒</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十三回　名物三件：車軾、使節、烹鼎
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　甕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 282 L238 282" stroke-width="0.14"/>
      <path d="M100 262 Q94 240 104 222 Q112 210 132 208 L152 208 Q172 210 180 222 Q190 240 184 262 Q142 274 100 262 Z" stroke-width="0.34"/>
      <path d="M132 208 L132 200 L152 200 L152 208" stroke-width="0.16"/>
      <path d="M126 196 L158 196 L158 204 L126 204 Z" stroke-width="0.1"/>
      <path d="M102 228 Q142 218 182 228 M100 244 Q142 234 184 244" stroke-width="0.1"/>
      <path d="M130 190 L154 190" stroke-width="0.1"/>
      <path d="M204 250 L226 250 L222 268 L208 268 Z" stroke-width="0.14"/>
      <path d="M210 250 L210 244 M220 250 L220 244" stroke-width="0.08"/>
      <path d="M70 270 L76 274 M212 274 L218 278" stroke-width="0.06"/>
    </g>
    <text x="140" y="182" font-size="6.5" fill="#8C2E23" stroke="none">三年的酒　瓮口壓一塊河石</text>
    <text x="142" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「齐的酒，三年才开瓮」</text>
    <text x="142" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不烈，但是沉；三卮走不动</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　城</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 282 L464 282" stroke-width="0.14"/>
      <path d="M292 282 L292 226 L300 226 L300 220 L308 220 L308 226 L318 226 L318 220 L326 220 L326 226 L334 226 L334 282" stroke-width="0.18"/>
      <path d="M300 240 L326 238 M300 252 L326 250 M300 264 L326 262" stroke-width="0.08"/>
      <path d="M356 282 L356 232 L372 232 L372 258 L380 258 L380 232 L396 232 L396 282" stroke-width="0.18"/>
      <path d="M362 238 L366 238 M386 238 L390 238" stroke-width="0.06"/>
      <path d="M356 250 L396 250" stroke-width="0.08"/>
      <path d="M334 262 L356 262" stroke-width="0.1"/>
      <path d="M340 262 L340 276 M350 262 L350 276" stroke-width="0.08"/>
      <path d="M404 282 L404 226 L414 226 L414 220 L422 220 L422 226 L432 226 L432 282" stroke-width="0.14"/>
      <path d="M412 240 L428 240 M412 252 L428 252" stroke-width="0.06"/>
      <path d="M336 282 L354 282" stroke-width="0.06"/>
    </g>
    <text x="368" y="202" font-size="6.5" fill="#8C2E23" stroke="none">城門開著　人往外跑　帶著包袱</text>
    <text x="378" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「临淄的城门，是开着的」</text>
    <text x="378" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">街宽到能并行四车，店门钉着木板</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　灰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M526 282 L702 282" stroke-width="0.14"/>
      <path d="M548 278 L556 252 L576 252 L580 278" stroke-width="0.16"/>
      <path d="M640 278 L644 254 L664 254 L672 278" stroke-width="0.16"/>
      <path d="M582 278 L594 268 L622 268 L634 278" stroke-width="0.14"/>
      <path d="M590 250 L628 250 L626 266 L592 266 Z" stroke-width="0.16"/>
      <path d="M596 258 L622 258" stroke-width="0.08"/>
      <path d="M600 266 L596 274 M618 266 L622 274" stroke-width="0.1"/>
      <path d="M584 274 Q604 268 626 274 Q640 278 648 274" stroke-width="0.1"/>
      <path d="M592 272 L596 276 M604 270 L608 274 M616 270 L620 274 M628 274 L632 278" stroke-width="0.06"/>
      <path d="M662 262 L674 260 L676 268 L664 270 Z" stroke-width="0.1"/>
      <path d="M544 280 L552 282 M668 280 L676 282" stroke-width="0.06"/>
    </g>
    <text x="616" y="234" font-size="6.5" fill="#8C2E23" stroke="none">柴燒一半　一半黑　一半白</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「举大事不细谨」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">说完，他不再说话</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十三回　義理三事：开瓮之酒、开城之门、灶中之灰
</div>
</div>
"""


def a():
    return page("三物", "卷三 荥阳　第二十三回　軾　節　鼎", A_HTML, height=600, tip="三格：軾·節·鼎")


def b():
    return page("三事", "卷三 荥阳　第二十三回　甕　城　灰", B_HTML, height=600, tip="三格：甕·城·灰")


FIGS = {"lu023-a-sanwu": a, "lu023-b-sanshi": b}
