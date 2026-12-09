// --- Animated chat demo: UI strings and scenarios (EN / DE / ID) ---
// Step formats:
//   ['in',    { text?, photos?: [names], voice?: { duration, transcript } }]  customer sends a message
//   ['tap',   'Button label']                       customer taps a reply button of the last business message
//   ['stage', nodeIndex, [log lines]]               AI pipeline moves to a node (0 Chat … 4 Reply)
//   ['out',   { text, buttons?: [labels], doc? }]   AI agent replies in the chat
//   ['event', { icon, tap?, pending, text }]        action outside the chat (e.g. Face ID approval on a secure page)
const demoUI = {
  en: {
    nodes: ['Chat', 'AI Agent', 'Verify', 'CRM / ERP', 'Reply'],
    subtitle: { whatsapp: 'Business account', telegram: 'bot' },
    typing: 'typing…',
    placeholder: 'Message',
    recording: 'Recording…',
    transcript: 'Transcript',
    photo: 'Photo',
    today: 'Today',
    verified: 'Verified business account',
    replay: 'Replay',
    inbound: (ch, sc) => ch === 'whatsapp' ? `webhook ← WhatsApp ${sc.phone}` : `webhook ← Telegram user ${sc.tgId}`,
    resolved: (s) => `Resolved in ${s} s of processing – right in the chat, no login, no app download.`,
    status: {
      in: 'Customer sends a message',
      tap: 'Customer taps a button',
      stage: ['Message received', 'AI agent understands the request', 'Checking identity', 'Reading / writing data in CRM / ERP', 'Sending reply'],
      out: 'AI agent replies in the chat'
    }
  },
  de: {
    nodes: ['Chat', 'KI-Agent', 'Prüfung', 'CRM / ERP', 'Antwort'],
    subtitle: { whatsapp: 'Unternehmenskonto', telegram: 'Bot' },
    typing: 'schreibt…',
    placeholder: 'Nachricht',
    recording: 'Aufnahme…',
    transcript: 'Transkript',
    photo: 'Foto',
    today: 'Heute',
    verified: 'Verifiziertes Unternehmenskonto',
    replay: 'Nochmal abspielen',
    inbound: (ch, sc) => ch === 'whatsapp' ? `Webhook ← WhatsApp ${sc.phone}` : `Webhook ← Telegram-Nutzer ${sc.tgId}`,
    resolved: (s) => `Gelöst in ${s.replace('.', ',')} s Bearbeitungszeit – direkt im Chat, ohne Login, ohne App-Download.`,
    status: {
      in: 'Kunde schickt eine Nachricht',
      tap: 'Kunde tippt auf einen Button',
      stage: ['Nachricht eingegangen', 'KI-Agent versteht das Anliegen', 'Identität wird geprüft', 'Daten im CRM / ERP lesen & schreiben', 'Antwort wird gesendet'],
      out: 'KI-Agent antwortet im Chat'
    }
  },
  id: {
    nodes: ['Chat', 'Agen AI', 'Verifikasi', 'CRM / ERP', 'Balasan'],
    subtitle: { whatsapp: 'Akun bisnis', telegram: 'bot' },
    typing: 'sedang mengetik…',
    placeholder: 'Ketik pesan',
    recording: 'Merekam…',
    transcript: 'Transkrip',
    photo: 'Foto',
    today: 'Hari ini',
    verified: 'Akun bisnis terverifikasi',
    replay: 'Putar ulang',
    inbound: (ch, sc) => ch === 'whatsapp' ? `webhook ← WhatsApp ${sc.phone}` : `webhook ← pengguna Telegram ${sc.tgId}`,
    resolved: (s) => `Selesai dalam ${s.replace('.', ',')} detik pemrosesan – langsung di chat, tanpa login, tanpa unduh aplikasi.`,
    status: {
      in: 'Pelanggan mengirim pesan',
      tap: 'Pelanggan mengetuk tombol',
      stage: ['Pesan diterima', 'Agen AI memahami permintaan', 'Memeriksa identitas', 'Membaca & memperbarui data di CRM / ERP', 'Mengirim balasan'],
      out: 'Agen AI membalas di chat'
    }
  }
};

