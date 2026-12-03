# -*- coding: utf-8 -*-
"""LU033《第三十三回 封功臣 十八侯》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M40 286 L244 286" stroke-width="0.14"/>
      <path d="M56 172 L114 172 L114 268 L56 268 Z" stroke-width="0.24"/>
      <path d="M126 172 L184 172 L184 268 L126 268 Z" stroke-width="0.24"/>
      <path d="M114 190 L124 190 L124 204 L114 204 M114 218 L124 218 L124 232 L114 232 M114 246 L124 246 L124 260 L114 260" stroke-width="0.18"/>
      <path d="M126 197 L126 207 M126 225 L126 235 M126 253 L126 263" stroke-width="0.08"/>
      <path d="M64 186 L106 186 M64 210 L106 210 M64 234 L106 234 M64 256 L98 256" stroke-width="0.06"/>
      <path d="M134 186 L176 186 M134 210 L176 210 M134 234 L176 234 M134 256 L168 256" stroke-width="0.06"/>
      <path d="M48 202 L192 202" stroke-width="0.16"/>
      <path d="M48 254 L192 254" stroke-width="0.16"/>
      <path d="M44 198 L44 206 M196 198 L196 206 M44 250 L44 258 M196 250 L196 258" stroke-width="0.08"/>
    </g>
    <text x="120" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一剖為二　齒三級　繩束兩道</text>
    <text x="120" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">齒不寫名　只寫是不是</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">剖符</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一半與侯　一半留在宗廟</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　契</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 286 L484 286" stroke-width="0.14"/>
      <path d="M316 178 L428 178 L428 266 L316 266 Z" stroke-width="0.28"/>
      <path d="M326 188 L418 188 L418 256 L326 256 Z" stroke-width="0.06"/>
      <path d="M308 266 L436 266 L436 274 L308 274 Z" stroke-width="0.12"/>
      <path d="M312 274 L312 284 M432 274 L432 284 M302 284 L442 284" stroke-width="0.06"/>
    </g>
    <g fill="none" stroke="#8C2E23" stroke-width="1.1">
      <path d="M340 198 L340 250 M356 196 L356 254 M372 196 L372 246 M388 196 L388 252 M404 198 L404 242" stroke-width="0.14"/>
    </g>
    <text x="380" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">熟鐵磨平再刻　朱砂填字口</text>
    <text x="380" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">字是紅的　痕是刻的</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">丹書鐵契</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">朱砂會掉　掉了字還在　是刻的痕</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　匱</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M510 284 L742 284" stroke-width="0.14"/>
      <path d="M580 192 L654 192 L654 268 L580 268 Z" stroke-width="0.26"/>
      <path d="M572 180 L662 180 L662 192 L572 192 Z" stroke-width="0.18"/>
      <path d="M572 180 L662 180" stroke-width="0.06"/>
      <path d="M586 200 L648 200" stroke-width="0.04"/>
      <path d="M610 226 L624 226 L624 240 L610 240 Z" stroke-width="0.14"/>
      <path d="M614 226 Q621 218 628 226" stroke-width="0.08"/>
      <path d="M617 240 L617 246" stroke-width="0.06"/>
      <path d="M580 268 L580 276 M654 268 L654 276 M566 276 L668 276" stroke-width="0.06"/>
    </g>
    <text x="618" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">銅胎塗金　塗不厚　厚則裂</text>
    <text x="618" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鎖是銅鎖　鑰在符節令手裡</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">金匱</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">匱在石室　石室無窗　開門舉火</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十三回　名物三事：一根剖開的符、一塊填著朱砂的鐵、一隻塗金的匱
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　蹤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M70 268 L70 276 Q70 284 78 284 Q86 284 86 276 L86 268" stroke-width="0.16"/>
      <path d="M104 264 L104 272 Q104 280 112 280 Q120 280 120 272 L120 264" stroke-width="0.16"/>
      <path d="M138 268 L138 276 Q138 284 146 284 Q154 284 154 276 L154 268" stroke-width="0.16"/>
      <path d="M172 264 L172 272 Q172 280 180 280 Q188 280 188 272 L188 264" stroke-width="0.16"/>
      <path d="M186 282 Q194 268 198 246 M196 282 Q204 270 210 252" stroke-width="0.06"/>
      <path d="M78 282 Q70 268 66 250 M70 282 Q62 274 58 262" stroke-width="0.06"/>
      <path d="M100 240 Q104 232 110 228 M108 240 Q114 234 122 232" stroke-width="0.05"/>
    </g>
    <text x="141" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">發蹤指示獸處者人也</text>
    <text x="141" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">蹤在草裡　看草的人先到</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">地上的蹤</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">追的人跟著印走　指的人不看印</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　冊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M272 284 L486 284" stroke-width="0.14"/>
      <path d="M300 284 L300 164 L342 164 L342 284" stroke-width="0.2"/>
      <path d="M350 284 L350 164 L392 164 L392 284" stroke-width="0.2"/>
      <path d="M400 284 L400 164 L442 164 L442 284" stroke-width="0.2"/>
      <path d="M306 180 L336 180 M306 196 L336 196 M306 212 L336 212 M306 228 L336 228 M306 244 L330 244" stroke-width="0.1"/>
      <path d="M356 180 L386 180 M356 196 L386 196 M356 212 L386 212 M356 228 L386 228 M356 244 L380 244" stroke-width="0.1"/>
      <path d="M406 180 L436 180 M406 196 L436 196 M406 212 L436 212 M406 228 L436 228 M406 244 L430 244" stroke-width="0.1"/>
      <path d="M310 264 L336 274 M360 264 L386 274 M410 264 L436 274" stroke-width="0.12"/>
      <path d="M290 172 L296 172 M342 172 L350 172 M392 172 L400 172 M442 172 L448 172" stroke-width="0.1"/>
      <path d="M290 276 L296 276 M342 276 L350 276 M392 276 L400 276 M442 276 L448 276" stroke-width="0.1"/>
    </g>
    <text x="380" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一片十戶　田界線畫得細</text>
    <text x="380" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">男死換子名　畫一道斜線</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">戶冊</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">戶名寫男人　不寫女人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 284 L724 284" stroke-width="0.14"/>
      <path d="M552 224 L664 224" stroke-width="0.24"/>
      <path d="M552 238 L664 238" stroke-width="0.24"/>
      <path d="M552 224 L552 238 M664 224 L664 238" stroke-width="0.06"/>
      <rect x="596" y="222" width="16" height="18" stroke-width="0.12"/>
      <path d="M604 240 L574 274" stroke-width="0.14"/>
      <path d="M608 242 L578 276" stroke-width="0.14"/>
      <path d="M596 246 L586 240 M604 250 L614 244" stroke-width="0.12"/>
      <path d="M608 242 L618 234" stroke-width="0.12"/>
      <ellipse cx="621" cy="231" rx="3.4" ry="3.4" stroke-width="0.1"/>
      <path d="M608 238 L612 238" stroke-width="0.06"/>
    </g>
    <text x="618" y="102" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帶劍　履　不趨</text>
    <text x="618" y="114" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三樣　都是把規矩挪開一寸</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">帶與劍</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不趨就走得慢　慢　就把那一段路走長了</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三十三回　義理三事：草裡的一串蹤、冊上的一道斜線、腰間的一條帶
</div>
</div>
"""


def a():
    return page("符契匱", "卷四 垓下　第三十三回　符　契　匱", A_HTML, height=600, tip="三格：剖符·鐵契·金匱")


def b():
    return page("蹤冊劍", "卷四 垓下　第三十三回　蹤　冊　劍", B_HTML, height=600, tip="三格：獸蹤·戶冊·劍帶")


FIGS = {"lu033-a-sanwu": a, "lu033-b-sanshi": b}
