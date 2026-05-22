# Slide patterns

Each pattern is one slide archetype with the CSS rules and an HTML skeleton you can drop straight into a `<deck-stage>`. They're tuned for the design tokens in `tokens.md`. Combine patterns freely — a typical deck mixes 5–8 of them.

The atoms (`.chrome-top`, `.chrome-bot`, `.eyebrow`, `.num-display`, `.rule`) are defined in `starter.html` and shared across patterns. Each pattern's CSS uses a unique `.s-<name>` class on the `<section>` so its rules don't collide.

---

## 1. Cover (`s-title`)

Full-bleed accent background. One mega-headline (144 px) with a smaller subhead below. Date / location top-right, meta strip at the bottom, a short white accent rule in the corner. **No chrome-top or chrome-bot** — the cover sets the brand register itself.

```css
.s-title { background: var(--samsung-blue); color: #fff; }
.s-title .stripe-bg {
  position: absolute; inset: 0;
  background:
    radial-gradient(1100px 700px at 78% 30%, rgba(255,255,255,0.10), transparent 60%),
    radial-gradient(900px 600px at 18% 90%, rgba(0,0,0,0.20), transparent 60%);
}
.s-title .grid-bg {
  position: absolute; inset: 0;
  background-image:
    linear-gradient(to right, rgba(255,255,255,0.04) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255,255,255,0.04) 1px, transparent 1px);
  background-size: 80px 80px;
}
.s-title .body { position: relative; padding: 110px 120px; height: 100%; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; }
.s-title .top { display: flex; align-items: center; justify-content: space-between; }
.s-title .top .mark { font-weight: 800; letter-spacing: 0.06em; font-size: 22px; }
.s-title .top .date { font-size: 16px; opacity: 0.8; letter-spacing: 0.06em; }
.s-title h1 { font-size: 144px; font-weight: 800; line-height: 0.95; letter-spacing: -0.05em; margin: 0; }
.s-title h1 .small { display:block; font-size: 56px; font-weight: 500; letter-spacing: -0.02em; opacity: 0.85; margin-top: 28px; }
.s-title .meta { display: flex; gap: 80px; align-items: flex-end; }
.s-title .meta .item { font-size: 16px; opacity: 0.85; letter-spacing: 0.04em; }
.s-title .meta .item b { display: block; font-weight: 600; font-size: 22px; margin-bottom: 6px; letter-spacing: 0; opacity: 1; }
.s-title .corner-rule { position: absolute; bottom: 110px; right: 120px; width: 220px; height: 4px; background: #fff; opacity: 0.85; }
```

```html
<section class="s-title">
  <div class="grid-bg"></div>
  <div class="stripe-bg"></div>
  <div class="body">
    <div class="top">
      <div class="mark">BRAND</div>
      <div class="date">2026년 4월 30일 · 장소</div>
    </div>
    <div>
      <div style="font-size:20px; letter-spacing:0.16em; opacity:0.85; margin-bottom:36px; font-weight:600;">EYEBROW LABEL · CONTEXT</div>
      <h1>2026년<br/>1분기 실적<span class="small">한 줄 요약 · headline subtext</span></h1>
    </div>
    <div class="meta">
      <div class="item"><b>발표 주체</b>회사명</div>
      <div class="item"><b>회계 기간</b>2026.01.01 ~ 03.31</div>
      <div class="item"><b>공시 분류</b>분기 실적</div>
    </div>
  </div>
  <div class="corner-rule"></div>
</section>
```

---

## 2. Two-number summary (`s-summary`)

The "two metrics that matter" slide. Two large stat cards in a 1:1 grid; each card has a ribbon label, a 196-px number, a unit, and a `Δ` line in the accent color. Use this as slide 2 right after the cover.

