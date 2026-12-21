# Overlay snippets shared by index.html and build_pages.py
def box(cls, style, h1, h2, inner, extra=''):
    return f'<div class="ov rv {cls}" style="{style}" aria-hidden="true"{extra}><div class="h"><span>{h1}</span><span>{h2}</span></div>{inner}</div>'

def rows(pairs):
    return '<div class="rows">' + ''.join(f'<div><span>{a}</span><span>{b}</span></div>' for a, b in pairs) + '</div>'

SPEC = box('spec-ov', '', 'Specimen A', 'Observing', rows([('Form', 'Radiolaria'), ('Structure', 'Nested shells')]))

# Learning from scientists: competing explanations converge on evidence agreed in advance
AGREE = box('', 'left:6%;bottom:6%;width:min(380px,86%)', 'Agreed in advance', 'Before results', '''
<svg viewBox="0 0 380 150"><g transform="translate(16,0)">
<circle class="f" cx="6" cy="34" r="4"/><circle class="f" cx="6" cy="75" r="4"/><circle class="f" cx="6" cy="116" r="4"/>
<text x="20" y="38">EXPLANATION A</text><text x="20" y="79">EXPLANATION B</text><text x="20" y="120">EXPLANATION C</text>
<path class="ln dr" pathLength="1" d="M128 34 C 190 34, 190 75, 238 75"/><path class="ln dr" pathLength="1" d="M128 75 H 238"/><path class="ln dr" pathLength="1" d="M128 116 C 190 116, 190 75, 238 75"/>
<circle class="sd pop" cx="248" cy="75" r="9"/>
<text class="pop" x="268" y="71">SHARED</text><text class="pop" x="268" y="86">EVIDENCE</text>
</g></svg>''' + rows([('Criteria', 'Set before the outcome')]))

# Learning from evolution: a mechanism found in a long-lived species, tested in a shorter-lived one, then in people
TREE = box('', 'right:6%;top:7%;width:min(330px,86%)', 'Across species', 'One mechanism', '''
<svg viewBox="0 0 330 150"><g transform="translate(18,0)">
<path class="ln dr" pathLength="1" d="M0 118 H 46 V 30 H 176"/><path class="ln dr" pathLength="1" d="M46 118 H 96 V 74 H 176"/><path class="ln dr" pathLength="1" d="M96 118 H 176"/>
<circle class="sd pop" cx="184" cy="30" r="7"/><circle class="o pop" cx="184" cy="74" r="6"/><circle class="o pop" cx="184" cy="118" r="6"/>
<text x="200" y="27">LONG-LIVED</text><text x="200" y="40" opacity=".7">FOUND</text>
<text x="200" y="71">SHORTER-LIVED</text><text x="200" y="84" opacity=".7">TEST NEXT</text>
<text x="200" y="115">PEOPLE</text><text x="200" y="128" opacity=".7">THEN</text>
</g></svg>''')

# column icons on the home page
ICO_DEFINE = '<svg class="ico" viewBox="0 0 132 34" aria-hidden="true"><path class="ln" d="M6 17 H 126" opacity=".35"/>' + ''.join(f'<circle class="{"sd" if i == 0 else "o"}" cx="{6 + i * 20}" cy="17" r="{5 if i == 0 else 4}" style="fill:{"" if i == 0 else "var(--paper)"}"/>' for i in range(7)) + '</svg>'
ICO_MEASURE = '<svg class="ico" viewBox="0 0 132 34" aria-hidden="true">' + ''.join(f'<rect class="o" x="1" y="{2 + i * 11}" width="130" height="7"/><rect class="f" x="2.5" y="{3.5 + i * 11}" width="{w}" height="4"/>' for i, w in enumerate([127, 71, 71])) + '</svg>'
ICO_ADVANCE = '<svg class="ico" viewBox="0 0 132 34" aria-hidden="true"><circle class="o" cx="8" cy="17" r="6"/><circle class="o" cx="66" cy="17" r="6"/><circle class="sd" cx="124" cy="17" r="6"/><path class="ln" d="M16 17 H 56 M52 13 l5 4 -5 4 M74 17 H 114 M110 13 l5 4 -5 4"/></svg>'

# inner page heroes
IDX = box('', 'right:5%;top:12%;width:min(330px,86%)', 'Index', '15 capabilities',
  '<div class="bars">' + ''.join(f'<div><span>{a}</span><i style="--w:{w}"></i><b>{n}</b></div>' for a, w, n in [('Understanding', '100%', 7), ('Judgment', '57%', 4), ('Discovery', '57%', 4)]) + '</div>')

