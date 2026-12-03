# -*- coding: utf-8 -*-
"""LU008《第八回 约法》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　封泥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M76 268 L208 268" stroke-width="0.14"/>
      <path d="M112 246 Q110 224 132 218 Q158 212 176 220 Q184 228 180 248 Q176 264 154 268 Q126 270 112 258 Z" stroke-width="0.44"/>
      <path d="M134 230 L152 228 L154 246 L136 248 Z" stroke-width="0.28"/>
      <path d="M140 236 L148 236 M140 242 L148 242" stroke-width="0.12"/>
      <path d="M124 264 L120 276" stroke-width="0.1"/>
      <path d="M170 264 L174 276" stroke-width="0.1"/>
      <path d="M126 266 L124 276 M166 266 L166 276" stroke-width="0.1"/>
    <text x="146" y="256" font-size="6.5" fill="#8C2E23" stroke="none">印</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「门是楚的，东西就出不来」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">门上、门闩上、门缝上，三道</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　镜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <circle cx="366" cy="232" r="45" stroke-width="0.18"/>
      <circle cx="366" cy="232" r="42" stroke-width="0.5"/>
      <circle cx="366" cy="232" r="20" stroke-width="0.12"/>
      <circle cx="366" cy="232" r="10" stroke-width="0.34"/>
      <circle cx="366" cy="232" r="6" stroke-width="0.22"/>
      <path d="M366 246 Q368 240 366 236" stroke-width="0.1"/>
      <path d="M340 224 Q352 214 366 214 Q380 214 392 224" stroke-width="0.1"/>
      <path d="M338 244 Q352 254 366 254 Q380 254 394 244" stroke-width="0.1"/>
      <path d="M362 276 L362 284 M370 276 L370 284" stroke-width="0.14"/>
      <path d="M396 214 L412 208 M396 250 L410 256" stroke-width="0.1"/>
    </g>
    <text x="388" y="196" font-size="6.5" fill="#8C2E23" stroke="none">鈕</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「镜子照的是自己」</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">背面有纹，纹是蟠的</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M590 242 L590 272 M605 240 L605 272 M620 243 L620 272 M635 241 L635 272 M650 243 L650 272 M665 241 L665 272 M678 242 L678 272" stroke-width="0.32"/>
      <path d="M576 242 L576 272 M686 242 L686 272" stroke-width="0.34"/>
      <path d="M574 250 L690 250 M574 266 L690 266" stroke-width="0.26"/>
      <path d="M576 272 L686 272" stroke-width="0.3"/>
      <path d="M604 246 L640 246 M604 270 L634 270" stroke-width="0.08"/>
      <circle cx="694" cy="255" r="7" stroke-width="0.24"/>
      <path d="M694 248 L694 262" stroke-width="0.12"/>
      <path d="M600 244 L640 244 M600 268 L632 268" stroke-width="0.08"/>
    <text x="610" y="216" font-size="6.5" fill="#8C2E23" stroke="none">箧上標籤：律</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「律不可以再得」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">先抬「律」，再抬「圖」，再抬「戶」</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第八回　名物三件：封泥、铜镜、律令之简
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M46 284 L238 284" stroke-width="0.7"/>
      <path d="M74 252 L192 252 L206 274 L88 274 Z" stroke-width="0.42"/>
      <path d="M74 246 L192 246 L206 268 L88 268 Z" stroke-width="0.24"/>
      <path d="M78 252 L96 256 M96 250 L114 254 M114 250 L132 254 M132 250 L150 254 M150 250 L168 254 M168 250 L186 254" stroke-width="0.1"/>
      <path d="M90 266 L108 270 M108 264 L126 268 M126 264 L144 268 M144 264 L162 268 M162 264 L180 268" stroke-width="0.1"/>
      <path d="M74 252 Q64 258 66 270 Q72 276 82 274" stroke-width="0.3"/>
      <path d="M84 254 L86 272" stroke-width="0.12"/>
    <text x="150" y="236" font-size="6.5" fill="#8C2E23" stroke="none">銅墜</text>
    <text x="140" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「这席很好」</text>
    <text x="140" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">坐下的时候，席上有一点响</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M288 284 L462 284" stroke-width="0.7"/>
      <path d="M316 284 L316 210 L440 210 L440 284" stroke-width="0.4"/>
      <path d="M332 284 L332 216 L424 216 L424 284" stroke-width="0.2"/>
      <path d="M336 224 L420 224 M336 240 L420 240" stroke-width="0.1"/>
      <path d="M374 212 L374 284 M378 212 L378 284" stroke-width="0.14"/>
      <path d="M330 250 L432 262" stroke-width="0.5"/>
      <path d="M330 262 L432 250" stroke-width="0.5"/>
      <circle cx="364" cy="256" r="5" stroke-width="0.3"/>
      <circle cx="400" cy="256" r="4" stroke-width="0.24"/>
      <path d="M306 276 L330 276 M426 276 L450 276" stroke-width="0.12"/>
    </g>
    <text x="368" y="196" font-size="6.5" fill="#8C2E23" stroke="none">封條交叉</text>
    <text x="376" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「等有人来开」</text>
    <text x="376" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">来开的人，会带着另外半边的符</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　垒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M514 284 L728 284" stroke-width="0.7"/>
      <path d="M540 284 L548 226 L684 226 L692 284" stroke-width="0.44"/>
      <path d="M548 240 L684 240" stroke-width="0.12"/>
      <path d="M548 226 L548 214 L562 214 L562 226 M570 226 L570 214 L584 214 L584 226 M592 226 L592 214 L606 214 L606 226 M614 226 L614 214 L628 214 L628 226 M636 226 L636 214 L650 214 L650 226 M658 226 L658 214 L672 214 L672 226 M678 226 L678 214 L684 214 L684 226" stroke-width="0.2"/>
      <path d="M552 250 L680 250 M552 264 L680 264" stroke-width="0.12"/>
      <path d="M560 250 L560 264 M580 250 L580 264 M600 250 L600 264 M620 250 L620 264 M640 250 L640 264 M660 250 L660 264" stroke-width="0.08"/>
      <path d="M584 226 L584 200" stroke-width="0.16"/>
      <path d="M584 202 L600 206 L584 214 Z" stroke-width="0.22"/>
      <path d="M620 284 L640 284" stroke-width="0.16"/>
      <path d="M552 284 L552 278 M684 284 L684 278" stroke-width="0.1"/>
      <path d="M612 240 L612 254 M640 240 L640 254" stroke-width="0.1"/>
    </g>
    <text x="594" y="192" font-size="6.5" fill="#8C2E23" stroke="none">霸上</text>
    <text x="616" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">「拿了，就要守」</text>
    <text x="616" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">垒高一丈，垛与垛之间隔三步</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第八回　義理三事：宫中之席、库上之封、霸上之垒
</div>
</div>
"""


def a():
    return page("三物", "卷一 鹿走　第八回　封泥　鏡　簡", A_HTML,
                height=600, tip="三格：封泥·鏡·簡")


def b():
    return page("三事", "卷一 鹿走　第八回　席　封　壘", B_HTML,
                height=600, tip="三格：席·封·壘")


FIGS = {"lu008-a-sanwu": a, "lu008-b-sanshi": b}