```css
.s-summary { padding: 140px 120px 80px; box-sizing: border-box; }
.s-summary .head { display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 80px; }
.s-summary .head .ti { font-size: 56px; font-weight: 700; letter-spacing: -0.03em; }
.s-summary .head .ti .em { color: var(--samsung-blue); }
.s-summary .head .sub { font-size: 20px; color: var(--ink-3); max-width: 560px; line-height: 1.6; }
.s-summary .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
.stat-card { background: var(--paper-2); border: 1px solid var(--line); padding: 64px 56px 56px; position: relative; }
.stat-card .label { font-size: 20px; color: var(--ink-3); font-weight: 500; }
.stat-card .value { font-size: 196px; font-weight: 800; color: var(--ink); margin-top: 24px; }
.stat-card .value .unit { font-size: 60px; font-weight: 600; color: var(--ink-2); margin-left: 12px; }
.stat-card .ribbon { position: absolute; top: 0; left: 0; padding: 8px 18px; background: var(--samsung-blue); color: #fff; font-size: 13px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; }
.stat-card .delta { margin-top: 20px; font-size: 22px; color: var(--samsung-blue); font-weight: 600; }
.stat-card .delta .arrow { display: inline-block; width: 0; height: 0; border-left: 8px solid transparent; border-right: 8px solid transparent; border-bottom: 12px solid var(--samsung-blue); margin-right: 10px; vertical-align: 2px; }
```

```html
<section class="s-summary">
  <div class="chrome-top">
    <div class="mark">BRAND</div>
    <div>핵심 요약 · Executive Summary</div>
  </div>
  <div class="head">
    <div class="ti">두 지표 모두<br/><span class="em">사상 최대치</span>를 기록했습니다.</div>
    <div class="sub">한 줄 컨텍스트 — 왜 이 두 숫자가 중요한지.</div>
  </div>
  <div class="grid">
    <div class="stat-card">
      <div class="ribbon">분기 매출</div>
      <div class="label">CONSOLIDATED REVENUE</div>
      <div class="value num-display">133.9<span class="unit">조원</span></div>
      <div class="delta"><span class="arrow"></span>전분기 대비 +43%</div>
    </div>
    <div class="stat-card">
      <div class="ribbon">영업이익</div>
      <div class="label">OPERATING PROFIT</div>
      <div class="value num-display">57.2<span class="unit">조원</span></div>
      <div class="delta"><span class="arrow"></span>역대 분기 최고치</div>
    </div>
  </div>
  <div class="chrome-bot">
    <div><span class="dot"></span>출처 : 연결재무제표</div>
    <div>02 / 11</div>
  </div>
</section>
```

**Variant**: for a single-number slide, use one `.stat-card` at `grid-template-columns: 1fr` and let it run full-width.

---

## 3. QoQ chart + callout (`s-chart`)

Bar chart on the left (1.4fr), full-bleed accent callout panel on the right (1fr). Current period in accent blue, comparison period in `--ink-4` gray. The callout repeats the headline number at 196 px with a giant arrow.

```css
.s-chart { padding: 140px 120px 80px; box-sizing: border-box; }
.s-chart .ti { font-size: 56px; font-weight: 700; letter-spacing: -0.03em; margin-bottom: 12px; }
.s-chart .ti .em { color: var(--samsung-blue); }
.s-chart .sub { font-size: 20px; color: var(--ink-3); margin-bottom: 60px; max-width: 800px; }
.s-chart .chart-wrap { display: grid; grid-template-columns: 1.4fr 1fr; gap: 72px; align-items: stretch; }
.bars { position: relative; height: 540px; padding: 30px 0 56px; border-bottom: 2px solid var(--ink); }
.bars .gridlines { position: absolute; inset: 0 0 56px 0; }
.bars .gridlines div { position: absolute; left: 0; right: 0; border-top: 1px dashed var(--line); font-size: 12px; color: var(--ink-4); padding-left: 6px; box-sizing: border-box; }
.bars .group { display: flex; gap: 56px; height: 100%; align-items: flex-end; position: relative; }
.bars .col { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 14px; height: 100%; position: relative; }
.bars .bar-stack { width: 130px; display: flex; align-items: flex-end; height: 100%; position: relative; }
.bars .bar { width: 100%; background: var(--samsung-blue); position: relative; }
.bars .bar.prev { background: var(--ink-4); }
.bars .bar .v { position: absolute; top: -42px; left: 50%; transform: translateX(-50%); font-size: 28px; font-weight: 700; color: var(--ink); letter-spacing: -0.02em; }
.bars .lbl { position: absolute; bottom: -40px; font-size: 16px; color: var(--ink-3); font-weight: 600; }
.legend { display: flex; gap: 28px; margin-top: 30px; font-size: 15px; color: var(--ink-3); }
.legend .key { display: inline-flex; align-items: center; gap: 10px; }
.legend .sw { width: 14px; height: 14px; }
.legend .sw.blue { background: var(--samsung-blue); }
.legend .sw.grey { background: var(--ink-4); }

.callout { background: var(--samsung-blue); color: #fff; padding: 64px 56px; display: flex; flex-direction: column; justify-content: space-between; position: relative; overflow: hidden; }
.callout::after { content: ""; position: absolute; right: -120px; top: -120px; width: 360px; height: 360px; border-radius: 50%; background: rgba(255,255,255,0.06); }
.callout .big { font-size: 196px; font-weight: 800; letter-spacing: -0.05em; line-height: 0.9; }
.callout .big .pct { font-size: 88px; font-weight: 700; margin-left: 4px; }
.callout .big .arr { display: inline-block; margin-right: 12px; transform: translateY(-12px); font-size: 96px; }
.callout .desc { font-size: 22px; line-height: 1.55; opacity: 0.92; max-width: 460px; }
```

