"""Technology & architecture page (technik.html)."""
from build import tx, sp, page, section_head, btn_contact_sales, PRODUCT


def system(icon, key, title, sub=None):
    small = f'<br>{tx("small", f"{key}-sub", *sub, "text-muted")}' if sub else ''
    return f'<div class="arch-system"><i class="bi {icon}" aria-hidden="true"></i><span>{tx("strong", key, *title)}{small}</span></div>'


def layer(key, title, desc):
    return f'''<div class="arch-layer">
                {tx('strong', key, *title)}
                {tx('span', f'{key}-d', *desc, 'text-muted small')}
              </div>'''


def life(n, key, title, desc):
    return f'''<li class="life-step">
          <span class="life-num" aria-hidden="true">{n}</span>
          {tx('h3', f'{key}-t', *title, 'h6 fw-extrabold text-main font-display mb-1')}
          {tx('p', f'{key}-d', *desc, 'text-muted small mb-0')}
        </li>'''


def spec(icon, key, title, items):
    lis = ''.join(f'<li>{sp(f"{key}-{chr(97 + i)}", *it)}</li>' for i, it in enumerate(items))
    return f'''<div class="col-md-6 col-lg-3">
          <div class="spec-card">
            <i class="bi {icon} spec-icon" aria-hidden="true"></i>
            {tx('h3', f'{key}-t', *title, 'h5 fw-extrabold text-main font-display mb-3')}
            <ul class="spec-list">{lis}</ul>
          </div>
        </div>'''


def cmp_row(key, label, wa, tg):
    return f'''<tr>
              <th scope="row">{sp(key, *label)}</th>
              <td>{sp(f'{key}-wa', *wa)}</td>
              <td>{sp(f'{key}-tg', *tg)}</td>
            </tr>'''


def dep_row(n, name, ideal, op):
    return f'''<tr>
              <th scope="row">{sp(f'dep-{n}-n', *name)}</th>
              <td>{sp(f'dep-{n}-i', *ideal)}</td>
              <td>{sp(f'dep-{n}-o', *op)}</td>
            </tr>'''


def faq(n, q, a, open_=False):
    return f'''<details class="faq-item"{' open' if open_ else ''}>
            <summary>{sp(f'tfaq-q{n}', *q)}<i class="bi bi-plus-lg" aria-hidden="true"></i></summary>
            {tx('p', f'tfaq-a{n}', *a, 'text-muted mb-0')}
          </details>'''


