---
id: demo-creation
name: Demo Creation
type: specialized-workflow
version: "0.1.0"
related: [portfolio-and-project-presentation, testing-and-verification, external-sharing-cleanup, tool-use-consent]
purpose: Produce accurate, concise screenshots, animated GIFs and video demonstrations of real application behavior using existing capture tools and repeatable scenarios where useful.
use_when: Create, refresh or regenerate a project demo, README preview, portfolio screenshot, GIF, video or recording of a defining interaction.
---

# Demo Creation

Make it easy to say "Make a demo of this app" or "Refresh the GIF showing this feature" without having to specify a recording workflow every time.

## 1. Discover

- Inspect the project documentation, existing media, launch instructions and available UI tests. Identify the actual implemented interaction that best communicates the requested feature or the application's distinctive value.
- Reuse a suitable existing demo or test before inventing a scenario. Prefer one defining interaction, around five seconds when practical; use longer recordings only when necessary to understand the feature.
- Choose the smallest useful output: PNG for static appearance, GIF for short silent interactions, MP4 for longer or smoother demonstrations or when audio matters. Match the intended destination and its supported formats.

## 2. Prepare

- Establish the app version or source revision, launch method, actual execution environment and available capture tools. Do not claim access to an app or desktop that is unavailable.
- Use an isolated demo session with fictional or non-sensitive sample data, a clean window, readable text, and representative dimensions and theme. Preserve the real interface and existing user state.
- Close or exclude unrelated windows, notifications, personal paths, usernames, credentials, private repository names, conversations and other sensitive information. Avoid recording production accounts or private workspaces.
- Use existing free or authorized tools within the [Tool Use and Consent Boundaries](tool-use-consent.md). Do not install tools, invoke restricted capabilities, alter application behavior, or publish media without the relevant authorization.

## 3. Perform and capture

- Launch the actual application and perform the requested interaction, preferably by reusing or adapting existing UI or end-to-end tests. Keep test assertions intact and avoid adding artificial behavior solely for a recording.
- Capture a representative initial state, readable action sequence and visible result. Use pauses or deliberate pacing when useful. Include a cursor or action highlight only if it improves comprehension and reflects the real interaction.
- Use the platform-appropriate capture method. Prefer direct screenshots or recordings over generated approximations. If automation is unavailable, use existing genuine media or provide a concise manual recording procedure; identify the missing capability and any unexecuted steps.
- Trim unnecessary setup and waiting, crop to the relevant surface, and compress appropriately without making text unreadable or misrepresenting behavior. For audio applications, capture actual permitted application audio in a suitable video format; GIF has no audio.

## 4. Reproduce when useful

For recurring demos, preserve a lightweight scenario in the existing project structure. Reuse existing scripts, fixtures and UI tests where practical. A scenario can be a short document, configuration or executable script; no new framework or folder is required.

Record only what is needed to regenerate the output: the app revision or version, launch/setup method, sample state, interaction steps, capture settings, output path and expected visible result. Prefer stable names and the existing asset directory. For example, an optional layout is:

```text
demos/
  scenarios/
    core-interaction.yaml
  assets/
    preview.png
    demo.gif
    demo.mp4
```

Keep source scenarios separate from generated media where useful. Do not commit large raw recordings or duplicate assets by default. Refresh existing demos in place when explicitly requested; use source revisions and scenario expectations to identify potentially stale media rather than assuming every commit requires regeneration. Do not make demo creation a mandatory development milestone.

## 5. Verify and deliver

- Open or play the actual exported asset. Check that it shows the intended real interaction, has readable framing and pacing, contains no unnecessary private information, and has an appropriate format and file size for its destination. Check audio when requested.
- Distinguish successful capture, visual review, and application test results. A demo is evidence of the shown interaction, not proof of comprehensive correctness. Follow [Testing and Verification](testing-and-verification.md) when making testing claims.
- Report the source version, output paths, format, and what was actually captured and checked; explicitly identify missing or unverified items. Never fabricate output, screenshots, links, or successful execution.
- Use [Portfolio and Project Presentation](portfolio-and-project-presentation.md) for README and portfolio placement when requested. Apply [External-Sharing Cleanup](../workflows/external-sharing-cleanup.md) to public-facing content. Preparing an asset does not independently authorize publishing it.

## Prior art and capture options

Select tools based on the application and execution environment; these are options, not required dependencies.

- [Playwright](https://playwright.dev/docs/screenshots) — browser UI automation and screenshots; [video recording](https://playwright.dev/docs/videos) for browser sessions.
- [Windows UI Automation](https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32) — native Windows UI automation; pair with an available screenshot or screen-recording tool.
- [ScreenToGif](https://www.screentogif.com/) — desktop capture and GIF editing when manual recording is more practical.
- [FFmpeg](https://ffmpeg.org/) — media conversion, trimming, resizing and compression.

Reuse established tools and project automation rather than building another screen recorder. Tool availability and compatibility must be checked in the actual environment.

**Success criterion:** The requested real application behavior is captured in a verified, usable asset, with repeatable steps retained when beneficial, or the actual capture blocker is reported without claiming a demo was produced.
