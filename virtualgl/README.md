# Firefox on the GPU (VirtualGL layer)

Image `ghcr.io/tiagolo/ubuntu-vnc-xfce-firefox-vgl`: `accetto/ubuntu-vnc-xfce-firefox-g3` plus
[VirtualGL](https://virtualgl.org) 3.1.5 and the GL/EGL loader, so Firefox can render on an NVIDIA GPU while
the desktop is served by Xvnc (a software X server that offers no GPU acceleration by itself).

Built by `.github/workflows/virtualgl.yml` on every change to this folder, on demand, and weekly (to follow
upstream Firefox updates). Everything else in this fork is untouched upstream code.

## Use

- Run the container with the NVIDIA runtime and the GPU assigned (on TrueNAS: the app's GPU option).
- Start Firefox with `firefox-gpu` instead of `firefox` (same arguments). Without a visible GPU it runs plain
  Firefox. `VGL_DISPLAY` selects another EGL device (`egl1`, `/dev/dri/card0`).
- Check: on the host, `nvidia-smi` lists a `firefox` process; in Firefox, `about:support` → Compositing shows
  `WebRender` (not `WebRender (Software)`).

`gpu-prefs.js` (Firefox default prefs) turns on hardware WebRender and Firefox's GPU process. Measured on an animated
test page (1024x768, RTX 2070): software 173% CPU, VirtualGL alone 116%, VirtualGL + these prefs 98%.

The frames still travel GPU → memory → Xvnc → VNC client, so VNC encoding stays on the CPU.
