"""Home page (index.html)."""
from build import tx, sp, reg, page, section_head, btn_book_demo, btn_contact_sales, PRODUCT

HERO_SVG = '''<svg class="hero-art-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 450" aria-hidden="true" focusable="false">
              <style>
                .ha-ln { stroke: var(--border-color, #121212); stroke-width: 4; stroke-linejoin: round; stroke-linecap: round; }
                .ha-ln3 { stroke: var(--border-color, #121212); stroke-width: 3; stroke-linejoin: round; stroke-linecap: round; }
                .ha-sh { fill: var(--shadow-color, #121212); }
                .ha-pp { fill: var(--bg-surface, #FFFFFF); }
                .ha-bg { fill: var(--bg-surface-hover, #F3F1ED); }
                .ha-or { fill: var(--primary-color, #FF5722); }
                .ha-bl { fill: var(--secondary-color, #2563EB); }
                .ha-gr { fill: var(--success-color, #10B981); }
                .ha-bar { fill: var(--border-color, #121212); opacity: 0.18; }
                .ha-dbar { fill: #121212; opacity: 0.28; }
                .ha-ink { fill: var(--border-color, #121212); }
                .ha-wh { stroke: #FFFFFF; stroke-width: 5; fill: none; stroke-linecap: round; stroke-linejoin: round; }
                .ha-dk { stroke: #121212; stroke-width: 5; fill: none; stroke-linecap: round; stroke-linejoin: round; }
                .ha-txt { font-family: 'Space Grotesk', system-ui, sans-serif; font-weight: 700; fill: #121212; }
              </style>

              <!-- soft backdrop -->
              <circle cx="290" cy="235" r="205" class="ha-bg"/>

              <!-- phone -->
              <rect x="160" y="38" width="232" height="396" rx="36" class="ha-sh"/>
              <rect x="150" y="28" width="232" height="396" rx="36" class="ha-pp ha-ln"/>
              <rect x="236" y="42" width="60" height="9" rx="4.5" class="ha-ink"/>

              <!-- chat header -->
              <rect x="166" y="62" width="200" height="48" rx="12" class="ha-or ha-ln3"/>
              <circle cx="191" cy="86" r="13" fill="#FFFFFF" class="ha-ln3"/>
              <rect x="212" y="76" width="78" height="9" rx="4.5" fill="#FFFFFF"/>
              <rect x="212" y="91" width="48" height="7" rx="3.5" fill="#FFFFFF" opacity="0.75"/>
              <circle cx="304" cy="80" r="9" class="ha-bl" stroke="#FFFFFF" stroke-width="2"/>
              <path d="M299.5 80 L303 83.5 L309 77" stroke="#FFFFFF" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>

              <!-- business bubble -->
              <path d="M184 124 H306 Q318 124 318 136 V162 Q318 174 306 174 H184 Q172 174 172 162 V136 Q172 124 184 124 Z" class="ha-pp ha-ln3"/>
              <rect x="186" y="138" width="104" height="8" rx="4" class="ha-bar"/>
              <rect x="186" y="153" width="72" height="8" rx="4" class="ha-bar"/>

              <!-- customer bubble -->
              <path d="M240 188 H346 Q358 188 358 200 V214 Q358 226 346 226 H240 Q228 226 228 214 V200 Q228 188 240 188 Z" class="ha-gr ha-ln3"/>
              <rect x="242" y="203" width="84" height="8" rx="4" class="ha-dbar"/>

              <!-- business bubble with buttons -->
              <path d="M184 240 H316 Q328 240 328 252 V270 Q328 282 316 282 H184 Q172 282 172 270 V252 Q172 240 184 240 Z" class="ha-pp ha-ln3"/>
              <rect x="186" y="256" width="96" height="8" rx="4" class="ha-bar"/>
              <rect x="172" y="290" width="156" height="26" rx="13" class="ha-pp ha-ln3"/>
              <rect x="214" y="299" width="72" height="8" rx="4" class="ha-bar"/>
              <rect x="172" y="322" width="156" height="26" rx="13" class="ha-or ha-ln3"/>
              <path d="M226 335 L233 342 L246 328" class="ha-wh" style="stroke-width:4"/>
              <rect x="254" y="331" width="40" height="8" rx="4" fill="#FFFFFF"/>

              <!-- input bar -->
              <rect x="166" y="372" width="156" height="32" rx="16" class="ha-bg ha-ln3"/>
              <rect x="182" y="384" width="70" height="8" rx="4" class="ha-bar"/>
              <circle cx="346" cy="388" r="17" class="ha-or ha-ln3"/>
              <path d="M339 388 H352 M346 381 L353 388 L346 395" class="ha-wh" style="stroke-width:3.5"/>

              <!-- voice message bubble (outside the phone) -->
              <rect x="388" y="168" width="148" height="58" rx="22" class="ha-sh" transform="translate(6 6)"/>
              <path d="M410 168 H514 Q536 168 536 190 V204 Q536 226 514 226 H420 L398 244 L404 222 Q388 216 388 198 V190 Q388 168 410 168 Z" class="ha-gr ha-ln"/>
              <circle cx="418" cy="197" r="13" fill="#FFFFFF" class="ha-ln3"/>
              <path d="M414 190 L424 197 L414 204 Z" fill="#121212"/>
              <rect x="440" y="191" width="5" height="12" rx="2.5" fill="#121212"/>
              <rect x="450" y="185" width="5" height="24" rx="2.5" fill="#121212"/>
              <rect x="460" y="189" width="5" height="16" rx="2.5" fill="#121212"/>
              <rect x="470" y="182" width="5" height="30" rx="2.5" fill="#121212"/>
              <rect x="480" y="189" width="5" height="16" rx="2.5" fill="#121212"/>
              <rect x="490" y="192" width="5" height="10" rx="2.5" fill="#121212"/>
              <rect x="500" y="187" width="5" height="20" rx="2.5" fill="#121212"/>
              <rect x="510" y="192" width="5" height="10" rx="2.5" fill="#121212"/>

              <!-- verified badge -->
              <circle cx="430" cy="96" r="34" class="ha-sh" transform="translate(5 5)"/>
              <circle cx="430" cy="96" r="34" class="ha-bl ha-ln"/>
              <path d="M415 96 L426 107 L446 86" class="ha-wh" style="stroke-width:7"/>

              <!-- speed badge -->
              <circle cx="452" cy="330" r="42" class="ha-sh" transform="translate(5 5)"/>
              <circle cx="452" cy="330" r="42" class="ha-or ha-ln"/>
              <text x="452" y="339" text-anchor="middle" class="ha-txt" font-size="26">24/7</text>

              <!-- AI spark bubble (left) -->
              <rect x="38" y="210" width="96" height="78" rx="22" class="ha-sh" transform="translate(6 6)"/>
              <path d="M60 210 H112 Q134 210 134 232 V266 Q134 288 112 288 H74 L52 306 L56 284 Q38 278 38 262 V232 Q38 210 60 210 Z" class="ha-pp ha-ln"/>
              <path d="M86 226 Q89 243 104 248 Q89 253 86 270 Q83 253 68 248 Q83 243 86 226 Z" class="ha-or ha-ln3"/>

              <!-- sparkles -->
              <path d="M84 104 Q88 120 104 124 Q88 128 84 144 Q80 128 64 124 Q80 120 84 104 Z" class="ha-or ha-ln" style="stroke-width:3"/>
              <path d="M520 262 Q523 273 534 276 Q523 279 520 290 Q517 279 506 276 Q517 273 520 262 Z" class="ha-bl"/>
              <path d="M110 380 Q112 388 120 390 Q112 392 110 400 Q108 392 100 390 Q108 388 110 380 Z" class="ha-ink"/>
              <circle cx="132" cy="60" r="6" class="ha-ink"/>
              <circle cx="494" cy="420" r="5" class="ha-or"/>
            </svg>'''


def card(icon, key, title, desc, cls='col-md-6 col-lg-3'):
    return f'''<div class="{cls}">
          <div class="neo-card problem-card h-100">
            <div class="problem-icon-wrapper" aria-hidden="true"><i class="bi {icon}"></i></div>
            {tx('h3', f'{key}-title', *title, 'fw-extrabold h5 text-main')}
            {tx('p', f'{key}-desc', *desc, 'text-muted small mb-0')}
          </div>
        </div>'''


