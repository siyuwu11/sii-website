/* SII site behaviour. No dependencies. */
(() => {
  const $ = (s, r = document) => r.querySelector(s)
  const $$ = (s, r = document) => [...r.querySelectorAll(s)]
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
  const page = document.body.dataset.page || 'home'
  const small = () => innerWidth <= 860
  // One-document mode: all pages live in <div class="view"> blocks and the hash picks one (#index, #challenges, #about)
  const VIEWS = $$('.view')
  const SPA = VIEWS.length > 0
  const ROUTE = { 'index.html': 'home', 'the-index.html': 'index', 'challenges.html': 'challenges', 'about.html': 'about' }
  const href = f => SPA ? '#' + ROUTE[f] : f
  const ROOTS = SPA ? VIEWS : [document]

  /* ---------- shared header + footer ---------- */
  const NAV = [
    ['about.html', 'About', 'about'],
    ['challenges.html', 'Grand Challenges', 'challenges'],
    ['the-index.html', 'Index', 'index'],
  ]
  const btnDot = '<span class="bd" aria-hidden="true"></span>'
  const header = document.createElement('header')
  header.className = 'header'
  header.innerHTML = `
    <div class="frame">
      <a class="brand" href="${href('index.html')}" aria-label="Scientific Intelligence Institute, home">
        <img class="on-light" src="assets/logo/SII_logo_horizontal_black.svg" alt="Scientific Intelligence Institute" width="240" height="15">
        <img class="on-dark" src="assets/logo/SII_logo_horizontal_white.svg" alt="" width="240" height="15">
      </a>
      <nav class="nav" aria-label="Main">${NAV.map(([h, l, k]) => `<a href="${href(h)}" data-k="${k}"${k === page ? ' aria-current="page"' : ''}>${l}</a>`).join('')}</nav>
      <button class="menu-btn" aria-expanded="false" aria-label="Menu">Menu <i></i></button>
    </div>`
  document.body.prepend(header)
  const skip = document.createElement('a')
  skip.className = 'skip'; skip.href = '#main'; skip.textContent = 'Skip to content'
  document.body.prepend(skip)
  const mb = $('.menu-btn', header)
  mb.addEventListener('click', () => { const o = header.classList.toggle('open'); mb.setAttribute('aria-expanded', o) })

  const footer = document.createElement('footer')
  footer.className = 'footer'
  footer.innerHTML = `
    <div class="frame">
      <div class="f-l">
        <img src="assets/logo/SII_logo_horizontal_white.svg" alt="Scientific Intelligence Institute" width="290" height="18">
        <p>Define, measure and verify scientific intelligence<span class="dot" aria-hidden="true"></span></p>
      </div>
      <div class="f-r">
        <ul><li class="label">Institute</li>${NAV.map(([h, l]) => `<li><a href="${href(h)}">${l}</a></li>`).join('')}</ul>
        <ul><li class="label">Benchmarks</li>
          <li><a href="https://kejunying-lab.github.io/RawSci-Bench/" target="_blank" rel="noopener">RawSci-Bench</a></li>
        </ul>
      </div>
    </div>
    <div class="legal"><div class="frame label"><span>© ${new Date().getFullYear()} Scientific Intelligence Institute</span><span>A nonprofit research institute</span></div></div>`
  document.body.append(footer)

  /* ---------- split lines for .lines headings ---------- */
  $$('.lines').forEach(el => {
    const rows = el.innerHTML.split(/<br\s*\/?>/i)
    el.innerHTML = rows.map((r, i) => `<span class="ln"><span style="--i:${i}">${r.trim()}</span></span>`).join('')
  })

  /* ---------- reveal on enter ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }), { rootMargin: '0px 0px -12% 0px' })
  $$('.rv, .lines, .hl').forEach(el => io.observe(el))

  /* ---------- videos: right size, play only when visible ---------- */
  $$('video[data-src]').forEach(v => {
    const s = small() && v.dataset.srcM ? v.dataset.srcM : v.dataset.src
    v.muted = true; v.playsInline = true; v.loop = true
    v.src = s
    if (v.dataset.poster) v.poster = small() && v.dataset.posterM ? v.dataset.posterM : v.dataset.poster
  })
  const vio = new IntersectionObserver(es => es.forEach(e => { const v = e.target; if (e.isIntersecting && !reduce) v.play().catch(() => {}); else v.pause() }), { threshold: .05 })
  $$('video').forEach(v => vio.observe(v))

  /* ---------- scroll-linked: parallax, header tone, statement dot, orbits ---------- */
  const pars = $$('.par')
  const statements = $$('.statement-inner')
  const orbitPaths = $$('.orbits path, .hero-arc path')
  const measure = p => { const L = p.getTotalLength(); if (L > 0) { p.style.strokeDasharray = L; p.style.strokeDashoffset = L; p.dataset.len = L } }
  orbitPaths.forEach(measure)
  let ticking = false
  const onScroll = () => {
    ticking = false
    const vh = innerHeight
    for (const p of pars) {
      const r = p.parentElement.getBoundingClientRect()
      if (r.bottom < -100 || r.top > vh + 100) continue
      const t = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2)
      p.style.transform = `translate3d(0, ${(-t * 6).toFixed(2)}%, 0)`
    }
    for (const statement of statements) {
      const r = statement.getBoundingClientRect()
      if (!r.height) continue
      const fr = $('.frame', statement).getBoundingClientRect()
      const cx = Math.max(fr.left - r.left + (small() ? 14 : 26), 20)
      const cy = small() ? 52 : 70
      const prog = Math.min(1, Math.max(0, (vh - r.top) / (vh * (small() ? .75 : .85))))
      const e = reduce ? 1 : prog * prog * (3 - 2 * prog)
      const R = Math.hypot(Math.max(cx, r.width - cx), r.height) + 40
      statement.style.setProperty('--cx', cx + 'px')
      statement.style.setProperty('--cy', cy + 'px')
      statement.style.setProperty('--r', (9 + e * R).toFixed(1) + 'px')
    }
    for (const p of orbitPaths) {
      if (!p.dataset.len) measure(p)
      if (!p.dataset.len) continue
      const host = p.closest('section, .hero-band') || p.parentElement
      const r = host.getBoundingClientRect()
      const prog = Math.min(1, Math.max(0, (vh * .95 - r.top) / (r.height * .9)))
      p.style.strokeDashoffset = (p.dataset.len * (1 - (reduce ? 1 : prog))).toFixed(1)
    }
    // header tone: dark when the band under it is dark
    const under = document.elementsFromPoint(innerWidth / 2, 49).find(el => !header.contains(el))
    const dark = under && under.closest('.dark, .statement-inner, .footer')
    const st = under && under.closest('.statement-inner')
    let isDark = !!dark
    if (st) { const r = st.getBoundingClientRect(); isDark = parseFloat(st.style.getPropertyValue('--r')) > r.width * .6 }
    header.classList.toggle('is-dark', isDark)
  }
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll) } }, { passive: true })
  addEventListener('resize', onScroll)
  onScroll()

  /* ---------- hero lens + readout ---------- */
  const band = $('.hero-band')
  if (band) {
    const media = $('.media', band)
    const lens = $('.lens', band)
    const vid = $('video', media)
    const xo = $('[data-x]'), yo = $('[data-y]'), mo = $('[data-mode]'), ob = $('.lens-obj span'), ruler = $('.hero-ruler', band), ry = $('[data-ry]', band)
    const home = { x: parseFloat(media.dataset.dotX || .5), y: parseFloat(media.dataset.dotY || .55) } // position of the bright dot in the source frame
    let target = null, cur = null, hover = false
    const dotInBox = () => {
      const w = media.clientWidth, h = media.clientHeight
      const vw = (vid && vid.videoWidth) || 1600, vhh = (vid && vid.videoHeight) || 526
      const s = Math.max(w / vw, h / vhh)
      return { x: (w - vw * s) * .8 + home.x * vw * s, y: (h - vhh * s) / 2 + home.y * vhh * s }
    }
    const loop = () => {
      const t = performance.now() / 1000
      const d = dotInBox()
      const goal = hover && target ? target : d
      cur = cur ? { x: cur.x + (goal.x - cur.x) * .12, y: cur.y + (goal.y - cur.y) * .12 } : goal
      lens.style.transform = `translate(${cur.x.toFixed(1)}px, ${cur.y.toFixed(1)}px)`
      if (xo) xo.textContent = (cur.x / media.clientWidth).toFixed(3)
      if (yo) yo.textContent = (cur.y / media.clientHeight).toFixed(3)
      if (ruler) { ruler.style.setProperty('--ry', (cur.y / media.clientHeight * 100).toFixed(2) + '%'); if (ry) ry.textContent = (cur.y / media.clientHeight).toFixed(3) }
      requestAnimationFrame(loop)
    }
    media.addEventListener('pointermove', e => { const r = media.getBoundingClientRect(); target = { x: e.clientX - r.left, y: e.clientY - r.top }; hover = true; if (mo) mo.textContent = 'Observing'; if (ob) ob.textContent = 'Scanning' })
    media.addEventListener('pointerleave', () => { hover = false; if (mo) mo.textContent = 'Locked'; if (ob) ob.textContent = 'Radiolaria' })
    if (vid) vid.addEventListener('loadedmetadata', () => { cur = null })
    requestAnimationFrame(loop)
    // typed readout
    const lines = $$('.readout [data-type]')
    lines.forEach(l => { l.dataset.full = l.textContent; if (!reduce) l.textContent = '' })
    if (!reduce) {
      let i = 0
      const typeNext = () => {
        if (i >= lines.length) return
        const l = lines[i++], full = l.dataset.full
        let k = 0
        const step = () => { l.textContent = full.slice(0, ++k); if (k < full.length) setTimeout(step, 12); else setTimeout(typeNext, 50) }
        step()
      }
      setTimeout(typeNext, 300)
    }
  }

  /* ---------- Index tabs + diagram ---------- */
  const ABIL = [
    { key: 'Understanding', q: 'Does AI see what the microscope shows?', img: 'assets/media/spec-folds.jpg',
      caps: [['Reason across fields of biology'], ['Interpret images, figures and tables'], ['Read biological representations such as sequences and cell states'], ['Predict structures and effects in new settings'], ['Rank interactions and compare binding strengths'], ['Produce a design that meets independently verified criteria', 1], ['Predict a measurable outcome']] },
    { key: 'Judgment', q: 'Does a forecast update with new evidence?', img: 'assets/media/spec-network.jpg',
      caps: [['Appraise the strength of evidence'], ['Detect bias and unsupported claims'], ['Choose a worthwhile research question', 1], ['Revise a decision as evidence changes']] },
    { key: 'Discovery', q: 'Can an explanation predict what comes next?', img: 'assets/media/spec-radiolaria.jpg',
      caps: [['Integrate independent evidence across fields', 1], ['Formulate or reframe a research question', 1], ['Explain data and support an inference'], ['Independently confirm a new finding', 1]] },
  ]
  ROOTS.forEach(root => {
  const tabs = $$('.tab', root)
  const dg = $('.diagram', root)
  if (tabs.length && dg) {
    const qEl = $('.dg-q p', dg), meter = $('.dg-q .meter i', dg), mk = $('.dg-q .mk b', dg)
    const capOl = $('.dg-cap ol', dg), capH = $('.dg-cap .h', dg)
    const sv = $('.dg-streams svg', dg)
    const NS = 'http://www.w3.org/2000/svg'
    const mkEl = (tag, at, parent) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (parent) parent.append(e); return e }
    const COLX = [68, 200, 332], CY = 292, R = 58, H = 640
    const cols = ABIL.map((a, i) => {
      const g = mkEl('g', { class: 'col' }, sv)
      mkEl('line', { class: 'guide', x1: COLX[i], x2: COLX[i], y1: 0, y2: H }, g)
      const clip = mkEl('clipPath', { id: `dgc-${i}-${Math.random().toString(36).slice(2, 7)}` }, g); mkEl('circle', { cx: COLX[i], cy: CY, r: R }, clip)
      mkEl('circle', { class: 'node', cx: COLX[i], cy: CY, r: R }, g)
      mkEl('image', { href: a.img, x: COLX[i] - R, y: CY - R, width: R * 2, height: R * 2, preserveAspectRatio: 'xMidYMid slice', 'clip-path': `url(#${clip.id})` }, g)
      mkEl('circle', { class: 'ring', cx: COLX[i], cy: CY, r: R }, g)
      const halo = mkEl('g', { class: 'halo' }, g)
      mkEl('circle', { cx: COLX[i], cy: CY, r: R + 10 }, halo)
      ;[0, 90, 180, 270].forEach(d => mkEl('line', { x1: COLX[i], x2: COLX[i], y1: CY - R - 16, y2: CY - R - 6, transform: `rotate(${d} ${COLX[i]} ${CY})` }, halo))
      const t1 = mkEl('text', { class: 'nm', x: COLX[i], y: CY + R + 36, 'text-anchor': 'middle' }, g); t1.textContent = a.key
      const t2 = mkEl('text', { class: 'ct', x: COLX[i], y: CY + R + 56, 'text-anchor': 'middle' }, g); t2.textContent = `${a.caps.length} capabilities`
      mkEl('path', { class: 'chev', d: `M${COLX[i] - 5} ${H - 22} l5 6 5 -6` }, g)
      const dots = a.caps.map((c, k) => ({ tl: mkEl('line', { class: 'tl', x1: COLX[i], x2: COLX[i], y1: -40, y2: -26 }, g), el: mkEl('circle', { class: 'pd' + (c[1] ? ' need' : ''), cx: COLX[i], cy: -20, r: 5 }, g), off: k / a.caps.length }))
      return { g, halo, dots, y: 0 }
    })
    let last = performance.now()
    const flow = now => {
      const dt = Math.min(64, now - last) / 1000; last = now
      cols.forEach((c, i) => {
        const on = i === active
        c.y = (c.y + dt * (reduce ? 0 : on ? 42 : 16)) % (H + 40)
        c.dots.forEach(d => {
          const y = ((c.y + d.off * (H + 40)) % (H + 40)) - 20
          const inside = y > CY - R - 10 && y < CY + R + 66
          d.el.setAttribute('cy', y.toFixed(1)); d.tl.setAttribute('y1', (y - 26).toFixed(1)); d.tl.setAttribute('y2', (y - 8).toFixed(1))
          d.el.style.opacity = d.tl.style.opacity = inside ? 0 : 1
        })
        if (on && !reduce) c.halo.setAttribute('transform', `rotate(${(now / 60) % 360} ${COLX[i]} ${CY})`)
      })
      requestAnimationFrame(flow)
    }
    const verbs = $$('.dg-hatch .verbs span', dg)
    let active = 0, auto = true, timer = null
    const set = (n, user) => {
      active = n
      if (user) { auto = false; clearTimeout(timer) }
      tabs.forEach((t, i) => { t.setAttribute('aria-selected', i === n); t.tabIndex = i === n ? 0 : -1 })
      const a = ABIL[n]
      const have = a.caps.filter(c => !c[1]).length
      qEl.textContent = a.q
      meter.style.setProperty('--w', (have / a.caps.length * 100) + '%')
      mk.textContent = `${have} of ${a.caps.length}`
      capH.textContent = `${a.key} · ${a.caps.length} capabilities`
      capOl.innerHTML = a.caps.map(c => `<li${c[1] ? ' class="need"' : ''}><span>${c[0]}</span></li>`).join('')
      cols.forEach((c, i) => c.g.classList.toggle('on', i === n))
      verbs.forEach((v, i) => v.classList.toggle('on', i === 1))
      tabs.forEach(t => { const b = $('.bar', t); b.style.transition = 'none'; b.style.width = 0 })
      if (auto && !reduce) {
        const b = $('.bar', tabs[n]); requestAnimationFrame(() => { b.style.transition = 'width 8s linear'; b.style.width = '100%' })
        timer = setTimeout(() => set((active + 1) % ABIL.length), 8000)
      }
    }
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => set(i, true))
      t.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { const n = (i + (e.key === 'ArrowRight' ? 1 : 2)) % 3; set(n, true); tabs[n].focus() } })
    })
    const dio = new IntersectionObserver(es => { if (es[0].isIntersecting) { if (auto) set(active); dio.disconnect() } }, { threshold: .3 })
    dio.observe(dg)
    set(0, false); clearTimeout(timer); auto = true
    requestAnimationFrame(flow)
  }
  })

  /* ---------- Challenges accordion + stars ---------- */
  ROOTS.forEach(root => {
  const acc = $('.acc', root)
  if (acc) {
    const items = $$('.acc-item', acc)
    const svg = $('.stars svg', root)
    const W = 600, H = 640
    const pts = items.map((_, i) => { const a = -Math.PI * .85 + i / (items.length - 1) * Math.PI * 1.25; return { x: W * .52 + Math.cos(a) * W * .36, y: H * .55 + Math.sin(a) * H * .34 } })
    if (svg) {
      svg.setAttribute('viewBox', `0 0 ${W} ${H}`)
      svg.setAttribute('preserveAspectRatio', 'xMidYMid slice')
      svg.innerHTML = `<ellipse class="orbit" cx="${W * .52}" cy="${H * .55}" rx="${W * .36}" ry="${H * .34}"></ellipse>` +
        pts.map((p, i) => `<g class="q" data-i="${i}"><circle class="halo" cx="${p.x}" cy="${p.y}" r="18"></circle><circle class="core" cx="${p.x}" cy="${p.y}" r="6"></circle><text x="${p.x + 26}" y="${p.y + 4}">Q${i + 1}</text></g>`).join('')
    }
    const qs = svg ? $$('.q', svg) : []
    let ptr = null, ang = null, goal = null
    const ANG = items.map((_, i) => -Math.PI * .85 + i / (items.length - 1) * Math.PI * 1.25)
    if (svg) {
      ptr = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); ptr.setAttribute('class', 'ptr'); ptr.setAttribute('r', 5); svg.append(ptr)
      const glide = () => {
        if (goal !== null) {
          ang = ang === null || reduce ? goal : ang + (goal - ang) * .06
          ptr.setAttribute('cx', (W * .52 + Math.cos(ang) * W * .36).toFixed(1)); ptr.setAttribute('cy', (H * .55 + Math.sin(ang) * H * .34).toFixed(1))
          ptr.style.opacity = Math.abs(goal - ang) < .01 ? 0 : 1
        }
        requestAnimationFrame(glide)
      }
      requestAnimationFrame(glide)
    }
    let cur = 0, auto = true, t = null
    const open = (n, user) => {
      cur = n
      if (user) { auto = false; clearTimeout(t); items.forEach(it => it.classList.remove('auto')) }
      items.forEach((it, i) => { it.classList.toggle('open', i === n); $('button', it).setAttribute('aria-expanded', i === n) })
      qs.forEach((q, i) => q.classList.toggle('on', i === n))
      goal = ANG[n]
      if (auto && !reduce) {
        items.forEach(it => it.classList.remove('auto')); void items[n].offsetWidth; items[n].classList.add('auto')
        clearTimeout(t); t = setTimeout(() => open((cur + 1) % items.length), 7000)
      }
    }
    items.forEach((it, i) => $('button', it).addEventListener('click', () => open(i, true)))
    qs.forEach((q, i) => q.addEventListener('click', () => open(i, true)))
    const aio = new IntersectionObserver(es => { if (es[0].isIntersecting) { if (auto) open(cur); aio.disconnect() } }, { threshold: .25 })
    aio.observe(acc)
    open(0, false); clearTimeout(t)
  }
  })

  /* ---------- decision example ---------- */
  const decide = $('.decide')
  if (decide) {
    const cells = $$('.grid12 span', decide)
    const res = $('.result', decide)
    const R = {
      ADAMTS5: ['If you chose ADAMTS5', 'Four of your five choices held up. The association with ADAMTS5 fell short of the threshold in the independent group.'],
      TIMP1: ['If you chose TIMP1', 'All five choices held up. Simply taking the five smallest P values would have selected the same five.'],
    }
    $$('.choice', decide).forEach(b => b.addEventListener('click', () => {
      const pick = b.dataset.pick
      $$('.choice', decide).forEach(x => x.setAttribute('aria-pressed', x === b))
      cells.forEach(c => {
        c.className = c.dataset.k === 'both' ? 'both' : ''
        if (c.dataset.k === 'both') c.classList.add('ok')
        if (c.dataset.k === pick) c.classList.add(pick === 'ADAMTS5' ? 'fail' : 'ok')
        if (c.dataset.k && c.dataset.k !== 'both' && c.dataset.k !== pick) c.classList.add('cand')
      })
      res.classList.remove('empty')
      res.innerHTML = `<h3 class="title-s">${R[pick][0]}</h3><p class="body">${R[pick][1]}</p>`
    }))
  }

  /* ---------- one-document router ---------- */
  if (SPA) {
    const TITLES = { home: 'Scientific Intelligence Institute', index: 'Scientific Intelligence Index', challenges: 'Grand Challenges', about: 'About' }
    const show = first => {
      const k = location.hash.slice(1)
      if (k && !TITLES[k]) return
      const v = k || 'home'
      VIEWS.forEach(x => x.classList.toggle('on', x.dataset.view === v))
      document.body.dataset.page = v
      $$('.nav a', header).forEach(a => { if (a.dataset.k === v) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current') })
      header.classList.remove('open'); mb.setAttribute('aria-expanded', false)
      document.title = v === 'home' ? TITLES.home : TITLES[v] + ' · Scientific Intelligence Institute'
      if (!first) scrollTo(0, 0)
      requestAnimationFrame(onScroll)
    }
    addEventListener('hashchange', () => show(false))
    show(true)
  }

  /* ---------- mission lines type themselves; the caret settles into the blue dot ---------- */
  $$('.type-on').forEach(h => {
    const full = h.textContent.trim()
    const body = full.replace(/\.$/, '')
    h.setAttribute('aria-label', full)
    const typed = document.createElement('span'), rest = document.createElement('span'), caret = document.createElement('i')
    typed.setAttribute('aria-hidden', 'true'); rest.setAttribute('aria-hidden', 'true')
    rest.className = 'rest'; caret.className = 'caret'
    const finish = () => { typed.textContent = body; rest.textContent = ''; caret.classList.add('done') }
    h.textContent = ''; h.append(typed, caret, rest)
    if (reduce) { finish(); return }
    rest.textContent = body
    let started = false
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting || started) return
      started = true; io.disconnect()
      let n = 0
      const step = () => {
        n = Math.min(body.length, n + 2)
        typed.textContent = body.slice(0, n); rest.textContent = body.slice(n)
        if (n < body.length) setTimeout(step, 16 + (body[n - 1] === ',' ? 90 : 0))
        else setTimeout(finish, 260)
      }
      setTimeout(step, 250)
    }), { threshold: .35 })
    io.observe(h)
  })

  /* ---------- Define, Measure, Advance: the dot hops from word to word ---------- */
  $$('.hop-verbs').forEach(row => {
    const words = $$('b', row), dot = $('.hop', row), box = $('span', row)
    if (!words.length || !dot) return
    let i = -1, timer = null
    const at = w => { const a = w.getBoundingClientRect(), b = box.getBoundingClientRect(); return a.left - b.left + a.width / 2 - 5 }
    const go = () => {
      const from = i < 0 ? at(words[0]) - 40 : at(words[i])
      i = (i + 1) % words.length
      const to = at(words[i])
      words.forEach((w, k) => w.classList.toggle('on', k === i))
      if (reduce) { dot.style.transform = `translate(${to}px, 0)`; return }
      dot.animate([
        { transform: `translate(${from}px, 0)` },
        { transform: `translate(${(from + to) / 2}px, -26px)`, offset: .5 },
        { transform: `translate(${to}px, 0)` },
      ], { duration: 520, easing: 'cubic-bezier(.4,0,.2,1)', fill: 'forwards' })
    }
    const io = new IntersectionObserver(es => es.forEach(e => {
      clearInterval(timer)
      if (e.isIntersecting) { go(); if (!reduce) timer = setInterval(go, 1500) }
    }))
    io.observe(row)
    addEventListener('resize', () => { if (i < 0) return; dot.getAnimations().forEach(a => a.cancel()); dot.style.transform = `translate(${at(words[i])}px, 0)` })
  })

  /* ---------- blueprints: one blue dot hops through the steps, lighting each node it reaches ---------- */
  $$('.bp-svg').forEach(svg => {
    const NS = 'http://www.w3.org/2000/svg'
    const paths = $$('path.fl[data-step]', svg)
    if (!paths.length || reduce) return
    const steps = [...new Set(paths.map(p => +p.dataset.step))].sort((a, b) => a - b)
    const lens = paths.map(p => p.getTotalLength())
    const halos = paths.map(() => { const c = document.createElementNS(NS, 'circle'); c.setAttribute('class', 'pk-halo'); c.setAttribute('r', '15'); c.style.opacity = 0; svg.appendChild(c); return c })
    const dots = paths.map(() => { const c = document.createElementNS(NS, 'circle'); c.setAttribute('class', 'pk'); c.setAttribute('r', '7'); c.style.opacity = 0; svg.appendChild(c); return c })
    const first = svg.querySelector('.bx[data-k]:not([data-k=""])')
    const node = k => k && svg.querySelector(`.bx[data-k="${k}"]`)
    const flash = n => { if (!n) return; n.classList.add('hit'); setTimeout(() => n.classList.toggle('hit', false), 1100) }
    const rings = [0, 1, 2, 3].map(() => { const r = document.createElementNS(NS, 'circle'); r.setAttribute('class', 'ripple'); r.setAttribute('r', '22'); r.style.opacity = 0; svg.appendChild(r); return r })
    let ri = 0
    const ring = (x, y) => {
      const r = rings[ri++ % rings.length]
      r.setAttribute('cx', x); r.setAttribute('cy', y)
      r.animate([{ transform: 'scale(.2)', opacity: .9 }, { transform: 'scale(1)', opacity: 0 }], { duration: 900, easing: 'cubic-bezier(.2,.7,.2,1)' })
    }
    const DUR = 900, GAP = 320, LEAD = 700, PAUSE = 1500
    const total = LEAD + steps.length * (DUR + GAP) + PAUSE
    const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2
    let t0 = null, run = false, cyc = -1, hits = new Set()
    const tick = now => {
      if (!run) return
      if (t0 === null) t0 = now
      const c = Math.floor((now - t0) / total), T = (now - t0) % total
      if (c !== cyc) { cyc = c; hits = new Set(); flash(first) }
      paths.forEach((p, i) => {
        const st = LEAD + steps.indexOf(+p.dataset.step) * (DUR + GAP)
        const u = (T - st) / DUR, d = dots[i]
        const hl = halos[i]
        if (u < 0 || u > 1) { d.style.opacity = 0; hl.style.opacity = 0; return }
        const pt = p.getPointAtLength(ease(u) * lens[i])
        d.setAttribute('cx', pt.x); d.setAttribute('cy', pt.y); d.style.opacity = 1; hl.setAttribute('cx', pt.x); hl.setAttribute('cy', pt.y); hl.style.opacity = ''
        if (u > .96 && !hits.has(i)) { hits.add(i); ring(pt.x, pt.y); flash(node(p.dataset.to)) }
      })
      requestAnimationFrame(tick)
    }
    new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting && !run) { run = true; t0 = null; cyc = -1; requestAnimationFrame(tick) }
      else if (!e.isIntersecting) { run = false; dots.concat(halos).forEach(d => { d.style.opacity = 0 }) }
    }), { threshold: .2 }).observe(svg)
  })
})()

;(() => {
  const run = () => {
    const rows = [...document.querySelectorAll('[data-page="about"] .page-band .ov .verbs3 > div')]
    if (rows.length < 2 || matchMedia('(prefers-reduced-motion: reduce)').matches) return
    let i = 0
    setInterval(() => { i = (i + 1) % rows.length; rows.forEach((r, k) => r.classList.toggle('on', k === i)) }, 2200)
  }
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', run) : run()
})()
