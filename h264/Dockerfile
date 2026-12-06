# accetto/ubuntu-vnc-xfce-firefox-g3 + the system FFmpeg decoder library, so Firefox plays H.264.
#
# Firefox on Linux decodes H.264 (and HEVC) only through the system libavcodec. The upstream image has none,
# so <video> and MSE refuse avc1: HLS recordings (e.g. Frigate /vod) never load, while WebRTC live video
# still works through the OpenH264 plugin. libavcodec60 is Ubuntu 24.04's FFmpeg 6.1, supported by Firefox.
#
# The workflow pins BASE_IMAGE to the upstream digest and records it in the
# org.opencontainers.image.base.digest label, to rebuild only when upstream changes.
ARG BASE_IMAGE=accetto/ubuntu-vnc-xfce-firefox-g3:latest
FROM ${BASE_IMAGE}

USER 0

RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends libavcodec60 \
 && rm -rf /var/lib/apt/lists/*

COPY test/ /opt/h264-smoke/

LABEL org.opencontainers.image.description="accetto/ubuntu-vnc-xfce-firefox-g3 + libavcodec60: Firefox plays H.264/AAC (HLS, MP4)"

USER 1001
