# Troubleshooting without the panic

Most accessibility problems are ordinary technology problems wearing a fancy hat. The microphone is muted. The wrong output device is selected. The app does not expose its buttons. The language pack never finished downloading.

Work from the outside in. Do not reset everything at once. Change one thing, test, and note the result.

## The five-minute triage

1. **Is the device making any sound at all?** Play a system sound or a video. If not, fix volume, output, and mute first.
2. **Is the microphone working?** Record a voice memo or use the system sound tester. If not, fix input and permission first.
3. **Is the feature actually on?** Check the toggle, the shortcut, and whether the feature turned itself off after a timeout.
4. **Is the right app focused?** Dictation and captions often follow the active window. Click the intended field or app.
5. **Did anything update?** An OS or app update can move settings, reset permissions, or change a shortcut.

If all five are fine, move to the specific sections below.

## No speech from a screen reader

| Check | What to do |
| --- | --- |
| Volume and output | Raise volume, unmute, and select the correct speakers or headphones. |
| Screen reader mute | Check the screen reader's own mute setting. Narrator, VoiceOver, TalkBack, and Orca each have one. |
| Speech rate | A very high rate can sound like silence or gibberish. Slow it down. |
| Voice download | Some natural voices require a download. Check the voice settings. |
| Speech service | On Linux, test `spd-say "hello"` to see whether Speech Dispatcher works outside Orca. |
| Bluetooth | Audio may be routed to a disconnected or distant Bluetooth device. Turn Bluetooth off and test. |
| Safe mode | If speech works in safe mode, a startup app or extension may be interfering. |

### Narrator-specific

- Press **Win+Ctrl+Enter** to toggle.
- Press **Ctrl** to stop speech, then **Narrator+R** to read again.
- Open **Win+Ctrl+N** and check the voice and startup settings.
- If Narrator speaks before sign-in but not after, check the "start after sign-in" setting.

### VoiceOver-specific

- Press **Cmd+F5** and check the welcome dialog.
- Press **Ctrl** to pause or resume.
- Check **VoiceOver Utility > Speech > Voices** for Mute Speech.
- If VoiceOver is on but silent on one app, the app may not be accessible. Try another app.

### TalkBack-specific

- Check media volume, not just ring volume.
- Open TalkBack settings and confirm speech is enabled.
- Run the TalkBack tutorial to confirm gestures.
- If TalkBack speaks in some apps but not others, the app may lack labels.

### Orca-specific

- Run `orca` in a terminal and read the error output.
- Test `spd-say "hello"`.
- Check that `speech-dispatcher` and a synthesizer such as `espeak-ng` are installed.
- Try `orca --replace` if an old instance is stuck.

## Dictation inserts nothing

1. Confirm the cursor is in a text field.
2. Confirm the microphone permission for the specific app.
3. Confirm the correct input device is selected.
4. Wait for the listening indicator before speaking.
5. Check whether the tool requires internet.
6. Check whether a language pack is installed.
7. Restart the app, then the device.

On macOS, check **System Settings > Privacy & Security > Microphone** and **Speech Recognition**. On Windows, check **Settings > Privacy & security > Microphone**. On Android, check the app's permission in **Settings > Apps > [app] > Permissions**. On iOS, check **Settings > Privacy & Security > Microphone**.

## Dictation inserts the wrong words

- Move the microphone closer.
- Use a headset.
- Reduce background noise.
- Speak one sentence at a time.
- Check the selected language and dialect.
- Add names to custom vocabulary.
- Slow down slightly.
- Proofread before sending.

If the errors are consistently similar sounds, the model may be confusing homophones. Rephrase the sentence. If the errors are random, the audio is probably the problem.

## Captions do not appear

- Confirm the feature is on.
- Confirm audio is actually playing.
- Check whether the caption window is hidden, minimized, or behind another window.
- Check the selected source: app audio versus microphone.
- Download the language pack.
- Update the app or OS.
- Try a different video or app to isolate the problem.

If captions work in one app but not another, the other app may use protected audio or a rendering path the caption tool cannot capture.