def feature(icon, key, title, desc):
    return f'''<div class="col-md-6 col-lg-4">
          <div class="neo-card feature-card h-100">
            <div class="feature-icon" aria-hidden="true"><i class="bi {icon}"></i></div>
            {tx('h3', f'{key}-title', *title, 'fw-extrabold h5 text-main font-display')}
            {tx('p', f'{key}-desc', *desc, 'text-muted small mb-0')}
          </div>
        </div>'''


def flow_step(n, key, title, desc):
    return f'''<div class="flow-step">
              <div class="flow-badge">{n}</div>
              <div>
                {tx('h3', f'{key}-title', *title, 'h5 fw-extrabold text-main mb-1 font-display')}
                {tx('p', f'{key}-desc', *desc, 'text-muted mb-0 small')}
              </div>
            </div>'''


def li(key, en, de, id_):
    return tx('li', key, en, de, id_)


def story_step(icon, key, en, de, id_):
    return f'<li><span class="story-icon" aria-hidden="true"><i class="bi {icon}"></i></span>{sp(key, en, de, id_)}</li>'


def sec_card(icon, key, title, desc):
    return f'''<div class="col-sm-6">
              <div class="security-card">
                <i class="bi {icon} security-icon" aria-hidden="true"></i>
                {tx('h3', f'{key}-title', *title, 'h5 fw-extrabold text-main font-display')}
                {tx('p', f'{key}-desc', *desc, 'text-muted small mb-0')}
              </div>
            </div>'''


def timeline(n, key, title, desc):
    return f'''<div class="timeline-item">
          <div class="timeline-node" aria-hidden="true">{n}</div>
          <div>
            {tx('h3', f'{key}-title', *title, 'h5 fw-extrabold text-main mb-2 font-display')}
            {tx('p', f'{key}-desc', *desc, 'text-muted small mb-0')}
          </div>
        </div>'''


def tab(industry, key, en, de, id_, active=False):
    reg(key, en, de, id_)
    return (f'<button type="button" class="email-tab-btn{" active" if active else ""}" id="tab-{industry}" role="tab" '
            f'aria-selected="{"true" if active else "false"}" aria-controls="email-content" '
            f'onclick="switchUseCase(\'{industry}\')" data-key="{key}">{en}</button>')


