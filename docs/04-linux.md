# Linux: Orca, dictation, and captions

Linux is different from the other platforms in this manual. It has a strong free screen reader, Orca, built into the GNOME desktop and available on most distributions. It does **not** have a universal, system-wide dictation feature or a universal, system-wide live-caption feature comparable to Windows or macOS. Those gaps are real, and this chapter names them instead of pretending otherwise.

You can still build a good free setup. The path is:

- **Orca** for screen reading.
- **Speech Dispatcher** and **eSpeak NG** for speech output.
- A local-first dictation app for voice typing, if your distribution does not yet include one.
- **Chrome Live Caption** for browser audio, plus a phone or local transcription tool for other audio.

This chapter assumes a desktop Linux system, not a server. Commands are examples for Debian/Ubuntu, Fedora, and Arch. Use your distribution's package manager if it differs.

## What is built in

| Feature | Status on Linux | Notes |
| --- | --- | --- |
| Orca screen reader | Built into GNOME; installable elsewhere | Free and open source; speech and braille |
| Speech output | Speech Dispatcher plus a synthesizer | Usually eSpeak NG; other voices can be added |
| System-wide dictation | Not standard in GNOME or KDE Plasma as of late 2026 | Ubuntu 26.10 introduced Myna; availability varies |
| System-wide live captions | Not standard | Chrome Live Caption covers browser audio; other apps need another tool |
| On-screen keyboard | Available in GNOME and KDE | Useful with a mouse, switch, or touch |
| Magnifier | Available in GNOME and KDE | Useful for low vision |

The important distinction: Orca is a first-class built-in. Dictation and captions are usually add-ons, distribution features, or browser features.

## Orca: the built-in screen reader

Orca reads the graphical desktop using speech and refreshable braille. It works with applications that support AT-SPI, the Linux accessibility infrastructure. That includes GTK, Qt, LibreOffice, Firefox, Chromium, and many others.

### Install Orca if it is missing

On many GNOME systems Orca is already installed. If not:

```bash
# Debian or Ubuntu
sudo apt install orca speech-dispatcher espeak-ng

# Fedora
sudo dnf install orca speech-dispatcher espeak-ng

# Arch Linux
sudo pacman -S orca speech-dispatcher espeak-ng
```

Package names can differ. Search your distribution's software center for "Orca" and "Speech Dispatcher" if a command fails.

### Turn Orca on and off

- In GNOME, press **Super+Alt+S** to toggle the screen reader.
- Or open **Settings > Accessibility** and turn on **Screen Reader**.
- Or run `orca` in a terminal.
- To open Orca preferences, press **Orca+Space** while Orca is running, or run `orca --setup`.

The Orca modifier is usually **Insert**. Some setups use **Caps Lock**. Check the Orca preferences if a command does not work.

### Commands worth memorizing first

| Press | What it does |
| --- | --- |
| Super+Alt+S | Toggle Orca in GNOME |
| Orca+Space | Open Orca preferences |
| Orca+H | Enter Learn Mode |
| Esc | Exit Learn Mode |
| Orca+Left or Right arrow | Move to the previous or next object |
| Orca+Up or Down arrow | Move by line or item, depending on context |
| Orca+Enter | Activate the current item |
| Orca+Tab | Read the current item |
| Orca+End | Read from the current location to the end |
| Orca+Home | Read from the beginning |
| Numpad Plus | Read from the current location, depending on layout |
| Numpad Enter | Activate the current item, depending on layout |

Orca has desktop and laptop keyboard layouts. The exact bindings differ. Use **Learn Mode** to discover what a key does without triggering it. The official command reference is the source of truth.

### Learn Mode

Press **Orca+H**. Orca announces each key you press and the command it is bound to. Press **Esc** to leave. This is the fastest way to learn Orca because it adapts to your keyboard layout.

### Flat review