## Captions are inaccurate or delayed

- Use a closer microphone.
- Reduce background noise.
- Avoid overlapping speakers.
- Match the language.
- Close heavy apps.
- Use a wired connection if the tool is cloud-based.
- Accept that some latency is normal.
- Use the meeting app's own captions when possible.

Do not judge a caption tool by a single noisy test. Run the accuracy test in the [live captions playbook](08-live-captions-playbook.md) in both quiet and noisy conditions.

## A screen reader cannot read an app

The app may not expose accessibility information. Try:

- Updating the app.
- Using the app's own keyboard shortcuts.
- Using a browser instead of a desktop app, or the reverse.
- Turning on screen recognition or image descriptions, if available.
- Reporting the problem to the developer with the app name, version, OS version, and exact steps.

A screen reader is not a camera. It can only announce what the app exposes. Custom-drawn interfaces are a common cause of silence.

## Keyboard shortcuts conflict

- Screen readers use modifier keys to avoid conflicts. Learn the modifier.
- Some apps capture the same shortcut. Check the app's keyboard settings.
- On macOS, check **System Settings > Keyboard > Keyboard Shortcuts**.
- On Windows, check the app's settings and the Narrator command list.
- On Linux, check the desktop's keyboard shortcuts and Orca's keybindings.
- On Android, check TalkBack gesture customization.

If a shortcut works in one app but not another, the app is probably intercepting it.

## Bluetooth audio problems

- Confirm the device is connected and selected as the output.
- Turn off Bluetooth and test with wired headphones or speakers.
- Re-pair the device.
- Check whether the microphone is using the headset profile, which can sound lower quality.
- Keep the device charged.

Bluetooth adds latency. For live captions and dictation, wired audio is often more reliable.

## Performance and battery

Screen readers, dictation, and captions all use CPU. On older devices:

- Close unused apps and browser tabs.
- Use a smaller or lower-quality speech model if the tool allows it.
- Turn off captioning when not needed.
- Keep the device plugged in for long sessions.
- Expect battery drain from always-listening features such as Sound Notifications.

If the device becomes hot or sluggish, disable the feature and re-enable it only for the task at hand.

## After an update

Updates can:

- Move settings to a new menu.
- Reset microphone or accessibility permissions.
- Change a keyboard shortcut.
- Require a new language download.
- Change which voice is used.

Re-check the official documentation after a major update. If a feature disappeared, search Settings for its name before assuming it was removed.

## When to reset

Reset only one layer at a time:

1. Restart the app.
2. Restart the device.
3. Toggle the feature off and on.
4. Remove and re-add the language pack.
5. Reset the feature's settings to default.
6. Reinstall the app.
7. Reset the device only as a last resort, after a backup.

Do not erase a device to fix a microphone permission.

## How to report a bug well

Include:

- Device model and OS version.
- App name and version.
- The exact feature and setting.
- Steps to reproduce.
- What you expected.
- What happened instead.
- Whether it works in another app.
- A screenshot or screen recording if it does not expose private information.
- Whether a screen reader, braille display, or switch is involved.

Do not include passwords, medical records, client data, or personal information in a public bug report.

## Quick reference

| Symptom | First thing to check |
| --- | --- |
| No sound | Volume, output device, mute |
| No dictation | Microphone permission, input device, focus |
| No captions | Feature toggle, audio source, language pack |
| Wrong words | Microphone distance, noise, language |
| Screen reader silent in one app | App accessibility, update, alternative app |
| Shortcut does nothing | Modifier key, app conflict, feature state |
| Everything broke after update | Settings moved, permission reset, language pack |

## Official support routes

- [Microsoft Accessibility support](https://www.microsoft.com/en-us/accessibility)
- [Apple Accessibility](https://www.apple.com/accessibility/)
- [Google Accessibility support](https://support.google.com/accessibility/)
- [GNOME Accessibility](https://help.gnome.org/gnome-help/a11y.html)

Next: [Privacy and safety](11-privacy-and-safety.md).