def build():
    body = f'''
  <!-- --- Hero --- -->
  <header class="hero-section">
    <div class="container">
      <div class="row align-items-center g-5">
        <div class="col-lg-6 text-center text-lg-start">
          <div class="neo-badge mb-3"><i class="bi bi-chat-dots me-1" aria-hidden="true"></i> {sp('hero-badge', 'AI agent for WhatsApp &amp; Telegram', 'KI-Agent für WhatsApp &amp; Telegram', 'Agen AI untuk WhatsApp &amp; Telegram')}</div>
          {tx('h1', 'hero-title',
              'Customer service in the chat app your customers already use',
              'Kundenservice in der Chat-App, die Ihre Kunden ohnehin nutzen',
              'Layanan pelanggan di aplikasi chat yang sudah dipakai pelanggan Anda',
              'display-4 fw-extrabold mb-3')}
          {tx('p', 'hero-subtitle',
              'Your customers chat on WhatsApp and Telegram every day. TrustFlow Messenger Chat turns these chats into a complete service channel: the AI agent answers questions, verifies identities and reads and writes data in your systems – no portal, no extra app, no password.',
              'Ihre Kunden schreiben jeden Tag auf WhatsApp und Telegram. TrustFlow Messenger Chat macht daraus einen vollwertigen Servicekanal: Der KI-Agent beantwortet Fragen, prüft die Identität und liest und schreibt Daten in Ihren Systemen – ohne Portal, ohne zusätzliche App, ohne Passwort.',
              'Pelanggan Anda chatting di WhatsApp dan Telegram setiap hari. TrustFlow Messenger Chat mengubah chat tersebut menjadi saluran layanan yang lengkap: agen AI menjawab pertanyaan, memverifikasi identitas, serta membaca dan memperbarui data di sistem Anda – tanpa portal, tanpa aplikasi tambahan, tanpa kata sandi.',
              'lead text-muted mb-4 fs-5')}
          <div class="d-flex flex-column flex-sm-row justify-content-center justify-content-lg-start gap-3">
            <button type="button" class="btn btn-primary-custom px-4 py-3 fs-6" onclick="document.getElementById('bookDemoModal').showModal()"><i class="bi bi-calendar-event me-2" aria-hidden="true"></i>{sp('hero-cta-primary', 'Book a Demo', 'Demo buchen', 'Jadwalkan Demo')}</button>
            <a class="btn btn-secondary-custom px-4 py-3 fs-6" href="#usecases"><i class="bi bi-play-circle me-2" aria-hidden="true"></i>{sp('hero-cta-secondary', 'Watch the live demo', 'Live-Demo ansehen', 'Lihat demo langsung')}</a>
          </div>

          <div class="row mt-5 pt-4 border-top border-dark border-opacity-10 text-start justify-content-center justify-content-lg-start">
            <div class="col-6 col-sm-4 mb-3 mb-sm-0">
              {tx('p', 'hero-stat-val-1', 'No login', 'Kein Login', 'Tanpa login', 'h4 fw-extrabold text-main mb-1 font-display')}
              {tx('p', 'hero-stat-1', 'No portal, no password', 'Kein Portal, kein Passwort', 'Tanpa portal, tanpa kata sandi', 'small text-muted mb-0')}
            </div>
            <div class="col-6 col-sm-4">
              {tx('p', 'hero-stat-val-2', 'No new app', 'Keine neue App', 'Tanpa aplikasi baru', 'h4 fw-extrabold text-main mb-1 font-display')}
              {tx('p', 'hero-stat-2', 'Works right in WhatsApp and Telegram', 'Läuft direkt in WhatsApp und Telegram', 'Langsung di WhatsApp dan Telegram', 'small text-muted mb-0')}
            </div>
            <div class="col-6 col-sm-4">
              <p class="h4 fw-extrabold text-main mb-1 font-display">24/7</p>
              {tx('p', 'hero-stat-3', 'Replies in seconds, around the clock', 'Antwort in Sekunden, rund um die Uhr', 'Balasan dalam hitungan detik, kapan saja', 'small text-muted mb-0')}
            </div>
          </div>
        </div>
        <div class="col-lg-6 d-flex align-items-center justify-content-center">
          <div class="hero-art">
            {tx('p', 'hero-v-label',
                'Illustration: a chat on a smartphone with a verified business account, a voice message and reply buttons.',
                'Illustration: ein Chat auf dem Smartphone mit verifiziertem Unternehmenskonto, Sprachnachricht und Antwort-Buttons.',
                'Ilustrasi: chat di ponsel dengan akun bisnis terverifikasi, pesan suara, dan tombol balasan.',
                'visually-hidden')}
            {HERO_SVG}
          </div>
        </div>
      </div>
    </div>
  </header>

  <!-- --- Problem --- -->
  <section id="problem" class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      {section_head('prob',
          ('Service friction', 'Hürden im Kundenservice', 'Hambatan layanan'),
          ('The cost of forcing portal sign-ins', 'Was Portal-Zwang wirklich kostet', 'Mahalnya memaksa pelanggan masuk ke portal'),
          ('Complex customer apps and service portals lead to abandoned requests, frustrated customers and overloaded hotlines.',
           'Komplizierte Kunden-Apps und Serviceportale führen zu abgebrochenen Vorgängen, verärgerten Kunden und überlasteten Servicehotlines.',
           'Aplikasi dan portal layanan yang rumit membuat pelanggan menyerah di tengah jalan, kecewa, dan akhirnya membebani call center Anda.'),
          badge_cls='text-danger')}
      <div class="row g-4">
        {card('bi-shield-slash', 'prob-card-1',
              ('Forgotten logins', 'Vergessene Zugangsdaten', 'Lupa kata sandi'),
              ('Customers reset usernames and passwords just to look up a bill amount or their contract details.',
               'Kunden müssen Benutzername und Passwort zurücksetzen, nur um einen Rechnungsbetrag oder ihre Vertragsdaten nachzusehen.',
               'Pelanggan harus mengatur ulang nama pengguna dan kata sandi hanya untuk melihat tagihan atau detail kontrak.'))}
        {card('bi-box-arrow-in-down', 'prob-card-2',
              ('App store barriers', 'Hürde App Store', 'Hambatan app store'),
              ("Many customers won't download a dedicated app from their utility or insurer just for a simple service question.",
               'Viele Kunden laden für eine einfache Serviceanfrage keine eigene App ihres Versorgers oder ihrer Versicherung herunter.',
               'Banyak pelanggan enggan mengunduh aplikasi khusus dari penyedia listrik atau asuransi hanya untuk pertanyaan sederhana.'))}
        {card('bi-signpost-split', 'prob-card-3',
              ('Buried menus', 'Versteckte Menüs', 'Menu yang tersembunyi'),
              ('Documents and billing histories are hidden behind nested menus, tabs and dashboards.',
               'Dokumente und Rechnungsverläufe sind hinter verschachtelten Menüs, Reitern und Übersichtsseiten versteckt.',
               'Dokumen dan riwayat tagihan tersembunyi di balik menu, tab, dan dasbor yang berlapis-lapis.'))}
        {card('bi-telephone-x', 'prob-card-4',
              ('Overloaded hotlines', 'Überlastete Hotline', 'Call center kewalahan'),
              ('Hotlines are flooded with simple calls because web portals are too complicated on a smartphone.',
               'Die Servicehotline wird mit einfachen Anrufen überflutet, weil die Webportale auf dem Smartphone zu kompliziert sind.',
               'Call center dibanjiri panggilan sederhana karena portal web terlalu sulit digunakan di ponsel.'))}
      </div>
    </div>
  </section>

  <!-- --- Real-life counter-example: appointment by phone vs. messenger --- -->
  <section id="example" class="py-5">
    <div class="container">
      {section_head('story',
          ('Real-life example', 'Aus dem Alltag', 'Contoh nyata'),
          ('One appointment. Seven calls. Almost an hour.', 'Ein Termin. Sieben Anrufe. Fast eine Stunde.', 'Satu janji temu. Tujuh panggilan. Hampir satu jam.'),
          ('A real case: a heat pump company wants to reschedule an appointment. This is how it went by phone – and how it could have gone in WhatsApp.',
           'Ein echter Fall: Eine Wärmepumpenfirma möchte einen Termin verschieben. So lief es per Telefon – und so hätte es per WhatsApp laufen können.',
           'Kasus nyata: sebuah perusahaan pompa panas ingin menjadwalkan ulang janji temu. Beginilah jalannya lewat telepon – dan beginilah seharusnya bisa berjalan lewat WhatsApp.'),
          badge_cls='text-danger')}
      <div class="row g-4 align-items-stretch">
        <div class="col-lg-7">
          <div class="neo-card story-card story-phone h-100">
            <h3 class="story-head"><i class="bi bi-telephone-fill" aria-hidden="true"></i> {sp('story-phone-head', 'By phone', 'Per Telefon', 'Lewat telepon')}</h3>
            <ol class="story-steps">
              {story_step('bi-telephone-x', 'story-p1', "The heat pump company calls to reschedule an appointment. I can't pick up.", 'Die Wärmepumpenfirma ruft an, um einen Termin zu verschieben. Ich kann gerade nicht rangehen.', 'Perusahaan pompa panas menelepon untuk menjadwalkan ulang janji temu. Saya tidak bisa mengangkat.')}
              {story_step('bi-hourglass-split', 'story-p2', '20 minutes later I call back the number given – and end up in a technical queue. Three attempts until someone answers.', '20 Minuten später rufe ich die angegebene Nummer zurück – und lande in einer technischen Warteschlange. Drei Versuche, bis jemand abhebt.', '20 menit kemudian saya menelepon balik ke nomor yang tertera – dan masuk antrean otomatis. Tiga kali mencoba sampai ada yang mengangkat.')}
              {story_step('bi-person-x', 'story-p3', 'I reach a colleague of the person who called. She is already on another call and will call me back later.', 'Am Telefon ist eine Kollegin der Anruferin. Die ist gerade selbst im Gespräch und will mich später zurückrufen.', 'Yang mengangkat adalah rekan dari penelepon tadi. Penelepon sedang menerima panggilan lain dan akan menelepon balik nanti.')}
              {story_step('bi-telephone-inbound', 'story-p4', "The callback comes: the appointment should be moved forward. I'm away for two more days and first have to check with my wife at home.", 'Der Rückruf kommt: Der Termin soll vorverlegt werden. Ich bin noch zwei Tage unterwegs und muss das erst mit meiner Frau zu Hause abstimmen.', 'Telepon balik datang: janji temu ingin dimajukan. Saya masih dua hari di luar kota dan harus membicarakannya dulu dengan istri di rumah.')}
              {story_step('bi-telephone-outbound', 'story-p5', 'Call my wife, sort it out – then back to the same hotline to confirm the appointment.', 'Telefonat mit meiner Frau, Klärung – dann wieder über dieselbe Hotline zurückrufen, um den Termin zu bestätigen.', 'Menelepon istri, membahasnya – lalu menelepon lagi hotline yang sama untuk mengonfirmasi janji temu.')}
            </ol>
            <div class="story-result story-result-bad"><i class="bi bi-stopwatch" aria-hidden="true"></i> {sp('story-phone-result', 'Almost an hour of my life – and a lot of nerves.', 'Fast eine Stunde Lebenszeit – und jede Menge Nerven.', 'Hampir satu jam waktu terbuang – dan banyak kesabaran.')}</div>
          </div>
        </div>
        <div class="col-lg-5">
          <div class="neo-card story-card story-email h-100">
            <h3 class="story-head"><i class="bi bi-whatsapp" aria-hidden="true"></i> {sp('story-msg-head', 'In WhatsApp with TrustFlow Messenger Chat', 'Per WhatsApp mit TrustFlow Messenger Chat', 'Lewat WhatsApp dengan TrustFlow Messenger Chat')}</h3>
            <ol class="story-steps">
              {story_step('bi-chat-square-text', 'story-m1', 'The company sends one WhatsApp message with three new appointment options as buttons.', 'Die Firma schickt eine WhatsApp-Nachricht mit drei neuen Terminvorschlägen als Buttons.', 'Perusahaan mengirim satu pesan WhatsApp berisi tiga pilihan jadwal baru dalam bentuk tombol.')}
              {story_step('bi-people', 'story-m2', 'I check the options with my wife – whenever it suits me, even while travelling.', 'Ich stimme die Vorschläge mit meiner Frau ab – wann es mir passt, auch von unterwegs.', 'Saya membicarakan pilihan itu dengan istri – kapan pun sempat, bahkan saat bepergian.')}
              {story_step('bi-hand-index-thumb', 'story-m3', 'One tap on “Option 2”.', 'Ein Tipp auf „Vorschlag 2“.', 'Satu ketukan pada "Pilihan 2".')}
              {story_step('bi-calendar-check', 'story-m4', 'The AI books the appointment in the system and confirms it in the chat – with a reminder the day before.', 'Die KI trägt den Termin im System ein und bestätigt ihn im Chat – mit Erinnerung am Vortag.', 'AI mencatat janji temu di sistem dan mengonfirmasinya di chat – lengkap dengan pengingat sehari sebelumnya.')}
            </ol>
            <div class="story-result story-result-good"><i class="bi bi-check-circle-fill" aria-hidden="true"></i> {sp('story-msg-result', 'One message, one tap – no queue, no callback ping-pong.', 'Eine Nachricht, ein Tipp – ohne Warteschlange, ohne Rückruf-Pingpong.', 'Satu pesan, satu ketukan – tanpa antrean, tanpa saling telepon balik.')}</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- --- Solution --- -->
  <section id="solution" class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      <div class="row align-items-center g-5">
        <div class="col-lg-6">
          {tx('span', 'sol-badge', 'How it works', 'So funktioniert es', 'Cara kerja', 'text-primary fw-bold text-uppercase mb-2 d-block font-display', 'style="color: var(--primary-color) !important;"')}
          {tx('h2', 'sol-title', 'How TrustFlow Messenger Chat works', 'So arbeitet TrustFlow Messenger Chat', 'Cara kerja TrustFlow Messenger Chat', 'display-6 fw-extrabold mb-4')}
          {tx('p', 'sol-subtitle',
              'TrustFlow Messenger Chat connects your WhatsApp Business account and your Telegram bot to your systems. The AI understands the request, checks the identity, queries your systems and replies within seconds.',
              'TrustFlow Messenger Chat verbindet Ihr WhatsApp-Business-Konto und Ihren Telegram-Bot mit Ihren Systemen. Die KI versteht das Anliegen, prüft die Identität, fragt Ihre Systeme ab und antwortet innerhalb von Sekunden.',
              'TrustFlow Messenger Chat menghubungkan akun WhatsApp Business dan bot Telegram Anda dengan sistem Anda. AI memahami permintaan, memeriksa identitas, mengambil data dari sistem Anda, dan membalas dalam hitungan detik.',
              'text-muted mb-4')}
          <div class="flow-container">
            {flow_step(1, 'sol-step-1',
                       ('Message arrives', 'Nachricht kommt an', 'Pesan masuk'),
                       ('The customer writes, sends a voice message or a photo – in WhatsApp or Telegram.',
                        'Der Kunde schreibt, schickt eine Sprachnachricht oder ein Foto – in WhatsApp oder Telegram.',
                        'Pelanggan menulis, mengirim pesan suara, atau foto – lewat WhatsApp atau Telegram.'))}
            {flow_step(2, 'sol-step-2',
                       ('Identity check', 'Identitätsprüfung', 'Pemeriksaan identitas'),
                       ('The chat is linked to the customer account once. Important actions are confirmed with a tap – sensitive ones with fingerprint or Face ID.',
                        'Der Chat wird einmalig mit dem Kundenkonto verknüpft. Wichtige Aktionen werden per Tipp bestätigt – sensible per Fingerabdruck oder Face ID.',
                        'Chat dihubungkan sekali dengan akun pelanggan. Tindakan penting dikonfirmasi dengan satu ketukan – yang sensitif dengan sidik jari atau Face ID.'))}
            {flow_step(3, 'sol-step-3',
                       ('ERP &amp; CRM connection', 'Anbindung an ERP &amp; CRM', 'Koneksi ERP &amp; CRM'),
                       ('The agent reads or updates data in Salesforce, SAP, ServiceNow or your own REST APIs.',
                        'Der Agent liest oder ändert Daten in Salesforce, SAP, ServiceNow oder Ihren eigenen REST-Schnittstellen.',
                        'Agen membaca atau memperbarui data di Salesforce, SAP, ServiceNow, atau REST API Anda sendiri.'))}
            {flow_step(4, 'sol-step-4',
                       ('Reply in the chat', 'Antwort im Chat', 'Balasan di chat'),
                       ('Seconds later the answer arrives in the same chat – with buttons, lists or a PDF if needed.',
                        'Sekunden später steht die Antwort im selben Chat – bei Bedarf mit Buttons, Auswahllisten oder PDF.',
                        'Beberapa detik kemudian jawaban muncul di chat yang sama – bila perlu dengan tombol, daftar pilihan, atau PDF.'))}
          </div>
          <a class="btn btn-secondary-custom mt-4" href="registrierung.html"><i class="bi bi-qr-code-scan me-2" aria-hidden="true"></i>{sp('sol-howto-link', 'How does customer registration work?', 'Wie funktioniert die Registrierung?', 'Bagaimana cara registrasi pelanggan?')}</a>
        </div>
        <div class="col-lg-6">
          <div class="neo-card p-4 text-start">
            <h3 class="h4 fw-extrabold text-main mb-3 font-display"><i class="bi bi-terminal me-2" aria-hidden="true"></i>{sp('sol-console-title', 'Under the hood', 'Ein Blick unter die Haube', 'Di balik layar')}</h3>
            {tx('p', 'sol-console-subtitle',
                'Every message arrives in real time as a signed webhook – no polling, no changes to your systems.',
                'Jede Nachricht kommt in Echtzeit als signierter Webhook an – ohne Abfrageintervall, ohne Umbau Ihrer Systeme.',
                'Setiap pesan masuk secara real-time sebagai webhook bertanda tangan – tanpa polling, tanpa mengubah sistem Anda.',
                'text-muted small')}
            <div class="p-3 bg-dark text-success rounded border border-dark mb-3 font-monospace small console-box">
              <div class="d-flex align-items-center justify-content-between mb-2">
                <span class="text-warning">&lt;WEBHOOK&gt;</span>
                <span class="text-secondary">HMAC_SHA256 ✓</span>
              </div>
              POST /webhooks/whatsapp ← message.image<br>
              IDENTITY: LINKED · UT-88392<br>
              OCR: meterReading = "44921" (0.99)<br>
              POST /api/v2/meter-readings → 201 CREATED<br>
              REPLY: interactive.button → delivered ✓
            </div>
            {tx('p', 'sol-console-footer',
                'Connectors for Salesforce, SAP, Zendesk, ServiceNow, HubSpot and custom SQL/REST back-ends.',
                'Konnektoren für Salesforce, SAP, Zendesk, ServiceNow, HubSpot sowie eigene SQL-/REST-Systeme.',
                'Konektor untuk Salesforce, SAP, Zendesk, ServiceNow, HubSpot, serta sistem SQL/REST Anda sendiri.',
                'text-muted small mb-0')}
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- --- Use cases: animated chat demo --- -->
  <section id="usecases" class="py-5">
    <div class="container">
      {section_head('usecases',
          ('Live demo', 'Live-Demo', 'Demo langsung'),
          ('See a real conversation unfold', 'Erleben Sie ein echtes Gespräch', 'Lihat percakapan nyata berlangsung'),
          ('The customer writes, sends a photo or a voice message – the AI agent checks, reads and writes data and replies in the same chat. Choose a messenger and an industry.',
           'Der Kunde schreibt, schickt ein Foto oder eine Sprachnachricht – der KI-Agent prüft, liest und schreibt Daten und antwortet im selben Chat. Wählen Sie einen Messenger und eine Branche.',
           'Pelanggan menulis, mengirim foto atau pesan suara – agen AI memeriksa, membaca, dan memperbarui data, lalu membalas di chat yang sama. Pilih messenger dan industri.'))}
      <div class="email-client-mockup chat-mockup view-whatsapp" id="chat-mockup">
        <div class="email-client-header">
          <div class="dot-indicators" aria-hidden="true">
            <span class="dot-red"></span><span class="dot-yellow"></span><span class="dot-green"></span>
          </div>
          <div class="channel-switch" role="group" aria-label="Messenger">
            <button type="button" class="channel-btn active" data-channel="whatsapp" aria-pressed="true"><i class="bi bi-whatsapp" aria-hidden="true"></i> WhatsApp</button>
            <button type="button" class="channel-btn" data-channel="telegram" aria-pressed="false"><i class="bi bi-telegram" aria-hidden="true"></i> Telegram</button>
          </div>
          <div class="d-none d-md-block" style="width: 52px;"></div>
        </div>
        <div class="email-client-tabs" role="tablist">
          {tab('insurance', 'tab-ins', 'Insurance', 'Versicherung', 'Asuransi', True)}
          {tab('banking', 'tab-bank', 'Banking', 'Bank', 'Perbankan')}
          {tab('telecom', 'tab-tel', 'Telecom', 'Telekommunikation', 'Telekomunikasi')}
          {tab('utilities', 'tab-util', 'Utilities', 'Energieversorger', 'Listrik &amp; Gas')}
          {tab('ecommerce', 'tab-ecom', 'E-Commerce', 'Onlinehandel', 'E-Commerce')}
          {tab('health', 'tab-health', 'Medical practice', 'Arztpraxis', 'Praktik dokter')}
          {tab('hr', 'tab-hr-label', 'Human resources', 'Personalwesen', 'SDM')}
        </div>

        <div class="email-content-pane demo-stage" id="email-content" role="tabpanel">
          <!-- Animated pipeline: Chat → AI Agent → Verify → CRM/ERP → Reply -->
          <div class="demo-pipeline" aria-hidden="true">
            <div class="demo-track"><div class="demo-track-fill" id="demo-track-fill"></div></div>
            <div class="demo-token" id="demo-token"><i class="bi bi-chat-dots-fill"></i></div>
            <div class="demo-node" data-node="0"><span class="demo-node-icon"><i class="bi bi-chat-left-text-fill"></i></span><span class="demo-node-label">Chat</span></div>
            <div class="demo-node" data-node="1"><span class="demo-node-icon"><i class="bi bi-robot"></i></span><span class="demo-node-label">AI Agent</span></div>
            <div class="demo-node" data-node="2"><span class="demo-node-icon"><i class="bi bi-shield-lock-fill"></i></span><span class="demo-node-label">Verify</span></div>
            <div class="demo-node" data-node="3"><span class="demo-node-icon"><i class="bi bi-database-fill"></i></span><span class="demo-node-label">CRM / ERP</span></div>
            <div class="demo-node" data-node="4"><span class="demo-node-icon"><i class="bi bi-send-check-fill"></i></span><span class="demo-node-label">Reply</span></div>
          </div>

          <div class="demo-body">
            <div class="demo-client chat-client">
              <div class="client-bar chat-bar" id="client-bar"></div>
              <div class="demo-thread chat-thread" id="demo-thread"></div>
              <div class="chat-input" id="chat-input" aria-hidden="true">
                <i class="bi bi-emoji-smile chat-input-icon"></i>
                <span class="chat-input-field" id="chat-input-field"></span>
                <i class="bi bi-paperclip chat-input-icon"></i>
                <span class="chat-send" id="chat-send"><i class="bi bi-mic-fill"></i></span>
              </div>
            </div>
            <aside class="demo-log" aria-hidden="true">
              <div class="demo-log-head">
                <span class="text-warning">&lt;AGENT_LOG&gt;</span>
                <span class="demo-live"><span class="demo-live-dot"></span>LIVE</span>
              </div>
              <ol class="demo-log-lines" id="demo-log"></ol>
            </aside>
          </div>

          <div class="demo-controls">
            <div class="demo-progress"><div class="demo-progress-bar" id="demo-progress-bar"></div></div>
            <p class="demo-status mb-0" id="demo-status" aria-live="polite"></p>
            <button type="button" class="btn btn-secondary-custom btn-sm demo-replay" id="demo-replay">
              <i class="bi bi-arrow-clockwise me-1" aria-hidden="true"></i><span id="demo-replay-label">Replay</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- --- More than text: messenger features --- -->
  <section id="features" class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      {section_head('feat',
          ('More than text', 'Mehr als Text', 'Lebih dari sekadar teks'),
          ('What a chat can do that a portal can’t', 'Was ein Chat kann, was ein Portal nicht kann', 'Yang bisa dilakukan chat, tapi tidak bisa dilakukan portal'),
          ('Messengers offer much more than text. TrustFlow Messenger Chat uses all of it – so customers can get things done the way that suits them.',
           'Messenger können viel mehr als Text. TrustFlow Messenger Chat nutzt das – damit Kunden ihr Anliegen so erledigen, wie es ihnen am leichtesten fällt.',
           'Messenger bisa jauh lebih dari sekadar teks. TrustFlow Messenger Chat memanfaatkan semuanya – agar pelanggan bisa menyelesaikan urusannya dengan cara yang paling mudah bagi mereka.'))}
      <div class="row g-4">
        {feature('bi-mic-fill', 'feat-1',
                 ('Voice messages', 'Sprachnachrichten', 'Pesan suara'),
                 ('Customers simply say what they need. The AI transcribes and understands the voice message and replies in writing.',
                  'Kunden sagen einfach, was sie brauchen. Die KI schreibt die Sprachnachricht mit, versteht sie und antwortet schriftlich.',
                  'Pelanggan cukup mengatakan apa yang mereka butuhkan. AI menuliskan dan memahami pesan suara, lalu membalas secara tertulis.'))}
        {feature('bi-camera-fill', 'feat-2',
                 ('Photos', 'Fotos', 'Foto'),
                 ('A photo of the meter, the damage or a letter is enough – meter readings, plates and reference numbers are recognised automatically.',
                  'Ein Foto vom Zähler, vom Schaden oder vom Brief genügt – Zählerstände, Kennzeichen und Aktenzeichen werden automatisch erkannt.',
                  'Cukup foto meteran, kerusakan, atau surat – angka meteran, pelat nomor, dan nomor referensi dikenali secara otomatis.'))}
        {feature('bi-ui-radios', 'feat-3',
                 ('Buttons &amp; lists', 'Buttons &amp; Auswahllisten', 'Tombol &amp; daftar pilihan'),
                 ('Tap instead of type: appointment slots, confirmations and options appear as buttons right in the chat.',
                  'Tippen statt tippen: Terminvorschläge, Bestätigungen und Optionen erscheinen als Buttons direkt im Chat.',
                  'Cukup ketuk, tidak perlu mengetik: pilihan jadwal, konfirmasi, dan opsi muncul sebagai tombol langsung di chat.'))}
        {feature('bi-file-earmark-pdf-fill', 'feat-4',
                 ('Documents', 'Dokumente', 'Dokumen'),
                 ('Bills, return labels and confirmations arrive as a PDF in the chat – sensitive documents via a secure link.',
                  'Rechnungen, Rücksendeetiketten und Bestätigungen kommen als PDF in den Chat – vertrauliche Dokumente über einen sicheren Link.',
                  'Tagihan, label retur, dan konfirmasi dikirim sebagai PDF di chat – dokumen rahasia melalui tautan aman.'))}
        {feature('bi-bell-fill', 'feat-5',
                 ('Proactive reminders', 'Erinnerungen &amp; Updates', 'Pengingat proaktif'),
                 ('Appointment reminders, delivery status or meter reading requests – sent to the chat customers read anyway, with their consent.',
                  'Terminerinnerungen, Lieferstatus oder Ablese-Aufforderungen – direkt in den Chat, den Kunden ohnehin lesen. Mit ihrer Einwilligung.',
                  'Pengingat janji temu, status pengiriman, atau permintaan baca meteran – dikirim ke chat yang memang dibaca pelanggan, dengan persetujuan mereka.'))}
        {feature('bi-translate', 'feat-6',
                 ('Every language', 'Jede Sprache', 'Semua bahasa'),
                 ('The AI agent replies in the language the customer writes in – without extra staff for every language.',
                  'Der KI-Agent antwortet in der Sprache, in der der Kunde schreibt – ohne zusätzliches Personal für jede Sprache.',
                  'Agen AI membalas dalam bahasa yang digunakan pelanggan – tanpa perlu staf tambahan untuk setiap bahasa.'))}
      </div>
    </div>
  </section>

  <!-- --- Benefits --- -->
  <section id="benefits" class="py-5">
    <div class="container">
      {section_head('ben',
          ('Your benefit', 'Ihr Nutzen', 'Nilai strategis'),
          ('A win for both sides', 'Gewinn für beide Seiten', 'Menguntungkan kedua belah pihak'),
          ('A familiar channel for your customers – and secure automation for your business.',
           'Ein vertrauter Kanal für Ihre Kunden – und eine sichere Automatisierung für Ihr Unternehmen.',
           'Saluran yang sudah akrab bagi pelanggan – dan otomatisasi yang aman bagi perusahaan Anda.'))}
      <div class="row g-5">
        <div class="col-lg-6">
          <div class="neo-card p-4 h-100">
            <h3 class="fw-extrabold mb-3 text-main font-display"><i class="bi bi-emoji-smile me-2 text-primary" aria-hidden="true"></i>{sp('ben-c-title', 'For your customers', 'Für Ihre Kunden', 'Untuk pelanggan Anda')}</h3>
            {tx('p', 'ben-c-subtitle',
                'No password, no new app, no waiting on hold. Requests are solved where your customers are every day anyway: in their chat.',
                'Kein Passwort, keine neue App, keine Warteschleife. Anliegen werden dort gelöst, wo Ihre Kunden ohnehin jeden Tag sind: im Chat.',
                'Tanpa kata sandi, tanpa aplikasi baru, tanpa antre. Urusan diselesaikan di tempat yang mereka buka setiap hari: di chat.',
                'text-muted mb-4')}
            <ul class="benefit-list">
              {li('ben-c-list-1', '<strong>Nothing to install:</strong> WhatsApp or Telegram is already on their phone.', '<strong>Nichts installieren:</strong> WhatsApp oder Telegram ist längst auf dem Smartphone.', '<strong>Tanpa instalasi:</strong> WhatsApp atau Telegram sudah ada di ponsel mereka.')}
              {li('ben-c-list-2', '<strong>No passwords:</strong> no login screens, no locked customer accounts.', '<strong>Kein Passwort:</strong> keine Anmeldemasken, keine gesperrten Kundenkonten.', '<strong>Tanpa kata sandi:</strong> tidak ada halaman login, tidak ada akun yang terkunci.')}
              {li('ben-c-list-3', '<strong>No waiting on hold:</strong> answers within seconds, around the clock.', '<strong>Keine Warteschleife:</strong> Antworten in Sekunden, rund um die Uhr.', '<strong>Tanpa antre telepon:</strong> jawaban dalam hitungan detik, 24 jam sehari.')}
              {li('ben-c-list-4', '<strong>Speak instead of type:</strong> voice messages and photos are understood.', '<strong>Sprechen statt tippen:</strong> Sprachnachrichten und Fotos werden verstanden.', '<strong>Bicara, tidak perlu mengetik:</strong> pesan suara dan foto dipahami.')}
              {li('ben-c-list-5', '<strong>Generation-friendly:</strong> many older customers chat with their family every day – they already know how.', '<strong>Generationenfreundlich:</strong> Viele ältere Kunden chatten täglich mit ihrer Familie – sie können es also schon.', '<strong>Ramah semua usia:</strong> banyak pelanggan lanjut usia chatting dengan keluarga setiap hari – mereka sudah terbiasa.')}
            </ul>
          </div>
        </div>
        <div class="col-lg-6">
          <div class="neo-card p-4 h-100">
            <h3 class="fw-extrabold mb-3 text-main font-display"><i class="bi bi-graph-up me-2 text-primary" aria-hidden="true"></i>{sp('ben-b-title', 'For your business', 'Für Ihr Unternehmen', 'Untuk bisnis Anda')}</h3>
            {tx('p', 'ben-b-subtitle',
                'Relieve your service team, automate routine requests and reach customers where they actually read messages.',
                'Entlasten Sie Ihr Serviceteam, automatisieren Sie Routinevorgänge und erreichen Sie Kunden dort, wo sie Nachrichten wirklich lesen.',
                'Ringankan beban tim layanan, otomatiskan proses rutin, dan jangkau pelanggan di tempat mereka benar-benar membaca pesan.',
                'text-muted mb-4')}
            <ul class="benefit-list">
              {li('ben-b-list-1', '<strong>Lower service costs:</strong> fewer calls and tickets thanks to automated handling.', '<strong>Weniger Servicekosten:</strong> weniger Anrufe und Tickets durch automatisierte Bearbeitung.', '<strong>Biaya layanan lebih rendah:</strong> lebih sedikit panggilan dan tiket berkat penanganan otomatis.')}
              {li('ben-b-list-2', '<strong>Reach customers where they are:</strong> reminders and status updates land in the chat customers check anyway.', '<strong>Kunden dort erreichen, wo sie sind:</strong> Erinnerungen und Statusmeldungen landen im Chat, den Kunden ohnehin ansehen.', '<strong>Jangkau pelanggan di tempat mereka berada:</strong> pengingat dan pembaruan status masuk ke chat yang memang selalu dibuka pelanggan.')}
              {li('ben-b-list-3', '<strong>Scalable:</strong> thousands of conversations at the same time – without extra staff.', '<strong>Beliebig skalierbar:</strong> Tausende Gespräche gleichzeitig – ohne zusätzliches Personal.', '<strong>Skalabel:</strong> ribuan percakapan sekaligus – tanpa menambah staf.')}
              {li('ben-b-list-4', '<strong>One platform, two channels:</strong> WhatsApp and Telegram with one rule set and one admin console.', '<strong>Eine Plattform, zwei Kanäle:</strong> WhatsApp und Telegram mit einem Regelwerk und einer Verwaltungsoberfläche.', '<strong>Satu platform, dua saluran:</strong> WhatsApp dan Telegram dengan satu set aturan dan satu konsol admin.')}
              {li('ben-b-list-5', '<strong>Fast integration:</strong> secure connection to your existing CRM and ERP systems.', '<strong>Schnelle Anbindung:</strong> sichere Verbindung zu Ihren bestehenden CRM- und ERP-Systemen.', '<strong>Integrasi cepat:</strong> koneksi aman ke sistem CRM dan ERP yang sudah ada.')}
            </ul>
          </div>
        </div>
      </div>

      <!-- Generation-friendly highlight -->
      <div class="neo-card senior-card p-4 p-lg-5 mt-5">
        <div class="row g-5 align-items-center">
          <div class="col-lg-7">
            <div class="neo-badge senior-badge mb-3"><i class="bi bi-heart-fill me-1" aria-hidden="true"></i> {sp('sen-badge', 'Built for every generation', 'Für jede Generation', 'Untuk segala usia')}</div>
            {tx('h3', 'sen-title', 'Your older customers are already chatting.', 'Ihre älteren Kunden chatten längst.', 'Pelanggan lanjut usia Anda sudah terbiasa chatting.', 'display-6 fw-extrabold text-main font-display mb-3')}
            {tx('p', 'sen-subtitle',
                'Many older people use WhatsApp every day – for family photos, voice messages and video calls with their grandchildren. Portals, passwords and app stores, on the other hand, put them off. TrustFlow Messenger Chat meets them where they feel confident: in the chat they already use.',
                'Viele ältere Menschen nutzen WhatsApp jeden Tag – für Familienfotos, Sprachnachrichten und Videoanrufe mit den Enkeln. Portale, Passwörter und App Stores schrecken sie dagegen ab. TrustFlow Messenger Chat holt sie dort ab, wo sie sich sicher fühlen: im Chat, den sie ohnehin nutzen.',
                'Banyak orang lanjut usia memakai WhatsApp setiap hari – untuk foto keluarga, pesan suara, dan video call dengan cucu. Sebaliknya, portal, kata sandi, dan app store membuat mereka kesulitan. TrustFlow Messenger Chat melayani mereka di tempat yang sudah mereka kuasai: chat yang mereka pakai setiap hari.',
                'text-muted mb-4 fs-6')}
            <div class="row g-3">
              <div class="col-md-4">
                <div class="senior-feature">
                  <i class="bi bi-mortarboard senior-feature-icon" aria-hidden="true"></i>
                  {tx('h4', 'sen-f1-title', 'Nothing new to learn', 'Nichts Neues lernen', 'Tidak perlu belajar hal baru', 'fw-extrabold text-main font-display h6 mb-1')}
                  {tx('p', 'sen-f1-desc', 'No app download, no account, no password. If you can send a WhatsApp message, you can use it.', 'Kein App-Download, kein Konto, kein Passwort. Wer eine WhatsApp-Nachricht schreiben kann, kann es nutzen.', 'Tanpa unduh aplikasi, tanpa akun, tanpa kata sandi. Siapa pun yang bisa mengirim pesan WhatsApp, bisa menggunakannya.', 'text-muted small mb-0')}
                </div>
              </div>
              <div class="col-md-4">
                <div class="senior-feature">
                  <i class="bi bi-mic senior-feature-icon" aria-hidden="true"></i>
                  {tx('h4', 'sen-f2-title', 'Speak instead of typing', 'Sprechen statt tippen', 'Bicara, tidak perlu mengetik', 'fw-extrabold text-main font-display h6 mb-1')}
                  {tx('p', 'sen-f2-desc', 'Just send a voice message – the AI understands it. No menus, no session timeouts.', 'Einfach eine Sprachnachricht schicken – die KI versteht sie. Keine Menüs, keine abgelaufenen Sitzungen.', 'Cukup kirim pesan suara – AI memahaminya. Tanpa menu, tanpa sesi kedaluwarsa.', 'text-muted small mb-0')}
                </div>
              </div>
              <div class="col-md-4">
                <div class="senior-feature">
                  <i class="bi bi-telephone-minus senior-feature-icon" aria-hidden="true"></i>
                  {tx('h4', 'sen-f3-title', 'Fewer calls, more independence', 'Weniger Anrufe, mehr Selbstständigkeit', 'Lebih sedikit telepon, lebih mandiri', 'fw-extrabold text-main font-display h6 mb-1')}
                  {tx('p', 'sen-f3-desc', 'Less load on your hotline – and no need to ask the grandchildren for help.', 'Entlastet Ihre Hotline – und niemand muss mehr die Enkel um Hilfe bitten.', 'Mengurangi beban call center Anda – dan tidak perlu lagi minta bantuan cucu.', 'text-muted small mb-0')}
                </div>
              </div>
            </div>
          </div>
          <div class="col-lg-5">
            <div class="compare-box">
              <div class="compare-col compare-portal">
                <div class="compare-head"><i class="bi bi-x-octagon-fill" aria-hidden="true"></i> {sp('sen-cmp-portal', 'Portal / App', 'Portal / App', 'Portal / Aplikasi')}</div>
                <ol class="compare-steps">
                  {li('sen-cmp-p1', 'Download the app', 'App herunterladen', 'Unduh aplikasi')}
                  {li('sen-cmp-p2', 'Create an account', 'Konto anlegen', 'Buat akun')}
                  {li('sen-cmp-p3', 'Choose &amp; remember a password', 'Passwort ausdenken &amp; merken', 'Buat &amp; ingat kata sandi')}
                  {li('sen-cmp-p4', 'Confirm 2FA in another app', 'Anmeldung in zweiter App bestätigen', 'Konfirmasi di aplikasi lain')}
                  {li('sen-cmp-p5', 'Find the right menu', 'Richtiges Menü finden', 'Cari menu yang tepat')}
                  {li('sen-cmp-p6', 'Fill in the form', 'Formular ausfüllen', 'Isi formulir')}
                  {tx('li', 'sen-cmp-p7', 'Session expired – start over', 'Sitzung abgelaufen – von vorn', 'Sesi kedaluwarsa – ulangi dari awal', 'compare-fail')}
                </ol>
              </div>
              <div class="compare-col compare-email">
                <div class="compare-head"><i class="bi bi-chat-dots-fill" aria-hidden="true"></i> {sp('sen-cmp-msg', 'Messenger Chat', 'Messenger Chat', 'Messenger Chat')}</div>
                <ol class="compare-steps">
                  {li('sen-cmp-m1', 'Send a message', 'Nachricht schicken', 'Kirim pesan')}
                </ol>
                <div class="compare-done"><i class="bi bi-check-circle-fill" aria-hidden="true"></i> {sp('sen-cmp-done', 'Done. The reply arrives within seconds.', 'Fertig. Die Antwort kommt in Sekunden.', 'Selesai. Balasan datang dalam hitungan detik.')}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- --- Security --- -->
  <section id="security" class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      <div class="row align-items-center g-5">
        <div class="col-lg-6">
          <div class="neo-badge mb-3"><i class="bi bi-shield-fill-check" aria-hidden="true"></i> {sp('sec-badge', 'Security', 'Sicherheit', 'Keamanan')}</div>
          {tx('h2', 'sec-title', 'Secured to corporate standards', 'Sicherheit auf Unternehmensniveau', 'Keamanan standar perusahaan', 'display-6 fw-extrabold mb-4')}
          {tx('p', 'sec-subtitle',
              'A chat is convenient – but convenience must never come at the expense of security. Several checks make sure a customer is clearly identified before data is shared or changed.',
              'Ein Chat ist bequem – aber Bequemlichkeit darf nie auf Kosten der Sicherheit gehen. Mehrere Prüfstufen stellen sicher, dass ein Kunde eindeutig identifiziert ist, bevor Daten herausgegeben oder geändert werden.',
              'Chat memang praktis – tetapi kemudahan tidak boleh mengorbankan keamanan. Beberapa lapis pemeriksaan memastikan pelanggan teridentifikasi dengan jelas sebelum data dibagikan atau diubah.',
              'text-muted mb-4')}
          <div class="row g-4">
            {sec_card('bi-link-45deg', 'sec-card-1',
                      ('Linked identity', 'Verknüpfte Identität', 'Identitas terhubung'),
                      ('Each chat is linked to the customer account once – via a personal linking code and the verified phone number.',
                       'Jeder Chat wird einmalig mit dem Kundenkonto verknüpft – über einen persönlichen Verknüpfungscode und die verifizierte Telefonnummer.',
                       'Setiap chat dihubungkan sekali dengan akun pelanggan – melalui kode penghubung pribadi dan nomor telepon terverifikasi.'))}
            {sec_card('bi-fingerprint', 'sec-card-2',
                      ('Fingerprint &amp; Face ID', 'Fingerabdruck &amp; Face ID', 'Sidik jari &amp; Face ID'),
                      ('Payments and data changes are approved with a passkey on the customer’s own phone – no codes to type.',
                       'Zahlungen und Datenänderungen werden mit einem Passkey auf dem eigenen Smartphone freigegeben – ohne Codes abzutippen.',
                       'Pembayaran dan perubahan data disetujui dengan passkey di ponsel pelanggan sendiri – tanpa mengetik kode.'))}
            {sec_card('bi-list-columns-reverse', 'sec-card-3',
                      ('Full audit logs', 'Lückenlose Protokolle', 'Log audit lengkap'),
                      ('Every step, every query and every reply is logged for audits and compliance.',
                       'Jeder Schritt, jede Abfrage und jede Antwort wird für Revision und Compliance protokolliert.',
                       'Setiap langkah, permintaan data, dan balasan dicatat untuk keperluan audit dan kepatuhan.'))}
            {sec_card('bi-cpu', 'sec-card-4',
                      ('Clear limits for the AI', 'Klare Grenzen für die KI', 'Batasan jelas untuk AI'),
                      ('The AI may only query approved data and perform approved actions.',
                       'Die KI darf nur vorab freigegebene Daten abfragen und freigegebene Aktionen ausführen.',
                       'AI hanya dapat mengakses data dan menjalankan tindakan yang telah disetujui sebelumnya.'))}
          </div>
        </div>
        <div class="col-lg-6">
          <div class="neo-card p-4">
            <h3 class="h4 fw-extrabold mb-3 text-main font-display"><i class="bi bi-person-raised-hand me-2" aria-hidden="true"></i>{sp('sec-loop-title', 'Handover to your team', 'Übergabe an Ihr Team', 'Diteruskan ke tim Anda')}</h3>
            {tx('p', 'sec-loop-subtitle',
                'Uncertain or sensitive requests are handed over to your service staff automatically – in the same chat, without the customer having to start again.',
                'Unsichere oder heikle Anfragen gehen automatisch an Ihre Mitarbeitenden im Kundenservice – im selben Chat, ohne dass der Kunde von vorn anfangen muss.',
                'Permintaan yang meragukan atau sensitif otomatis diteruskan ke tim layanan Anda – di chat yang sama, tanpa pelanggan harus mengulang dari awal.',
                'text-muted small')}
            <div class="p-3 bg-dark text-light rounded border border-dark text-start mb-3 font-monospace small">
              <div class="d-flex align-items-center justify-content-between mb-2">
                <span class="text-danger">&lt;ROUTING_ALERT&gt;</span>
                <span class="text-secondary">SCORE: 58%</span>
              </div>
              {tx('p', 'sec-loop-query', '<strong>Message:</strong> “I want to cancel my contract and get a refund.”', '<strong>Nachricht:</strong> „Ich möchte meinen Vertrag kündigen und mein Geld zurück.“', '<strong>Pesan:</strong> "Saya ingin menutup kontrak dan meminta pengembalian dana."', 'mb-2 text-warning')}
              {tx('p', 'sec-loop-action', '<strong>Action:</strong> Handing chat to service team [Retention_Billing]. Customer is informed in the chat.', '<strong>Aktion:</strong> Chat an Serviceteam [Kündigung_Abrechnung] übergeben. Kunde wird im Chat informiert.', '<strong>Tindakan:</strong> Chat diteruskan ke tim layanan [Retensi_Tagihan]. Pelanggan diberi tahu di chat.', 'mb-0 text-info')}
            </div>
            <p class="text-muted small mb-0"><i class="bi bi-info-circle me-1" aria-hidden="true"></i>{sp('sec-loop-footer', 'Clear thresholds and business rules prevent wrong decisions by the AI.', 'Klare Schwellenwerte und Geschäftsregeln verhindern Fehlentscheidungen der KI.', 'Ambang batas dan aturan bisnis yang jelas mencegah kesalahan keputusan AI.')}</p>
          </div>
        </div>
      </div>

      <!-- Verified business account -->
      <div class="row g-5 align-items-center mt-4">
        <div class="col-lg-6">
          <div class="neo-badge verified-badge mb-3"><i class="bi bi-patch-check-fill me-1" aria-hidden="true"></i> {sp('ver-badge', 'Verified business account', 'Verifiziertes Unternehmenskonto', 'Akun bisnis terverifikasi')}</div>
          {tx('h3', 'ver-title', 'The checkmark in your customers’ chat', 'Der Haken im Chat Ihrer Kunden', 'Tanda centang di chat pelanggan Anda', 'fw-extrabold text-main font-display mb-3')}
          {tx('p', 'ver-subtitle',
              'On WhatsApp and Telegram, verified business accounts carry a checkmark next to their name. It shows customers at a glance that they are really chatting with you – and not with a fake account that copies your name and logo.',
              'Auf WhatsApp und Telegram tragen verifizierte Unternehmenskonten einen Haken neben dem Namen. So sehen Kunden auf einen Blick, dass sie wirklich mit Ihnen chatten – und nicht mit einem gefälschten Konto, das Ihren Namen und Ihr Logo kopiert.',
              'Di WhatsApp dan Telegram, akun bisnis terverifikasi memiliki tanda centang di samping namanya. Pelanggan langsung tahu bahwa mereka benar-benar chatting dengan Anda – bukan dengan akun palsu yang meniru nama dan logo Anda.',
              'text-muted mb-4')}
          <ul class="benefit-list mb-3">
            {li('ver-list-1', '<strong>Phishing protection:</strong> fake accounts don’t have the checkmark – and your agent never asks for PINs or passwords.', '<strong>Schutz vor Betrug:</strong> Gefälschte Konten haben keinen Haken – und Ihr Agent fragt nie nach PIN oder Passwort.', '<strong>Perlindungan dari penipuan:</strong> akun palsu tidak memiliki tanda centang – dan agen Anda tidak pernah meminta PIN atau kata sandi.')}
            {li('ver-list-2', '<strong>Trust at a glance:</strong> your name, logo and checkmark in the chat header – a simple signal older customers recognise immediately.', '<strong>Vertrauen auf einen Blick:</strong> Name, Logo und Haken im Chatkopf – ein einfaches Signal, das auch ältere Kunden sofort erkennen.', '<strong>Kepercayaan sekilas pandang:</strong> nama, logo, dan tanda centang di kepala chat – tanda sederhana yang langsung dikenali pelanggan lanjut usia.')}
            {li('ver-list-3', '<strong>We handle the application:</strong> business verification, display name, profile and logo for both channels.', '<strong>Wir übernehmen die Beantragung:</strong> Unternehmensverifizierung, Anzeigename, Profil und Logo für beide Kanäle.', '<strong>Kami urus pengajuannya:</strong> verifikasi bisnis, nama tampilan, profil, dan logo untuk kedua saluran.')}
          </ul>
          <p class="text-muted small mb-0"><i class="bi bi-info-circle me-1" aria-hidden="true"></i>{sp('ver-footnote', 'The checkmark is granted by Meta and Telegram after their own review; eligibility criteria and, depending on the programme, fees apply.', 'Den Haken vergeben Meta bzw. Telegram nach eigener Prüfung; es gelten deren Voraussetzungen und je nach Programm Gebühren.', 'Tanda centang diberikan oleh Meta dan Telegram setelah peninjauan mereka sendiri; berlaku syarat dan, tergantung programnya, biaya.')}</p>
        </div>
        <div class="col-lg-6">
          <div class="inbox-mock" role="img" aria-label="Chat list: verified business account with checkmark next to an unverified fake account">
            <div class="inbox-mock-head"><i class="bi bi-chat-dots-fill me-2" aria-hidden="true"></i>{sp('ver-inbox', 'Chats', 'Chats', 'Chat')}</div>
            <div class="inbox-row inbox-row-verified">
              <span class="inbox-avatar">V</span>
              <div class="inbox-row-main">
                <div class="inbox-from">Vanguard Insurance <i class="bi bi-patch-check-fill verified-check" aria-hidden="true"></i></div>
                {tx('div', 'ver-mail-1', 'Your claim CLM-2026-0841 has been opened ✓', 'Ihr Schaden SCH-2026-0841 ist angelegt ✓', 'Klaim KLM-2026-0841 Anda telah dibuat ✓', 'inbox-subject')}
              </div>
              {tx('span', 'ver-tag-ok', 'Verified', 'Verifiziert', 'Terverifikasi', 'inbox-tag inbox-tag-ok')}
            </div>
            <div class="inbox-row inbox-row-phish">
              <span class="inbox-avatar inbox-avatar-unknown">?</span>
              <div class="inbox-row-main">
                <div class="inbox-from">Vanguard Service Team <span class="inbox-domain">+44 7700 900123</span></div>
                {tx('div', 'ver-mail-2', 'Policy suspended – pay now via this link!', 'Vertrag gesperrt – jetzt über diesen Link zahlen!', 'Polis diblokir – segera bayar lewat tautan ini!', 'inbox-subject')}
              </div>
              {tx('span', 'ver-tag-warn', 'Not verified', 'Nicht verifiziert', 'Tidak terverifikasi', 'inbox-tag inbox-tag-warn')}
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- --- Setup timeline --- -->
  <section id="howitworks" class="py-5">
    <div class="container">
      {section_head('time',
          ('Getting started', 'Einführung', 'Tahapan integrasi'),
          ('Ready in four steps', 'In vier Schritten startklar', 'Siap dalam empat langkah'),
          ('How we bring automated, secure customer service into WhatsApp and Telegram.',
           'So bringen wir automatisierten, sicheren Kundenservice in WhatsApp und Telegram.',
           'Begini cara kami menghadirkan layanan pelanggan otomatis dan aman di WhatsApp dan Telegram.'))}
      <div class="timeline-horizontal">
        {timeline(1, 'time-step-1',
                  ('Set up channels', 'Kanäle einrichten', 'Siapkan saluran'),
                  ('We set up your WhatsApp Business account and your Telegram bot – with your name, logo and verification.',
                   'Wir richten Ihr WhatsApp-Business-Konto und Ihren Telegram-Bot ein – mit Ihrem Namen, Logo und Verifizierung.',
                   'Kami menyiapkan akun WhatsApp Business dan bot Telegram Anda – lengkap dengan nama, logo, dan verifikasi.'))}
        {timeline(2, 'time-step-2',
                  ('Connect systems', 'Systeme verbinden', 'Hubungkan sistem'),
                  ('Securely connect CRM, business applications and payment systems to our platform.',
                   'Verbinden Sie CRM, Fachanwendungen und Zahlungssysteme sicher mit unserer Plattform.',
                   'Hubungkan CRM, aplikasi bisnis, dan sistem pembayaran dengan aman ke platform kami.'))}
        {timeline(3, 'time-step-3',
                  ('Set rules', 'Regeln festlegen', 'Tetapkan aturan'),
                  ('Decide which actions need a tap or Face ID – and when a chat is handed over to your team.',
                   'Legen Sie fest, welche Aktionen einen Tipp oder Face ID brauchen – und wann ein Chat an Ihr Team geht.',
                   'Tentukan tindakan mana yang perlu satu ketukan atau Face ID – dan kapan chat diteruskan ke tim Anda.'))}
        {timeline(4, 'time-step-4',
                  ('Invite customers', 'Kunden einladen', 'Undang pelanggan'),
                  ('QR codes on bills, letters and your website bring customers into the chat – you keep track in the admin console.',
                   'QR-Codes auf Rechnungen, Briefen und Ihrer Website bringen Kunden in den Chat – Sie behalten alles in der Verwaltungsoberfläche im Blick.',
                   'Kode QR di tagihan, surat, dan situs web Anda mengajak pelanggan ke chat – semuanya Anda pantau di konsol admin.'))}
      </div>
    </div>
  </section>

  <!-- --- Final CTA --- -->
  <section class="py-5 bg-main text-center position-relative border-top border-width border-color">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-lg-8">
          {tx('h2', 'cta-title', 'Bring your customer service into the chat', 'Holen Sie Ihren Kundenservice in den Chat', 'Bawa layanan pelanggan Anda ke dalam chat', 'display-5 fw-extrabold mb-3')}
          {tx('p', 'cta-subtitle',
              'Solve requests right in WhatsApp and Telegram. Lower your service costs and give customers answers within seconds.',
              'Lösen Sie Anliegen direkt in WhatsApp und Telegram. Senken Sie Ihre Servicekosten und geben Sie Kunden Antworten in Sekunden.',
              'Selesaikan permintaan langsung di WhatsApp dan Telegram. Tekan biaya layanan dan beri pelanggan jawaban dalam hitungan detik.',
              'lead text-muted mb-4')}
          <div class="d-flex flex-column flex-sm-row justify-content-center gap-3">
            {btn_book_demo('btn btn-primary-custom px-4 py-3')}
            {btn_contact_sales('btn btn-secondary-custom px-4 py-3')}
          </div>
        </div>
      </div>
    </div>
  </section>
'''
    page('index.html',
         f'{PRODUCT} | AI customer service in WhatsApp &amp; Telegram',
         'AI customer service right in WhatsApp and Telegram: answer questions, verify identities and update your systems – no portal, no extra app, no password.',
         body, home=True, with_demo=True)
