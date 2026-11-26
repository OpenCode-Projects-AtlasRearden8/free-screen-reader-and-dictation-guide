# Windows: Narrator, voice, and live captions

Windows includes a screen reader, two different speech-to-text systems, and a system-wide caption window. All are free. The exact options depend on whether you are on Windows 10 or Windows 11, and on your edition and language.

This chapter covers the tools most people need first:

- **Narrator** for hearing and navigating Windows.
- **Voice typing** for quick dictation in any text field.
- **Voice access** for controlling the whole PC by voice on Windows 11.
- **Live captions** for transcribing audio from apps, videos, and the microphone.
- **Read Aloud** in Microsoft Edge for reading web pages and documents aloud.

## What is available on your version

| Feature | Windows 10 | Windows 11 | Notes |
| --- | --- | --- | --- |
| Narrator | Yes | Yes | Built in; no download |
| Voice typing | Yes | Yes | Needs internet; press Win+H |
| Voice access | No | Yes, 22H2 and later | On-device after setup; replaces Windows Speech Recognition on newer builds |
| Live captions | No | Yes, 22H2 and later | On-device; first use downloads language files |
| Read Aloud in Edge | Yes | Yes | Browser-based; not system-wide |

If you are on Windows 10, Narrator and voice typing are still useful, and Edge Read Aloud can cover some reading tasks. Live captions and Voice access require Windows 11.

## Narrator: the built-in screen reader

Narrator reads the screen and lets you navigate with the keyboard, a touchscreen, or a braille display. It works with the Start menu, Settings, File Explorer, Edge, Office apps, and many third-party applications.

### Turn Narrator on and off

- Press **Win+Ctrl+Enter** to start or stop Narrator.
- Or open **Settings > Accessibility > Narrator** and turn it on.
- Press **Win+Ctrl+N** to open Narrator settings.

The first time you start Narrator, it offers a quick start guide. Take it. The guide teaches the Narrator key, basic navigation, and how to stop speech.

### The Narrator key

Narrator commands use a modifier key called the **Narrator key**. By default, either **Caps Lock** or **Insert** works. Commands are written like "Narrator+T" or "Narrator+Spacebar."

You can change the Narrator key in settings if Caps Lock interferes with typing.

### Commands worth memorizing first

| Press | What it does |
| --- | --- |
| Narrator+Space | Turn scan mode on or off |
| Narrator+Right or Left arrow | Move to the next or previous item |
| Narrator+Up or Down arrow | Read the current line or move by line, depending on mode |
| Narrator+Ctrl+Right arrow | Move to the next paragraph or item, depending on mode |
| Narrator+T | Read the window title |
| Narrator+W | Read the window |
| Narrator+R | Read from the current location |
| Narrator+Ctrl+R | Read from the beginning |
| Narrator+Tab | Read the current item |
| Ctrl | Stop speaking |
| Narrator+1 | Toggle input learning |
| Narrator+Esc | Exit Narrator |

These are starting points, not the full list. The official command appendix is the source of truth and is linked at the end of this chapter.

### Scan mode

Scan mode lets you read a document or web page with the arrow keys instead of tabbing through every control. Press **Narrator+Space** to toggle it.

In scan mode:

- **Down arrow** moves to the next line or block.
- **Up arrow** moves to the previous line or block.
- **Right arrow** moves by character.
- **Left arrow** moves by character backward.
- **H** jumps to the next heading in many contexts.
- **Tab** leaves the content and moves to the next control.

If the arrow keys stop working as expected, check whether scan mode is on. This is one of the most common sources of confusion.

### Practice drill

1. Start Narrator with **Win+Ctrl+Enter**.
2. Press **Win** to open Start. Use arrow keys to move through apps.
3. Open **Settings > Accessibility** and navigate to Narrator settings with the keyboard.
4. Open a web page in Edge. Press **Narrator+Space** for scan mode, then use **H** to jump between headings.
5. Press **Ctrl** to stop speech at any time.
6. Exit with **Narrator+Esc**.

If speech is too fast, use **Narrator+Plus** and **Narrator+Minus** to adjust speed. If you cannot hear it, check the output device and volume before changing Narrator settings.

### Natural voices and language

Narrator can download more natural-sounding voices. In **Settings > Accessibility > Narrator**, look for voice selection and language options. Downloads may require internet. Some voices are larger and work better on newer hardware.

The voice you choose for Narrator is separate from the voice used by Edge Read Aloud or Windows system text-to-speech. Changing one does not always change the others.

## Voice typing: quick dictation with Win+H

Voice typing is the fastest way to get text into almost any Windows text field. It uses online speech recognition, so it needs an internet connection.

### Set it up

1. Connect a microphone. A headset is best.
2. Click into a text field where you can type.
3. Press **Win+H**.
4. Wait for the listening indicator, then speak.
5. Say "stop listening" or press the microphone button to stop.

### Tips

- Speak at a normal pace. Pause briefly between sentences.
- Say punctuation if it is not added automatically: "period," "comma," "question mark," "new line," "new paragraph."
- Use "delete that" or select and retype when a word is wrong.
- Press **Win+Alt+H** to move through the voice typing menu with the keyboard.
- Voice typing suppresses audio from your speakers to reduce echo, but a headset still improves accuracy.

### What it is not

Voice typing does not control the whole PC. It only types into the focused text field. For commands such as "open File Explorer" or "click Save," use Voice access on Windows 11.

Voice typing is also not private by default in the same way as an on-device feature. Microsoft documents it as online speech recognition powered by Azure Speech services. If the text is sensitive, check your organization's policy and the current Microsoft privacy documentation.

## Voice access: control the PC by voice