const demoScenarios = {
  en: {
    insurance: {
      business: 'Vanguard Insurance', customer: 'Mark Stevens', phone: '+1 ••• ••• 8892', tgId: '58••••21',
      steps: [
        ['in', { photos: ['rear_bumper_1.jpg', 'rear_bumper_2.jpg'], text: 'Hi, someone rear-ended my car yesterday (plate TX-893-K). Photos attached – what do I need to do?' }],
        ['stage', 1, ['2 images + text received', 'intent: claim.create (0.96)', 'policy via linked chat: POL-55120']],
        ['stage', 2, ['sender: linked messenger account ✓', 'claim.create → confirmation in chat']],
        ['out', { text: "Hello Mr. Stevens, I'm sorry to hear that! I've prepared a claim for your VW Golf (TX-893-K) and added both photos.\n\nOne quick question: was anyone injured?", buttons: ['No, nobody was hurt', 'Yes, someone was hurt'] }],
        ['stage', 4, ['reply delivered ✓']],
        ['tap', 'No, nobody was hurt'],
        ['stage', 2, ['answer via button → confirmed ✓']],
        ['stage', 3, ['POST /claims → CLM-2026-0841', 'attach 2 photos → OK']],
        ['out', { text: 'Thank you! Your claim CLM-2026-0841 is open. An adjuster will contact you within 48 hours – right here in this chat if you like.\n\nAccording to your policy, your deductible is $300.' }],
        ['stage', 4, ['reply delivered ✓', 'claim opened · 0 agent minutes']]
      ]
    },
    banking: {
      business: 'Lumen Bank', customer: 'Helen Baker', phone: '+1 ••• ••• 4471', tgId: '73••••09',
      steps: [
        ['in', { voice: { duration: '0:09', transcript: 'Good morning, please send 150 dollars to my grandson Jonas for his birthday.' } }],
        ['stage', 1, ['voice message → transcribed', 'intent: payment.transfer (0.96)', 'payee: Jonas Baker ••3000 (known)']],
        ['stage', 2, ['risk: high → biometric approval required', 'secure link: passkey bound to $150 / J. Baker']],
        ['out', { text: 'Good morning Mrs. Baker! I have prepared the transfer:\n\n$150.00 to Jonas Baker (account ending 3000)\nReference: "Happy Birthday"\n\nTo approve, tap the button and confirm with your fingerprint or Face ID. We will never ask for your PIN or password in this chat.', buttons: ['Approve with Face ID'] }],
        ['stage', 4, ['reply delivered ✓']],
        ['event', { icon: 'bi-fingerprint', tap: 'Approve with Face ID', pending: 'Secure page open – waiting for Face ID…', text: 'Approved with Face ID (passkey)' }],
        ['stage', 2, ['passkey signature valid ✓', 'amount & payee match ✓']],
        ['stage', 3, ['POST /payments/instant → TX-2026-55813', 'balance updated ✓']],
        ['out', { text: 'Done! The $150.00 is on its way to Jonas as an instant transfer. Your new balance is $2,384.17.\n\nPlease pass on our birthday wishes! 🎂' }],
        ['stage', 4, ['reply delivered ✓', 'payment executed · no online-banking login']]
      ]
    },
    telecom: {
      business: 'Nexus Telecom', customer: 'Carla Davis', phone: '+1 ••• ••• 1137', tgId: '41••••66',
      steps: [
        ['in', { text: 'Hi, why is my bill $45 higher than usual this month?' }],
        ['stage', 1, ['intent: billing.explain (0.94)', 'account via linked chat: TEL-99201']],
        ['stage', 2, ['sender: linked messenger account ✓', 'risk: low → information only']],
        ['stage', 3, ['GET /invoices/INV-2026-05', 'overage: 12 GB on line 2']],
        ['out', { text: "Hi Carla! The extra $45 comes from a one-time data overage of 12 GB on line 2.\n\nFor just $10/month more, I can switch you to Unlimited Data so this doesn't happen again. Shall I?", buttons: ['Yes, switch me', 'No, thanks'] }],
        ['stage', 4, ['reply delivered ✓']],
        ['tap', 'Yes, switch me'],
        ['stage', 2, ['contract change → confirmed via button ✓']],
        ['stage', 3, ['PATCH /contracts/TEL-99201', 'tariff → UNLIMITED ✓']],
        ['out', { text: "Done! Unlimited Data is active from today. You'll see the new rate on your next bill. Anything else I can do for you?" }],
        ['stage', 4, ['reply delivered ✓', 'upsell +$120/yr · 0 agent minutes']]
      ]
    },
    utilities: {
      business: 'Metro Utilities', customer: 'Margaret Hoffman', phone: '+1 ••• ••• 0142', tgId: '29••••58',
      steps: [
        ['in', { photos: ['gas_meter.jpg'], text: 'Here is my gas meter.' }],
        ['stage', 1, ['image → meter reading 44921 (0.99)', 'meter no. matches UT-88392 ✓', 'intent: meter.submit']],
        ['stage', 2, ['sender: linked messenger account ✓', 'risk: low → no extra check']],
        ['out', { text: 'Good afternoon Mrs. Hoffman! I can read 44921 on your gas meter. Shall I save this reading?', buttons: ['Yes, save it', 'No, the number is different'] }],
        ['stage', 4, ['reply delivered ✓']],
        ['tap', 'Yes, save it'],
        ['stage', 3, ['POST /meter-readings 44921', 'usage 120 m³ → plausible ✓']],
        ['out', { text: 'Thank you, saved! Your usage of 120 m³ is within your normal range, so your monthly payment of $94.50 stays the same. Your next statement arrives on June 5.' }],
        ['stage', 4, ['reply delivered ✓', 'no portal login needed']]
      ]
    },
    ecommerce: {
      business: 'Lindgren Fashion', customer: 'Thomas Carter', phone: '+1 ••• ••• 2290', tgId: '66••••13',
      steps: [
        ['in', { text: 'Hi, the winter jacket from order 4471-2290 is too small for me. Can I send it back?' }],
        ['stage', 1, ['intent: order.return (0.97)', 'order 4471-2290 → buyer = linked chat ✓']],
        ['stage', 2, ['sender: linked messenger account ✓', 'return window: 12 days left ✓']],
        ['out', { text: 'Hello Mr. Carter, of course! For the winter jacket (size M, $129.00) I can offer you:', buttons: ['Return for a refund', 'Exchange for size L'] }],
        ['stage', 4, ['reply delivered ✓']],
        ['tap', 'Exchange for size L'],
        ['stage', 3, ['stock size L: 14 ✓', 'POST /returns → RET-88310 (exchange)', 'return label created (PDF + QR)']],
        ['out', { text: 'Done! Size L is reserved for you and ships as soon as your return is scanned – at no extra cost.\n\nHere is your free return label. Just show the QR code at the drop-off point.', doc: 'return_label_RET-88310.pdf' }],
        ['stage', 4, ['reply delivered ✓', 'return + exchange · 0 agent minutes']]
      ]
    },
    health: {
      business: "Dr. Summers' Practice", customer: 'Walter Smith', phone: '+1 ••• ••• 0417', tgId: '35••••72',
      steps: [
        ['in', { text: "Good morning, I need an appointment with Dr. Summers this week – I've had back pain for a few days. Mornings would be best." }],
        ['stage', 1, ['intent: appointment.book (0.95)', 'patient via linked chat: PAT-20417']],
        ['stage', 2, ['sender: linked messenger account ✓', 'health data → minimal, encrypted ✓']],
        ['stage', 3, ['GET /calendar/dr-summers?mornings → 3 free slots']],
        ['out', { text: 'Good morning Mr. Smith, Dr. Summers has these morning slots free this week. Just tap your preferred time.\n\nIf your symptoms are severe or come on suddenly, please call the practice directly or dial 911.', buttons: ['Wed 8:30 a.m.', 'Thu 10:15 a.m.', 'Fri 9:00 a.m.'] }],
        ['stage', 4, ['reply delivered ✓']],
        ['tap', 'Thu 10:15 a.m.'],
        ['stage', 3, ['POST /appointments → Thu 10:15 ✓', 'reminder scheduled: 1 day before']],
        ['out', { text: "Booked: Thursday, 10:15 a.m. with Dr. Summers. Please bring your insurance card.\n\nI'll send you a reminder here the day before – you can cancel or reschedule with a short message anytime." }],
        ['stage', 4, ['reply delivered ✓', 'appointment booked · phone line relieved']]
      ]
    },
    hr: {
      business: 'Northwind HR Service', customer: 'Alice Lin', phone: '+1 ••• ••• 1039', tgId: '80••••44',
      steps: [
        ['in', { text: 'Hi! How many vacation days do I have left this year?' }],
        ['stage', 1, ['intent: leave.balance (0.97)']],
        ['stage', 2, ['employee via linked chat: EMP-1039 ✓', 'no company email or HR portal needed']],
        ['stage', 3, ['GET /hr/leave/EMP-1039 → 14 days']],
        ['out', { text: 'Hi Alice, you have 14 vacation days left for 2026.\n\nWant to book some time off? Just send me the dates, e.g. "July 6–10".' }],
        ['stage', 4, ['reply delivered ✓']],
        ['in', { text: 'Great, then July 6–10 please!' }],
        ['stage', 3, ['POST /hr/leave-requests (5 days)', 'notify manager: J. Weber']],
        ['out', { text: "All set! Your request for July 6–10 (5 days) has been sent to Julia Weber for approval. I'll let you know here as soon as it's approved – you'll have 9 days left afterwards." }],
        ['stage', 4, ['reply delivered ✓', 'frontline staff reached without email']]
      ]
    }
  },

  de: {
    insurance: {
      business: 'Vanguard Versicherung', customer: 'Markus Stein', phone: '+49 ••• •••8892', tgId: '58••••21',
      steps: [
        ['in', { photos: ['heck_1.jpg', 'heck_2.jpg'], text: 'Hallo, mir ist gestern jemand hinten aufs Auto gefahren (Kennzeichen M-TX 893). Fotos anbei – was muss ich tun?' }],
        ['stage', 1, ['2 Bilder + Text empfangen', 'Anliegen: Schaden melden (0,96)', 'Vertrag über verknüpften Chat: POL-55120']],
        ['stage', 2, ['Absender: verknüpftes Messenger-Konto ✓', 'Schadenmeldung → Bestätigung im Chat']],
        ['out', { text: 'Guten Tag Herr Stein, das tut mir leid! Ich habe eine Schadenmeldung für Ihren VW Golf (M-TX 893) vorbereitet und beide Fotos angehängt.\n\nEine kurze Frage noch: Wurde jemand verletzt?', buttons: ['Nein, niemand', 'Ja, es gibt Verletzte'] }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['tap', 'Nein, niemand'],
        ['stage', 2, ['Antwort per Button → bestätigt ✓']],
        ['stage', 3, ['POST /claims → SCH-2026-0841', '2 Fotos angehängt → OK']],
        ['out', { text: 'Vielen Dank! Ihr Schaden SCH-2026-0841 ist angelegt. Ein Gutachter meldet sich innerhalb von 48 Stunden – auf Wunsch direkt hier im Chat.\n\nIhre Selbstbeteiligung beträgt laut Vertrag 300 €.' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'Schaden angelegt · 0 Minuten Sachbearbeitung']]
      ]
    },
    banking: {
      business: 'Lumen Bank', customer: 'Helga Becker', phone: '+49 ••• •••4471', tgId: '73••••09',
      steps: [
        ['in', { voice: { duration: '0:09', transcript: 'Guten Morgen, bitte überweisen Sie 150 Euro an meinen Enkel Jonas zum Geburtstag.' } }],
        ['stage', 1, ['Sprachnachricht → verschriftet', 'Anliegen: Überweisung (0,96)', 'Empfänger: Jonas Becker ••3000 (bekannt)']],
        ['stage', 2, ['Risiko: hoch → biometrische Freigabe nötig', 'sicherer Link: Passkey gebunden an 150 € / J. Becker']],
        ['out', { text: 'Guten Morgen Frau Becker! Ich habe die Überweisung vorbereitet:\n\n150,00 € an Jonas Becker (IBAN endet auf 3000)\nVerwendungszweck: „Alles Gute zum Geburtstag“\n\nZur Freigabe tippen Sie auf den Button und bestätigen mit Fingerabdruck oder Face ID. Nach PIN oder Passwort fragen wir in diesem Chat niemals.', buttons: ['Mit Face ID freigeben'] }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['event', { icon: 'bi-fingerprint', tap: 'Mit Face ID freigeben', pending: 'Sichere Seite geöffnet – warte auf Face ID…', text: 'Mit Face ID freigegeben (Passkey)' }],
        ['stage', 2, ['Passkey-Signatur gültig ✓', 'Betrag & Empfänger stimmen ✓']],
        ['stage', 3, ['POST /payments/instant → TX-2026-55813', 'Kontostand aktualisiert ✓']],
        ['out', { text: 'Erledigt! Die 150,00 € sind als Echtzeitüberweisung bei Jonas unterwegs. Ihr neuer Kontostand beträgt 2.384,17 €.\n\nRichten Sie gern auch unsere Glückwünsche aus! 🎂' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'Zahlung ausgeführt · ohne Online-Banking-Login']]
      ]
    },
    telecom: {
      business: 'Nexus Telecom', customer: 'Carla Weiß', phone: '+49 ••• •••1137', tgId: '41••••66',
      steps: [
        ['in', { text: 'Hallo, warum ist meine Rechnung diesen Monat 45 € höher als sonst?' }],
        ['stage', 1, ['Anliegen: Rechnung erklären (0,94)', 'Kundenkonto über verknüpften Chat: TEL-99201']],
        ['stage', 2, ['Absender: verknüpftes Messenger-Konto ✓', 'Risiko: niedrig → nur Auskunft']],
        ['stage', 3, ['GET /invoices/INV-2026-05', 'Mehrverbrauch: 12 GB auf Leitung 2']],
        ['out', { text: 'Hallo Frau Weiß! Die 45 € Mehrkosten entstehen durch einen einmaligen Datenmehrverbrauch von 12 GB auf Leitung 2.\n\nFür nur 10 € mehr im Monat kann ich Sie auf „Unlimited Data“ umstellen, damit das nicht wieder passiert. Soll ich?', buttons: ['Ja, bitte umstellen', 'Nein, danke'] }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['tap', 'Ja, bitte umstellen'],
        ['stage', 2, ['Vertragsänderung → per Button bestätigt ✓']],
        ['stage', 3, ['PATCH /contracts/TEL-99201', 'Tarif → UNLIMITED ✓']],
        ['out', { text: 'Erledigt! „Unlimited Data“ ist ab heute aktiv. Den neuen Tarif sehen Sie auf Ihrer nächsten Rechnung. Kann ich sonst noch etwas für Sie tun?' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'Zusatzumsatz +120 €/Jahr · 0 Minuten Sachbearbeitung']]
      ]
    },
    utilities: {
      business: 'Stadtwerke Metro', customer: 'Gertrud Hoffmann', phone: '+49 ••• •••0142', tgId: '29••••58',
      steps: [
        ['in', { photos: ['gaszaehler.jpg'], text: 'Hier ist mein Gaszähler.' }],
        ['stage', 1, ['Bild → Zählerstand 44921 (0,99)', 'Zählernummer passt zu UT-88392 ✓', 'Anliegen: Zählerstand melden']],
        ['stage', 2, ['Absender: verknüpftes Messenger-Konto ✓', 'Risiko: niedrig → keine Zusatzprüfung']],
        ['out', { text: 'Guten Tag Frau Hoffmann! Auf Ihrem Gaszähler lese ich 44921. Soll ich diesen Stand speichern?', buttons: ['Ja, speichern', 'Nein, die Zahl stimmt nicht'] }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['tap', 'Ja, speichern'],
        ['stage', 3, ['POST /meter-readings 44921', 'Verbrauch 120 m³ → plausibel ✓']],
        ['out', { text: 'Vielen Dank, gespeichert! Ihr Verbrauch von 120 m³ liegt im üblichen Rahmen, Ihr monatlicher Abschlag von 94,50 € bleibt also gleich. Ihre nächste Rechnung erhalten Sie am 5. Juni.' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'kein Portal-Login nötig']]
      ]
    },
    ecommerce: {
      business: 'Lindgren Mode', customer: 'Thomas Krüger', phone: '+49 ••• •••2290', tgId: '66••••13',
      steps: [
        ['in', { text: 'Hallo, die Winterjacke aus Bestellung 4471-2290 ist mir zu klein. Kann ich sie zurückschicken?' }],
        ['stage', 1, ['Anliegen: Rücksendung (0,97)', 'Bestellung 4471-2290 → Käufer = verknüpfter Chat ✓']],
        ['stage', 2, ['Absender: verknüpftes Messenger-Konto ✓', 'Rückgabefrist: noch 12 Tage ✓']],
        ['out', { text: 'Hallo Herr Krüger, selbstverständlich! Für die Winterjacke (Größe M, 129,00 €) kann ich Ihnen anbieten:', buttons: ['Zurückgeben, Geld zurück', 'Umtausch in Größe L'] }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['tap', 'Umtausch in Größe L'],
        ['stage', 3, ['Bestand Größe L: 14 ✓', 'POST /returns → RET-88310 (Umtausch)', 'Rücksendeetikett erstellt (PDF + QR)']],
        ['out', { text: 'Erledigt! Größe L ist für Sie reserviert und geht raus, sobald Ihre Rücksendung eingescannt ist – ohne Mehrkosten.\n\nHier ist Ihr kostenloses Rücksendeetikett. Zeigen Sie einfach den QR-Code in der Paketannahme vor.', doc: 'Ruecksendeetikett_RET-88310.pdf' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'Rücksendung + Umtausch · 0 Minuten Sachbearbeitung']]
      ]
    },
    health: {
      business: 'Praxis Dr. Sommer', customer: 'Werner Schulz', phone: '+49 ••• •••0417', tgId: '35••••72',
      steps: [
        ['in', { text: 'Guten Morgen, ich bräuchte diese Woche einen Termin bei Frau Dr. Sommer, ich habe seit ein paar Tagen Rückenschmerzen. Vormittags wäre mir am liebsten.' }],
        ['stage', 1, ['Anliegen: Termin buchen (0,95)', 'Patient über verknüpften Chat: PAT-20417']],
        ['stage', 2, ['Absender: verknüpftes Messenger-Konto ✓', 'Gesundheitsdaten → sparsam, verschlüsselt ✓']],
        ['stage', 3, ['GET /calendar/dr-sommer?vormittags → 3 freie Termine']],
        ['out', { text: 'Guten Morgen Herr Schulz, Frau Dr. Sommer hat diese Woche vormittags diese Termine frei. Tippen Sie einfach auf Ihren Wunschtermin.\n\nBei starken oder plötzlich auftretenden Beschwerden rufen Sie bitte direkt in der Praxis an oder wählen Sie den Notruf 112.', buttons: ['Mi., 8:30 Uhr', 'Do., 10:15 Uhr', 'Fr., 9:00 Uhr'] }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['tap', 'Do., 10:15 Uhr'],
        ['stage', 3, ['POST /appointments → Do. 10:15 ✓', 'Erinnerung geplant: 1 Tag vorher']],
        ['out', { text: 'Gebucht: Donnerstag, 10:15 Uhr bei Frau Dr. Sommer. Bitte bringen Sie Ihre Gesundheitskarte mit.\n\nEinen Tag vorher erinnere ich Sie hier im Chat – absagen oder verschieben können Sie jederzeit mit einer kurzen Nachricht.' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'Termin gebucht · Praxistelefon entlastet']]
      ]
    },
    hr: {
      business: 'Northwind Personalservice', customer: 'Alice Lin', phone: '+49 ••• •••1039', tgId: '80••••44',
      steps: [
        ['in', { text: 'Hi! Wie viele Urlaubstage habe ich dieses Jahr noch?' }],
        ['stage', 1, ['Anliegen: Resturlaub (0,97)']],
        ['stage', 2, ['Mitarbeiterin über verknüpften Chat: EMP-1039 ✓', 'ohne Firmen-E-Mail oder Personalportal']],
        ['stage', 3, ['GET /hr/leave/EMP-1039 → 14 Tage']],
        ['out', { text: 'Hallo Alice, du hast für 2026 noch 14 Urlaubstage.\n\nMöchtest du Urlaub beantragen? Schick mir einfach die Daten, z. B. „6.–10. Juli“.' }],
        ['stage', 4, ['Antwort zugestellt ✓']],
        ['in', { text: 'Super, dann bitte 6.–10. Juli!' }],
        ['stage', 3, ['POST /hr/leave-requests (5 Tage)', 'Info an Führungskraft: J. Weber']],
        ['out', { text: 'Erledigt! Dein Antrag für den 6.–10. Juli (5 Tage) ist zur Freigabe bei Julia Weber. Ich melde mich hier, sobald er genehmigt ist – danach hast du noch 9 Tage übrig.' }],
        ['stage', 4, ['Antwort zugestellt ✓', 'Beschäftigte ohne E-Mail erreicht']]
      ]
    }
  },

  id: {
    insurance: {
      business: 'Vanguard Insurance', customer: 'Andi Pratama', phone: '+62 ••• ••••8892', tgId: '58••••21',
      steps: [
        ['in', { photos: ['bemper_1.jpg', 'bemper_2.jpg'], text: 'Halo, kemarin mobil saya ditabrak dari belakang (pelat B 1893 TXK). Fotonya terlampir – apa yang harus saya lakukan?' }],
        ['stage', 1, ['2 gambar + teks diterima', 'maksud: buat klaim (0,96)', 'polis via chat terhubung: POL-55120']],
        ['stage', 2, ['pengirim: akun messenger terhubung ✓', 'buat klaim → konfirmasi di chat']],
        ['out', { text: 'Selamat siang Bapak Andi, turut prihatin atas kejadiannya! Saya sudah menyiapkan klaim untuk Toyota Avanza Anda (B 1893 TXK) dan melampirkan kedua foto.\n\nSatu pertanyaan singkat: apakah ada yang terluka?', buttons: ['Tidak, tidak ada', 'Ya, ada yang terluka'] }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['tap', 'Tidak, tidak ada'],
        ['stage', 2, ['jawaban lewat tombol → dikonfirmasi ✓']],
        ['stage', 3, ['POST /claims → KLM-2026-0841', 'lampirkan 2 foto → OK']],
        ['out', { text: 'Terima kasih! Klaim KLM-2026-0841 Anda sudah dibuat. Petugas survei akan menghubungi Anda dalam 48 jam – bisa langsung di chat ini.\n\nSesuai polis, biaya risiko sendiri Anda adalah Rp300.000.' }],
        ['stage', 4, ['balasan terkirim ✓', 'klaim dibuat · 0 menit kerja petugas']]
      ]
    },
    banking: {
      business: 'Lumen Bank', customer: 'Siti Aminah', phone: '+62 ••• ••••4471', tgId: '73••••09',
      steps: [
        ['in', { voice: { duration: '0:09', transcript: 'Selamat pagi, tolong kirim lima ratus ribu ke cucu saya Raka untuk ulang tahunnya.' } }],
        ['stage', 1, ['pesan suara → ditranskripsi', 'maksud: transfer (0,96)', 'penerima: Raka Pratama ••3000 (dikenal)']],
        ['stage', 2, ['risiko: tinggi → perlu persetujuan biometrik', 'tautan aman: passkey terikat Rp500.000 / R. Pratama']],
        ['out', { text: 'Selamat pagi Ibu Siti! Transfer sudah saya siapkan:\n\nRp500.000 ke Raka Pratama (rekening berakhiran 3000)\nBerita: "Selamat ulang tahun"\n\nUntuk menyetujui, ketuk tombol di bawah dan konfirmasi dengan sidik jari atau Face ID. Kami tidak pernah meminta PIN atau kata sandi di chat ini.', buttons: ['Setujui dengan Face ID'] }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['event', { icon: 'bi-fingerprint', tap: 'Setujui dengan Face ID', pending: 'Halaman aman terbuka – menunggu Face ID…', text: 'Disetujui dengan Face ID (passkey)' }],
        ['stage', 2, ['tanda tangan passkey valid ✓', 'jumlah & penerima cocok ✓']],
        ['stage', 3, ['POST /payments/instant → TX-2026-55813', 'saldo diperbarui ✓']],
        ['out', { text: 'Beres! Rp500.000 sudah dikirim ke Raka secara real-time. Saldo Anda sekarang Rp7.384.170.\n\nSampaikan juga ucapan selamat ulang tahun dari kami! 🎂' }],
        ['stage', 4, ['balasan terkirim ✓', 'pembayaran selesai · tanpa login internet banking']]
      ]
    },
    telecom: {
      business: 'Nexus Telecom', customer: 'Dewi Lestari', phone: '+62 ••• ••••1137', tgId: '41••••66',
      steps: [
        ['in', { text: 'Halo, kenapa tagihan saya bulan ini Rp75.000 lebih mahal dari biasanya?' }],
        ['stage', 1, ['maksud: jelaskan tagihan (0,94)', 'akun via chat terhubung: TEL-99201']],
        ['stage', 2, ['pengirim: akun messenger terhubung ✓', 'risiko: rendah → hanya informasi']],
        ['stage', 3, ['GET /invoices/INV-2026-05', 'pemakaian lebih: 12 GB di nomor kedua']],
        ['out', { text: 'Halo Ibu Dewi! Tambahan Rp75.000 berasal dari pemakaian data berlebih satu kali sebesar 12 GB di nomor kedua.\n\nHanya dengan tambahan Rp20.000/bulan, saya bisa memindahkan Anda ke paket Unlimited agar hal ini tidak terulang. Mau saya pindahkan?', buttons: ['Ya, pindahkan', 'Tidak, terima kasih'] }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['tap', 'Ya, pindahkan'],
        ['stage', 2, ['perubahan kontrak → dikonfirmasi lewat tombol ✓']],
        ['stage', 3, ['PATCH /contracts/TEL-99201', 'paket → UNLIMITED ✓']],
        ['out', { text: 'Beres! Paket Unlimited aktif mulai hari ini. Tarif baru akan terlihat di tagihan berikutnya. Ada lagi yang bisa saya bantu?' }],
        ['stage', 4, ['balasan terkirim ✓', 'upsell +Rp240rb/thn · 0 menit kerja petugas']]
      ]
    },
    utilities: {
      business: 'Metro Energi', customer: 'Sri Wahyuni', phone: '+62 ••• ••••0142', tgId: '29••••58',
      steps: [
        ['in', { photos: ['meteran_gas.jpg'], text: 'Ini meteran gas saya.' }],
        ['stage', 1, ['gambar → angka meteran 44921 (0,99)', 'no. meteran cocok dengan UT-88392 ✓', 'maksud: lapor angka meteran']],
        ['stage', 2, ['pengirim: akun messenger terhubung ✓', 'risiko: rendah → tanpa pemeriksaan tambahan']],
        ['out', { text: 'Selamat siang Ibu Sri! Angka di meteran gas Anda terbaca 44921. Mau saya simpan?', buttons: ['Ya, simpan', 'Tidak, angkanya beda'] }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['tap', 'Ya, simpan'],
        ['stage', 3, ['POST /meter-readings 44921', 'pemakaian 120 m³ → wajar ✓']],
        ['out', { text: 'Terima kasih, sudah tersimpan! Pemakaian Anda sebesar 120 m³ masih dalam batas normal, jadi tagihan bulanan Anda tetap Rp450.000. Tagihan berikutnya akan Anda terima pada 5 Juni.' }],
        ['stage', 4, ['balasan terkirim ✓', 'tanpa login portal']]
      ]
    },
    ecommerce: {
      business: 'Lindgren Fashion', customer: 'Agus Setiawan', phone: '+62 ••• ••••2290', tgId: '66••••13',
      steps: [
        ['in', { text: 'Halo, jaket dari pesanan 4471-2290 ternyata kekecilan. Bisa saya kembalikan?' }],
        ['stage', 1, ['maksud: retur pesanan (0,97)', 'pesanan 4471-2290 → pembeli = chat terhubung ✓']],
        ['stage', 2, ['pengirim: akun messenger terhubung ✓', 'batas retur: sisa 12 hari ✓']],
        ['out', { text: 'Halo Bapak Agus, tentu bisa! Untuk jaket Anda (ukuran M, Rp899.000) ada dua pilihan:', buttons: ['Kembalikan, uang kembali', 'Tukar ke ukuran L'] }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['tap', 'Tukar ke ukuran L'],
        ['stage', 3, ['stok ukuran L: 14 ✓', 'POST /returns → RET-88310 (tukar)', 'label retur dibuat (PDF + QR)']],
        ['out', { text: 'Beres! Ukuran L sudah kami siapkan dan akan dikirim begitu paket retur Anda dipindai – tanpa biaya tambahan.\n\nIni label retur gratis Anda. Cukup tunjukkan kode QR-nya di tempat drop-off.', doc: 'label_retur_RET-88310.pdf' }],
        ['stage', 4, ['balasan terkirim ✓', 'retur + tukar · 0 menit kerja petugas']]
      ]
    },
    health: {
      business: 'Praktik dr. Sari', customer: 'Bambang Susilo', phone: '+62 ••• ••••0417', tgId: '35••••72',
      steps: [
        ['in', { text: 'Selamat pagi, saya ingin membuat janji dengan dr. Sari minggu ini, sudah beberapa hari punggung saya sakit. Kalau bisa pagi hari.' }],
        ['stage', 1, ['maksud: buat janji temu (0,95)', 'pasien via chat terhubung: PAT-20417']],
        ['stage', 2, ['pengirim: akun messenger terhubung ✓', 'data kesehatan → minimal, terenkripsi ✓']],
        ['stage', 3, ['GET /calendar/dr-sari?pagi → 3 jadwal kosong']],
        ['out', { text: 'Selamat pagi Bapak Bambang, dr. Sari masih memiliki jadwal pagi berikut minggu ini. Cukup ketuk waktu yang Anda pilih.\n\nJika keluhan Anda berat atau muncul tiba-tiba, segera hubungi praktik secara langsung atau telepon 112.', buttons: ['Rabu, 08.30', 'Kamis, 10.15', 'Jumat, 09.00'] }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['tap', 'Kamis, 10.15'],
        ['stage', 3, ['POST /appointments → Kamis 10.15 ✓', 'pengingat dijadwalkan: 1 hari sebelumnya']],
        ['out', { text: 'Sudah terjadwal: Kamis, pukul 10.15 dengan dr. Sari. Mohon bawa kartu BPJS atau kartu asuransi Anda.\n\nSehari sebelumnya saya akan mengirim pengingat di sini – Anda bisa membatalkan atau mengubah jadwal kapan saja dengan pesan singkat.' }],
        ['stage', 4, ['balasan terkirim ✓', 'janji temu terjadwal · telepon praktik lebih lega']]
      ]
    },
    hr: {
      business: 'Layanan SDM Northwind', customer: 'Rina Wijaya', phone: '+62 ••• ••••1039', tgId: '80••••44',
      steps: [
        ['in', { text: 'Halo! Sisa cuti saya tahun ini berapa hari ya?' }],
        ['stage', 1, ['maksud: sisa cuti (0,97)']],
        ['stage', 2, ['karyawan via chat terhubung: EMP-1039 ✓', 'tanpa email kantor atau portal SDM']],
        ['stage', 3, ['GET /hr/leave/EMP-1039 → 12 hari']],
        ['out', { text: 'Halo Rina, sisa cuti tahunan kamu untuk 2026 adalah 12 hari.\n\nMau langsung mengajukan cuti? Kirim saja tanggalnya, misalnya "6–10 Juli".' }],
        ['stage', 4, ['balasan terkirim ✓']],
        ['in', { text: 'Sip, kalau begitu 6–10 Juli ya!' }],
        ['stage', 3, ['POST /hr/leave-requests (5 hari)', 'notifikasi atasan: B. Hartono']],
        ['out', { text: 'Beres! Pengajuan cuti kamu untuk 6–10 Juli (5 hari) sudah dikirim ke Bapak Budi Hartono untuk disetujui. Saya kabari di sini begitu disetujui – setelah itu sisa cuti kamu 7 hari.' }],
        ['stage', 4, ['balasan terkirim ✓', 'karyawan lapangan terjangkau tanpa email']]
      ]
    }
  }
};