Flat review lets you explore a window spatially, as if you were moving a cursor over the screen. It is useful for reading text that is not in a normal document flow, such as a dialog or a custom app. Commands are in the Orca command reference; many users bind flat review to the numeric keypad.

### Practice drill

1. Start Orca with **Super+Alt+S**.
2. Open **Settings > Accessibility** and navigate with the arrow and Tab keys.
3. Press **Orca+H** and press a few keys to hear what they do. Press **Esc**.
4. Open Firefox or Chromium and load a familiar page. Use Orca's structural navigation to move by heading and link.
5. Open a text editor and type a sentence. Check whether Orca echoes characters and words.
6. Press **Orca+Space** to open preferences and adjust speech rate and voice.

If speech is slow or robotic, install a better synthesizer or voice. eSpeak NG is reliable and small; other synthesizers may sound more natural but require more setup.

## The Linux dictation gap

As of late 2026, GNOME and KDE Plasma do not ship a universal dictation shortcut that types into any focused app. This is not a failure of your setup. It is a platform gap.

Ubuntu 26.10 introduced **Myna**, an on-device speech-to-text project for Ubuntu Desktop. It targets GNOME on Wayland, prioritizes local processing, and is designed to be a first-class dictation experience. Availability may depend on your Ubuntu edition, installation type, and updates. Check whether Myna is present before installing a third-party tool.

If Myna is not available, choose a free local-first option:

| Tool | Type | Good for | Notes |
| --- | --- | --- | --- |
| Speech Note | Desktop app with local models | Transcribing in its own window; privacy | Flatpak; not always system-wide typing |
| Handy | Press-to-talk desktop app | Offline dictation into other apps | Free and open source; Wayland support varies |
| nerd-dictation | Script using VOSK | X11 users who like configuration | On Wayland, needs an input tool such as ydotool or dotool |
| Vocalinux | Desktop app with local engines | X11 and Wayland, packaged builds | Free and open source; check current release notes |
| Myna | Ubuntu desktop feature | Ubuntu 26.10+ on GNOME Wayland | Newer; confirm availability on your install |

Do not install random "speech to text" browser extensions that ask for access to every page. Prefer tools whose source code and privacy documentation you can inspect.

### Wayland and X11 matter

Dictation tools often work by simulating keystrokes. On **X11**, this is relatively unrestricted. On **Wayland**, compositors intentionally restrict global input injection. That is a security feature, not a bug.

Check your session type:

```bash
echo "$XDG_SESSION_TYPE"
```

If it prints `wayland`, a dictation tool may need:

- A supported input backend such as `wtype`, `ydotool`, or `dotool`.
- Permission to access `/dev/uinput`.
- A desktop-specific extension or portal.
- A clipboard-based fallback instead of direct typing.

If it prints `x11`, older tools such as nerd-dictation with xdotool are more likely to work out of the box.

### A pragmatic dictation workflow

If system-wide dictation is unreliable on your setup:

1. Use Speech Note or a local Whisper tool to transcribe in its own window.
2. Copy the text.
3. Paste it into the app you are using.
4. Keep sensitive audio local and delete recordings when done.

This is less elegant than Windows voice typing, but it is private and dependable.

## Live captions on Linux

There is no universal built-in live-caption window in GNOME or KDE. Practical free options:

### Chrome Live Caption

Chrome on Windows, macOS, and Linux can caption audio and video played in the browser. Processing is local according to Google, and captions are not stored. This covers web videos, web calls, and media files you open in Chrome.

1. Open Chrome.
2. Go to **Settings > Accessibility > Captions** on Linux.
3. Turn on **Live Caption**.
4. Add languages if needed.
5. Play audio in Chrome.

Chrome Live Caption is not system-wide. It will not caption a native video player, a desktop meeting app, or a conversation in the room.

### Browser and app captions

- Many video sites and meeting apps have their own caption or transcript features. Look for a **CC** button, a transcript panel, or an accessibility menu.
- Firefox and Chromium support platform caption settings where the site provides captions.
- Some video players can display subtitles from a file. This is not live transcription, but it is often better than automatic captions when a prepared subtitle file exists.

