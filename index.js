// TrustFlow Messenger Chat – site behaviour
// translations (i18n.js) and demoUI/demoScenarios (demo-data.js) are loaded before this file.

let currentLanguage = 'en';

// --- Theme Switcher ---
const themeToggleBtn = document.getElementById('theme-toggle');

function getTheme() {
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme) return savedTheme;
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

function setTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  document.documentElement.setAttribute('data-bs-theme', theme);
  const metaColorScheme = document.querySelector('meta[name="color-scheme"]');
  if (metaColorScheme) metaColorScheme.content = theme === 'dark' ? 'dark' : 'light';
}

themeToggleBtn.addEventListener('click', () => {
  const newTheme = getTheme() === 'light' ? 'dark' : 'light';
  localStorage.setItem('theme', newTheme);
  setTheme(newTheme);
});

window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
  if (!localStorage.getItem('theme')) setTheme(e.matches ? 'dark' : 'light');
});

// --- Language ---
const SUPPORTED_LANGUAGES = ['en', 'de', 'id'];
const PAGE_LINK = /^(index|registrierung|technik|impressum|datenschutz|nutzungsbedingungen)\.html/;
const langSelect = document.getElementById('lang-select');

function setLanguage(lang) {
  if (!SUPPORTED_LANGUAGES.includes(lang)) lang = 'en';
  currentLanguage = lang;
  localStorage.setItem('language', lang);

  // Keep the language in the URL (?lang=id) so the current address can be shared as-is
  const url = new URL(window.location.href);
  if (url.searchParams.get('lang') !== lang) {
    url.searchParams.set('lang', lang);
    history.replaceState(null, '', url);
  }
  // Internal links carry the language to the other page
  document.querySelectorAll('a[href]').forEach(a => {
    const href = a.getAttribute('href');
    if (!PAGE_LINK.test(href)) return;
    const [path, hash] = href.split('#');
    a.setAttribute('href', `${path.split('?')[0]}?lang=${lang}${hash ? '#' + hash : ''}`);
  });

  langSelect.value = lang;
  const dict = translations[lang] || translations.en;

  document.querySelectorAll('[data-key]').forEach(el => {
    const value = dict[el.getAttribute('data-key')];
    if (value !== undefined) el.innerHTML = value;
  });
  document.querySelectorAll('[data-key-placeholder]').forEach(el => {
    const value = dict[el.getAttribute('data-key-placeholder')];
    if (value !== undefined) el.placeholder = value;
  });

  document.documentElement.lang = lang;
  DemoPlayer.refresh();
}

langSelect.addEventListener('change', () => setLanguage(langSelect.value));

function tr(key) {
  return (translations[currentLanguage] && translations[currentLanguage][key]) || translations.en[key] || '';
}

// --- Use case + channel selectors ---
function switchUseCase(industry) {
  document.querySelectorAll('.email-tab-btn').forEach(tab => {
    const isActive = tab.id === `tab-${industry}`;
    tab.classList.toggle('active', isActive);
    tab.setAttribute('aria-selected', String(isActive));
  });
  DemoPlayer.load({ industry });
}

document.querySelectorAll('.channel-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.channel-btn').forEach(b => {
      const on = b === btn;
      b.classList.toggle('active', on);
      b.setAttribute('aria-pressed', String(on));
    });
    DemoPlayer.load({ channel: btn.dataset.channel });
  });
});

