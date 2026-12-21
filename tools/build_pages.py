"""Builds the four inner pages of the SII site from one template.
Copy comes from the round 15 working draft (see 2026-12-19 v7 app/src/content/pages.ts).
Run: python3 tools/build_pages.py   (from the project folder)
"""
import re
from pathlib import Path
import sys; sys.path.insert(0, str(Path(__file__).parent)); import overlays as O

SITE = Path(__file__).resolve().parent.parent / 'site'
home = (SITE / 'index.html').read_text()

def block(start, end):
    i = home.index(start); j = home.index(end, i)
    return home[i:j]

# the tabs + diagram + nothing else, reused on the Index page
PART = Path(__file__).resolve().parent / 'partials'
TABS = (PART / 'tabs.html').read_text()
RESOURCES = (PART / 'resources.html').read_text()
VISION = (PART / 'vision.html').read_text()
SPLITS = (PART / 'splits.html').read_text()

BD = '<span class="bd" aria-hidden="true"></span>'

def head(title, desc):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Scientific Intelligence Institute</title>
<meta name="claude:search" content="Website of the Scientific Intelligence Institute, a nonprofit research institute for artificial intelligence. Visitors read about the Scientific Intelligence Index, the Grand Challenges on aging and the research plans. Editorial serif headlines, grainy blue imagery and a single blue dot that runs through the pages.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f9fafd">
<link rel="icon" href="assets/logo/SII_mark_black.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/newsreader-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
</head>'''

def hero(eyebrow, rows, img, alt, lede_left, lede_right, chip=None, pos='50% 50%', ov='', cpos='left:6%;top:56%', lead='r'):
    DOT = '<span class="dot pulse" aria-hidden="true"></span>'
    def it(r, last):
        if not last: return r
        w = r.rsplit(' ', 1)
        return (w[0] + ' ' if len(w) == 2 else '') + f'<i class="it">{w[-1]}</i>'
    rws = ''.join(f'<span class="row" style="--i:{i}"><span><b>{it(r, i == len(rows) - 1)}{DOT if i == len(rows) - 1 else ""}</b></span></span>' for i, r in enumerate(rows))
    ch = f'<span class="chip lead-{lead}" style="{cpos}"><i></i><span>{chip}</span></span>' if chip else ''
    return f'''
  <section class="hero page-hero" aria-labelledby="page-title">
    <div class="frame">
      <div class="hero-head">
        <p class="eyebrow">{eyebrow}</p>
        <h1 class="display hl" id="page-title">{rws}</h1>
      </div>
    </div>
    <div class="rule"></div>
    <div class="frame">
      <div class="media grain page-band"><div class="par"><img src="assets/media/{img}.jpg" alt="{alt}" style="object-position:{pos}"></div>{ch}{ov}</div>
      <div class="lede">
        <p class="title-s rv">{lede_left}</p>
        <div class="rv" style="--d:.1s">{lede_right}</div>
      </div>
    </div>
  </section>'''

def page(slug, key, title, desc, body):
    html = head(title, desc) + f'\n<body data-page="{key}">\n<main id="main">{body}\n</main>\n<script src="assets/js/site.js"></script>\n</body>\n</html>\n'
    (SITE / slug).write_text(html)
    print('wrote', slug, len(html))

# ---------------- Index ----------------
U = ['Reason across fields of biology', 'Interpret images, figures and tables', 'Read biological representations such as sequences and cell states', 'Predict structures and effects in new settings', 'Rank interactions and compare binding strengths', ('Produce a design that meets independently verified criteria',), 'Predict a measurable outcome']
J = ['Appraise the strength of evidence', 'Detect bias and unsupported claims', ('Choose a worthwhile research question',), 'Revise a decision as evidence changes']
D = [('Integrate independent evidence across fields',), ('Formulate or reframe a research question',), 'Explain data and support an inference', ('Independently confirm a new finding',)]

def cap_col(name, n, items, d):
    lis = ''.join(f'<li><span>{x[0]}<br><em>Test needed</em></span></li>' if isinstance(x, tuple) else f'<li><span>{x}</span></li>' for x in items)
    meter = ''.join('<i class="need"></i>' if isinstance(x, tuple) else '<i></i>' for x in items)
    return f'<div class="rv stag-{d}"><h3>{name}<span class="label">{len(items)}</span></h3><div class="meter-row" aria-hidden="true">{meter}</div><ol>{lis}</ol></div>'

index_body = hero('Measure', ['Scientific Intelligence', 'Index'], 'spec-network2-w', 'A network of neurons drawn in points of light',
    'The Scientific Intelligence Index measures what AI can do in scientific research.',
    '<p class="body-l">We begin in the life sciences and assess three abilities separately. The Index is in development. This edition describes the evaluation design. Model results will follow once testing is complete.</p>',
    chip='Index in development', pos='50% 50%', ov=O.IDX, cpos='left:6%;top:56%;--lead:230px') + f'''
  <section class="sec dark pad" aria-labelledby="ab-title">
    <div class="frame">
      <div class="sec-head" style="padding-top:0">
        <div><p class="label eyebrow-s">Three abilities</p><h2 class="title lines" id="ab-title">Understanding, judgment and discovery</h2></div>
        <p class="body-l rv">Each ability is assessed on its own. Select one to see its question and the capabilities it covers.</p>
      </div>
      {TABS}
    </div>
  </section>

  <section class="sec dark pad" aria-labelledby="caps-title" style="padding-top:24px">
    <div class="frame">
      <div class="rule"></div>
      <div class="sec-head" style="padding-bottom:48px">
        <div><p class="label eyebrow-s">Methodology</p><h2 class="title lines" id="caps-title">What the Index covers</h2></div>
        <p class="body-l rv">The framework identifies 15 capabilities. We have proposed 34 tests covering 10 of them. Five still need a reliable way to assess them.</p>
      </div>
      <div class="rule"></div>
      <div class="list3">{cap_col('Understanding', 7, U, 1)}{cap_col('Judgment', 4, J, 2)}{cap_col('Discovery', 4, D, 3)}</div>
      <div class="rule"></div>
    </div>
  </section>

  <section class="sec mist pad" aria-labelledby="eval-title">
    <div class="frame">
      <div class="sec-head" style="padding-bottom:56px">
        <div><p class="label eyebrow-s">Method</p><h2 class="title lines" id="eval-title">How we evaluate AI</h2></div>
        <div class="rv"><p class="body-l">Public benchmarks compare models on the same tasks. In a blind evaluation, models and scientists submit predictions from the same evidence before they see the outcome. Independent reviewers then score those predictions against the experimental results.</p></div>
      </div>
      {O.BLUEPRINT}
      <div class="cols3">
        <div class="rv stag-1"><div><p class="label eyebrow-s">01</p><h3 class="subhead">Same evidence</h3></div><p class="body">Models and scientists submit predictions from the same evidence before they see the outcome.</p></div>
        <div class="rv stag-2"><div><p class="label eyebrow-s">02</p><h3 class="subhead">Independent scoring</h3></div><p class="body">Independent reviewers score those predictions against the experimental results.</p></div>
        <div class="rv stag-3"><div><p class="label eyebrow-s">03</p><h3 class="subhead">Fixed in advance</h3></div><p class="body">Under the proposed rules, each round begins with a scoring method and a baseline fixed in advance. Models developed with the Institute serve as baselines and stay out of the rankings.</p></div>
      </div>
      <div class="rule"></div>
    </div>
  </section>

  <section class="sec paper pad" aria-labelledby="ex-title">
    <div class="frame">
      <div class="sec-head" style="padding-bottom:56px">
        <div><p class="label eyebrow-s">Try an example</p><h2 class="title lines" id="ex-title">A research decision</h2></div>
        <p class="body-l rv">You are reviewing a study of blood proteins and age. Twelve associations have results from an independent group. With those results hidden and only five places available, which associations would you choose to check?</p>
      </div>
      <div class="decide">
        <div class="q">
          <h3 class="title-s">The fifth choice</h3>
          <p class="body">One list takes the five largest observed effects. The other takes the five smallest P values. Four findings appear on both lists. Which gets your fifth place?</p>
          <div class="grid12" aria-label="Five places">
            <span data-k="both">Shared</span><span data-k="both">Shared</span><span data-k="both">Shared</span><span data-k="both">Shared</span><span data-k="ADAMTS5">ADAMTS5</span><span data-k="TIMP1">TIMP1</span>
          </div>
          <div class="choices">
            <button class="choice" data-pick="ADAMTS5" aria-pressed="false"><b>ADAMTS5</b><span>The larger observed effect.</span></button>
            <button class="choice" data-pick="TIMP1" aria-pressed="false"><b>TIMP1</b><span>The smaller P value.</span></button>
          </div>
        </div>
        <div class="a">
          <p class="label eyebrow-s">Replication results</p>
          <div class="result empty" aria-live="polite"><p class="body">Choose one to reveal the replication results.</p></div>
          <div class="rule"></div>
          <h3 class="title-s">What a perfect result tells us</h3>
          <p class="body">A simple rule already gets every choice right here. Even a perfect AI result would leave us unable to tell whether its advice helps scientists choose better.</p>
          <p class="body" style="font-size:14px">This is a replay of published research. No model took the test. A finding counts if the direction agrees and the replication P value is below 0.05 / 12.</p>
          <a class="link" href="https://pmc.ncbi.nlm.nih.gov/articles/PMC4469006/#T2" target="_blank" rel="noopener">Read Table 2 in Menni et al. {BD}</a>
        </div>
      </div>
      <div style="padding:40px 24px 0;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-blue" href="challenges.html">View the Grand Challenges {BD}</a><a class="btn btn-line" href="about.html">Why independence matters {BD}</a></div>
    </div>
  </section>'''
page('the-index.html', 'index', 'Scientific Intelligence Index', 'How the Scientific Intelligence Index measures what AI can do in scientific research.', index_body)

# ---------------- Challenges ----------------
Q = [
  ('Why do we age?', 'Why we age', 'Identify a mechanism that sets the pace of other aging processes. Changing that mechanism alone would have to accelerate or delay multiple signs of aging across more than one species.'),
  ('What have other species solved that we have not?', 'Protective mechanisms in other species', 'Explain how a long-lived species protects itself from age-related damage. Show that the same mechanism protects a shorter-lived species and ultimately works in people.'),
  ('How long can a human live?', 'The limits of human lifespan', 'Explain from biology how mortality risk rises with age. Use the same principle to predict the pattern in other species and determine whether human lifespan has a limit and what could shift it.'),
  ('Can one number say how old a body is?', 'Biological age', 'Across different interventions, a change in the measure should predict later changes in health and survival. Estimating chronological age accurately cannot establish that a treatment works.'),
  ('Do the diseases of old age share one cause?', 'A common cause of age-related disease', 'An intervention targeting one aging mechanism would need to delay cancer, dementia and heart disease in a controlled study, with evidence linking all three effects to that mechanism.'),
  ('Is aging reversible?', 'Reversing aging', 'An older mammal would regain and retain youthful physical function, cognition and remaining life expectancy. An alternative answer would establish a biological principle that rules this out.'),
  ('Will a renewed brain keep its memories?', 'Learning and memory', 'An older brain would regain its earlier capacity to learn, retain that gain after treatment ends and preserve memories formed long before treatment.'),
]
crit = ''.join(f'''<details{' open' if i == 0 else ''} class="rv" style="--d:{i*0.04:.2f}s"><summary><span class="n">{i+1:02d}</span><span class="q">{q}</span><span class="label topic">{t}</span><span class="plus" aria-hidden="true"></span></summary><div class="ans"><span class="label">What would count as an answer</span><p>{a}</p></div></details>''' for i, (q, t, a) in enumerate(Q))
ch_body = hero('Define', ['Grand Challenges'], 'spec-weave-w', 'A glass sponge, its lattice drawn in points of light',
    'Some scientific problems remain open after decades of work.',
    '<p class="body-l">We invite scientists who study them and peers who favor competing explanations to agree on the evidence that would settle each one.</p>',
    chip='Open problems', pos='50% 50%', ov=O.CH_L, cpos='right:6%;top:58%;--lead:200px', lead='l') + f'''
  <section class="sec mist pad" aria-labelledby="s1-title">
    <div class="frame">
      <div class="sec-head" style="padding-bottom:56px">
        <div><p class="label eyebrow-s">Series I</p><h2 class="title lines" id="s1-title">Aging</h2></div>
        <p class="body-l rv">Aging spans molecules, whole organisms and the workings of memory. Our first seven problems ask why we age, how aging might change and which abilities we could recover. The criteria describe the evidence scientists would need to see.</p>
      </div>
      <div class="crit">{crit}</div>
      <p class="label note">The questions and criteria are still under review. Registration has yet to open.</p>
    </div>
  </section>

  <section class="sec dark pad" aria-labelledby="how-title">
    <div class="frame">
      <div class="sec-head" style="padding-top:0;padding-bottom:48px">
        <div><p class="label eyebrow-s">Process</p><h2 class="title lines" id="how-title">How a challenge works</h2></div>
        <p class="body-l rv">A challenge can span several rounds of prediction or verification. Individual rounds can contribute to the Index. A problem stays open until the evidence meets the standard set for the full question.</p>
      </div>
      {O.LOOP}
      <div class="cols3">
        <div class="rv stag-1"><div><p class="label eyebrow-s">01</p><h3 class="subhead">Agree on the evidence</h3></div><p class="body">Scientists with competing explanations agree in advance on what evidence would settle the question.</p></div>
        <div class="rv stag-2"><div><p class="label eyebrow-s">02</p><h3 class="subhead">Predict and verify</h3></div><p class="body">Rounds of prediction or verification test candidate answers. Individual rounds can contribute to the Index.</p></div>
        <div class="rv stag-3"><div><p class="label eyebrow-s">03</p><h3 class="subhead">Stay open until met</h3></div><p class="body">A problem stays open until the evidence meets the standard set for the full question.</p></div>
      </div>
      <div class="rule"></div>
      <div style="padding:40px 24px 0"><a class="btn btn-line" href="the-index.html">How the Index works {BD}</a></div>
    </div>
  </section>'''
page('challenges.html', 'challenges', 'Grand Challenges', 'Open problems in science, starting with seven questions on aging.', ch_body)

# ---------------- Research ----------------
R = [
  ('Data across species', 'spec-trio', 'Three radiolarians of different sizes, drawn in light', 'blue', 'Across species', 'Species vary widely in lifespan and their ability to repair damage. Records from different labs can be hard to compare. We plan to collect and organize measurements across molecules, cells and tissues using common methods.'),
  ('Experiments and validation', 'spec-brain', 'A human brain drawn in points of light', 'mark', 'Starting with the brain', 'We plan to begin with the brain, using common protocols to compare how cells from different species respond to the same intervention. Each measurement can help us decide which hypotheses to pursue and what evidence to gather next.'),
  ('Reference models', 'spec-folds', 'Folded neural tissue drawn in points of light', 'blue', 'Reproducible baselines', 'To tell how much a new model has improved, researchers need a reliable point of comparison. We plan to provide reproducible baselines so researchers can tell which changes led to an improvement.'),
]
rows = ''.join(f'''
      <article class="split">
        <div><div class="media grain" style="height:520px"><div class="par"><img src="assets/media/{img}.jpg" alt="{alt}" loading="lazy"></div><span class="chip" style="left:8%;top:{[62,30,70][i]}%"><i></i><span>{chip}</span></span>{[O.ATLAS, O.SAME, O.BASE][i]}</div></div>
        <div class="txt"><p class="label eyebrow-s">Plan {i+1:02d}</p><h3 class="title lines">{t}</h3><p class="body-l rv">{b}</p></div>
      </article>''' for i, (t, img, alt, c, chip, b) in enumerate(R))
re_body = hero('Advance', ['Research'], 'spec-division-w', 'A dividing cell drawn in points of light',
    'We plan to work with partner labs to run experiments, build an open atlas of life across species and release reference models.',
    '<p class="body-l">Researchers everywhere can use these resources to verify findings, compare methods and test new ideas.</p>',
    chip='Partner labs', pos='50% 50%', ov=O.RES, cpos='left:6%;top:28%;--lead:270px') + f'''
  <section class="sec mist pad" aria-label="Research plans">
    <div class="frame">{rows}
    </div>
  </section>

  <section class="sec mist card-sec" aria-labelledby="res-title" style="padding-top:0">
    <div class="frame">
      {RESOURCES}
    </div>
  </section>'''
page('research.html', 'research', 'Research', 'Experiments, data across species and reference models, with open resources from our team.', re_body)

# ---------------- About ----------------
ab_body = hero('About', ['Scientific Intelligence', 'Institute'], 'spec-folds-w', 'Folded neural tissue drawn in points of light',
    'A nonprofit AI lab dedicated to defining, measuring and advancing scientific intelligence.',
    '<p class="body-l">We envision a future in which scientists and AI learn from each other, our capacity for discovery keeps growing, and everyone can take part.</p>',
    chip='Nonprofit', pos='50% 50%', ov=O.ABOUT_L, cpos='right:6%;top:30%;--lead:250px', lead='l') + f'''
  <section class="sec mist pad" aria-labelledby="grow-title">
    <div class="frame">
      <div class="sec-head" style="padding-bottom:56px">
        <div><p class="label eyebrow-s">Two sources</p><h2 class="title lines" id="grow-title">How scientific intelligence grows</h2></div>
        <p class="body-l rv">We learn from scientists how to recognize a question worth pursuing, and from evolution by comparing how different species meet the same challenge.</p>
      </div>
    </div>
    <div class="frame">
      {SPLITS}
    </div>
    <div class="frame" style="margin-top:72px">
      <div class="rule"></div>
      <div class="sec-head" style="padding-bottom:40px">
        <div><p class="label eyebrow-s">Our work</p><h2 class="title-s lines">We start in the life sciences</h2></div>
        <p class="body rv">Our Grand Challenges identify questions worth sustained effort. The Scientific Intelligence Index independently assesses AI’s scientific capabilities. We also plan to run experiments with partner labs, collect new data and share datasets and reference models.</p>
      </div>
      <div class="facts">
        <a class="rv stag-1" href="challenges.html"><span class="label verb">Define</span><div><h3 class="subhead">Grand Challenges</h3><span class="link" style="margin-top:16px">Open {BD}</span></div></a>
        <a class="rv stag-2" href="the-index.html"><span class="label verb">Measure</span><div><h3 class="subhead">Scientific Intelligence Index</h3><span class="link" style="margin-top:16px">Open {BD}</span></div></a>
        <a class="rv stag-3" href="research.html"><span class="label verb">Advance</span><div><h3 class="subhead">Research</h3><span class="link" style="margin-top:16px">Open {BD}</span></div></a>
      </div>
    </div>
  </section>

  <section class="statement mission" aria-label="Why independence matters">
    <div class="frame">
      <p class="eyebrow">Why independence matters</p>
      <h2 class="type-on">We conduct research and design evaluations. Under our proposed rules, models we help develop serve only as baselines. Independent reviewers score submissions using criteria published in advance.</h2>
      <div class="mission-cta rv"><a class="btn btn-mark" style="height:44px" href="the-index.html">Read the evaluation methods {BD}</a></div>
    </div>
  </section>

  <section class="sec dark" aria-label="Vision">
    <div class="frame">
      {VISION}
    </div>
  </section>'''
page('about.html', 'about', 'About', 'The Scientific Intelligence Institute is a nonprofit AI lab dedicated to defining, measuring and advancing scientific intelligence.', ab_body)