### Use a phone as a caption device

For in-person conversations, a phone running Android Live Transcribe or iPhone Live Captions can act as a second screen. Put the phone on the table with the microphone toward the speaker. This is often more accurate than trying to caption through a laptop microphone in a noisy room.

### Local transcription tools

If you need a saved transcript and privacy matters, use a local Whisper-based tool. Many are free and open source. Check:

- Whether the model runs locally or sends audio to a service.
- Where recordings and transcripts are stored.
- Whether you can delete them easily.
- How much CPU, GPU, and RAM the model needs.

Do not assume "open source" means "no network." Read the documentation.

## Accessibility settings in GNOME

Useful built-in settings:

- **Settings > Accessibility > Seeing:** screen reader, magnifier, high contrast, large text.
- **Settings > Accessibility > Hearing:** visual alerts, mono audio.
- **Settings > Accessibility > Typing:** on-screen keyboard, sticky keys, slow keys, bounce keys.
- **Settings > Accessibility > Pointing and Clicking:** mouse keys, click assist.
- **Settings > Region & Language:** input sources and keyboard layouts.

KDE Plasma has a comparable Accessibility section in System Settings. The names differ, but the categories are similar.

## A 30-minute Linux setup

- [ ] Confirm your desktop environment and whether you are on Wayland or X11.
- [ ] Install Orca and Speech Dispatcher if they are missing.
- [ ] Start Orca and complete a short navigation drill.
- [ ] Use Learn Mode to discover the Orca modifier and basic commands.
- [ ] Test a local dictation tool in its own window, or check whether Myna is available.
- [ ] Turn on Chrome Live Caption and caption a web video.
- [ ] Test captions with your phone as a second device.
- [ ] Write down which tools you will actually maintain. Linux setups can become fragile if you install too many overlapping packages.

## If this does not work

| Problem | Try this |
| --- | --- |
| Orca does not start | Install `orca` and `speech-dispatcher`. Check that a speech synthesizer such as `espeak-ng` is installed. Run `orca` in a terminal to see errors. |
| Orca starts but is silent | Check volume, output device, and Speech Dispatcher. Test `spd-say "hello"` in a terminal. |
| Orca commands do not work | Confirm the Orca modifier. Try Insert instead of Caps Lock, or check preferences. |
| Orca reads some apps poorly | The app may not expose accessibility information. Try a different app or report the issue. |
| Dictation types nothing | Check whether you are on Wayland. Confirm the input backend, permissions, and microphone. |
| Dictation is inaccurate | Use a headset, reduce noise, choose the right language model, and proofread. |
| Chrome Live Caption is missing | Update Chrome. Check **Settings > Accessibility > Captions**. Language support varies. |
| Captions lag or drop words | Close heavy tabs, use a wired microphone, and avoid overlapping speech. |

## Official sources

- [Orca Screen Reader](https://help.gnome.org/orca/)
- [Orca commands](https://help.gnome.org/orca/commands.html)
- [GNOME: Read screen aloud](https://help.gnome.org/gnome-help/a11y-screen-reader.html)
- [GNOME accessibility](https://help.gnome.org/gnome-help/a11y.html)
- [Orca project site](https://orca.gnome.org/)
- [Introducing Myna: speech to text for Ubuntu Desktop](https://discourse.ubuntu.com/t/introducing-myna-speech-to-text-for-ubuntu-desktop/84251)
- [Speech Note](https://github.com/mkiol/dsnote)
- [Handy](https://handy.computer/)
- [nerd-dictation](https://github.com/ideasman42/nerd-dictation)
- [Vocalinux](https://github.com/VocaHQ/vocalinux)
- [Chrome Live Caption](https://support.google.com/chrome/answer/10538231?hl=en)

Next: [iOS and iPadOS](05-ios.md) or the [privacy and safety](11-privacy-and-safety.md) chapter.
