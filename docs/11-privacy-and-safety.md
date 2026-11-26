# Privacy and safety

Accessibility tools often need your microphone, your screen, or both. That is a lot of trust. This chapter explains the questions to ask, the settings to check, and the situations where you should slow down.

This is general education, not legal, medical, or compliance advice. Rules vary by country, employer, and industry.

## The central question: where does the audio go?

Ask three questions about any dictation or caption tool:

1. **Is audio processed on the device or sent to a server?**
2. **Is audio stored, and for how long?**
3. **Is a transcript stored, and who can access it?**

The answers can differ within one product. A tool may process basic dictation on-device but send audio to the cloud for translation, "fix it" suggestions, or detailed edits. Read the current documentation and the app's privacy settings.

| Tool | Typical processing | What to verify |
| --- | --- | --- |
| Windows Narrator | On-device speech | Voice downloads and telemetry settings |
| Windows voice typing | Online, Azure Speech | Network requirement and Microsoft privacy terms |
| Windows Voice access | On-device after setup | Language downloads and permissions |
| Windows Live captions | On-device | Microphone consent and language packs |
| macOS VoiceOver | On-device | Voice downloads and analytics |
| macOS Dictation | On-device in many languages | Keyboard settings show processing details |
| macOS Live Captions | On-device | Apple silicon requirement and language packs |
| iOS/iPadOS Dictation | On-device in many languages | Search fields may send text to a search engine |
| iOS/iPadOS Live Captions | On-device | Call caption retention setting |
| Android TalkBack | On-device | Accessibility service permission |
| Gboard voice typing | On-device for many features; some online | Privacy settings and advanced features |
| Android Live Caption | On-device | Language pack and call captioning |
| Android Live Transcribe | On-device or cloud depending on language/settings | Offline packs and transcript retention |
| Orca | On-device | Speech Dispatcher and voice engine |
| Linux dictation tools | Varies by tool and model | Model location, network access, input backend |

Vendors update these details. Treat the table as a starting point, not a permanent guarantee.

## Permissions are power

- **Microphone** lets an app hear you. Grant it only to apps you use for dictation or captions.
- **Speech recognition** on Apple devices lets an app convert speech to text. It is separate from microphone access.
- **Accessibility service** on Android lets an app read the screen and perform actions. This is extremely powerful. Only grant it to trusted apps.
- **Screen recording** on macOS lets an app capture screen content. Prefer built-in tools that do not need it.
- **Input monitoring** on macOS lets an app watch keyboard or input events. Dictation tools may need it to type into other apps.
- **Notifications** are lower risk but can reveal sensitive content on a lock screen.

Review permissions periodically. Revoke access for apps you no longer use.

## Consent and other people

Captioning a conversation creates a text record of someone else's speech. In many places, that requires consent or at least notice. Ethical practice:

- Tell people when captions or transcription are on.
- Explain whether the text is saved.
- Ask before recording a call or meeting.
- Do not share transcripts without permission.
- Give people a way to opt out.
- Follow workplace policy and applicable law.

This matters especially in healthcare, education, legal settings, and journalism.

## Sensitive information

Do not dictate or caption:

- Passwords and passcodes.
- Full payment card numbers.
- Government identification numbers.
- Account recovery codes.
- Client secrets or trade secrets.
- Protected health information without approval.
- Anything you would not want stored on a vendor's server.

If you must handle sensitive information, use an approved on-device tool, confirm retention, and follow your organization's policy.

## Healthcare workers: extra care

This manual is education only. It is not medical advice and does not create a clinical standard.

If you work in healthcare:

- Treat consumer captioning and dictation as potential disclosures of patient information.
- Check whether the tool is approved by your employer.
- Do not assume a consumer app is HIPAA-compliant. Many vendors explicitly say it is not.
- Use a qualified medical interpreter for language access. Do not rely on machine translation for clinical communication.
- Verify medication names, doses, and instructions in writing.
- Do not use captions as the sole record of a consent conversation.
- Do not rely on captions in an emergency.

The same caution applies to legal, financial, and social-services work.

## Minors and vulnerable people

- Get consent from a parent or guardian when required.
- Do not record or transcribe a child's private conversation without a clear reason.
- Be careful with captions in classrooms; other students may be identifiable.
- Do not publish transcripts that reveal a vulnerable person's identity.

## Workplace considerations

- Ask whether the device is managed by IT.
- Check whether accessibility software is allowed.
- Use employer-approved tools for confidential meetings.
- Do not install browser extensions that request access to all sites without approval.
- Report inaccessible software to IT or the vendor.

Accessibility accommodations are often a legal right, but the specific process depends on where you work.

## Deletion and retention

Ask:

- Does the app keep audio?
- Does it keep transcripts?
- For how long?
- Can I delete them?
- Are they backed up?
- Are they used to train models?
- Can I opt out?

Turn off training or personalization where possible. Delete old recordings and transcripts. Check cloud storage and backups, not just the app.

## Privacy settings to check

### Windows

- **Settings > Privacy & security > Microphone**
- **Settings > Privacy & security > Speech**
- **Settings > Privacy & security > Diagnostics & feedback**
- **Settings > Accessibility > Captions** for caption options

### macOS

- **System Settings > Privacy & Security > Microphone**
- **System Settings > Privacy & Security > Speech Recognition**
- **System Settings > Privacy & Security > Accessibility**
- **System Settings > Keyboard > Dictation** for processing details

### iOS and iPadOS

- **Settings > Privacy & Security > Microphone**
- **Settings > Privacy & Security > Speech Recognition**
- **Settings > Accessibility > Live Captions** for call caption retention

### Android

- **Settings > Apps > [app] > Permissions**
- **Settings > Accessibility** for enabled services
- **Gboard > Settings > Privacy**
- **Live Transcribe > Settings** for offline and transcript options

### Linux

- Check your desktop's microphone permissions and any sandboxing (Flatpak, Snap, or portal settings).
- Check whether the dictation tool has network access.
- Check where models and transcripts are stored in your home directory.
- Remove models and recordings you no longer need.

## A privacy review you can do in ten minutes

- [ ] List the accessibility apps and services you have enabled.
- [ ] For each one, ask: does it need microphone, screen, or accessibility access?
- [ ] Revoke access for anything you do not use.
- [ ] Check whether dictation and captions are on-device or cloud-based.
- [ ] Turn off model training or personalization where possible.
- [ ] Delete old transcripts and recordings.
- [ ] Check whether your lock screen shows sensitive notifications.
- [ ] Confirm your workplace policy for confidential information.
- [ ] Write down one rule you will follow, such as "no patient information in consumer dictation."

## Safety limits

- Do not rely on captions or speech recognition in an emergency.
- Do not use screen recognition or image descriptions for navigation without a reliable backup.
- Do not use machine transcription as the only record of a high-stakes conversation.
- Do not assume a feature works in every language, accent, or noisy environment.
- Keep a non-digital backup for critical information.

## If something goes wrong

- Turn off the microphone or caption feature.
- Revoke the app's permission.
- Delete the transcript or recording if possible.
- Tell your privacy or security contact at work if sensitive data may have been disclosed.
- Do not post the data publicly while asking for help.
- Follow your organization's incident process.

## Official privacy resources

- [Microsoft Privacy Statement](https://privacy.microsoft.com/privacystatement)
- [Apple Privacy](https://www.apple.com/privacy/)
- [Google Privacy](https://policies.google.com/privacy)
- [GNOME Privacy](https://help.gnome.org/gnome-help/privacy.html)

Next: [Official links](12-official-links.md).