// --- Animated chat demo ---
const DemoPlayer = (() => {
  const CANCELLED = Symbol('cancelled');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  const stage = document.getElementById('email-content');
  if (!stage || typeof demoScenarios === 'undefined') return { load() {}, refresh() {} };

  const mockup = document.getElementById('chat-mockup');
  const thread = document.getElementById('demo-thread');
  const logList = document.getElementById('demo-log');
  const token = document.getElementById('demo-token');
  const trackFill = document.getElementById('demo-track-fill');
  const nodes = Array.from(document.querySelectorAll('.demo-node'));
  const progressBar = document.getElementById('demo-progress-bar');
  const statusEl = document.getElementById('demo-status');
  const replayBtn = document.getElementById('demo-replay');
  const replayLabel = document.getElementById('demo-replay-label');
  const clientBar = document.getElementById('client-bar');
  const inputField = document.getElementById('chat-input-field');
  const sendBtn = document.getElementById('chat-send');

  let runId = 0;
  let industry = 'insurance';
  let channel = 'whatsapp';
  let isVisible = false;
  let hasStarted = false;
  let simClock = 0;     // simulated ms elapsed (only advances while visible)
  let sentAt = 0;       // simClock when the first customer message was sent
  let processingMs = 0; // accumulated AI processing time (customer message → reply delivered)
  let subtitleEl = null;
  let lastCustomer = null;  // last customer bubble (ticks + pending transcript)
  let lastBusiness = null;  // last business bubble (reply buttons)

  // Waits only count down while the demo is on screen and the tab is visible
  async function wait(ms, id) {
    let left = ms;
    while (left > 0) {
      const step = Math.min(left, 40);
      await new Promise(r => setTimeout(r, step));
      if (id !== runId) throw CANCELLED;
      if (isVisible && !document.hidden) {
        left -= step;
        simClock += step;
      }
    }
  }

  const ui = () => demoUI[currentLanguage];
  const scenario = () => demoScenarios[currentLanguage][industry];

  const el = (tag, cls, text) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const icon = (cls) => {
    const i = el('i', `bi ${cls}`);
    i.setAttribute('aria-hidden', 'true');
    return i;
  };

  function scrollThread() {
    thread.scrollTop = thread.scrollHeight;
  }

  function formatClock(minutes) {
    const h = Math.floor(minutes / 60) % 24;
    const m = minutes % 60;
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}`;
  }

  function setPipeline(node) {
    const pos = Math.max(0, node);
    token.style.setProperty('--pos', pos);
    trackFill.style.setProperty('--pos', pos);
    nodes.forEach((n, i) => {
      n.classList.toggle('done', i < pos || (pos === 4 && i === 4));
      n.classList.toggle('active', i === pos && pos !== 4);
    });
  }

  function setStatus(text) {
    statusEl.textContent = text;
  }

  function appendLog(text) {
    const li = document.createElement('li');
    const seconds = ((simClock - sentAt) / 1000).toFixed(1);
    li.append(el('span', 'demo-log-time', `T+${seconds}s`), document.createTextNode(` ${text}`));
    logList.appendChild(li);
    logList.scrollTop = logList.scrollHeight;
  }

  function initials(name) {
    return name.replace(/^(Dr\.|dr\.|Praxis|Praktik|Layanan)\s+/, '')
      .split(/\s+/).filter(Boolean).slice(0, 2).map(w => w[0].toUpperCase()).join('');
  }

  // --- Chat header (business name, checkmark, status line) ---
  function renderClientBar() {
    const sc = scenario();
    clientBar.innerHTML = '';
    clientBar.setAttribute('aria-hidden', 'true');
    const title = el('span', 'chat-title');
    const name = el('strong', null, sc.business);
    const check = icon('bi-patch-check-fill verified-check');
    check.setAttribute('aria-label', ui().verified);
    check.removeAttribute('aria-hidden');
    name.append(' ', check);
    subtitleEl = el('small', 'chat-subtitle', ui().subtitle[channel]);
    title.append(name, subtitleEl);
    const actions = el('span', 'chat-actions');
    actions.append(...(channel === 'whatsapp'
      ? [icon('bi-camera-video'), icon('bi-telephone'), icon('bi-three-dots-vertical')]
      : [icon('bi-search'), icon('bi-three-dots-vertical')]));
    clientBar.append(el('span', 'chat-back'), el('span', 'chat-avatar', initials(sc.business)), title, actions);
    clientBar.querySelector('.chat-back').append(icon('bi-arrow-left'));
  }

  function setSubtitle(text, typing = false) {
    if (!subtitleEl) return;
    subtitleEl.textContent = text;
    subtitleEl.classList.toggle('is-typing', typing);
  }

  function setInput(text = '', mode = 'idle') {
    inputField.textContent = text || ui().placeholder;
    inputField.classList.toggle('is-empty', !text);
    inputField.classList.toggle('is-recording', mode === 'recording');
    sendBtn.innerHTML = '';
    sendBtn.append(icon(mode === 'typing' ? 'bi-send-fill' : 'bi-mic-fill'));
    sendBtn.classList.toggle('is-recording', mode === 'recording');
  }

  // --- Messages ---
  function bubble(dir, time) {
    const wrap = el('div', `chat-msg ${dir === 'cust' ? 'from-cust' : 'from-biz'}`);
    const b = el('div', 'chat-bubble');
    const body = el('div', 'chat-body');
    const meta = el('span', 'chat-meta');
    meta.append(el('span', 'chat-time', time));
    let ticks = null;
    if (dir === 'cust') {
      ticks = icon('bi-check2-all chat-ticks');
      meta.append(ticks);
    }
    b.append(body, meta);
    wrap.append(b);
    thread.appendChild(wrap);
    scrollThread();
    return { wrap, bubble: b, body, ticks };
  }

  function addPhotos(body, names) {
    const grid = el('div', `chat-photos${names.length > 1 ? ' is-grid' : ''}`);
    names.forEach(name => {
      const p = el('div', 'chat-photo');
      p.append(icon(/meter|zaehler|meteran/i.test(name) ? 'bi-speedometer2' : 'bi-image'), el('span', null, name));
      grid.append(p);
    });
    body.append(grid);
  }

  function addVoice(body, voice) {
    const v = el('div', 'chat-voice');
    const wave = el('span', 'chat-wave');
    [6, 12, 18, 9, 22, 14, 8, 17, 11, 20, 7, 13, 16, 9, 12, 6].forEach(h => {
      const bar = el('span');
      bar.style.height = `${h}px`;
      wave.append(bar);
    });
    v.append(el('span', 'chat-play'), wave, el('span', 'chat-dur', voice.duration));
    v.querySelector('.chat-play').append(icon('bi-play-fill'));
    body.append(v);
  }

  function addTranscript(body, text) {
    const t = el('div', 'chat-transcript');
    t.append(icon('bi-text-left'), el('span', null, ` ${ui().transcript}: “${text}”`));
    body.append(t);
  }

  function addText(body, text) {
    if (text) body.append(el('div', 'chat-text', text));
  }

  function addDoc(body, name) {
    const d = el('div', 'chat-doc');
    const info = el('span', 'chat-doc-info');
    info.append(el('strong', null, name), el('small', null, 'PDF · 48 kB'));
    d.append(icon('bi-file-earmark-pdf-fill'), info);
    body.prepend(d);
  }

  function addButtons(wrap, labels) {
    const row = el('div', 'chat-buttons');
    labels.forEach(label => {
      const b = el('span', 'chat-button', label);
      row.append(b);
    });
    wrap.append(row);
  }

  function markTapped(label) {
    if (!lastBusiness) return;
    lastBusiness.querySelectorAll('.chat-button').forEach(b => {
      b.classList.toggle('is-tapped', b.textContent === label);
      b.classList.toggle('is-dim', b.textContent !== label);
    });
  }

  function createEvent(data) {
    const ev = el('div', 'demo-event chat-event is-pending');
    ev.append(icon(data.icon), el('span', null, data.pending));
    thread.appendChild(ev);
    scrollThread();
    return ev;
  }

  function completeEvent(ev, data) {
    ev.classList.remove('is-pending');
    ev.querySelector('span').textContent = data.text;
    ev.append(icon('bi-check-circle-fill'));
  }

  function setTicks(ticks, state) {
    if (!ticks) return;
    ticks.className = `bi ${state === 'sent' ? 'bi-check2' : 'bi-check2-all'} chat-ticks${state === 'read' ? ' is-read' : ''}`;
  }

  function customerMessage(data, time) {
    const m = bubble('cust', time);
    if (data.photos) addPhotos(m.body, data.photos);
    if (data.voice) addVoice(m.body, data.voice);
    addText(m.body, data.text);
    lastCustomer = { ...m, transcript: data.voice ? data.voice.transcript : null };
    return m;
  }

  function businessMessage(data, time) {
    const m = bubble('biz', time);
    addText(m.body, data.text);
    if (data.doc) addDoc(m.body, data.doc);
    if (data.buttons) addButtons(m.wrap, data.buttons);
    lastBusiness = m.wrap;
    return m;
  }

  function addDatePill() {
    thread.append(el('div', 'chat-date', ui().today));
  }

  function reset() {
    thread.innerHTML = '';
    logList.innerHTML = '';
    simClock = 0;
    sentAt = 0;
    processingMs = 0;
    lastCustomer = null;
    lastBusiness = null;
    setPipeline(0);
    nodes.forEach(n => n.classList.remove('active', 'done'));
    progressBar.style.width = '0%';
    stage.classList.remove('is-finished');
    nodes.forEach((n, i) => { n.querySelector('.demo-node-label').textContent = ui().nodes[i]; });
    replayLabel.textContent = ui().replay;
    renderClientBar();
    setInput();
    addDatePill();
    setStatus('');
  }

  function finish() {
    const seconds = (processingMs / 1000).toFixed(1);
    const badge = el('div', 'demo-resolved');
    badge.append(icon('bi-check-circle-fill'), document.createTextNode(ui().resolved(seconds)));
    thread.appendChild(badge);
    scrollThread();
    setStatus(ui().resolved(seconds));
    progressBar.style.width = '100%';
    stage.classList.add('is-finished');
  }

  // Whole conversation at once (reduced motion)
  function renderInstant() {
    reset();
    const sc = scenario();
    let minutes = 9 * 60 + 41;
    sc.steps.forEach(([type, a, b]) => {
      const time = formatClock(minutes);
      if (type === 'in') {
        const m = customerMessage(a, time);
        setTicks(m.ticks, 'read');
        if (lastCustomer.transcript) addTranscript(m.body, lastCustomer.transcript);
      } else if (type === 'tap') {
        markTapped(a);
        setTicks(customerMessage({ text: a }, time).ticks, 'read');
      } else if (type === 'out') {
        businessMessage(a, time);
        minutes += 1;
      } else if (type === 'event') {
        if (a.tap) markTapped(a.tap);
        completeEvent(createEvent(a), a);
      } else {
        b.forEach(line => logList.append(el('li', null, line)));
      }
    });
    setPipeline(4);
    nodes.forEach(n => n.classList.add('done'));
    processingMs = 3800;
    finish();
  }

  async function sendCustomer(data, time, id, sc) {
    setStatus(data.tap ? ui().status.tap : ui().status.in);
    setPipeline(0);
    nodes.forEach(n => n.classList.remove('done'));
    nodes[0].classList.add('active');

    if (data.tap) {
      await wait(500, id);
      markTapped(data.tap);
      await wait(550, id);
    } else if (data.voice) {
      await wait(300, id);
      setInput(`${ui().recording} 0:01`, 'recording');
      for (let s = 1; s <= 3; s++) {
        inputField.textContent = `${ui().recording} 0:0${s * 3}`;
        await wait(550, id);
      }
      setInput();
    } else {
      await wait(300, id);
      if (data.photos) {
        setInput(`📎 ${data.photos.length} × ${ui().photo}`, 'typing');
        await wait(600, id);
      }
      const text = data.text || '';
      const prefix = data.photos ? `📎 ${data.photos.length} × ${ui().photo} · ` : '';
      for (let i = 1; i <= text.length; i += 2) {
        setInput(prefix + text.slice(0, i), 'typing');
        const ch = text[i - 1];
        await wait(ch === '.' || ch === ',' || ch === '?' ? 70 : 22, id);
      }
      setInput(prefix + text, 'typing');
      await wait(300, id);
      setInput();
    }

    const m = customerMessage(data.tap ? { text: data.tap } : data, time);
    m.wrap.classList.add('just-sent');
    setTicks(m.ticks, 'sent');
    if (!sentAt) sentAt = simClock;
    appendLog(ui().inbound(channel, sc));
    await wait(350, id);
    setTicks(m.ticks, 'delivered');
    await wait(250, id);
    return simClock;
  }

  async function run(id) {
    reset();
    const sc = scenario();
    const total = sc.steps.length;
    let minutes = 9 * 60 + 41;
    let segmentStart = 0;

    for (let i = 0; i < total; i++) {
      const [type, a, b] = sc.steps[i];
      const time = formatClock(minutes);

      if (type === 'in') {
        segmentStart = await sendCustomer(a, time, id, sc);
      } else if (type === 'tap') {
        segmentStart = await sendCustomer({ tap: a }, time, id, sc);
      } else if (type === 'stage') {
        setStatus(ui().status.stage[a]);
        setPipeline(a);
        if (a === 1 && lastCustomer) {
          setTicks(lastCustomer.ticks, 'read');
          if (lastCustomer.transcript) {
            await wait(350, id);
            addTranscript(lastCustomer.body, lastCustomer.transcript);
            lastCustomer.transcript = null;
            scrollThread();
          }
        }
        await wait(500, id);
        for (const line of b) {
          appendLog(line);
          await wait(480, id);
        }
        if (a === 4) {
          processingMs += simClock - segmentStart;
          minutes += 1;
          await wait(800, id);
        }
      } else if (type === 'event') {
        setStatus(a.pending);
        if (a.tap) {
          await wait(500, id);
          markTapped(a.tap);
          await wait(450, id);
        }
        const ev = createEvent(a);
        await wait(2000, id);
        completeEvent(ev, a);
        setStatus(a.text);
        segmentStart = simClock;
        await wait(600, id);
      } else if (type === 'out') {
        setStatus(ui().status.out);
        setSubtitle(ui().typing, true);
        const typing = el('div', 'chat-msg from-biz chat-typing-row');
        const dots = el('div', 'chat-bubble chat-typing');
        dots.append(el('span'), el('span'), el('span'));
        typing.append(dots);
        thread.appendChild(typing);
        scrollThread();
        await wait(Math.min(2200, 700 + a.text.length * 6), id);
        typing.remove();
        setSubtitle(ui().subtitle[channel]);
        const m = businessMessage(a, time);
        m.wrap.classList.add('just-sent');
        scrollThread();
        await wait(400, id);
      }

      progressBar.style.width = `${Math.round(((i + 1) / total) * 100)}%`;
    }
    finish();
  }

  function start() {
    const id = ++runId;
    hasStarted = true;
    if (reducedMotion.matches) {
      renderInstant();
      return;
    }
    run(id).catch(err => { if (err !== CANCELLED) console.error(err); });
  }

  function load(opts = {}) {
    if (opts.industry) industry = opts.industry;
    if (opts.channel) {
      channel = opts.channel;
      mockup.classList.toggle('view-whatsapp', channel === 'whatsapp');
      mockup.classList.toggle('view-telegram', channel === 'telegram');
    }
    runId++; // cancel a running animation
    if (hasStarted || isVisible) start();
    else reset();
  }

  // Start when the demo first scrolls into view; pause while off-screen
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      isVisible = entry.isIntersecting;
      if (isVisible && !hasStarted) start();
    });
  }, { threshold: 0.35 });
  observer.observe(stage);

  replayBtn.addEventListener('click', start);

  return { load, refresh: () => load() };
})();

// --- Contact forms: open the visitor's mail program (no data is sent to a server) ---
// Address is assembled at runtime so it doesn't sit as plain text in the HTML
const CONTACT_EMAIL = ['patrick.van.issem', 'proton.me'].join('@');

const MAIL_FORMS = {
  demo: { subject: 'mail-subject-demo', intro: 'mail-intro-demo', fields: ['demo-name', 'demo-email', 'demo-company', 'demo-industry', 'demo-channel', 'demo-date', 'demo-time'] },
  contact: { subject: 'mail-subject-sales', intro: 'mail-intro-sales', fields: ['contact-name', 'contact-email', 'contact-volume', 'contact-message'] }
};

function mailtoUrl(subject, body) {
  const params = [`subject=${encodeURIComponent(subject)}`];
  if (body) params.push(`body=${encodeURIComponent(body)}`);
  return `mailto:${CONTACT_EMAIL}?${params.join('&')}`;
}

function fieldValue(field) {
  if (!field || !field.value.trim()) return '';
  if (field.tagName === 'SELECT') return field.selectedOptions[0] ? field.selectedOptions[0].textContent.trim() : '';
  if (field.type === 'date') {
    const [y, m, d] = field.value.split('-').map(Number);
    return new Date(y, m - 1, d).toLocaleDateString({ en: 'en-US', de: 'de-DE', id: 'id-ID' }[currentLanguage]);
  }
  return field.value.trim();
}

function showMailSent(formType) {
  const form = document.getElementById(`${formType}-form`);
  const successMessage = document.getElementById(`${formType}-success`);
  if (!form || !successMessage) return;
  const fallback = successMessage.querySelector('.mail-fallback');
  if (fallback) {
    fallback.textContent = CONTACT_EMAIL;
    fallback.href = `mailto:${CONTACT_EMAIL}`;
  }
  form.classList.add('d-none');
  successMessage.classList.remove('d-none');
}

function handleFormSubmit(event, formType) {
  event.preventDefault();
  const cfg = MAIL_FORMS[formType];
  if (!cfg) return;

  const lines = [];
  let message = '';
  let name = '';
  cfg.fields.forEach(id => {
    const field = document.getElementById(id);
    const value = fieldValue(field);
    if (!value) return;
    if (field.tagName === 'TEXTAREA') { message = value; return; }
    if (id.endsWith('-name')) name = value;
    const label = document.querySelector(`label[for="${id}"]`);
    lines.push(`${label ? label.textContent.trim() : id}: ${value}`);
  });

  const parts = [tr(cfg.intro)];
  if (lines.length) parts.push(lines.join('\n'));
  if (message) parts.push(message);
  parts.push(`${tr('mail-closing')}${name ? '\n' + name : ''}`);

  window.location.href = mailtoUrl(tr(cfg.subject), parts.join('\n\n'));
  showMailSent(formType);
}

// "Write an email without the form": only recipient + subject
function openPlainMail(formType) {
  const cfg = MAIL_FORMS[formType];
  if (!cfg) return;
  window.location.href = mailtoUrl(tr(cfg.subject), '');
  showMailSent(formType);
}

function resetModalState(modalId) {
  const modal = document.getElementById(modalId);
  if (!modal) return;
  const form = modal.querySelector('form');
  const successMsg = modal.querySelector('div[id$="-success"]');
  if (form && successMsg) {
    form.reset();
    form.classList.remove('d-none');
    successMsg.classList.add('d-none');
  }
  modal.close();
}

// --- Close dialogs on backdrop click (browsers without closedby support) ---
if (!('closedBy' in HTMLDialogElement.prototype)) {
  document.querySelectorAll('dialog').forEach(dialog => {
    dialog.addEventListener('click', (event) => {
      if (event.target !== dialog) return;
      const rect = dialog.getBoundingClientRect();
      const inside = event.clientX >= rect.left && event.clientX <= rect.right &&
        event.clientY >= rect.top && event.clientY <= rect.bottom;
      if (!inside) dialog.close();
    });
  });
}

// --- Init ---
document.addEventListener('DOMContentLoaded', () => {
  // Priority: ?lang= in the link > last choice on this device > English
  const urlLang = (new URLSearchParams(window.location.search).get('lang') || '').toLowerCase();
  const savedLang = (SUPPORTED_LANGUAGES.includes(urlLang) ? urlLang : null) || localStorage.getItem('language') || 'en';
  setLanguage(savedLang);
  setTheme(getTheme());
});