Each `.bar`'s `height: NN%` is the value's share of the chart's 100% (which equals the topmost gridline label). Set the topmost gridline so the largest bar lands in the 75–90 % range — don't max out at 100 %.

```html
<section class="s-chart">
  <div class="chrome-top"><div class="mark">BRAND</div><div>분기 성장 · QoQ Growth</div></div>
  <div class="ti">전분기 대비 <span class="em">+43%</span> 성장.</div>
  <div class="sub">짧은 컨텍스트 한 줄.</div>
  <div class="chart-wrap">
    <div>
      <div class="bars">
        <div class="gridlines">
          <div style="bottom: 0%;">0</div>
          <div style="bottom: 25%;">40</div>
          <div style="bottom: 50%;">80</div>
          <div style="bottom: 75%;">120</div>
          <div style="bottom: 100%;">160 (조원)</div>
        </div>
        <div class="group">
          <div class="col"><div class="bar-stack"><div class="bar prev" style="height: 58.5%;"><span class="v">93.6</span></div></div><div class="lbl">4Q 2025</div></div>
          <div class="col"><div class="bar-stack"><div class="bar" style="height: 83.7%;"><span class="v">133.9</span></div></div><div class="lbl">1Q 2026</div></div>
        </div>
      </div>
      <div class="legend">
        <div class="key"><span class="sw blue"></span>당분기</div>
        <div class="key"><span class="sw grey"></span>전분기</div>
      </div>
    </div>
    <div class="callout">
      <div>
        <div style="font-size:14px; letter-spacing:0.16em; opacity:0.8; font-weight:700;">QUARTER-ON-QUARTER</div>
        <div style="font-size:18px; opacity:0.85; margin-top:14px;">전사 매출 증가율</div>
      </div>
      <div><div class="big num-display"><span class="arr">↑</span>43<span class="pct">%</span></div></div>
      <div class="desc">설명 문장 — 두 부문이 함께 견인.</div>
    </div>
  </div>
  <div class="chrome-bot"><div><span class="dot"></span>단위 : 조원</div><div>03 / 11</div></div>
</section>
```

---

## 4. Divisional grid (`s-div`)

Four equal cards in a row, each with a top accent stripe, division name, big revenue number, and an operating-profit row below a hairline. Beneath: a footer of three full-width "callout cells" with key takeaways. Use when you have 3–5 segments to compare side-by-side.