CH = box('', 'right:5%;top:12%;width:min(340px,86%)', 'Series I · Aging', '7 questions', '''
<svg viewBox="0 0 340 62"><g transform="translate(22,0)"><path class="ln dr" pathLength="1" d="M0 24 H 296"/>''' + ''.join(f'<circle class="{"sd" if i == 0 else "o"} pop" cx="{i * 49.3:.1f}" cy="24" r="{7 if i == 0 else 5}" style="fill:{"" if i == 0 else "rgba(40,86,210,.6)"}"/><text x="{i * 49.3 - 7:.1f}" y="52">0{i + 1}</text>' for i in range(7)) + '</g></svg>' + rows([('Criteria', 'Under review')]))

FLOW3 = lambda a, b, c: f'''<svg viewBox="0 0 330 70"><g transform="translate(14,0)">
<rect class="o" x="0" y="18" width="84" height="32"/><rect class="o" x="109" y="18" width="84" height="32"/><rect class="o" x="218" y="18" width="84" height="32" style="fill:rgba(255,255,255,.92)"/>
<text x="42" y="38" text-anchor="middle">{a}</text><text x="151" y="38" text-anchor="middle">{b}</text><text x="260" y="38" text-anchor="middle" style="fill:var(--dot-bright)">{c}</text>
<path class="ln dr" pathLength="1" d="M86 34 H 105"/><path class="ln dr" pathLength="1" d="M195 34 H 214"/></g></svg>'''
RES = box('', 'right:5%;bottom:10%;width:min(330px,86%)', 'Plan', 'Partner labs', FLOW3('DATA', 'EXPERIMENTS', 'MODELS'))

ABOUT = box('', 'right:5%;top:12%;width:min(450px,88%)', 'Institute', 'SII', '<div class="verbs3"><div class="on"><em>Define</em><span>Grand Challenges</span></div><div><em>Measure</em><span>The Index</span></div><div><em>Verify</em><span>Blind evaluation</span></div></div>')

# research rows
ATLAS = box('', 'right:6%;top:7%;width:min(300px,84%)', 'Common methods', 'Atlas', '''
<svg viewBox="0 0 300 118"><g transform="translate(16,0)">
<text x="110" y="20">SP. A</text><text x="166" y="20">SP. B</text><text x="222" y="20">SP. C</text>
<text x="0" y="50">MOLECULES</text><text x="0" y="78">CELLS</text><text x="0" y="106">TISSUES</text>''' + ''.join(f'<circle class="{"f" if (r + c) % 2 == 0 or (r, c) == (1, 1) else "o"} pop" cx="{124 + c * 56}" cy="{46 + r * 28}" r="5"/>' for r in range(3) for c in range(3)) + '</g></svg>')

SAME = box('', 'left:8%;bottom:7%;width:min(330px,84%)', 'Same intervention', 'Brain first', '''
<svg viewBox="0 0 330 112"><g transform="translate(16,0)">
<text x="0" y="60">INTERVENTION</text><path class="ln dr" pathLength="1" d="M100 56 C 126 56, 126 22, 150 22"/><path class="ln dr" pathLength="1" d="M100 56 H 150"/><path class="ln dr" pathLength="1" d="M100 56 C 126 56, 126 90, 150 90"/>
<text x="158" y="26">SP. A</text><text x="158" y="60">SP. B</text><text x="158" y="94">SP. C</text>
<rect class="f pop" x="206" y="17" width="80" height="6"/><rect class="f pop" x="206" y="51" width="44" height="6"/><rect class="f pop" x="206" y="85" width="62" height="6"/>
</g></svg>''' + rows([('Compare', 'Response by species')]))

BASE = box('', 'right:6%;top:7%;width:min(320px,84%)', 'Comparison', 'Reproducible', '''
<svg viewBox="0 0 320 120"><g transform="translate(16,0)">
<path class="lt" d="M0 100 H 288"/><path class="ln" d="M0 74 H 288" style="stroke-dasharray:4 4"/><text x="0" y="66">BASELINE</text>
<path class="ln dr" pathLength="1" d="M0 96 C 70 92, 120 70, 170 52 S 250 26, 288 22"/><circle class="sd pop" cx="288" cy="22" r="6"/>
<path class="ln pop" d="M262 30 V 70 M258 30 H 266 M258 70 H 266"/><text class="pop" x="196" y="54">GAIN</text>
<text x="196" y="14">NEW MODEL</text></g></svg>''')


# ---------- Blueprints: how one evaluation round runs; site.js hops one blue dot along the wires, step by step ----------
def _corners(x, y, w, h, o=6, c=11):
    a, b, r, t = x - o, y - o, x + w + o, y + h + o
    return (f'<path class="cn" d="M{a} {b + c} V{b} H{a + c} M{r - c} {b} H{r} V{b + c} '
            f'M{r} {t - c} V{t} H{r - c} M{a + c} {t} H{a} V{t - c}"/>')

