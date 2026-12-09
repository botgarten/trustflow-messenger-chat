"""Registration how-to (registrierung.html): linking a WhatsApp / Telegram chat to a customer account."""
from build import tx, sp, page, section_head, btn_book_demo, PRODUCT

BIZ = ('Metro Utilities', 'Stadtwerke Metro', 'Metro Energi')


def phone(body, biz_key='reg-biz'):
    """Phone frame with a mini chat (WhatsApp-like look)."""
    return f'''<div class="phone-mock mchat-phone" aria-hidden="true">
                  <div class="phone-notch"></div>
                  <div class="mchat-head"><span class="mchat-avatar">M</span>{sp(biz_key, *BIZ)} <i class="bi bi-patch-check-fill verified-check"></i></div>
                  <div class="mchat">
                    {body}
                  </div>
                </div>'''


def b_in(key, en, de, id_):
    """Message from the business (left)."""
    return tx('div', key, en, de, id_, 'mchat-msg mchat-biz')


def b_out(key, en, de, id_):
    """Message from the customer (right)."""
    return tx('div', key, en, de, id_, 'mchat-msg mchat-cust')


def buttons(*items, tapped=None):
    out = []
    for i, (key, en, de, id_) in enumerate(items):
        cls = 'mchat-btn' + (' is-tapped' if tapped == i else '')
        out.append(tx('span', key, en, de, id_, cls))
    return f'<div class="mchat-btns">{"".join(out)}</div>'


def sysmsg(icon, key, en, de, id_):
    return f'<div class="mchat-sys"><i class="bi {icon}" aria-hidden="true"></i> {sp(key, en, de, id_)}</div>'


def step(n, key, title, desc, mock):
    return f'''<div class="howto-step">
            <div class="timeline-node howto-node" aria-hidden="true">{n}</div>
            <div class="howto-text">
              {tx('h2', f'{key}-title', *title, 'h4 fw-extrabold text-main font-display mb-2')}
              {tx('p', f'{key}-desc', *desc, 'text-muted mb-0')}
            </div>
            <div class="howto-mock">
              {mock}
            </div>
          </div>'''


def faq(n, q, a, open_=False):
    return f'''<details class="faq-item"{' open' if open_ else ''}>
            <summary>{sp(f'reg-faq-q{n}', *q)}<i class="bi bi-plus-lg" aria-hidden="true"></i></summary>
            {tx('p', f'reg-faq-a{n}', *a, 'text-muted mb-0')}
          </details>'''


def level_row(n, name, ex, req):
    return f'''<tr>
              <th scope="row"><span class="level-dot level-dot-{n}" aria-hidden="true"></span>{sp(f'reg-lvl-{n}-name', *name)}</th>
              <td>{sp(f'reg-lvl-{n}-ex', *ex)}</td>
              <td class="fw-bold">{sp(f'reg-lvl-{n}-req', *req)}</td>
            </tr>'''


def channel_card(icon, cls, key, title, items):
    lis = ''.join(tx('li', f'{key}-{i + 1}', *it) for i, it in enumerate(items))
    return f'''<div class="col-lg-6">
          <div class="neo-card channel-card {cls} p-4 h-100">
            <h3 class="h4 fw-extrabold text-main font-display mb-3"><i class="bi {icon} me-2" aria-hidden="true"></i>{sp(f'{key}-title', *title)}</h3>
            <ul class="benefit-list mb-0">{lis}</ul>
          </div>
        </div>'''