```css
.s-div { padding: 140px 120px 80px; box-sizing: border-box; }
.s-div .ti { font-size: 56px; font-weight: 700; letter-spacing: -0.03em; margin-bottom: 12px; }
.s-div .ti .em { color: var(--samsung-blue); }
.s-div .sub { font-size: 20px; color: var(--ink-3); margin-bottom: 56px; max-width: 800px; }
.div-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 28px; }
.div-card { background: var(--paper); border: 1px solid var(--line); padding: 36px 32px 32px; position: relative; }
.div-card .bar-top { position: absolute; top: 0; left: 0; right: 0; height: 6px; background: var(--samsung-blue); }
.div-card .name { font-size: 16px; color: var(--ink-3); font-weight: 600; letter-spacing: 0.04em; }
.div-card .name b { display: block; color: var(--ink); font-size: 28px; font-weight: 700; letter-spacing: -0.02em; margin-top: 4px; }
.div-card .rev { font-size: 88px; font-weight: 800; letter-spacing: -0.04em; margin-top: 36px; color: var(--ink); }
.div-card .rev .u { font-size: 28px; font-weight: 600; color: var(--ink-2); margin-left: 6px; }
.div-card .rev-lbl { font-size: 14px; color: var(--ink-3); margin-top: 4px; letter-spacing: 0.04em; }
.div-card .op { margin-top: 28px; padding-top: 24px; border-top: 1px solid var(--line); display: flex; justify-content: space-between; align-items: baseline; }
.div-card .op .l { font-size: 14px; color: var(--ink-3); letter-spacing: 0.04em; }
.div-card .op .v { font-size: 32px; font-weight: 700; color: var(--samsung-blue); letter-spacing: -0.02em; }
.div-card .op .v .u { font-size: 14px; font-weight: 600; margin-left: 4px; color: var(--ink-3); }

.div-foot { margin-top: 48px; display: flex; gap: 0; align-items: stretch; border-top: 1px solid var(--line); }
.div-foot .fcell { flex: 1; padding: 28px 32px; border-right: 1px solid var(--line); }
.div-foot .fcell:last-child { border-right: 0; }
.div-foot .fcell .l { font-size: 13px; color: var(--ink-3); letter-spacing: 0.06em; text-transform: uppercase; }
.div-foot .fcell .v { font-size: 22px; color: var(--ink); margin-top: 8px; line-height: 1.45; }
.div-foot .fcell .v b { color: var(--samsung-blue); font-weight: 700; }
```

For 3 segments use `repeat(3, 1fr)`; for 5+ segments don't use this pattern — it gets cramped. Move to a vertical list instead.

---

## 5. Hero + 3 segments (`s-ds`)

Heading on top in a 1.2 : 1 grid (title + dense subhead). One full-width accent-blue hero band with 3 columns of headline numbers. Below: 3 "biz-row" columns each with a thin black top rule, a tiny accent eyebrow, a 28-px h, and a paragraph. Use for a deep-dive on one segment.

```css
.s-ds { padding: 140px 120px 80px; box-sizing: border-box; }
.s-ds .head { display: grid; grid-template-columns: 1.2fr 1fr; gap: 80px; margin-bottom: 60px; align-items: end; }
.s-ds .head .ti { font-size: 56px; font-weight: 700; letter-spacing: -0.03em; line-height: 1.05; }
.s-ds .head .ti .em { color: var(--samsung-blue); }
.s-ds .head .sub { font-size: 18px; color: var(--ink-3); line-height: 1.65; }
.s-ds .hero { background: var(--samsung-blue); color: #fff; padding: 64px 72px; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 48px; margin-bottom: 40px; }
.s-ds .hero .stat .l { font-size: 16px; opacity: 0.75; letter-spacing: 0.04em; }
.s-ds .hero .stat .v { font-size: 110px; font-weight: 800; letter-spacing: -0.04em; margin-top: 8px; line-height: 0.95; }
.s-ds .hero .stat .v .u { font-size: 32px; font-weight: 600; opacity: 0.85; margin-left: 6px; }
.s-ds .hero .stat .d { margin-top: 12px; font-size: 18px; opacity: 0.85; font-weight: 500; }
.s-ds .biz { display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; }
.biz-row { border-top: 2px solid var(--ink); padding-top: 24px; }
.biz-row .nm { font-size: 13px; color: var(--samsung-blue); font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; }
.biz-row .h { font-size: 28px; font-weight: 700; letter-spacing: -0.02em; margin-top: 10px; color: var(--ink); }
.biz-row .p { font-size: 16px; color: var(--ink-3); line-height: 1.6; margin-top: 16px; }
```

---

## 6. Three-card showcase + dark footer quote (`s-mem`)

Three equal product/tech cards (badge, 44-px headline, subhead, descriptive paragraph; an absolutely positioned 01/02/03 numeral top-right). Below: a black `.mem-foot` strip with a 22-px quote on the left and a small uppercase tag on the right. Use for product/technology showcases or "three pillars" slides.