def _bx(x, y, w, h, title, rows=(), cls='', tag='', key=''):
    s = f'<g class="bx {cls}" data-k="{key}"><rect class="fr" x="{x}" y="{y}" width="{w}" height="{h}"/>' + _corners(x, y, w, h)
    s += f'<text class="t" x="{x+16}" y="{y+26}">{title}</text>'
    if tag: s += f'<text class="tg" x="{x+w-14}" y="{y+26}" text-anchor="end">{tag}</text>'
    ry = y + 44
    for r in rows:
        s += f'<line class="sep" x1="{x}" y1="{ry}" x2="{x+w}" y2="{ry}"/><circle class="ic" cx="{x+20}" cy="{ry+17}" r="4.5"/><text class="r" x="{x+38}" y="{ry+22}">{r}</text>'
        ry += 34
    return s + '</g>'

def _ix(x, y, w, h, key, bars, y0, gap):
    s = f'<g class="bx light" data-k="{key}"><rect class="fr" x="{x}" y="{y}" width="{w}" height="{h}"/>' + _corners(x, y, w, h)
    s += f'<text class="t" x="{x+16}" y="{y+26}">Index</text><line class="sep" x1="{x}" y1="{y+44}" x2="{x+w}" y2="{y+44}"/>'
    for i, b in enumerate(bars):
        yy = y0 + i * gap
        s += f'<text class="r" x="{x+16}" y="{yy}">{b}</text><rect class="track" x="{x+16}" y="{yy+8}" width="{w-32}" height="8"/>'
    return s

def _arrow(d, step, to, cls='fl'):
    return f'<path class="{cls}" d="{d}" data-step="{step}" data-to="{to}"/>'

def _defs(k): return ('<defs><pattern id="bp-h-'+k+'" width="8" height="8" patternUnits="userSpaceOnUse">'
         '<circle cx="4" cy="4" r="1.1" fill="rgba(255,255,255,.7)"/></pattern>'
         '<marker id="bp-a-'+k+'" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">'
         '<path d="M0 0 L10 5 L0 10z" fill="#fff"/></marker></defs>')

_AL = 'One evaluation round: models and scientists predict from the same evidence, reviewers score them against experimental results, and the scores feed the Index'
BLUEPRINT_W = (f'<svg class="bp-svg bp-w" viewBox="0 0 1200 600" role="img" aria-label="{_AL}">'
  + _defs('w') +
  '<g class="bx hatch"><rect x="40" y="28" width="1120" height="46"/><rect class="chip" x="52" y="38" width="228" height="26"/><text class="t" x="64" y="56">03 · Fixed in advance</text>'
  '<rect class="chip" x="880" y="38" width="268" height="26"/><text class="r" x="1136" y="56" text-anchor="end">Scoring method · Baseline</text></g>'
  + _bx(40, 132, 250, 150, '01 · Same evidence', ['Data', 'Figures', 'Records'], 'light', key='ev')
  + _bx(370, 112, 250, 150, 'AI models', ['Model A', 'Model B', 'Model C'], key='ai')
  + _bx(370, 296, 250, 150, 'Scientists', ['Scientist A', 'Scientist B', 'Scientist C'], key='sc')
  + _bx(700, 212, 210, 112, 'Predictions', ['Sealed', 'Before outcome'], 'light', key='pr')
  + _bx(700, 440, 210, 80, 'Outcome', ['Experiment results'], 'dash', key='oc')
  + _bx(960, 112, 200, 80, '02 · Reviewers', ['Independent'], key='rv')
  + _ix(960, 282, 200, 270, 'ix', ['Understanding', 'Judgment', 'Discovery'], 358, 54)
  + '<text class="tg" x="976" y="530">Results pending</text></g>'
  + _arrow('M290 200 H330 V187 H362', 1, 'ai') + _arrow('M290 260 H330 V371 H362', 1, 'sc')
  + _arrow('M620 187 H660 V262 H692', 2, 'pr') + _arrow('M620 371 H660 V302 H692', 2, 'pr')
  + _arrow('M910 282 H930 V150 H952', 3, 'rv') + _arrow('M910 480 H946 V176 H952', 3, 'rv', 'fl dim')
  + _arrow('M1060 192 V274', 4, 'ix')
  + '</svg>')