Voice access is a Windows 11 feature that lets you open apps, click controls, scroll, and dictate without touching the keyboard or mouse. It uses on-device speech recognition after the initial setup download.

### Requirements

- Windows 11, version 22H2 or later.
- A microphone.
- Internet for initial setup and language download.
- Available in English, Spanish, French, and German according to Microsoft's FAQ. Check the current language list before relying on it.

### Set it up

1. Open **Settings > Accessibility > Speech**.
2. Turn on **Voice access**.
3. Follow the setup prompts and download the language files.
4. Choose whether voice access starts before or after sign-in.
5. Complete the voice access guide. It is a practice area, and it is worth the five minutes.

You can also search Start for "voice access" and open it from there.

### Commands to try

- "Voice access wake up" to start listening after sleep.
- "Open File Explorer."
- "Switch to Edge."
- "Show numbers" to put numbers on clickable items.
- "Click 3" to click the numbered item.
- "Scroll down."
- "Go to sleep" to stop listening without turning the feature off.
- "What can I say?" to see help.

The exact command set changes. Microsoft publishes a command list linked from the setup page.

### Voice access versus voice typing

| | Voice typing | Voice access |
| --- | --- | --- |
| Shortcut | Win+H | Settings or Start |
| Scope | Types into a text field | Controls the whole PC |
| Internet | Required | Not required after setup |
| Best for | Drafting text | Hands-free navigation and editing |

If voice access is running and you press **Win+H**, Windows may tell you to dictate through voice access instead.

## Live captions: captions for any audio

Live captions displays automatic captions for audio playing on your PC. It can also caption microphone input, which makes it useful for in-person conversations.

### Turn it on

- Press **Win+Ctrl+L**.
- Or open **Settings > Accessibility > Captions** and turn on **Live captions**.
- Or use Quick Settings and the Accessibility flyout.

The first time you use it, Windows asks for consent to process voice data and downloads language files. The processing is on-device. According to Microsoft, audio, voice data, and captions do not leave the device and captions are not stored.

### Use it well

1. Start the audio or video you want to follow.
2. Turn on Live captions.
3. Drag the caption window where it is comfortable.
4. Open the caption settings to change text size, style, and position.
5. To caption people around you, enable the microphone option in the caption window.

Live captions can translate on Copilot+ PCs running Windows 11 24H2 or later. Translation support is more limited than captioning and depends on the language pair. Do not assume it is available on every PC.

### Limitations

- It captions speech, not music lyrics or complex sound effects.
- Accuracy drops with background noise, overlapping speakers, and unusual names.
- It is not a substitute for a professional captioner in a legal, medical, or emergency setting.
- It may not capture audio from protected content or some apps.

## Edge Read Aloud and Immersive Reader

If you mainly need to **read** rather than navigate, Microsoft Edge can read web pages, PDFs, and some documents aloud. This is often easier than learning a full screen reader.

- Open a page in Edge.
- Use the Read Aloud control in the address bar or the **More** menu.
- Use Immersive Reader to simplify the page, change spacing, and highlight lines.

Read Aloud is not a screen reader. It reads content, not controls. Use Narrator when you need to operate the interface.

## A 20-minute Windows setup

- [ ] Update Windows and restart if updates are pending.
- [ ] Plug in or pair a microphone. Test it in **Settings > System > Sound**.
- [ ] Start Narrator and complete the quick start.
- [ ] Practice scan mode on a familiar web page.
- [ ] Test voice typing in Notepad with one sentence.
- [ ] On Windows 11, open Voice access and complete its guide.
- [ ] Turn on Live captions and caption a short video.
- [ ] Decide which feature you will use daily and write its shortcut on a note.
- [ ] Turn off any feature you do not need. You can always turn it back on.

## If this does not work

| Problem | Try this |
| --- | --- |
| Narrator is silent | Check volume, output device, and whether Narrator is muted. Press Ctrl to stop speech, then Narrator+R to read again. |
| Narrator reads too fast | Narrator+Minus to slow down; adjust voice speed in settings. |
| Voice typing hears nothing | Check microphone permission in **Settings > Privacy & security > Microphone**. Make sure the correct input device is selected. |
| Voice typing inserts wrong words | Use a headset, reduce background noise, speak punctuation, and proofread. |
| Voice access will not start | Confirm Windows 11 22H2 or later, install pending updates, and complete the language download. |
| Live captions is missing | Confirm Windows 11 22H2 or later. Check Windows Update and language availability. |
| Captions are delayed | Expect some latency. Close heavy apps, use a wired or close microphone, and avoid overlapping speech. |
| Audio feedback or echo | Use headphones, lower speaker volume, or disable microphone captioning when not needed. |

## Official sources

- [Complete guide to Narrator](https://support.microsoft.com/en-us/accessibility/windows/narrator/complete-guide-to-narrator)
- [Narrator keyboard commands and touch gestures](https://support.microsoft.com/en-us/accessibility/windows/narrator/appendix-b-narrator-keyboard-commands-and-touch-gestures)
- [Use voice typing to talk instead of type](https://support.microsoft.com/en-us/accessibility/windows/use-voice-typing-to-talk-instead-of-type-on-your-pc)
- [Set up voice access](https://support.microsoft.com/en-us/accessibility/windows/voice-access/set-up-voice-access)
- [Use voice access to control your PC](https://support.microsoft.com/en-us/accessibility/windows/voice-access/use-voice-access-to-control-your-pc-author-text-with-your-voice)
- [Use live captions](https://support.microsoft.com/en-us/accessibility/windows/use-live-captions-to-better-understand-audio)
- [Windows accessibility features](https://www.microsoft.com/en-us/windows/accessibility-features)

Next: [macOS](03-macos.md) or the [dictation playbook](07-dictation-playbook.md).