```css
.s-mem { padding: 120px 120px 120px; box-sizing: border-box; }
.s-mem .ti { font-size: 56px; font-weight: 700; letter-spacing: -0.03em; margin-bottom: 12px; }
.s-mem .ti .em { color: var(--samsung-blue); }
.s-mem .sub { font-size: 20px; color: var(--ink-3); margin-bottom: 60px; max-width: 880px; line-height: 1.6; }
.tech-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; }
.tech-card { background: var(--paper); border: 1px solid var(--line); padding: 40px 36px 36px; position: relative; min-height: 320px; display: flex; flex-direction: column; }
.tech-card .badge { display: inline-block; background: var(--samsung-blue-soft); color: var(--samsung-blue); font-size: 13px; font-weight: 700; padding: 6px 12px; letter-spacing: 0.08em; }
.tech-card .h { font-size: 44px; font-weight: 800; letter-spacing: -0.03em; margin-top: 24px; color: var(--ink); }
.tech-card .s { font-size: 16px; color: var(--ink-3); margin-top: 8px; font-weight: 500; }
.tech-card .desc { font-size: 16px; color: var(--ink-2); line-height: 1.65; margin-top: auto; padding-top: 28px; }
.tech-card .num { position: absolute; top: 36px; right: 36px; font-size: 18px; color: var(--ink-4); font-weight: 600; }

.mem-foot { margin-top: 36px; background: var(--ink); color: #fff; padding: 32px 56px; display: flex; align-items: center; justify-content: space-between; gap: 48px; }
.mem-foot .lq { font-size: 22px; font-weight: 500; max-width: 1000px; line-height: 1.5; }
.mem-foot .lq b { color: #fff; font-weight: 700; }
.mem-foot .tag { font-size: 14px; opacity: 0.7; letter-spacing: 0.12em; text-transform: uppercase; white-space: nowrap; }
```

**Watch the bottom**: this pattern uses 120 px bottom padding (not 80 px) because the dark footer eats more visual space. Don't shrink it.

---

## 7. Two-column numbers + outlook cards (`s-sdc`)

A 1 : 1.1 grid: on the left a `--paper-2` panel with a thick `--samsung-blue` left rule and 2–3 number rows (label on left, 88-px value on right, hairline separators). On the right, 2–3 bordered "outlook" cards stacked. Use when you have a few big numbers AND a few forward-looking notes side-by-side.

```css
.s-sdc { padding: 140px 120px 80px; box-sizing: border-box; display: grid; grid-template-rows: auto 1fr; gap: 56px; }
.s-sdc .head .eb { font-size: 14px; font-weight: 700; letter-spacing: 0.16em; color: var(--samsung-blue); text-transform: uppercase; }
.s-sdc .head .ti { font-size: 56px; font-weight: 700; letter-spacing: -0.03em; margin-top: 14px; }
.s-sdc .head .ti .em { color: var(--samsung-blue); }
.s-sdc .head .sub { font-size: 20px; color: var(--ink-3); margin-top: 16px; max-width: 880px; line-height: 1.6; }
.s-sdc .body2 { display: grid; grid-template-columns: 1fr 1.1fr; gap: 64px; align-items: stretch; }
.s-sdc .nums { background: var(--paper-2); padding: 56px 56px; border-left: 8px solid var(--samsung-blue); display: flex; flex-direction: column; justify-content: center; gap: 48px; }
.s-sdc .nums .row { display: flex; align-items: baseline; justify-content: space-between; padding-bottom: 32px; border-bottom: 1px solid var(--line); }
.s-sdc .nums .row:last-child { border-bottom: 0; padding-bottom: 0; }
.s-sdc .nums .row .l { font-size: 18px; color: var(--ink-3); letter-spacing: 0.02em; }
.s-sdc .nums .row .v { font-size: 88px; font-weight: 800; letter-spacing: -0.04em; color: var(--ink); }
.s-sdc .nums .row .v .u { font-size: 26px; font-weight: 600; margin-left: 6px; color: var(--ink-2); }

.s-sdc .outlook { display: flex; flex-direction: column; gap: 24px; }
.outlook-card { border: 1px solid var(--line); padding: 36px 40px; }
.outlook-card .l { font-size: 13px; font-weight: 700; letter-spacing: 0.14em; color: var(--samsung-blue); text-transform: uppercase; }
.outlook-card h3 { font-size: 26px; font-weight: 700; margin: 12px 0 14px; letter-spacing: -0.02em; }
.outlook-card p { font-size: 16px; color: var(--ink-3); line-height: 1.65; margin: 0; }
```