BLUEPRINT_M = (f'<svg class="bp-svg bp-m" viewBox="0 0 360 980" role="img" aria-label="{_AL}">'
  + _defs('m') +
  '<g class="bx hatch"><rect x="12" y="12" width="336" height="46"/><rect class="chip" x="22" y="22" width="228" height="26"/><text class="t" x="34" y="40">03 · Fixed in advance</text></g>'
  + _bx(12, 92, 336, 156, '01 · Same evidence', ['Data', 'Figures', 'Records'], 'light', key='ev')
  + _bx(12, 290, 160, 150, 'AI models', ['Model A', 'Model B', 'Model C'], key='ai')
  + _bx(188, 290, 160, 150, 'Scientists', ['Scientist A', 'Scientist B', 'Scientist C'], key='sc')
  + _bx(12, 482, 336, 80, 'Predictions', ['Sealed before outcome'], 'light', key='pr')
  + _bx(12, 636, 160, 78, 'Outcome', ['Results'], 'dash', key='oc')
  + _bx(188, 636, 160, 78, '02 · Reviewers', ['Independent'], key='rv')
  + _ix(12, 756, 336, 212, 'ix', ['Understanding', 'Judgment', 'Discovery'], 830, 48)
  + '</g>'
  + _arrow('M92 248 V282', 1, 'ai') + _arrow('M268 248 V282', 1, 'sc') + _arrow('M92 440 V474', 2, 'pr') + _arrow('M268 440 V474', 2, 'pr')
  + _arrow('M268 562 V628', 3, 'rv') + _arrow('M172 675 H180', 3, 'rv', 'fl dim') + _arrow('M268 714 V748', 4, 'ix')
  + '</svg>')

BLUEPRINT = f'<div class="bp rv" ><div class="bp-main">{BLUEPRINT_W}{BLUEPRINT_M}</div><div class="bp-side"><span class="label">SII 003<br>Method</span></div></div>'

# ---------- How a challenge runs (rounds until the standard is met) ----------
_AC = 'A challenge: scientists agree on the evidence, rounds of prediction and verification follow, and the problem stays open until the standard is met'
LOOP_W = (f'<svg class="bp-svg bp-w loop" viewBox="0 36 1200 320" role="img" aria-label="{_AC}">'
  + _defs('lw') +
  _bx(40, 60, 280, 146, '01 · Agree on evidence', ['Explanation A', 'Explanation B', 'Explanation C'], 'light', key='ag')
  + _bx(400, 60, 340, 146, '02 · Rounds', ['Round 1 · Predict', 'Round 2 · Verify', 'Next round'], key='rd')
  + _bx(820, 60, 340, 112, '03 · Standard met?', ['Yes · Answered', 'No · Stays open'], 'light', key='st')
  + _bx(820, 236, 340, 60, 'Index', [], 'light', tag='Rounds can contribute', key='ix')
  + _arrow('M320 133 H392', 1, 'rd') + _arrow('M740 116 H812', 2, 'st') + _arrow('M740 184 H780 V266 H812', 2, 'ix')
  + _arrow('M1160 155 H1182 V336 H570 V214', 3, 'rd', 'fl dim')
  + '<text class="tg" x="600" y="328">Until the standard is met</text>'
  + '</svg>')
LOOP_M = (f'<svg class="bp-svg bp-m loop" viewBox="0 0 360 700" role="img" aria-label="{_AC}">'
  + _defs('lm') +
  _bx(24, 12, 324, 146, '01 · Agree on evidence', ['Explanation A', 'Explanation B', 'Explanation C'], 'light', key='ag')
  + _bx(24, 196, 324, 146, '02 · Rounds', ['Round 1 · Predict', 'Round 2 · Verify', 'Next round'], key='rd')
  + _bx(24, 380, 324, 112, '03 · Standard met?', ['Yes · Answered', 'No · Stays open'], 'light', key='st')
  + _bx(24, 560, 324, 60, 'Index', [], 'light', key='ix')
  + '<text class="tg" x="186" y="545">Rounds can contribute</text>'
  + _arrow('M186 158 V188', 1, 'rd') + _arrow('M186 342 V372', 2, 'st') + _arrow('M150 492 V552', 3, 'ix')
  + _arrow('M24 475 H8 V290 H16', 4, 'rd', 'fl dim')
  + '</svg>')
LOOP = f'<div class="bp rv"><div class="bp-main">{LOOP_W}{LOOP_M}</div><div class="bp-side"><span class="label">SII 004<br>Challenge</span></div></div>'

CH_L = CH.replace("right:5%;top:12%;width:min(340px,86%)", "left:5%;top:12%;width:min(340px,86%)")
ABOUT_L = ABOUT.replace("right:5%;top:12%;width:min(450px,88%)", "left:4%;bottom:12%;width:min(400px,88%)")
