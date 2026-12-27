# Native Electron checks

Use this guide when a failure depends on the desktop shell, window sizing,
focus, shortcuts or IPC.

## Run the built app in isolation

The primary agent runs the native check on a machine with a graphical session.
Rebuild with the project's own build command after changes to the renderer,
main process or backend, so the check covers the current checkout.

Use the project's desktop test harness if it has one. Otherwise launch the
checkout's build through Playwright's `_electron`. Before launching, read the
main process to find everywhere the app keeps state: `userData`, dotfolders in
the home directory, the keychain, a local server's database. Point each one at a
temporary location. `--user-data-dir` only moves Electron's own profile. If some
state can't be redirected, report the gap instead of running against live data.

Adapt this skeleton to the feature. Replace the entry point, the environment
variable and the probe. Save it as an `.mjs` file in the project so imports
resolve, and delete it afterwards.

```js
import { _electron as electron } from "playwright";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";

const profile = await mkdtemp(join(tmpdir(), "break-profile-"));
const out = await mkdtemp(join(tmpdir(), "break-evidence-"));
console.log("Evidence", out);

let app;
try {
  app = await electron.launch({
    args: ["path/to/built/main.js", `--user-data-dir=${profile}`],
    env: { ...process.env, APP_DATA_DIR: profile }, // the app's own override
  });
  console.log("Electron", await app.evaluate(() => process.versions.electron));
  console.log("Profile", await app.evaluate(({ app }) => app.getPath("userData")));

  const page = await app.firstWindow();
  const window = await app.browserWindow(page);
  await window.evaluate(w => w.setBounds({ width: 1100, height: 780 }));

  await page.screenshot({ path: join(out, "before.png") });
  // Probe: act, interrupt, retry, then assert on the old and new state.
  await page.screenshot({ path: join(out, "after.png") });
} finally {
  await app?.close();
  await rm(profile, { recursive: true, force: true });
}
```

Check that the printed profile is the temporary one before trusting a result.

## Verify the desktop behavior

- Use `window.evaluate` on Electron's `BrowserWindow` for real bounds, minimize,
  restore and zoom. Wait for the resulting UI or window event before checking it.
  Resize through the tightest layout and back. Check for clipped controls and
  errors during continuous pointer movement.
- Switch between the affected views, type distinct text in each, use the relevant
  keyboard shortcuts and check where focus and any submitted input land.
- For drag and drop, cancel with Escape just before the drop, then retry. Also
  try a resize mid-drag, a drop on an unexpected target, and a drag while a
  request is in flight.
- Inspect the screenshots. Report the Electron build, actions, results and any
  gaps. Renderer captures omit OS decorations. For physical title-bar dragging,
  window-control clicks or switching between apps, use native input when
  available and report those checks separately from Electron API calls.
