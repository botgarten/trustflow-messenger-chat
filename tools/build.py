#!/usr/bin/env python3
"""Static site generator for TrustFlow Messenger Chat.

All page texts live in tools/pages_*.py, written side by side in English,
German and Indonesian. Running this script writes the HTML pages and i18n.js
into the repository root:

    python3 tools/build.py

English is rendered into the HTML; i18n.js holds all three languages so the
language switcher in index.js can swap texts at runtime.
Do not edit the generated *.html files or i18n.js by hand.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTIALS = os.path.join(ROOT, 'tools', 'partials')
SITE_URL = 'https://botgarten.github.io/trustflow-messenger-chat/'
PRODUCT = 'TrustFlow Messenger Chat'

I18N = {'en': {}, 'de': {}, 'id': {}}

# Attribute snippets kept outside f-string expressions (no backslashes allowed there before Python 3.12)
OPEN_DEMO_LINK = 'href="#" onclick="event.preventDefault(); document.getElementById(\'bookDemoModal\').showModal()"'
OPEN_SALES_LINK = 'href="#" onclick="event.preventDefault(); document.getElementById(\'contactSalesModal\').showModal()"'
CLOSE_DEMO = 'type="button" onclick="resetModalState(\'bookDemoModal\')"'
CLOSE_SALES = 'type="button" onclick="resetModalState(\'contactSalesModal\')"'


# --------------------------------------------------------------------------
# Translation helpers
# --------------------------------------------------------------------------
def reg(key, en, de, id_):
    """Register a translation; the same key must always carry the same texts."""
    for lang, value in (('en', en), ('de', de), ('id', id_)):
        old = I18N[lang].get(key)
        if old is not None and old != value:
            raise ValueError(f'Conflicting translation for "{key}" ({lang})')
        I18N[lang][key] = value


def tx(tag, key, en, de, id_, cls=None, attrs=''):
    """Element whose inner HTML is translated."""
    reg(key, en, de, id_)
    c = f' class="{cls}"' if cls else ''
    a = f' {attrs}' if attrs else ''
    return f'<{tag}{c}{a} data-key="{key}">{en}</{tag}>'


def sp(key, en, de, id_, cls=None):
    return tx('span', key, en, de, id_, cls)


def ph(key, en, de, id_):
    """Translated placeholder attribute."""
    reg(key, en, de, id_)
    return f'placeholder="{en}" data-key-placeholder="{key}"'


def raw(key, en, de, id_):
    """Text used only from JavaScript (e.g. email subjects)."""
    reg(key, en, de, id_)
    return ''


# --------------------------------------------------------------------------
# Shared building blocks
# --------------------------------------------------------------------------
def brand(size='fs-4'):
    return (f'<i class="bi bi-chat-square-dots-fill brand-icon me-2" aria-hidden="true"></i>'
            f'<span class="fw-bold {size} text-main font-display">{PRODUCT}</span>')


def head(title, description, path):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="keywords" content="WhatsApp customer service, Telegram bot, AI customer service, conversational AI, WhatsApp Business API, customer support agent, messenger chat">
  <meta name="author" content="Patrick van Issem">

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE_URL}{path}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:site_name" content="{PRODUCT}">
  <meta property="og:image" content="{SITE_URL}assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{PRODUCT}: AI customer service in WhatsApp and Telegram">
  <meta name="twitter:card" content="summary_large_image">

  <!-- Bootstrap 5 CSS -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
  <!-- Bootstrap Icons -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" rel="stylesheet">
  <!-- Custom Stylesheet -->
  <link rel="stylesheet" href="index.css">

  <!-- Set theme before first paint (no flash) -->
  <meta name="color-scheme" content="light dark">
  <script>
    (function() {{
      const savedTheme = localStorage.getItem('theme');
      const systemPrefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      const theme = savedTheme || (systemPrefersDark ? 'dark' : 'light');
      document.documentElement.setAttribute('data-theme', theme);
      document.documentElement.setAttribute('data-bs-theme', theme);
    }})();
  </script>
</head>
<body>
'''


def nav(active, home=False):
    """active: 'reg' | 'tech' | None. home: links point to in-page anchors."""
    base = '' if home else 'index.html'
    def item(key, en, de, id_, href, name):
        cur = ' active" aria-current="page' if active == name else ''
        return f'<li class="nav-item"><a class="nav-link{cur}" href="{href}" data-key="{key}">{en}</a></li>'
    reg('nav-usecases', 'Use Cases', 'Beispiele', 'Contoh')
    reg('nav-benefits', 'Benefits', 'Vorteile', 'Manfaat')
    reg('nav-howto', 'Registration', 'Registrierung', 'Registrasi')
    reg('nav-tech', 'Technology', 'Technik', 'Teknologi')
    return f'''
  <!-- --- Header & Navigation --- -->
  <nav class="navbar navbar-expand-lg navbar-custom fixed-top">
    <div class="container">
      <a class="navbar-brand d-flex align-items-center" href="{'#' if home else 'index.html'}" id="brand-logo">
        {brand()}
      </a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav mx-auto">
          {item('nav-usecases', 'Use Cases', '', '', base + '#usecases', 'uc')}
          {item('nav-benefits', 'Benefits', '', '', base + '#benefits', 'ben')}
          {item('nav-howto', 'Registration', '', '', 'registrierung.html', 'reg')}
          {item('nav-tech', 'Technology', '', '', 'technik.html', 'tech')}
        </ul>
        <div class="d-flex align-items-center gap-3 mt-3 mt-lg-0">
          <label for="lang-select" class="visually-hidden">Language</label>
          <select class="lang-select" id="lang-select" aria-label="Language / Sprache / Bahasa">
            <option value="en">EN</option>
            <option value="de">DE</option>
            <option value="id">ID</option>
          </select>
          <button class="theme-toggle-btn" id="theme-toggle" aria-label="Toggle dark/light theme">
            <svg class="sun-icon position-absolute" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364-6.364l-.707.707M6.343 17.657l-.707.707m2.828 0l.707-.707M17.657 6.343l.707-.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
            <svg class="moon-icon position-absolute" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
            </svg>
          </button>
          {btn_book_demo('btn btn-primary-custom', 'btn-book-demo')}
        </div>
      </div>
    </div>
  </nav>
'''


def btn_book_demo(cls, key='cta-btn-1', extra=''):
    return tx('button', key, 'Book a Demo', 'Demo buchen', 'Jadwalkan Demo', cls,
              f'type="button"{extra} onclick="document.getElementById(\'bookDemoModal\').showModal()"')


def btn_contact_sales(cls):
    return tx('button', 'cta-btn-2', 'Contact Sales', 'Vertrieb kontaktieren', 'Hubungi Tim Penjualan', cls,
              'type="button" onclick="document.getElementById(\'contactSalesModal\').showModal()"')


def footer(home=False):
    base = '' if home else 'index.html'
    return f'''
  <!-- --- Footer --- -->
  <footer class="py-5 border-top border-dark border-opacity-10">
    <div class="container">
      <div class="row g-4">
        <div class="col-lg-5 col-md-12">
          <a class="d-flex align-items-center mb-3 text-decoration-none" href="{'#' if home else 'index.html'}">
            {brand('fs-5')}
          </a>
          {tx('p', 'foot-desc',
              'AI customer service agents for WhatsApp and Telegram. Verified, integrated and secure.',
              'KI-Agenten für den Kundenservice in WhatsApp und Telegram. Geprüft, integriert und sicher.',
              'Agen AI layanan pelanggan untuk WhatsApp dan Telegram. Terverifikasi, terintegrasi, dan aman.',
              'text-muted small')}
          <div class="d-flex gap-2 mt-3 footer-channels" aria-hidden="true">
            <span class="howto-chip"><i class="bi bi-whatsapp"></i> WhatsApp</span>
            <span class="howto-chip"><i class="bi bi-telegram"></i> Telegram</span>
          </div>
        </div>
        <div class="col-lg-3 col-6 col-md-6">
          {tx('h6', 'foot-links-1-h', 'Product', 'Produkt', 'Produk', 'fw-bold text-main mb-3 font-display')}
          <ul class="list-unstyled footer-links">
            <li class="mb-2">{tx('a', 'foot-l1-1', 'How it works', 'Funktionsweise', 'Cara Kerja', 'text-muted small', f'href="{base}#solution"')}</li>
            <li class="mb-2">{tx('a', 'foot-l1-2', 'Use cases', 'Beispiele', 'Contoh', 'text-muted small', f'href="{base}#usecases"')}</li>
            <li class="mb-2">{tx('a', 'foot-l1-3', 'Registration', 'Registrierung', 'Registrasi', 'text-muted small', 'href="registrierung.html"')}</li>
            <li class="mb-2">{tx('a', 'foot-l1-4', 'Architecture &amp; API', 'Architektur &amp; Schnittstellen', 'Arsitektur &amp; API', 'text-muted small', 'href="technik.html"')}</li>
          </ul>
        </div>
        <div class="col-lg-4 col-6 col-md-6">
          {tx('h6', 'foot-links-2-h', 'Contact', 'Kontakt', 'Kontak', 'fw-bold text-main mb-3 font-display')}
          <ul class="list-unstyled footer-links">
            <li class="mb-2">{tx('a', 'foot-l2-1', 'Book a demo', 'Demo buchen', 'Jadwalkan demo', 'text-muted small', OPEN_DEMO_LINK)}</li>
            <li class="mb-2">{tx('a', 'foot-l2-2', 'Contact sales', 'Vertrieb kontaktieren', 'Hubungi tim penjualan', 'text-muted small', OPEN_SALES_LINK)}</li>
          </ul>
        </div>
      </div>
      <div class="row mt-5 pt-3 border-top border-dark border-opacity-10 text-muted text-center text-sm-start">
        <div class="col-sm-7 small">
          {tx('a', 'foot-legal-0', 'Imprint', 'Impressum', 'Impressum', 'text-muted me-3', 'href="impressum.html"')}
          {tx('a', 'foot-legal-1', 'Privacy Policy', 'Datenschutzerklärung', 'Kebijakan Privasi', 'text-muted me-3', 'href="datenschutz.html"')}
          {tx('a', 'foot-legal-2', 'Terms of Use', 'Nutzungsbedingungen', 'Syarat Penggunaan', 'text-muted', 'href="nutzungsbedingungen.html"')}
        </div>
        {tx('div', 'foot-legal-4',
            'WhatsApp and Telegram are trademarks of their respective owners.',
            'WhatsApp und Telegram sind Marken der jeweiligen Inhaber.',
            'WhatsApp dan Telegram adalah merek dagang dari pemiliknya masing-masing.',
            'col-sm-5 text-sm-end small mt-2 mt-sm-0')}
      </div>
    </div>
  </footer>
'''


def modals():
    def label(fid, key, en, de, id_):
        return tx('label', key, en, de, id_, 'form-label small fw-bold text-muted text-uppercase', f'for="{fid}"')

    def opt(value, key, en, de, id_, extra=''):
        return tx('option', key, en, de, id_, None, f'value="{value}"{extra}')

    hint = tx('p', 'modal-optional-hint',
              'All fields are optional – your email program opens with the details pre-filled.',
              'Alle Angaben sind freiwillig – Ihr E-Mail-Programm öffnet sich mit den Angaben vorausgefüllt.',
              'Semua isian bersifat opsional – aplikasi email Anda akan terbuka dengan data yang sudah terisi.',
              'text-muted small mb-3')
    direct = sp('modal-direct-mail', 'Write an email without the form', 'Ohne Formular direkt E-Mail schreiben',
                'Tulis email tanpa formulir')
    success_h = ('Your email program has opened', 'Ihr E-Mail-Programm wurde geöffnet',
                 'Aplikasi email Anda telah terbuka')
    success_d = ('Please send the prepared email there. Nothing happened? Write to us directly at:',
                 'Bitte senden Sie die vorbereitete E-Mail dort ab. Nichts passiert? Schreiben Sie uns direkt an:',
                 'Silakan kirim email yang sudah disiapkan. Tidak ada yang terbuka? Tulis langsung ke:')
    submit = ('Open in email program', 'Im E-Mail-Programm öffnen', 'Buka di aplikasi email')
    close = ('Close', 'Schließen', 'Tutup')

    raw('mail-subject-demo', f'Demo request – {PRODUCT}', f'Demo-Anfrage – {PRODUCT}', f'Permintaan demo – {PRODUCT}')
    raw('mail-subject-sales', f'Sales inquiry – {PRODUCT}', f'Vertriebsanfrage – {PRODUCT}', f'Pertanyaan penjualan – {PRODUCT}')
    raw('mail-intro-demo', f'Hello,\n\nI would like to book a demo of {PRODUCT}.',
        f'Guten Tag,\n\nich möchte gerne eine Demo von {PRODUCT} vereinbaren.',
        f'Halo,\n\nsaya ingin menjadwalkan demo {PRODUCT}.')
    raw('mail-intro-sales', f"Hello,\n\nI'm interested in {PRODUCT}.",
        f'Guten Tag,\n\nich interessiere mich für {PRODUCT}.',
        f'Halo,\n\nsaya tertarik dengan {PRODUCT}.')
    raw('mail-closing', 'Best regards', 'Viele Grüße', 'Salam')

    return f'''
  <!-- --- Modals (semantic <dialog>) --- -->
  <dialog id="bookDemoModal" closedby="any" aria-labelledby="bookDemoTitle">
    <div class="modal-header-custom">
      <h5 class="fw-extrabold text-main mb-0 font-display" id="bookDemoTitle"><i class="bi bi-calendar-event me-2 text-primary" aria-hidden="true"></i>{sp('modal-demo-title', 'Book a Demo', 'Demo buchen', 'Jadwalkan Demo')}</h5>
      <button type="button" class="modal-close-btn" onclick="document.getElementById('bookDemoModal').close()" aria-label="Close">&times;</button>
    </div>
    <div class="modal-body-custom">
      <form id="demo-form" onsubmit="handleFormSubmit(event, 'demo')">
        {hint}
        <div class="mb-3">
          {label('demo-name', 'modal-demo-name', 'Full name', 'Vor- und Nachname', 'Nama lengkap')}
          <input type="text" class="form-control form-control-custom" id="demo-name" {ph('ph-demo-name', 'Jane Doe', 'Erika Mustermann', 'Siti Rahma')}>
        </div>
        <div class="mb-3">
          {label('demo-email', 'modal-demo-email', 'Business email', 'Geschäftliche E-Mail', 'Email kantor')}
          <input type="email" class="form-control form-control-custom" id="demo-email" {ph('ph-demo-email', 'jane@company.com', 'erika@unternehmen.de', 'siti@perusahaan.co.id')}>
        </div>
        <div class="mb-3">
          {label('demo-company', 'modal-demo-company', 'Company', 'Unternehmen', 'Nama perusahaan')}
          <input type="text" class="form-control form-control-custom" id="demo-company" {ph('ph-demo-company', 'Acme Corp', 'Muster GmbH', 'PT Contoh Jaya')}>
        </div>
        <div class="row mb-3">
          <div class="col-sm-6 mb-3 mb-sm-0">
            {label('demo-industry', 'modal-demo-ind', 'Industry', 'Branche', 'Industri')}
            <select class="form-control form-control-custom" id="demo-industry">
              {opt('', 'modal-opt-select', 'Select industry …', 'Branche wählen …', 'Pilih industri …', ' disabled selected')}
              {opt('insurance', 'modal-opt-ins', 'Insurance', 'Versicherung', 'Asuransi')}
              {opt('banking', 'modal-opt-bank', 'Banking', 'Bankwesen', 'Perbankan')}
              {opt('telecom', 'modal-opt-tel', 'Telecommunications', 'Telekommunikation', 'Telekomunikasi')}
              {opt('utilities', 'modal-opt-util', 'Utilities', 'Energieversorger', 'Listrik &amp; Gas')}
              {opt('ecommerce', 'modal-opt-ecom', 'E-commerce', 'E-Commerce', 'E-Commerce')}
              {opt('health', 'modal-opt-health', 'Healthcare', 'Gesundheitswesen', 'Kesehatan')}
              {opt('hr', 'modal-opt-hr', 'Human resources', 'Personalwesen', 'SDM')}
              {opt('other', 'modal-opt-oth', 'Other industry', 'Andere Branche', 'Industri lainnya')}
            </select>
          </div>
          <div class="col-sm-6">
            {label('demo-channel', 'modal-demo-channel', 'Channel', 'Kanal', 'Saluran')}
            <select class="form-control form-control-custom" id="demo-channel">
              {opt('', 'modal-opt-select-c', 'Select channel …', 'Kanal wählen …', 'Pilih saluran …', ' disabled selected')}
              <option value="whatsapp">WhatsApp</option>
              <option value="telegram">Telegram</option>
              {opt('both', 'modal-opt-both', 'WhatsApp &amp; Telegram', 'WhatsApp &amp; Telegram', 'WhatsApp &amp; Telegram')}
            </select>
          </div>
        </div>
        <div class="row mb-4">
          <div class="col-sm-6 mb-3 mb-sm-0">
            {label('demo-date', 'modal-demo-date', 'Preferred date', 'Wunschtermin', 'Tanggal pilihan')}
            <input type="date" class="form-control form-control-custom" id="demo-date">
          </div>
          <div class="col-sm-6">
            {label('demo-time', 'modal-demo-time', 'Preferred time', 'Uhrzeit', 'Waktu pilihan')}
            <select class="form-control form-control-custom" id="demo-time">
              {opt('', 'modal-opt-select-t', 'Select time …', 'Uhrzeit wählen …', 'Pilih waktu …', ' disabled selected')}
              {opt('morning', 'modal-opt-morn', 'Morning (9 a.m. – 12 p.m.)', 'Vormittags (9–12 Uhr)', 'Pagi (09.00–12.00)')}
              {opt('afternoon', 'modal-opt-aft', 'Afternoon (12 – 5 p.m.)', 'Nachmittags (12–17 Uhr)', 'Siang (12.00–17.00)')}
            </select>
          </div>
        </div>
        {tx('button', 'modal-demo-submit', *submit, 'btn btn-primary-custom w-100 py-3', 'type="submit"')}
        <button type="button" class="btn btn-secondary-custom w-100 mt-2" onclick="openPlainMail('demo')"><i class="bi bi-envelope me-2" aria-hidden="true"></i>{direct}</button>
      </form>
      <div id="demo-success" class="text-center py-4 d-none">
        <i class="bi bi-check-square-fill display-4 mb-3 d-block" style="color: var(--success-color);" aria-hidden="true"></i>
        {tx('h4', 'modal-demo-success-h', *success_h, 'fw-extrabold text-main font-display')}
        {tx('p', 'modal-demo-success-d', *success_d, 'text-muted small')}
        <p class="small mb-3"><a class="mail-fallback fw-bold" href="#"></a></p>
        {tx('button', 'modal-close', *close, 'btn btn-secondary-custom mt-2', CLOSE_DEMO)}
      </div>
    </div>
  </dialog>

  <dialog id="contactSalesModal" closedby="any" aria-labelledby="contactSalesTitle">
    <div class="modal-header-custom">
      <h5 class="fw-extrabold text-main mb-0 font-display" id="contactSalesTitle"><i class="bi bi-chat-left-text-fill me-2 text-primary" aria-hidden="true"></i>{sp('modal-sales-title', 'Contact Sales', 'Vertrieb kontaktieren', 'Hubungi Tim Penjualan')}</h5>
      <button type="button" class="modal-close-btn" onclick="document.getElementById('contactSalesModal').close()" aria-label="Close">&times;</button>
    </div>
    <div class="modal-body-custom">
      <form id="contact-form" onsubmit="handleFormSubmit(event, 'contact')">
        {hint}
        <div class="mb-3">
          {label('contact-name', 'modal-sales-name', 'Full name', 'Vor- und Nachname', 'Nama lengkap')}
          <input type="text" class="form-control form-control-custom" id="contact-name" {ph('ph-contact-name', 'Alex Mercer', 'Max Mustermann', 'Budi Santoso')}>
        </div>
        <div class="mb-3">
          {label('contact-email', 'modal-sales-email', 'Business email', 'Geschäftliche E-Mail', 'Email kantor')}
          <input type="email" class="form-control form-control-custom" id="contact-email" {ph('ph-contact-email', 'alex@corporation.com', 'max@unternehmen.de', 'budi@perusahaan.co.id')}>
        </div>
        <div class="mb-3">
          {label('contact-volume', 'modal-sales-vol', 'Customer conversations per month', 'Kundengespräche pro Monat', 'Percakapan pelanggan per bulan')}
          <select class="form-control form-control-custom" id="contact-volume">
            {opt('', 'modal-sales-opt', 'Select volume …', 'Menge wählen …', 'Pilih jumlah …', ' disabled selected')}
            {opt('small', 'modal-sales-vol-1', '&lt; 5,000 conversations', '&lt; 5.000 Gespräche', '&lt; 5.000 percakapan')}
            {opt('medium', 'modal-sales-vol-2', '5,000 – 20,000 conversations', '5.000 – 20.000 Gespräche', '5.000 – 20.000 percakapan')}
            {opt('large', 'modal-sales-vol-3', '20,000 – 100,000 conversations', '20.000 – 100.000 Gespräche', '20.000 – 100.000 percakapan')}
            {opt('enterprise', 'modal-sales-vol-4', '&gt; 100,000 conversations', '&gt; 100.000 Gespräche', '&gt; 100.000 percakapan')}
          </select>
        </div>
        <div class="mb-4">
          {label('contact-message', 'modal-sales-brief', 'Your requirements', 'Ihre Anforderungen', 'Kebutuhan Anda')}
          <textarea class="form-control form-control-custom" id="contact-message" rows="3" {ph('ph-contact-message', 'Which CRM systems or APIs do you use? Do you already have a WhatsApp Business account?', 'Welche CRM-Systeme oder Schnittstellen nutzen Sie? Haben Sie bereits ein WhatsApp-Business-Konto?', 'Sistem CRM atau API apa yang Anda gunakan? Apakah Anda sudah memiliki akun WhatsApp Business?')}></textarea>
        </div>
        {tx('button', 'modal-sales-submit', *submit, 'btn btn-primary-custom w-100 py-3', 'type="submit"')}
        <button type="button" class="btn btn-secondary-custom w-100 mt-2" onclick="openPlainMail('contact')"><i class="bi bi-envelope me-2" aria-hidden="true"></i>{direct}</button>
      </form>
      <div id="contact-success" class="text-center py-4 d-none">
        <i class="bi bi-check-square-fill display-4 mb-3 d-block" style="color: var(--success-color);" aria-hidden="true"></i>
        {tx('h4', 'modal-sales-success-h', *success_h, 'fw-extrabold text-main font-display')}
        {tx('p', 'modal-sales-success-d', *success_d, 'text-muted small')}
        <p class="small mb-3"><a class="mail-fallback fw-bold" href="#"></a></p>
        {tx('button', 'modal-close-sales', *close, 'btn btn-secondary-custom mt-2', CLOSE_SALES)}
      </div>
    </div>
  </dialog>
'''


def tail(with_demo=False):
    demo = '\n  <script src="demo-data.js"></script>' if with_demo else ''
    return f'''
  <!-- Bootstrap 5 JS Bundle (with Popper) -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
  <script src="i18n.js"></script>{demo}
  <script src="index.js"></script>
</body>
</html>
'''


def section_head(prefix, badge, title, subtitle=None, badge_cls='text-primary', col='col-lg-8'):
    """Centered section heading. badge/title/subtitle are (en, de, id) tuples."""
    style = ' style="color: var(--primary-color) !important;"' if badge_cls == 'text-primary' else ''
    sub = tx('p', f'{prefix}-subtitle', *subtitle, 'text-muted') if subtitle else ''
    return f'''<div class="row justify-content-center text-center mb-5">
        <div class="{col}">
          {tx('div', f'{prefix}-badge', *badge, f'{badge_cls} fw-bold text-uppercase mb-2 font-display', style.strip())}
          {tx('h2', f'{prefix}-title', *title, 'display-6 fw-extrabold mb-3')}
          {sub}
        </div>
      </div>'''


def page(filename, title, description, body, active=None, home=False, with_demo=False):
    html = (head(title, description, '' if filename == 'index.html' else filename)
            + nav(active, home) + body + footer(home) + modals() + tail(with_demo))
    with open(os.path.join(ROOT, filename), 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  wrote {filename}')


def legal_page(filename, title, description):
    with open(os.path.join(PARTIALS, f'legal-{filename.replace(".html", "")}.html'), encoding='utf-8') as f:
        body = f.read()
    page(filename, title, description, '\n' + body)


def write_i18n():
    out = ('// Generated by tools/build.py – do not edit by hand.\n'
           '// English is the default text in the HTML; German and Indonesian are swapped in at runtime.\n'
           'const translations = ' + json.dumps(I18N, ensure_ascii=False, indent=1) + ';\n')
    with open(os.path.join(ROOT, 'i18n.js'), 'w', encoding='utf-8') as f:
        f.write(out)
    print(f'  wrote i18n.js ({len(I18N["en"])} keys)')


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    # Page modules do "from build import ..." – make them share this instance (and its I18N dict)
    sys.modules.setdefault('build', sys.modules[__name__])
    import pages_index
    import pages_registration
    import pages_tech

    pages_index.build()
    pages_registration.build()
    pages_tech.build()
    legal_page('impressum.html', f'Impressum | {PRODUCT}', f'Impressum von {PRODUCT} – Angaben gemäß § 5 DDG.')
    legal_page('datenschutz.html', f'Datenschutzerklärung | {PRODUCT}', f'Datenschutzerklärung der Website von {PRODUCT}.')
    legal_page('nutzungsbedingungen.html', f'Nutzungsbedingungen | {PRODUCT}', f'Nutzungsbedingungen der Website von {PRODUCT}.')
    write_i18n()


if __name__ == '__main__':
    main()