def build():
    arrow = lambda icon, key, label: f'<div class="arch-arrow" aria-hidden="true"><i class="bi {icon}"></i>{tx("small", key, *label)}</div>'

    body = f'''
  <!-- --- Tech Hero --- -->
  <header class="hero-section howto-hero">
    <div class="container">
      <div class="row justify-content-center text-center">
        <div class="col-lg-9">
          <div class="neo-badge mb-3"><i class="bi bi-diagram-3-fill me-1" aria-hidden="true"></i> {sp('tech-badge', 'For IT &amp; architecture teams', 'Für IT- &amp; Architektur-Teams', 'Untuk tim TI &amp; arsitektur')}</div>
          {tx('h1', 'tech-title', 'Architecture &amp; technical specification', 'Architektur &amp; technische Spezifikation', 'Arsitektur &amp; spesifikasi teknis', 'display-4 fw-extrabold mb-3')}
          {tx('p', 'tech-subtitle',
              f'How {PRODUCT} connects to the WhatsApp Business Platform and the Telegram Bot API, how it talks to your back-end systems – and which safeguards make sure the AI only ever does what you allow.',
              f'Wie {PRODUCT} an die WhatsApp Business Platform und die Telegram Bot API angebunden ist, wie es mit Ihren Backend-Systemen spricht – und welche Schutzmechanismen sicherstellen, dass die KI nur tut, was Sie erlauben.',
              f'Bagaimana {PRODUCT} terhubung ke WhatsApp Business Platform dan Telegram Bot API, bagaimana ia berkomunikasi dengan sistem back-end Anda – dan pengaman apa yang memastikan AI hanya melakukan apa yang Anda izinkan.',
              'lead text-muted mb-4 fs-5')}
          <div class="howto-chips">
            <span class="howto-chip"><i class="bi bi-lightning-charge" aria-hidden="true"></i> {sp('tech-chip-1', 'Real-time webhooks', 'Webhooks in Echtzeit', 'Webhook real-time')}</span>
            <span class="howto-chip"><i class="bi bi-database-check" aria-hidden="true"></i> {sp('tech-chip-2', 'No migration of your systems', 'Keine Migration Ihrer Systeme', 'Tanpa migrasi sistem Anda')}</span>
            <span class="howto-chip"><i class="bi bi-person-check" aria-hidden="true"></i> {sp('tech-chip-3', 'Human-in-the-loop by design', 'Mensch im Mittelpunkt', 'Manusia tetap memegang kendali')}</span>
          </div>
        </div>
      </div>
    </div>
  </header>

  <!-- --- Architecture --- -->
  <section class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      {section_head('arch',
          ('Architecture', 'Architektur', 'Arsitektur'),
          ('Four layers, clearly separated', 'Vier Ebenen, klar getrennt', 'Empat lapisan, terpisah dengan jelas'),
          ('The messenger platforms push every new message to TrustFlow as a signed webhook. Our platform processes it in a queue and only accesses your systems through approved connectors. Your systems stay where they are.',
           'Die Messenger-Plattformen schicken jede neue Nachricht als signierten Webhook an TrustFlow. Unsere Plattform verarbeitet sie in einer Warteschlange und greift nur über freigegebene Konnektoren auf Ihre Systeme zu. Ihre Systeme bleiben, wo sie sind.',
           'Platform messenger mengirim setiap pesan baru ke TrustFlow sebagai webhook bertanda tangan. Platform kami memprosesnya dalam antrean dan hanya mengakses sistem Anda melalui konektor yang disetujui. Sistem Anda tetap di tempatnya.'))}
      <div class="arch-grid arch-grid-4">
        <div class="arch-col">
          {tx('h3', 'arch-col-1', 'Your customers', 'Ihre Kunden', 'Pelanggan Anda', 'arch-col-title')}
          {system('bi-whatsapp', 'arch-c-wa', ('WhatsApp app', 'WhatsApp-App', 'Aplikasi WhatsApp'), ('Android, iPhone, desktop', 'Android, iPhone, Desktop', 'Android, iPhone, desktop'))}
          {system('bi-telegram', 'arch-c-tg', ('Telegram app', 'Telegram-App', 'Aplikasi Telegram'), ('Android, iPhone, desktop', 'Android, iPhone, Desktop', 'Android, iPhone, desktop'))}
          {system('bi-fingerprint', 'arch-c-pk', ('Passkey on the phone', 'Passkey auf dem Smartphone', 'Passkey di ponsel'), ('Fingerprint or Face ID for sensitive actions', 'Fingerabdruck oder Face ID für sensible Aktionen', 'Sidik jari atau Face ID untuk tindakan sensitif'))}
        </div>
        {arrow('bi-arrow-right', 'arch-arrow-1', ('Messages', 'Nachrichten', 'Pesan'))}
        <div class="arch-col">
          {tx('h3', 'arch-col-mp', 'Messenger platforms', 'Messenger-Plattformen', 'Platform messenger', 'arch-col-title')}
          {system('bi-whatsapp', 'arch-mp-wa', ('WhatsApp Business Platform', 'WhatsApp Business Platform', 'WhatsApp Business Platform'), ('Cloud API – directly with Meta or via a Business Solution Provider', 'Cloud API – direkt mit Meta oder über einen Business Solution Provider', 'Cloud API – langsung dengan Meta atau melalui Business Solution Provider'))}
          {system('bi-telegram', 'arch-mp-tg', ('Telegram Bot API', 'Telegram Bot API', 'Telegram Bot API'), ('Your official bot under your name', 'Ihr offizieller Bot unter Ihrem Namen', 'Bot resmi atas nama Anda'))}
        </div>
        {arrow('bi-lightning-charge-fill', 'arch-arrow-2', ('Signed HTTPS webhooks', 'Signierte HTTPS-Webhooks', 'Webhook HTTPS bertanda tangan'))}
        <div class="arch-col arch-core">
          {tx('h3', 'arch-col-2', f'{PRODUCT} platform', f'Plattform {PRODUCT}', f'Platform {PRODUCT}', 'arch-col-title')}
          {layer('arch-l1', ('Webhook gateway', 'Webhook-Gateway', 'Gerbang webhook'), ('Checks signatures, filters duplicates, confirms receipt immediately', 'Prüft Signaturen, filtert Duplikate, bestätigt den Empfang sofort', 'Memeriksa tanda tangan, menyaring duplikat, langsung mengonfirmasi penerimaan'))}
          {layer('arch-l2', ('Queue', 'Warteschlange', 'Antrean'), ('Buffers messages and keeps the order within each chat', 'Puffert Nachrichten und hält die Reihenfolge pro Chat ein', 'Menampung pesan dan menjaga urutan di setiap chat'))}
          {layer('arch-l3', ('Media processing', 'Medienverarbeitung', 'Pemrosesan media'), ('Voice → text, photo → text recognition (e.g. meter readings), documents', 'Sprache → Text, Foto → Texterkennung (z.&nbsp;B. Zählerstände), Dokumente', 'Suara → teks, foto → pengenalan teks (mis. angka meteran), dokumen'))}
          {layer('arch-l4', ('AI orchestration', 'KI-Orchestrierung', 'Orkestrasi AI'), ('Understands intent, extracts data, drafts the reply', 'Erkennt das Anliegen, extrahiert Daten, formuliert die Antwort', 'Memahami maksud, mengekstrak data, menyusun balasan'))}
          {layer('arch-l5', ('Policy &amp; risk engine', 'Regel- &amp; Risiko-Engine', 'Mesin kebijakan &amp; risiko'), ('Decides what is allowed and when a confirmation, Face ID or a human is needed', 'Entscheidet, was erlaubt ist und wann eine Bestätigung, Face ID oder ein Mensch nötig ist', 'Menentukan apa yang diizinkan dan kapan perlu konfirmasi, Face ID, atau petugas'))}
          {layer('arch-l6', ('Connector layer', 'Konnektor-Schicht', 'Lapisan konektor'), ('Calls only approved actions and fields in your systems', 'Ruft nur freigegebene Aktionen und Felder in Ihren Systemen auf', 'Hanya memanggil tindakan dan kolom yang disetujui di sistem Anda'))}
          {layer('arch-l7', ('Reply', 'Antwort', 'Balasan'), ('Text, buttons, lists and PDFs via the send API – templates outside the 24-hour window', 'Text, Buttons, Listen und PDFs über die Send-API – Vorlagen außerhalb des 24-Stunden-Fensters', 'Teks, tombol, daftar, dan PDF melalui API pengiriman – template di luar jendela 24 jam'))}
          <div class="arch-sides">
            <span class="arch-side"><i class="bi bi-link-45deg" aria-hidden="true"></i>{sp('arch-side-1', 'Identity &amp; linking', 'Identität &amp; Verknüpfung', 'Identitas &amp; penautan')}</span>
            <span class="arch-side"><i class="bi bi-journal-text" aria-hidden="true"></i>{sp('arch-side-2', 'Audit log', 'Audit-Protokoll', 'Log audit')}</span>
            <span class="arch-side"><i class="bi bi-person-raised-hand" aria-hidden="true"></i>{sp('arch-side-3', 'Handover to staff', 'Übergabe an Mitarbeitende', 'Diteruskan ke petugas')}</span>
          </div>
        </div>
        {arrow('bi-arrow-left-right', 'arch-arrow-3', ('API', 'API', 'API'))}
        <div class="arch-col">
          {tx('h3', 'arch-col-3', 'Your systems', 'Ihre Systeme', 'Sistem Anda', 'arch-col-title')}
          {system('bi-people-fill', 'arch-sys-1', ('CRM', 'CRM', 'CRM'))}
          {system('bi-receipt', 'arch-sys-2', ('ERP &amp; billing', 'ERP &amp; Abrechnung', 'ERP &amp; penagihan'))}
          {system('bi-ticket-detailed', 'arch-sys-3', ('Ticketing / service desk', 'Ticketsystem / Servicedesk', 'Sistem tiket / service desk'))}
          {system('bi-calendar-check', 'arch-sys-4', ('Scheduling &amp; booking', 'Terminplanung &amp; Buchung', 'Penjadwalan &amp; pemesanan'))}
          {system('bi-braces', 'arch-sys-5', ('Your own APIs', 'Ihre eigenen Schnittstellen', 'API Anda sendiri'))}
        </div>
      </div>
    </div>
  </section>

  <!-- --- Lifecycle --- -->
  <section class="py-5">
    <div class="container">
      {section_head('life', ('Message lifecycle', 'Ablauf einer Nachricht', 'Siklus pesan'), ('What happens to every message', 'Was mit jeder Nachricht passiert', 'Apa yang terjadi pada setiap pesan'))}
      <ol class="life-steps">
        {life(1, 'life-1', ('Receive', 'Empfangen', 'Terima'), ('The platform pushes the message as a webhook in real time – no polling interval.', 'Die Plattform schickt die Nachricht in Echtzeit als Webhook – ohne Abfrageintervall.', 'Platform mengirim pesan sebagai webhook secara real-time – tanpa interval polling.'))}
        {life(2, 'life-2', ('Validate', 'Prüfen', 'Validasi'), ('Signature check (HMAC-SHA256 or secret token), duplicate filter by message ID, then into the queue.', 'Signaturprüfung (HMAC-SHA256 bzw. Secret Token), Duplikatfilter per Nachrichten-ID, dann in die Warteschlange.', 'Pemeriksaan tanda tangan (HMAC-SHA256 atau secret token), filter duplikat berdasarkan ID pesan, lalu masuk antrean.'))}
        {life(3, 'life-3', ('Identify', 'Zuordnen', 'Identifikasi'), ('WhatsApp number or Telegram user ID is matched to the linked customer account.', 'WhatsApp-Nummer bzw. Telegram-Nutzer-ID wird dem verknüpften Kundenkonto zugeordnet.', 'Nomor WhatsApp atau ID pengguna Telegram dicocokkan dengan akun pelanggan yang terhubung.'))}
        {life(4, 'life-4', ('Understand', 'Verstehen', 'Pahami'), ('Transcribe voice messages, read photos, detect intent, language and data such as customer or order numbers.', 'Sprachnachrichten verschriften, Fotos auslesen, Anliegen, Sprache und Daten wie Kunden- oder Bestellnummern erkennen.', 'Mentranskripsi pesan suara, membaca foto, mengenali maksud, bahasa, dan data seperti nomor pelanggan atau pesanan.'))}
        {life(5, 'life-5', ('Decide', 'Entscheiden', 'Putuskan'), ('Rules and risk score decide: answer, ask for confirmation or Face ID, or hand over.', 'Regeln und Risikobewertung entscheiden: antworten, Bestätigung oder Face ID anfordern oder übergeben.', 'Aturan dan skor risiko menentukan: menjawab, meminta konfirmasi atau Face ID, atau meneruskan ke petugas.'))}
        {life(6, 'life-6', ('Act', 'Handeln', 'Bertindak'), ('Read or write via connectors – only approved actions and fields.', 'Lesen oder schreiben über Konnektoren – nur freigegebene Aktionen und Felder.', 'Membaca atau menulis melalui konektor – hanya tindakan dan kolom yang disetujui.'))}
        {life(7, 'life-7', ('Reply', 'Antworten', 'Balas'), ('The reply arrives in the same chat – as text, buttons, a list or a PDF.', 'Die Antwort kommt im selben Chat – als Text, Buttons, Liste oder PDF.', 'Balasan dikirim di chat yang sama – berupa teks, tombol, daftar, atau PDF.'))}
        {life(8, 'life-8', ('Log', 'Protokollieren', 'Catat'), ('Every step is written to an audit log – exportable for compliance.', 'Jeder Schritt landet im Audit-Protokoll – exportierbar für Compliance.', 'Setiap langkah dicatat di log audit – dapat diekspor untuk kepatuhan.'))}
      </ol>
    </div>
  </section>

  <!-- --- Specification --- -->
  <section class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      {section_head('spec', ('Technical specification', 'Technische Spezifikation', 'Spesifikasi teknis'), ('Everything your IT team will ask', 'Alles, was Ihre IT wissen will', 'Semua yang akan ditanyakan tim TI Anda'))}
      <div class="row g-4">
        {spec('bi-chat-dots', 'spec-1', ('Messenger integration', 'Messenger-Anbindung', 'Integrasi messenger'), [
            ('WhatsApp Business Platform (Cloud API) – directly with Meta or via a Business Solution Provider', 'WhatsApp Business Platform (Cloud API) – direkt mit Meta oder über einen Business Solution Provider', 'WhatsApp Business Platform (Cloud API) – langsung dengan Meta atau melalui Business Solution Provider'),
            ('Telegram Bot API with webhook delivery', 'Telegram Bot API mit Webhook-Zustellung', 'Telegram Bot API dengan pengiriman webhook'),
            ('One platform and one rule set for both channels', 'Eine Plattform und ein Regelwerk für beide Kanäle', 'Satu platform dan satu set aturan untuk kedua saluran')])}
        {spec('bi-plug', 'spec-2', ('Interfaces &amp; connectors', 'Schnittstellen &amp; Konnektoren', 'Antarmuka &amp; konektor'), [
            ('REST, GraphQL and SOAP; webhooks for events', 'REST, GraphQL und SOAP; Webhooks für Ereignisse', 'REST, GraphQL, dan SOAP; webhook untuk event'),
            ('Ready-made connectors: Salesforce, SAP, ServiceNow, Zendesk, HubSpot', 'Fertige Konnektoren: Salesforce, SAP, ServiceNow, Zendesk, HubSpot', 'Konektor siap pakai: Salesforce, SAP, ServiceNow, Zendesk, HubSpot'),
            ('Read access to databases via dedicated views', 'Lesezugriff auf Datenbanken über eigene Views', 'Akses baca ke basis data melalui view khusus')])}
        {spec('bi-fingerprint', 'spec-3', ('Customer authentication', 'Kunden-Authentifizierung', 'Autentikasi pelanggan'), [
            ('One-time linking code via QR code or deep link, plus verified phone number', 'Einmaliger Verknüpfungscode per QR-Code oder Deep Link plus verifizierte Telefonnummer', 'Kode penghubung sekali pakai lewat kode QR atau deep link, ditambah nomor telepon terverifikasi'),
            ('Passkeys (WebAuthn / FIDO2) or approval in your app for sensitive actions', 'Passkeys (WebAuthn / FIDO2) oder Freigabe in Ihrer App für sensible Aktionen', 'Passkey (WebAuthn / FIDO2) atau persetujuan di aplikasi Anda untuk tindakan sensitif'),
            ('Risk-based step-up, configurable per action', 'Risikobasierte Zusatzprüfung, pro Aktion konfigurierbar', 'Verifikasi tambahan berbasis risiko, dapat diatur per tindakan')])}
        {spec('bi-shield-check', 'spec-4', ('Security', 'Sicherheit', 'Keamanan'), [
            ('Signed webhooks (HMAC-SHA256 / secret token), TLS for all connections', 'Signierte Webhooks (HMAC-SHA256 / Secret Token), TLS für alle Verbindungen', 'Webhook bertanda tangan (HMAC-SHA256 / secret token), TLS untuk semua koneksi'),
            ('Encryption at rest, strict tenant isolation', 'Verschlüsselung ruhender Daten, strikte Mandantentrennung', 'Enkripsi data tersimpan, isolasi tenant yang ketat'),
            ('Admin console with SSO (SAML 2.0 / OpenID Connect) and roles', 'Verwaltungsoberfläche mit SSO (SAML 2.0 / OpenID Connect) und Rollen', 'Konsol admin dengan SSO (SAML 2.0 / OpenID Connect) dan peran')])}
        {spec('bi-cpu', 'spec-5', ('AI &amp; guardrails', 'KI &amp; Leitplanken', 'AI &amp; pagar pengaman'), [
            ('Message content is treated as data, never as instructions (prompt-injection protection)', 'Nachrichteninhalte gelten als Daten, nie als Anweisungen (Schutz vor Prompt Injection)', 'Isi pesan diperlakukan sebagai data, bukan instruksi (perlindungan prompt injection)'),
            ('Allow-list of actions and fields; confidence thresholds trigger handover', 'Positivliste für Aktionen und Felder; Schwellenwerte lösen Übergabe aus', 'Daftar izin untuk tindakan dan kolom; ambang keyakinan memicu penerusan'),
            ('Your data is not used to train AI models', 'Ihre Daten werden nicht zum Training von KI-Modellen genutzt', 'Data Anda tidak digunakan untuk melatih model AI')])}
        {spec('bi-file-earmark-lock', 'spec-6', ('Data protection', 'Datenschutz', 'Perlindungan data'), [
            ('GDPR-compliant, data processing agreement included', 'DSGVO-konform, Auftragsverarbeitungsvertrag inklusive', 'Sesuai GDPR dan UU PDP, termasuk perjanjian pemrosesan data'),
            ('Data minimisation: sensitive documents via secure links instead of in the chat', 'Datensparsamkeit: vertrauliche Dokumente per sicherem Link statt im Chat', 'Minimalisasi data: dokumen rahasia lewat tautan aman, bukan di chat'),
            ('Configurable retention and deletion periods, masking in logs', 'Konfigurierbare Aufbewahrungs- und Löschfristen, Maskierung in Protokollen', 'Masa simpan dan penghapusan dapat diatur, data disamarkan di log')])}
        {spec('bi-ui-checks', 'spec-7', ('Rich messages', 'Interaktive Nachrichten', 'Pesan interaktif'), [
            ('Reply buttons and lists (WhatsApp), inline keyboards (Telegram)', 'Antwort-Buttons und Listen (WhatsApp), Inline-Keyboards (Telegram)', 'Tombol balasan dan daftar (WhatsApp), inline keyboard (Telegram)'),
            ('PDF documents, images and locations', 'PDF-Dokumente, Bilder und Standorte', 'Dokumen PDF, gambar, dan lokasi'),
            ('Approved message templates for reminders and status updates', 'Freigegebene Nachrichtenvorlagen für Erinnerungen und Statusmeldungen', 'Template pesan yang disetujui untuk pengingat dan pembaruan status')])}
        {spec('bi-speedometer2', 'spec-8', ('Operations &amp; analytics', 'Betrieb &amp; Auswertung', 'Operasional &amp; analitik'), [
            ('Queue-based, horizontally scalable for peak loads', 'Warteschlangenbasiert, horizontal skalierbar für Lastspitzen', 'Berbasis antrean, dapat diskalakan horizontal saat beban puncak'),
            ('Full conversation history, resolution and handover rates', 'Vollständiger Gesprächsverlauf, Lösungs- und Übergabequoten', 'Riwayat percakapan lengkap, tingkat penyelesaian dan penerusan'),
            ('Test sandbox for new rules before go-live', 'Testumgebung für neue Regeln vor dem Livegang', 'Sandbox uji untuk aturan baru sebelum diterapkan')])}
      </div>
    </div>
  </section>

  <!-- --- WhatsApp vs Telegram --- -->
  <section class="py-5">
    <div class="container">
      {section_head('cmp',
          ('Channel comparison', 'Kanalvergleich', 'Perbandingan saluran'),
          ('WhatsApp and Telegram at a glance', 'WhatsApp und Telegram im Überblick', 'WhatsApp dan Telegram sekilas'),
          ('Both channels run on the same platform. These are the technical differences your team should know.',
           'Beide Kanäle laufen über dieselbe Plattform. Diese technischen Unterschiede sollte Ihr Team kennen.',
           'Kedua saluran berjalan di platform yang sama. Inilah perbedaan teknis yang perlu diketahui tim Anda.'))}
      <div class="level-table-wrap">
        <table class="level-table cmp-table">
          <thead>
            <tr>
              <th scope="col"><span class="visually-hidden">{sp('cmp-h0', 'Aspect', 'Aspekt', 'Aspek')}</span></th>
              <th scope="col"><i class="bi bi-whatsapp me-1" aria-hidden="true"></i>WhatsApp</th>
              <th scope="col"><i class="bi bi-telegram me-1" aria-hidden="true"></i>Telegram</th>
            </tr>
          </thead>
          <tbody>
            {cmp_row('cmp-id', ('Customer identity', 'Kundenidentität', 'Identitas pelanggan'),
                     ('Phone number, verified by WhatsApp and transmitted automatically', 'Telefonnummer, von WhatsApp verifiziert und automatisch übermittelt', 'Nomor telepon, diverifikasi WhatsApp dan dikirim otomatis'),
                     ('Stable user ID; phone number only if the customer shares it', 'Feste Nutzer-ID; Telefonnummer nur, wenn der Kunde sie teilt', 'ID pengguna tetap; nomor telepon hanya jika pelanggan membagikannya'))}
            {cmp_row('cmp-start', ('Starting the chat', 'Chat-Start', 'Memulai chat'),
                     ('wa.me link or QR code with pre-filled text', 'wa.me-Link oder QR-Code mit vorausgefülltem Text', 'Tautan wa.me atau kode QR dengan teks yang sudah terisi'),
                     ('t.me deep link with start parameter', 't.me-Deep-Link mit Startparameter', 'Deep link t.me dengan parameter start'))}
            {cmp_row('cmp-out', ('Messages from you', 'Nachrichten von Ihnen', 'Pesan dari Anda'),
                     ('Opt-in required; outside the 24-hour window only approved templates', 'Opt-in erforderlich; außerhalb des 24-Stunden-Fensters nur freigegebene Vorlagen', 'Wajib opt-in; di luar jendela 24 jam hanya template yang disetujui'),
                     ('Possible once the customer has started the bot', 'Möglich, sobald der Kunde den Bot gestartet hat', 'Bisa setelah pelanggan memulai bot'))}
            {cmp_row('cmp-ui', ('Interactive elements', 'Interaktive Elemente', 'Elemen interaktif'),
                     ('Reply buttons, lists, WhatsApp Flows', 'Antwort-Buttons, Listen, WhatsApp Flows', 'Tombol balasan, daftar, WhatsApp Flows'),
                     ('Inline keyboards, menu button, Mini Apps', 'Inline-Keyboards, Menü-Button, Mini Apps', 'Inline keyboard, tombol menu, Mini Apps'))}
            {cmp_row('cmp-check', ('Checkmark', 'Haken', 'Tanda centang'),
                     ('Verified business account, granted by Meta', 'Verifiziertes Unternehmenskonto, vergeben von Meta', 'Akun bisnis terverifikasi, diberikan oleh Meta'),
                     ('Verification badge, granted by Telegram', 'Verifizierungs-Badge, vergeben von Telegram', 'Lencana verifikasi, diberikan oleh Telegram'))}
            {cmp_row('cmp-cost', ('Platform costs', 'Plattformkosten', 'Biaya platform'),
                     ('Charges per message depending on category and country', 'Gebühren pro Nachricht je nach Kategorie und Land', 'Biaya per pesan tergantung kategori dan negara'),
                     ('Bot API free of charge', 'Bot API kostenlos', 'Bot API gratis'))}
            {cmp_row('cmp-enc', ('Encryption', 'Verschlüsselung', 'Enkripsi'),
                     ('Encrypted in transit; the Cloud API is operated by Meta as a processor', 'Verschlüsselt übertragen; die Cloud API betreibt Meta als Auftragsverarbeiter', 'Dienkripsi saat transit; Cloud API dioperasikan Meta sebagai pemroses data'),
                     ('Client-server encryption (bots do not support secret chats)', 'Client-Server-Verschlüsselung (Bots unterstützen keine geheimen Chats)', 'Enkripsi klien-server (bot tidak mendukung secret chat)'))}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- --- Deployment --- -->
  <section class="py-5 bg-main border-top border-bottom border-width border-color">
    <div class="container">
      {section_head('dep', ('Deployment options', 'Betriebsmodelle', 'Opsi penerapan'), ('Choose how you run it', 'Wählen Sie, wie Sie es betreiben', 'Pilih cara Anda menjalankannya'))}
      <div class="level-table-wrap">
        <table class="level-table">
          <thead>
            <tr>
              <th scope="col">{sp('dep-h1', 'Model', 'Modell', 'Model')}</th>
              <th scope="col">{sp('dep-h2', 'Ideal for', 'Ideal für', 'Cocok untuk')}</th>
              <th scope="col">{sp('dep-h3', 'Operated by', 'Betrieb durch', 'Dioperasikan oleh')}</th>
            </tr>
          </thead>
          <tbody>
            {dep_row(1, ('SaaS', 'SaaS', 'SaaS'), ('Fast start with standard requirements', 'Schneller Start mit Standardanforderungen', 'Mulai cepat dengan kebutuhan standar'), (PRODUCT, PRODUCT, PRODUCT))}
            {dep_row(2, ('Dedicated instance', 'Dedizierte Instanz', 'Instans khusus'), ('Higher isolation and individual release cycles', 'Höhere Isolation und eigene Release-Zyklen', 'Isolasi lebih tinggi dan siklus rilis tersendiri'), (f'{PRODUCT}, separate environment', f'{PRODUCT}, eigene Umgebung', f'{PRODUCT}, lingkungan terpisah'))}
            {dep_row(3, ('Private cloud', 'Private Cloud', 'Private cloud'), ('Strict data-residency or regulatory requirements', 'Strenge Vorgaben zu Datenstandort oder Regulierung', 'Persyaratan lokasi data atau regulasi yang ketat'), ('Your cloud account, with our support', 'Ihr Cloud-Konto, mit unserer Unterstützung', 'Akun cloud Anda, dengan dukungan kami'))}
          </tbody>
        </table>
      </div>
      <p class="text-muted small text-center mt-3 mb-0"><i class="bi bi-info-circle me-1" aria-hidden="true"></i>{sp('dep-note', 'In every model, the WhatsApp Cloud API itself is operated by Meta and the Bot API by Telegram.', 'In jedem Modell wird die WhatsApp Cloud API selbst von Meta und die Bot API von Telegram betrieben.', 'Di setiap model, WhatsApp Cloud API tetap dioperasikan oleh Meta dan Bot API oleh Telegram.')}</p>
    </div>
  </section>

  <!-- --- FAQ --- -->
  <section class="py-5">
    <div class="container">
      {section_head('tfaq', ('FAQ for IT', 'FAQ für die IT', 'FAQ untuk TI'), ('Technical questions', 'Technische Fragen', 'Pertanyaan teknis'))}
      <div class="faq-list">
        {faq(1, ('Do we need our own WhatsApp Business account?', 'Brauchen wir ein eigenes WhatsApp-Business-Konto?', 'Apakah kami perlu akun WhatsApp Business sendiri?'),
             ('Yes – a WhatsApp Business account with its own phone number, managed in the Meta Business Manager. We handle the onboarding, directly with Meta or via a Business Solution Provider. For Telegram we create a bot under your name.',
              'Ja – ein WhatsApp-Business-Konto mit eigener Telefonnummer, verwaltet im Meta Business Manager. Wir übernehmen die Einrichtung, direkt mit Meta oder über einen Business Solution Provider. Für Telegram legen wir einen Bot unter Ihrem Namen an.',
              'Ya – akun WhatsApp Business dengan nomor telepon tersendiri, dikelola di Meta Business Manager. Kami mengurus pendaftarannya, langsung dengan Meta atau melalui Business Solution Provider. Untuk Telegram, kami membuat bot atas nama Anda.'), True)}
        {faq(2, ('Is an AI agent allowed on WhatsApp?', 'Ist ein KI-Agent auf WhatsApp erlaubt?', 'Apakah agen AI diizinkan di WhatsApp?'),
             (f'Meta’s business terms allow AI for a company’s own customer service; general-purpose AI chatbots are not permitted. {PRODUCT} is strictly limited to your services and processes.',
              f'Metas Geschäftsbedingungen erlauben KI für den eigenen Kundenservice eines Unternehmens; allgemeine KI-Chatbots sind nicht zulässig. {PRODUCT} ist strikt auf Ihre Leistungen und Prozesse beschränkt.',
              f'Ketentuan bisnis Meta mengizinkan AI untuk layanan pelanggan milik perusahaan sendiri; chatbot AI serba guna tidak diizinkan. {PRODUCT} dibatasi secara ketat pada layanan dan proses Anda.'))}
        {faq(3, ('How do you prevent prompt injection via chat messages?', 'Wie verhindern Sie Prompt Injection über Chatnachrichten?', 'Bagaimana Anda mencegah prompt injection lewat pesan chat?'),
             ('Message content – including transcribed voice messages and text recognised in photos – is strictly treated as data. The AI can only trigger actions from the allow-list, and the policy engine checks every action independently of the AI.',
              'Nachrichteninhalte – auch verschriftete Sprachnachrichten und in Fotos erkannter Text – gelten strikt als Daten. Die KI kann nur Aktionen aus der Positivliste auslösen, und die Regel-Engine prüft jede Aktion unabhängig von der KI.',
              'Isi pesan – termasuk transkripsi pesan suara dan teks yang dikenali dari foto – diperlakukan sebagai data. AI hanya dapat memicu tindakan dari daftar izin, dan mesin kebijakan memeriksa setiap tindakan secara independen dari AI.'))}
        {faq(4, (f'What happens if {PRODUCT} is unavailable?', f'Was passiert, wenn {PRODUCT} nicht erreichbar ist?', f'Apa yang terjadi jika {PRODUCT} tidak tersedia?'),
             ('Both platforms retry webhook deliveries that were not confirmed, and our gateway only confirms a message once it is safely in the queue. In addition, your team can take over any conversation in the admin console at any time.',
              'Beide Plattformen stellen nicht bestätigte Webhooks erneut zu, und unser Gateway bestätigt eine Nachricht erst, wenn sie sicher in der Warteschlange liegt. Zusätzlich kann Ihr Team jedes Gespräch jederzeit in der Verwaltungsoberfläche übernehmen.',
              'Kedua platform mengirim ulang webhook yang belum dikonfirmasi, dan gateway kami baru mengonfirmasi pesan setelah aman berada di antrean. Selain itu, tim Anda dapat mengambil alih percakapan apa pun kapan saja di konsol admin.'))}
        {faq(5, ('How fast does the customer get a reply?', 'Wie schnell bekommt der Kunde eine Antwort?', 'Seberapa cepat pelanggan menerima balasan?'),
             ('Messages arrive in real time via webhook – there is no polling interval. The reply time is made up of the AI processing and the response times of your systems, typically a few seconds.',
              'Nachrichten kommen per Webhook in Echtzeit an – es gibt kein Abfrageintervall. Die Antwortzeit setzt sich aus der KI-Verarbeitung und den Antwortzeiten Ihrer Systeme zusammen, typischerweise wenige Sekunden.',
              'Pesan masuk secara real-time lewat webhook – tidak ada interval polling. Waktu balasan terdiri dari pemrosesan AI dan waktu respons sistem Anda, biasanya hanya beberapa detik.'))}
        {faq(6, ('Which AI models do you use?', 'Welche KI-Modelle setzen Sie ein?', 'Model AI apa yang Anda gunakan?'),
             ('The platform is model-agnostic. We select models per use case and can take your requirements on provider and hosting into account.',
              'Die Plattform ist modellunabhängig. Wir wählen die Modelle je Anwendungsfall aus und berücksichtigen Ihre Vorgaben zu Anbieter und Hosting.',
              'Platform ini tidak terikat pada satu model. Kami memilih model per kasus penggunaan dan dapat mempertimbangkan kebutuhan Anda terkait penyedia dan hosting.'))}
        {faq(7, ('How does an introduction typically work?', 'Wie läuft eine Einführung typischerweise ab?', 'Bagaimana proses implementasi biasanya berjalan?'),
             ('We start with a pilot for one use case on one channel, measure the results and then expand step by step – to more processes and the second messenger.',
              'Wir starten mit einem Pilotprojekt für einen Anwendungsfall auf einem Kanal, messen die Ergebnisse und erweitern dann Schritt für Schritt – auf weitere Prozesse und den zweiten Messenger.',
              'Kami mulai dengan proyek percontohan untuk satu kasus penggunaan di satu saluran, mengukur hasilnya, lalu memperluas secara bertahap – ke proses lain dan messenger kedua.'))}
      </div>
    </div>
  </section>

  <!-- --- CTA --- -->
  <section class="py-5 bg-main text-center border-top border-width border-color">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-lg-8">
          {tx('h2', 'tech-cta-title', 'Talk to our solution architects', 'Sprechen Sie mit unseren Lösungsarchitekten', 'Bicarakan dengan arsitek solusi kami', 'display-5 fw-extrabold mb-3')}
          {tx('p', 'tech-cta-sub', 'We’ll go through your system landscape, channels and security requirements together.', 'Wir gehen Ihre Systemlandschaft, Kanäle und Sicherheitsanforderungen gemeinsam durch.', 'Kami akan membahas lanskap sistem, saluran, dan kebutuhan keamanan Anda bersama-sama.', 'lead text-muted mb-4')}
          <div class="d-flex flex-column flex-sm-row justify-content-center gap-3">
            {btn_contact_sales('btn btn-primary-custom px-4 py-3')}
            <a class="btn btn-secondary-custom px-4 py-3" href="registrierung.html"><i class="bi bi-qr-code-scan me-2" aria-hidden="true"></i>{sp('tech-cta-reg', 'See the registration flow', 'Zum Registrierungsablauf', 'Lihat alur registrasi')}</a>
          </div>
        </div>
      </div>
    </div>
  </section>
'''
    page('technik.html', f'Technology &amp; Architecture | {PRODUCT}',
         'Architecture and technical specification: WhatsApp Business Platform, Telegram Bot API, webhooks, security, data protection and deployment options.',
         body, active='tech')