def build():
    letter = f'''<div class="letter-mock" aria-hidden="true">
                <div class="letter-head">
                  <span class="letter-logo">M</span>
                  <div>
                    <strong>{sp('reg-biz-letter', *BIZ)}</strong>
                    {tx('div', 'reg-s1-letter-sub', 'Your annual statement 2026 · Customer no. UT-88392', 'Ihre Jahresabrechnung 2026 · Kundennr. UT-88392', 'Tagihan tahunan 2026 · No. pelanggan UT-88392', 'letter-sub')}
                  </div>
                </div>
                <div class="letter-lines"><span></span><span></span><span></span></div>
                <div class="letter-qr">
                  <div class="qr-box"><i class="bi bi-qr-code"></i></div>
                  <div>
                    {tx('strong', 'reg-s1-qr-title', 'Service via WhatsApp or Telegram', 'Service per WhatsApp oder Telegram', 'Layanan lewat WhatsApp atau Telegram')}
                    {tx('div', 'reg-s1-qr-sub', 'Scan the code – your personal linking code is already included.', 'Code scannen – Ihr persönlicher Verknüpfungscode ist schon enthalten.', 'Pindai kode – kode penghubung pribadi Anda sudah termasuk.', 'letter-sub')}
                  </div>
                </div>
              </div>'''

    s1 = step(1, 'reg-s1',
              ('Start the chat – by QR code or link', 'Chat starten – per QR-Code oder Link', 'Mulai chat – lewat kode QR atau tautan'),
              ('The customer scans the QR code on their bill, a letter or in the customer portal – or taps the button on your website. WhatsApp or Telegram opens with a pre-filled start message that contains a one-time, personal linking code. All the customer has to do is tap “Send”.',
               'Der Kunde scannt den QR-Code auf seiner Rechnung, einem Brief oder im Kundenportal – oder tippt auf den Button auf Ihrer Website. WhatsApp oder Telegram öffnet sich mit einer vorausgefüllten Startnachricht, die einen einmaligen, persönlichen Verknüpfungscode enthält. Der Kunde muss nur noch auf „Senden“ tippen.',
               'Pelanggan memindai kode QR di tagihan, surat, atau portal pelanggan – atau mengetuk tombol di situs web Anda. WhatsApp atau Telegram terbuka dengan pesan awal yang sudah terisi, berisi kode penghubung pribadi sekali pakai. Pelanggan cukup mengetuk "Kirim".'),
              letter + phone(b_out('reg-s1-msg', 'Hello! I’d like to use the chat service. Code: K7P-4QX', 'Hallo! Ich möchte den Chat-Service nutzen. Code: K7P-4QX', 'Halo! Saya ingin memakai layanan chat. Kode: K7P-4QX')))

    s2 = step(2, 'reg-s2',
              ('Consent &amp; matching – automatic', 'Einwilligung &amp; Abgleich – automatisch', 'Persetujuan &amp; pencocokan – otomatis'),
              ('The AI agent recognises the linking code and asks for consent to service messages (opt-in). WhatsApp transmits the verified phone number automatically; on Telegram the customer shares it with one tap. The linking code and phone number are matched against your CRM – two independent proofs.',
               'Der KI-Agent erkennt den Verknüpfungscode und bittet um die Einwilligung in Servicenachrichten (Opt-in). WhatsApp übermittelt die verifizierte Telefonnummer automatisch, bei Telegram teilt der Kunde sie mit einem Tipp. Verknüpfungscode und Telefonnummer werden mit Ihrem CRM abgeglichen – zwei unabhängige Nachweise.',
               'Agen AI mengenali kode penghubung dan meminta persetujuan untuk pesan layanan (opt-in). WhatsApp mengirimkan nomor telepon terverifikasi secara otomatis; di Telegram pelanggan membagikannya dengan satu ketukan. Kode penghubung dan nomor telepon dicocokkan dengan CRM Anda – dua bukti yang independen.'),
              phone(b_in('reg-s2-msg', 'Hello Mrs. Hoffman! 👋 This is the official service chat of Metro Utilities. May we handle your requests here in future? Privacy information: metro-utilities.com/privacy',
                         'Guten Tag Frau Hoffmann! 👋 Hier ist der offizielle Service-Chat der Stadtwerke Metro. Dürfen wir Ihre Anliegen künftig hier bearbeiten? Hinweise zum Datenschutz: stadtwerke-metro.de/datenschutz',
                         'Selamat siang Ibu Sri! 👋 Ini adalah chat layanan resmi Metro Energi. Bolehkah kami menangani urusan Anda di sini ke depannya? Informasi privasi: metro-energi.co.id/privasi')
                    + buttons(('reg-s2-btn-yes', 'Yes, I agree', 'Ja, einverstanden', 'Ya, setuju'),
                              ('reg-s2-btn-no', 'No, thanks', 'Nein, danke', 'Tidak, terima kasih'), tapped=0)
                    + sysmsg('bi-check2-circle', 'reg-s2-sys', 'Number +1 555 0142 matches customer UT-88392', 'Nummer +49 151 2345 0142 passt zu Kunde UT-88392', 'Nomor +62 812 3456 0142 cocok dengan pelanggan UT-88392')))

    s3 = step(3, 'reg-s3',
              ('One question only the customer can answer', 'Eine Frage, die nur der Kunde beantworten kann', 'Satu pertanyaan yang hanya bisa dijawab pelanggan'),
              ('As a final check, the agent asks for a detail stored in your system – for example the date of birth. If a customer writes to your number without a linking code, a confirmation code is sent additionally by letter or email.',
               'Zum Abschluss fragt der Agent ein Merkmal ab, das in Ihrem System hinterlegt ist – zum Beispiel das Geburtsdatum. Schreibt ein Kunde ohne Verknüpfungscode an Ihre Nummer, kommt zusätzlich ein Bestätigungscode per Brief oder E-Mail.',
               'Sebagai pemeriksaan terakhir, agen menanyakan satu data yang tersimpan di sistem Anda – misalnya tanggal lahir. Jika pelanggan menghubungi nomor Anda tanpa kode penghubung, kode konfirmasi tambahan dikirim lewat surat atau email.'),
              phone(b_in('reg-s3-msg', 'Thank you! For your security, one last question: what is your date of birth?', 'Vielen Dank! Zu Ihrer Sicherheit noch eine letzte Frage: Wie lautet Ihr Geburtsdatum?', 'Terima kasih! Demi keamanan, satu pertanyaan terakhir: kapan tanggal lahir Anda?')
                    + b_out('reg-s3-reply', 'March 14, 1947', '14.03.1947', '14 Maret 1947')
                    + sysmsg('bi-check2-circle', 'reg-s3-sys', 'Date of birth matches ✓', 'Geburtsdatum stimmt ✓', 'Tanggal lahir cocok ✓')))

    s4 = step(4, 'reg-s4',
              ('Optional: fingerprint or Face ID for important actions', 'Optional: Fingerabdruck oder Face ID für wichtige Aktionen', 'Opsional: sidik jari atau Face ID untuk tindakan penting'),
              ('For payments and data changes, the customer can set up a passkey once: tap the secure link, confirm with fingerprint or Face ID – done. Nothing to remember, nothing to type. Alternatively, approval in your existing app also works.',
               'Für Zahlungen und Datenänderungen kann der Kunde einmalig einen Passkey einrichten: sicheren Link antippen, mit Fingerabdruck oder Face ID bestätigen – fertig. Nichts merken, nichts abtippen. Alternativ funktioniert auch die Freigabe in Ihrer bestehenden App.',
               'Untuk pembayaran dan perubahan data, pelanggan dapat menyiapkan passkey satu kali: ketuk tautan aman, konfirmasi dengan sidik jari atau Face ID – selesai. Tidak perlu mengingat atau mengetik apa pun. Persetujuan lewat aplikasi Anda yang sudah ada juga bisa.'),
              phone(b_in('reg-s4-msg', 'Would you like to confirm important changes with your fingerprint or Face ID in future? It takes 10 seconds.', 'Möchten Sie wichtige Änderungen künftig mit Fingerabdruck oder Face ID bestätigen? Das dauert 10 Sekunden.', 'Ingin mengonfirmasi perubahan penting dengan sidik jari atau Face ID ke depannya? Hanya butuh 10 detik.')
                    + buttons(('reg-s4-btn', '🔒 Set up Face ID', '🔒 Face ID einrichten', '🔒 Atur Face ID'), tapped=0)
                    + f'<div class="passkey-sheet"><i class="bi bi-fingerprint" aria-hidden="true"></i>{sp("reg-s4-sheet", "Passkey saved on this phone", "Passkey auf diesem Smartphone gespeichert", "Passkey tersimpan di ponsel ini")}</div>'))

    s5 = step(5, 'reg-s5',
              ('Done – chat linked', 'Fertig – Chat verknüpft', 'Selesai – chat terhubung'),
              ('The customer receives a confirmation listing everything that is now possible in the chat. Setup is complete – no password, no app download, about two minutes.',
               'Der Kunde erhält eine Bestätigung mit allem, was jetzt im Chat möglich ist. Die Einrichtung ist abgeschlossen – ohne Passwort, ohne App-Download, in etwa zwei Minuten.',
               'Pelanggan menerima konfirmasi berisi semua hal yang kini bisa dilakukan lewat chat. Pengaturan selesai – tanpa kata sandi, tanpa unduh aplikasi, sekitar dua menit.'),
              phone(b_in('reg-s5-msg', 'All set, Mrs. Hoffman! ✓\n\nFrom now on you can simply write to us here, for example to:\n• send your meter reading (a photo is enough)\n• change your monthly payment\n• book an appointment\n• request bills as PDF\n\nFor important changes I’ll ask you to confirm with Face ID.',
                         'Alles eingerichtet, Frau Hoffmann! ✓\n\nAb jetzt schreiben Sie uns einfach hier, zum Beispiel um:\n• Ihren Zählerstand zu melden (ein Foto genügt)\n• Ihren Abschlag zu ändern\n• einen Termin zu buchen\n• Rechnungen als PDF anzufordern\n\nBei wichtigen Änderungen bitte ich Sie um eine Bestätigung per Face ID.',
                         'Semua sudah siap, Ibu Sri! ✓\n\nMulai sekarang Anda cukup menulis kepada kami di sini, misalnya untuk:\n• melaporkan angka meteran (cukup kirim foto)\n• mengubah tagihan bulanan\n• membuat janji temu\n• meminta tagihan dalam bentuk PDF\n\nUntuk perubahan penting, saya akan meminta konfirmasi dengan Face ID.')))

    def example(icon, key, label, inner):
        return f'''<div class="howto-example">
                <div class="howto-example-label"><i class="bi {icon}" aria-hidden="true"></i> {sp(key, *label)}</div>
                {inner}
              </div>'''

    s6 = step(6, 'reg-s6',
              ('From now on: just write – or speak', 'Ab jetzt: einfach schreiben – oder sprechen', 'Mulai sekarang: cukup tulis – atau bicara'),
              ('For information, the linked chat is enough. Bookings are confirmed with one tap on a button, sensitive actions additionally with fingerprint or Face ID.',
               'Für Auskünfte genügt der verknüpfte Chat. Buchungen werden mit einem Tipp auf einen Button bestätigt, sensible Aktionen zusätzlich mit Fingerabdruck oder Face ID.',
               'Untuk informasi, chat yang terhubung sudah cukup. Pemesanan dikonfirmasi dengan satu ketukan tombol, tindakan sensitif juga dengan sidik jari atau Face ID.'),
              example('bi-chat-text-fill', 'reg-s6-a-label', ('Information · chat only', 'Auskunft · nur Chat', 'Informasi · cukup chat'),
                      tx('div', 'reg-s6-a-in', 'When is my next bill due?', 'Wann kommt meine nächste Rechnung?', 'Kapan tagihan saya berikutnya?', 'howto-bubble howto-bubble-cust')
                      + tx('div', 'reg-s6-a-out', 'On June 5 – the amount is $94.50.', 'Am 5. Juni – der Betrag liegt bei 94,50 €.', 'Pada 5 Juni – jumlahnya Rp450.000.', 'howto-bubble howto-bubble-biz'))
              + example('bi-hand-index-thumb-fill', 'reg-s6-b-label', ('Booking · one tap', 'Buchung · ein Tipp', 'Pemesanan · satu ketukan'),
                        tx('div', 'reg-s6-b-in', 'Please book the meter replacement for next Tuesday morning.', 'Bitte buchen Sie den Zählerwechsel für nächsten Dienstagvormittag.', 'Tolong jadwalkan penggantian meteran untuk Selasa depan pagi hari.', 'howto-bubble howto-bubble-cust')
                        + tx('div', 'reg-s6-b-out', 'Tuesday, 9 a.m.–12 p.m. is free. Shall I book it?', 'Dienstag, 9–12 Uhr ist frei. Soll ich buchen?', 'Selasa, pukul 09.00–12.00 masih kosong. Saya pesankan?', 'howto-bubble howto-bubble-biz')
                        + '<div class="howto-2fa"><i class="bi bi-hand-index-thumb" aria-hidden="true"></i> ' + sp('reg-s6-b-2fa', '“Book now” tapped', '„Jetzt buchen“ getippt', '"Pesan sekarang" diketuk') + ' <i class="bi bi-check-circle-fill" aria-hidden="true"></i></div>')
              + example('bi-shield-lock-fill', 'reg-s6-c-label', ('Sensitive · Face ID', 'Sensibel · Face ID', 'Sensitif · Face ID'),
                        tx('div', 'reg-s6-c-in', 'Please collect my monthly payment from my new bank account from July.', 'Bitte buchen Sie den Abschlag ab Juli von meinem neuen Konto ab.', 'Mulai Juli, tolong tagih pembayaran bulanan dari rekening baru saya.', 'howto-bubble howto-bubble-cust')
                        + '<div class="howto-2fa"><i class="bi bi-fingerprint" aria-hidden="true"></i> ' + sp('reg-s6-c-2fa', 'Confirmed with Face ID', 'Mit Face ID bestätigt', 'Dikonfirmasi dengan Face ID') + ' <i class="bi bi-check-circle-fill" aria-hidden="true"></i></div>'
                        + tx('div', 'reg-s6-c-out', 'Done – from July the payment will be collected from the new account.', 'Erledigt – ab Juli wird der Abschlag vom neuen Konto eingezogen.', 'Beres – mulai Juli pembayaran akan ditagih dari rekening baru.', 'howto-bubble howto-bubble-biz')))

    body = f'''
  <!-- --- How-To Hero --- -->
  <header class="hero-section howto-hero">
    <div class="container">
      <div class="row justify-content-center text-center">
        <div class="col-lg-9">
          <div class="neo-badge mb-3"><i class="bi bi-qr-code-scan me-1" aria-hidden="true"></i> {sp('reg-badge', 'How-to · Registration', 'Anleitung · Registrierung', 'Panduan · Registrasi')}</div>
          {tx('h1', 'reg-title', 'Link once – then do everything in the chat', 'Einmal verknüpfen – dann alles im Chat erledigen', 'Hubungkan sekali – lalu urus semuanya di chat', 'display-4 fw-extrabold mb-3')}
          {tx('p', 'reg-subtitle',
              'This is what onboarding can look like: the customer scans a QR code, taps “Send” and answers one question. From then on, the WhatsApp or Telegram chat is securely linked to their customer account – with fingerprint or Face ID only when it matters.',
              'So kann der Einstieg aussehen: Der Kunde scannt einen QR-Code, tippt auf „Senden“ und beantwortet eine Frage. Danach ist sein WhatsApp- oder Telegram-Chat sicher mit seinem Kundenkonto verknüpft – mit Fingerabdruck oder Face ID nur dann, wenn es darauf ankommt.',
              'Begini proses awalnya: pelanggan memindai kode QR, mengetuk "Kirim", dan menjawab satu pertanyaan. Setelah itu chat WhatsApp atau Telegram-nya terhubung dengan aman ke akun pelanggan – dengan sidik jari atau Face ID hanya saat benar-benar diperlukan.',
              'lead text-muted mb-4 fs-5')}
          <div class="howto-chips">
            <span class="howto-chip"><i class="bi bi-stopwatch" aria-hidden="true"></i> {sp('reg-chip-1', 'About 2 minutes, once', 'Ca. 2 Minuten, einmalig', 'Sekitar 2 menit, sekali saja')}</span>
            <span class="howto-chip"><i class="bi bi-key" aria-hidden="true"></i> {sp('reg-chip-2', 'No password', 'Kein Passwort', 'Tanpa kata sandi')}</span>
            <span class="howto-chip"><i class="bi bi-phone" aria-hidden="true"></i> {sp('reg-chip-3', 'No app download', 'Kein App-Download', 'Tanpa unduh aplikasi')}</span>
          </div>
        </div>
      </div>
    </div>
  </header>

  <!-- --- Step-by-step --- -->
  <section class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      <div class="howto-steps">
          <div class="howto-phase">{sp('reg-phase-1', 'Phase 1 · One-time setup', 'Phase 1 · Einmalige Einrichtung', 'Fase 1 · Pengaturan satu kali')}</div>
          {s1}
          {s2}
          {s3}
          {s4}
          {s5}
          <div class="howto-phase">{sp('reg-phase-2', 'Phase 2 · Everyday use', 'Phase 2 · Im Alltag', 'Fase 2 · Penggunaan sehari-hari')}</div>
          {s6}
      </div>
    </div>
  </section>

  <!-- --- Security levels --- -->
  <section class="py-5">
    <div class="container">
      {section_head('reg-lvl',
          ('Security levels', 'Sicherheitsstufen', 'Tingkat keamanan'),
          ('The right protection for every request', 'Der passende Schutz für jedes Anliegen', 'Perlindungan yang tepat untuk setiap permintaan'),
          ('You decide which actions need which confirmation. A typical setup:',
           'Sie legen fest, welche Aktionen welche Bestätigung brauchen. Eine typische Einstellung:',
           'Anda menentukan tindakan mana yang memerlukan konfirmasi apa. Contoh pengaturan umum:'))}
      <div class="level-table-wrap">
        <table class="level-table">
          <thead>
            <tr>
              <th scope="col">{sp('reg-lvl-h1', 'Request', 'Anliegen', 'Permintaan')}</th>
              <th scope="col">{sp('reg-lvl-h2', 'Examples', 'Beispiele', 'Contoh')}</th>
              <th scope="col">{sp('reg-lvl-h3', 'Required', 'Erforderlich', 'Yang diperlukan')}</th>
            </tr>
          </thead>
          <tbody>
            {level_row(1, ('Information', 'Auskünfte', 'Informasi'),
                       ('Bill amount, contract details, appointment times', 'Rechnungsbetrag, Vertragsdaten, Termine', 'Jumlah tagihan, detail kontrak, jadwal janji temu'),
                       ('Linked chat', 'Verknüpfter Chat', 'Chat yang terhubung'))}
            {level_row(2, ('Bookings &amp; changes', 'Buchungen &amp; Änderungen', 'Pemesanan &amp; perubahan'),
                       ('Book appointments, change tariffs, returns', 'Termine buchen, Tarif wechseln, Rücksendungen', 'Membuat janji, ganti paket, retur barang'),
                       ('Linked chat + confirmation by button', 'Verknüpfter Chat + Bestätigung per Button', 'Chat terhubung + konfirmasi lewat tombol'))}
            {level_row(3, ('Sensitive actions', 'Sensible Vorgänge', 'Tindakan sensitif'),
                       ('Payments, bank details, change of address', 'Zahlungen, Bankverbindung, Adressänderung', 'Pembayaran, data rekening, perubahan alamat'),
                       ('+ fingerprint / Face ID (passkey), optionally reviewed by staff', '+ Fingerabdruck / Face ID (Passkey), optional Prüfung durch Mitarbeitende', '+ sidik jari / Face ID (passkey), opsional diperiksa petugas'))}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- --- WhatsApp vs Telegram registration --- -->
  <section class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      {section_head('reg-ch',
          ('Two channels, one flow', 'Zwei Kanäle, ein Ablauf', 'Dua saluran, satu alur'),
          ('What differs between WhatsApp and Telegram', 'Was bei WhatsApp und Telegram anders ist', 'Perbedaan antara WhatsApp dan Telegram'),
          ('The flow is the same for your customers. Under the hood, we use the strengths of each platform.',
           'Für Ihre Kunden ist der Ablauf gleich. Im Hintergrund nutzen wir die Stärken der jeweiligen Plattform.',
           'Bagi pelanggan Anda alurnya sama. Di balik layar, kami memanfaatkan kelebihan masing-masing platform.'))}
      <div class="row g-4">
        {channel_card('bi-whatsapp', 'channel-wa', 'reg-ch-wa', ('WhatsApp', 'WhatsApp', 'WhatsApp'), [
            ('<strong>Start:</strong> wa.me link or QR code with a pre-filled message containing the linking code.', '<strong>Start:</strong> wa.me-Link oder QR-Code mit vorausgefüllter Nachricht samt Verknüpfungscode.', '<strong>Mulai:</strong> tautan wa.me atau kode QR dengan pesan yang sudah terisi, termasuk kode penghubung.'),
            ('<strong>Phone number:</strong> transmitted automatically with every message – verified by WhatsApp.', '<strong>Telefonnummer:</strong> kommt mit jeder Nachricht automatisch mit – von WhatsApp verifiziert.', '<strong>Nomor telepon:</strong> terkirim otomatis bersama setiap pesan – diverifikasi oleh WhatsApp.'),
            ('<strong>Opt-in:</strong> required before you send messages on your own initiative, e.g. reminders.', '<strong>Opt-in:</strong> nötig, bevor Sie von sich aus schreiben, z.&nbsp;B. für Erinnerungen.', '<strong>Opt-in:</strong> wajib sebelum Anda mengirim pesan atas inisiatif sendiri, misalnya pengingat.'),
            ('<strong>24-hour window:</strong> free replies for 24 hours after the customer’s last message, otherwise approved templates.', '<strong>24-Stunden-Fenster:</strong> freie Antworten bis 24 Stunden nach der letzten Kundennachricht, danach freigegebene Vorlagen.', '<strong>Jendela 24 jam:</strong> balasan bebas hingga 24 jam setelah pesan terakhir pelanggan, setelah itu memakai template yang disetujui.'),
        ])}
        {channel_card('bi-telegram', 'channel-tg', 'reg-ch-tg', ('Telegram', 'Telegram', 'Telegram'), [
            ('<strong>Start:</strong> t.me deep link or QR code – the linking code travels as a start parameter.', '<strong>Start:</strong> t.me-Deep-Link oder QR-Code – der Verknüpfungscode wird als Startparameter übergeben.', '<strong>Mulai:</strong> deep link t.me atau kode QR – kode penghubung dikirim sebagai parameter start.'),
            ('<strong>Phone number:</strong> only if the customer shares it – with one tap on “Share contact”.', '<strong>Telefonnummer:</strong> nur, wenn der Kunde sie teilt – mit einem Tipp auf „Kontakt teilen“.', '<strong>Nomor telepon:</strong> hanya jika pelanggan membagikannya – cukup satu ketukan pada "Bagikan kontak".'),
            ('<strong>Stable user ID:</strong> the link survives a change of phone number.', '<strong>Feste Nutzer-ID:</strong> Die Verknüpfung bleibt auch bei neuer Telefonnummer bestehen.', '<strong>ID pengguna tetap:</strong> tautan tetap berlaku meski nomor telepon berganti.'),
            ('<strong>Messages:</strong> the bot can only write after the customer has started the chat.', '<strong>Nachrichten:</strong> Der Bot kann erst schreiben, nachdem der Kunde den Chat gestartet hat.', '<strong>Pesan:</strong> bot baru bisa menulis setelah pelanggan memulai chat.'),
        ])}
      </div>
    </div>
  </section>

  <!-- --- FAQ --- -->
  <section class="py-5">
    <div class="container">
      {section_head('reg-faq', ('FAQ', 'FAQ', 'FAQ'), ('Good to know', 'Gut zu wissen', 'Perlu diketahui'))}
      <div class="faq-list">
        {faq(1, ('Does the customer need a password or a new app?', 'Braucht der Kunde ein Passwort oder eine neue App?', 'Apakah pelanggan perlu kata sandi atau aplikasi baru?'),
             ('No. WhatsApp or Telegram is enough. For sensitive actions, the customer confirms with the fingerprint or Face ID of their own phone – there is nothing to remember.',
              'Nein. WhatsApp oder Telegram genügen. Für sensible Aktionen bestätigt der Kunde mit Fingerabdruck oder Face ID seines eigenen Smartphones – merken muss er sich nichts.',
              'Tidak. WhatsApp atau Telegram sudah cukup. Untuk tindakan sensitif, pelanggan mengonfirmasi dengan sidik jari atau Face ID di ponselnya sendiri – tidak ada yang perlu diingat.'), True)}
        {faq(2, ('What if someone takes over the customer’s messenger account?', 'Was, wenn jemand das Messenger-Konto des Kunden übernimmt?', 'Bagaimana jika seseorang mengambil alih akun messenger pelanggan?'),
             ('Messenger accounts can be hijacked, for example through a SIM swap or a tricked verification code. That is why changes always need a confirmation and sensitive actions require the passkey – it is bound to the customer’s device and is not transferred with the account. Signals such as a changed phone number pause the link until the customer is verified again.',
              'Messenger-Konten können gekapert werden, etwa durch SIM-Tausch oder einen erschlichenen Bestätigungscode. Deshalb brauchen Änderungen immer eine Bestätigung und sensible Aktionen den Passkey – er ist an das Gerät des Kunden gebunden und wandert nicht mit dem Konto mit. Signale wie eine geänderte Telefonnummer setzen die Verknüpfung aus, bis der Kunde erneut bestätigt ist.',
              'Akun messenger bisa dibajak, misalnya lewat penggantian SIM atau kode verifikasi yang dicuri. Karena itu perubahan selalu memerlukan konfirmasi dan tindakan sensitif memerlukan passkey – passkey terikat pada perangkat pelanggan dan tidak ikut berpindah bersama akun. Tanda seperti nomor telepon yang berubah akan menangguhkan tautan sampai pelanggan diverifikasi ulang.'))}
        {faq(3, ('What happens if the customer gets a new phone or number?', 'Was passiert bei neuem Smartphone oder neuer Nummer?', 'Bagaimana jika pelanggan ganti ponsel atau nomor?'),
             ('New phone, same number: the chat stays linked; the passkey is set up again via a secure link if needed. New number: the customer links again via the QR code on the next letter or in the portal – the old link is removed.',
              'Neues Smartphone, gleiche Nummer: Der Chat bleibt verknüpft, der Passkey wird bei Bedarf über einen sicheren Link neu eingerichtet. Neue Nummer: Der Kunde verknüpft sich erneut über den QR-Code im nächsten Brief oder im Portal – die alte Verknüpfung wird entfernt.',
              'Ponsel baru, nomor sama: chat tetap terhubung; passkey dapat diatur ulang lewat tautan aman bila perlu. Nomor baru: pelanggan menghubungkan ulang melalui kode QR di surat berikutnya atau di portal – tautan lama dihapus.'))}
        {faq(4, ('Can relatives help an older customer?', 'Können Angehörige einem älteren Kunden helfen?', 'Bisakah keluarga membantu pelanggan lanjut usia?'),
             ('Yes. By default each chat is linked to exactly one customer account. If the customer agrees, a relative or carer can be linked as an authorised representative – with clearly defined rights.',
              'Ja. Standardmäßig ist jeder Chat mit genau einem Kundenkonto verknüpft. Wenn der Kunde zustimmt, kann ein Angehöriger oder Betreuer als Bevollmächtigter verknüpft werden – mit klar festgelegten Rechten.',
              'Ya. Secara bawaan setiap chat terhubung dengan tepat satu akun pelanggan. Jika pelanggan setuju, anggota keluarga atau pendamping dapat dihubungkan sebagai kuasa – dengan hak yang ditetapkan dengan jelas.'))}
        {faq(5, ('Can the customer withdraw consent?', 'Kann der Kunde seine Einwilligung widerrufen?', 'Bisakah pelanggan mencabut persetujuannya?'),
             ('At any time. A short “Stop” in the chat is enough – the link is removed and no further messages are sent.',
              'Jederzeit. Ein kurzes „Stopp“ im Chat genügt – die Verknüpfung wird entfernt und es kommen keine weiteren Nachrichten.',
              'Kapan saja. Cukup kirim "Stop" di chat – tautan dihapus dan tidak ada pesan lagi yang dikirim.'))}
        {faq(6, ('Does the existing portal remain available?', 'Bleibt das bestehende Portal erhalten?', 'Apakah portal yang ada tetap tersedia?'),
             (f'Of course. {PRODUCT} is an additional channel – customers who prefer the portal, the app or email can keep using them.',
              f'Selbstverständlich. {PRODUCT} ist ein zusätzlicher Kanal – wer lieber das Portal, die App oder E-Mail nutzt, kann das weiterhin tun.',
              f'Tentu saja. {PRODUCT} adalah saluran tambahan – pelanggan yang lebih suka portal, aplikasi, atau email tetap bisa menggunakannya.'))}
      </div>
    </div>
  </section>

  <!-- --- CTA --- -->
  <section class="py-5 bg-main text-center border-top border-width border-color">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-lg-8">
          {tx('h2', 'reg-cta-title', 'Want to see the registration live?', 'Möchten Sie die Registrierung live sehen?', 'Ingin melihat registrasi secara langsung?', 'display-5 fw-extrabold mb-3')}
          {tx('p', 'reg-cta-sub', 'We’ll show you the complete flow – with your own systems and on your own phone – in a demo.', 'Wir zeigen Ihnen den kompletten Ablauf in einer Demo – mit Ihren Systemen und auf Ihrem eigenen Smartphone.', 'Kami tunjukkan seluruh alurnya dalam demo – dengan sistem Anda dan di ponsel Anda sendiri.', 'lead text-muted mb-4')}
          <div class="d-flex flex-column flex-sm-row justify-content-center gap-3">
            {btn_book_demo('btn btn-primary-custom px-4 py-3')}
            <a class="btn btn-secondary-custom px-4 py-3" href="index.html"><i class="bi bi-arrow-left me-2" aria-hidden="true"></i>{sp('reg-cta-back', 'Back to overview', 'Zurück zur Übersicht', 'Kembali ke ringkasan')}</a>
          </div>
        </div>
      </div>
    </div>
  </section>
'''
    page('registrierung.html', f'Registration | {PRODUCT}',
         'How customers link their WhatsApp or Telegram chat to their customer account – by QR code, without a password or app download.',
         body, active='reg')
