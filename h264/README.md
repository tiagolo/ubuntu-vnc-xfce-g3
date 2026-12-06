# h264: Firefox that plays H.264

`ghcr.io/tiagolo/ubuntu-vnc-xfce-firefox-h264` = `accetto/ubuntu-vnc-xfce-firefox-g3` + `libavcodec60`.

Upstream Firefox on Linux decodes H.264/HEVC only through the system FFmpeg, which the upstream image lacks:
HLS/MP4 recordings (Frigate `/vod`, advanced-camera-card) never load, live WebRTC still works (OpenH264).

- Built by `.github/workflows/h264.yml` on push to `h264/`, on demand, and daily when the upstream digest changed
  (stored in the `org.opencontainers.image.base.digest` label).
- Each build runs `test/smoke.py`: headless Firefox must report `avc1` + `mp4a` playable (canPlayType and MSE).
- Tags: `latest`, `YYYYMMDD`, `sha-<short>`. Same entrypoint, user (1001) and env as upstream.
