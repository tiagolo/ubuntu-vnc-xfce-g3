// Default prefs for Firefox on the GPU under VirtualGL (measured 2026-12-05 on an animated test page, RTX 2070:
// software 173% CPU, VirtualGL alone 116%, with these prefs 98%). Profiles can still override them.
// Hardware WebRender and Firefox's GPU process (off by default on Linux) take the compositing off the main process.
pref("gfx.webrender.all", true);
pref("layers.gpu-process.enabled", true);
pref("layers.gpu-process.force-enabled", true);
// Accelerated 2D canvas: no measurable gain on the test page (the cost there is the page's own JavaScript), kept on.
pref("gfx.canvas.accelerated", true);
pref("gfx.canvas.accelerated.force-enabled", true);
