# -*- coding: utf-8 -*-
"""LU001《第一回 中阳里》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　木牘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M56 284 L240 284" stroke-width="0.7"/>
      <rect x="86" y="132" width="14" height="128" stroke-width="0.4"/>
      <rect x="108" y="126" width="14" height="134" stroke-width="0.4"/>
      <rect x="130" y="132" width="14" height="128" stroke-width="0.4"/>
      <path d="M84 168 L146 168" stroke-width="0.22"/>
      <path d="M84 226 L146 226" stroke-width="0.22"/>
      <path d="M84 168 L84 154 M146 168 L146 154" stroke-width="0.18"/>
      <path d="M92 142 L100 142 M92 152 L100 152" stroke-width="0.12"/>
      <path d="M92 180 L100 180 M92 190 L100 190 M92 200 L100 200" stroke-width="0.1"/>
      <path d="M92 212 L100 212 M92 222 L100 222" stroke-width="0.1"/>
      <path d="M114 138 L122 138 M114 148 L122 148" stroke-width="0.12"/>
      <path d="M114 178 L122 178 M114 188 L122 188 M114 198 L122 198" stroke-width="0.1"/>
      <path d="M114 210 L122 210 M114 220 L122 220" stroke-width="0.1"/>
      <path d="M136 144 L144 144 M136 154 L144 154" stroke-width="0.12"/>
      <path d="M136 182 L144 182 M136 192 L144 192" stroke-width="0.1"/>
      <path d="M136 214 L144 214 M136 224 L144 224" stroke-width="0.1"/>
      
    </g>
    <text x="206" y="272" text-anchor="end" font-size="7" fill="#8C2E23" stroke="none">泗水亭牘</text>
    <text x="142" y="314" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「牘上寫名籍，寫錯了用刀刮」</text>
    <text x="142" y="332" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">刮過的地方發白，像舊傷</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　赤霄劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M300 284 L462 284" stroke-width="0.7"/>
      <path d="M298 240 L404 190 L414 200 L308 252 Z" stroke-width="0.5"/>
      <path d="M302 246 L410 195" stroke-width="0.1"/>
      <path d="M402 186 L424 206" stroke-width="0.34"/>
      <path d="M410 196 L446 178" stroke-width="0.44"/>
      <path d="M413 186 L449 168" stroke-width="0.44"/>
      <path d="M413 190 L417 196 M424 186 L428 192 M435 182 L439 188" stroke-width="0.12"/>
      <circle cx="451" cy="176" r="4.2" stroke-width="0.3"/>
      <path d="M306 270 L416 220 L420 228 L310 280 Z" stroke-width="0.34"/>
      <path d="M412 218 L422 214" stroke-width="0.24"/>
      <path d="M320 268 L326 264 M338 262 L344 258" stroke-width="0.1"/>
      <text x="352" y="292" font-size="6.5" fill="#8C2E23" stroke="none">刃</text>
      <text x="432" y="196" font-size="6.5" fill="#8C2E23" stroke="none">柄</text>
    </g>
    <text x="368" y="300" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">鞘</text>
    <text x="380" y="314" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「血在夜裏是黑的」</text>
    <text x="380" y="332" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">後來說他斬了蛇，他不辯</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　竹皮冠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M520 284 L716 284" stroke-width="0.7"/>
      <path d="M566 252 Q624 230 684 244 L688 264 Q624 248 572 270 Z" stroke-width="0.5"/>
      <path d="M570 246 Q624 224 682 238" stroke-width="0.26"/>
      <path d="M576 250 Q624 232 678 242" stroke-width="0.2"/>
      <path d="M584 258 L588 268 M600 254 L604 264 M616 251 L620 261 M632 250 L636 260 M648 250 L652 260 M664 251 L668 261" stroke-width="0.1"/>
      <path d="M572 270 Q572 284 582 288" stroke-width="0.26"/>
      <path d="M684 262 Q686 278 676 286" stroke-width="0.26"/>
      <path d="M582 288 Q624 298 676 286" stroke-width="0.18"/>
      <path d="M618 292 L630 292" stroke-width="0.14"/>
    </g>
    <text x="624" y="304" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">竹皮</text>
    <text x="624" y="316" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「竹皮為冠，劉氏冠自此始」</text>
    <text x="624" y="334" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">旗也是新的，紅得不正</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　名物三件：亭長之牘、斩蛇之劍、後日之冠
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" style="width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　界石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M108 284 L100 252 L108 224 L124 210 L150 212 L162 228 L158 284" stroke-width="0.5"/>
      <path d="M122 232 L144 232" stroke-width="0.12"/>
      <path d="M110 284 L158 284" stroke-width="0.24"/>
      <path d="M120 226 L140 226 M118 240 L142 240 M116 254 L144 254" stroke-width="0.12"/>
      <path d="M128 212 L128 220" stroke-width="0.14"/>
      <path d="M170 284 L216 284" stroke-width="0.3"/>
      <path d="M62 284 L100 284" stroke-width="0.3"/>
      <path d="M78 284 L78 266 L88 266 L88 274" stroke-width="0.16"/>
    </g>
    <text x="134" y="198" text-anchor="middle" font-size="7.5" fill="#8C2E23" stroke="none">界</text>
    <text x="134" y="314" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「亭是秦制最末梢的一格」</text>
    <text x="134" y="332" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">再往外，就沒有王法了</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　酒甕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M290 284 L462 284" stroke-width="0.7"/>
      <path d="M328 184 L322 200 Q305 216 306 240 Q306 266 334 268 Q362 266 362 240 Q363 216 349 200 L342 184" stroke-width="0.5"/>
      <path d="M326 184 Q334 180 342 184" stroke-width="0.3"/>
      <path d="M322 206 Q314 214 322 222" stroke-width="0.18"/>
      <path d="M348 206 Q356 214 348 222" stroke-width="0.18"/>
      
      
      
      <path d="M316 238 L352 238" stroke-width="0.12"/>
      <path d="M318 250 L350 250" stroke-width="0.1"/>
      
      <path d="M322 268 L346 268" stroke-width="0.22"/>
      <rect x="384" y="248" width="18" height="24" stroke-width="0.34"/>
      <path d="M384 253 L402 253" stroke-width="0.16"/>
      <path d="M388 272 L386 280 M392 272 L392 280 M398 272 L400 280" stroke-width="0.14"/>
      <path d="M414 256 L430 256 L430 272 L414 272 Z" stroke-width="0.3"/>
      <path d="M414 260 L430 260" stroke-width="0.12"/>
      <path d="M406 216 Q412 206 420 212" stroke-width="0.14"/>
    </g>
    <text x="334" y="300" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">甕</text>
    <text x="404" y="296" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">卮</text>
    <text x="366" y="314" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「賒得起，就有人來」</text>
    <text x="366" y="332" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">那年冬天，兩家酒都賣得好</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　雲氣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M522 284 L714 284" stroke-width="0.7"/>
      <path d="M556 284 L640 196 L720 284" stroke-width="0.44"/>
      <path d="M572 174 Q584 162 596 172 Q608 182 620 172 Q632 162 644 174 Q656 184 668 174" stroke-width="0.24"/>
      <path d="M592 154 Q604 142 616 152 Q628 162 640 152 Q652 142 664 154" stroke-width="0.2"/>
      <path d="M586 190 Q598 180 610 188 Q622 196 634 188" stroke-width="0.14"/>
    </g>
    <text x="640" y="316" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「雲在他頭上」</text>
    <text x="640" y="334" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">我抬頭看，天上什麼也沒有</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　義理三事：制之末、人之聚、名之始
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第一回　泗水亭　赤霄劍　竹皮冠", A_HTML,
                height=600, tip="三格：木牘·赤霄劍·竹皮冠")


def b():
    return page("三事", "卷一 鹿走　第一回　界石　酒甕　雲氣", B_HTML,
                height=600, tip="三格：界石·酒甕·雲氣")


FIGS = {"lu001-a-sanwu": a, "lu001-b-sanshi": b}