---

## 8. Outlook timeline (dark) (`s-out`)

Full-bleed dark (`--ink`) background. Two columns of timeline entries (e.g., 2Q vs H2): tiny accent eyebrow with bottom rule, big "when" headline (56 px), bulleted list with 14-px accent squares. Use as the second-to-last slide before the closer.

Note: on dark backgrounds the accent shifts from `#1428A0` to a lighter `#6E8BFF` for readability. Hard-code that override per slide.

```css
.s-out { padding: 140px 120px 80px; box-sizing: border-box; background: var(--ink); color: #fff; }
.s-out .ti { font-size: 60px; font-weight: 700; letter-spacing: -0.03em; margin-bottom: 12px; color: #fff; }
.s-out .ti .em { color: #6E8BFF; }
.s-out .sub { font-size: 20px; color: rgba(255,255,255,0.7); margin-bottom: 80px; max-width: 920px; line-height: 1.6; }
.s-out .timeline { display: grid; grid-template-columns: 1fr 1fr; gap: 64px; position: relative; }
.s-out .col2 { position: relative; }
.s-out .col2 .tag { display: inline-block; font-size: 14px; font-weight: 700; letter-spacing: 0.18em; color: #6E8BFF; padding: 6px 0; border-bottom: 2px solid #6E8BFF; }
.s-out .col2 .when { font-size: 56px; font-weight: 800; letter-spacing: -0.03em; margin-top: 24px; line-height: 1.05; }
.s-out .col2 .when .sml { display: block; font-size: 22px; font-weight: 500; opacity: 0.75; margin-top: 8px; letter-spacing: 0; }
.s-out .col2 ul { list-style: none; padding: 0; margin: 40px 0 0; display: flex; flex-direction: column; gap: 22px; }
.s-out .col2 li { display: flex; gap: 16px; font-size: 18px; line-height: 1.55; color: rgba(255,255,255,0.88); }
.s-out .col2 li::before { content: ""; width: 14px; height: 14px; flex-shrink: 0; background: #6E8BFF; margin-top: 7px; }
.s-out .col2 li b { font-weight: 700; color: #fff; }
```

`.chrome-top` and `.chrome-bot` text needs to be lightened on dark slides — set them inline with `color: rgba(255,255,255,0.7)` and `opacity: 0.8` on the section if you keep the standard chrome.

---

## 9. Closer (`s-end`)

Full-bleed accent background. Top row: brand mark + small tag. Middle: 144-px h2 + 28-px paragraph. Bottom row: link strip. Mirrors the cover but without the photo grid / radial-glow chrome — the closer is intentionally quieter than the opener.

```css
.s-end { background: var(--samsung-blue); color: #fff; display: flex; flex-direction: column; justify-content: space-between; padding: 110px 120px; box-sizing: border-box; }
.s-end .top { display: flex; justify-content: space-between; align-items: center; font-size: 20px; opacity: 0.88; letter-spacing: 0.06em; }
.s-end .top .mark { font-weight: 800; letter-spacing: 0.06em; font-size: 22px; }
.s-end .mid { display: flex; flex-direction: column; gap: 36px; }
.s-end h2 { font-size: 144px; font-weight: 800; line-height: 0.98; letter-spacing: -0.05em; margin: 0; }
.s-end p { font-size: 28px; line-height: 1.5; max-width: 1200px; opacity: 0.9; margin: 0; font-weight: 400; }
.s-end .foot { display: flex; align-items: center; justify-content: space-between; }
.s-end .foot .links { display: flex; gap: 48px; font-size: 16px; opacity: 0.85; }
.s-end .foot .links span { letter-spacing: 0.04em; }
```

---

## When you need a new pattern

If the user's content doesn't fit any pattern above, **combine atoms before inventing a new layout**:
- `.eyebrow` + `.ti` + `.sub` is the universal header — works on any white slide
- `.stat-card`, `.div-card`, `.tech-card`, `.outlook-card` cover most "boxed content" needs
- `.callout` and `.hero` cover the "one accent block per slide" need
- Dark `.mem-foot` adds a quote/conclusion strip to any white slide

Only when none of the above compose cleanly should you write fresh CSS — and when you do, follow the token rules in `tokens.md` (no new colors, no rounded corners, no shadows, sharp 1-px hairlines).
