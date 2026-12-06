# Firefox on the NVIDIA GPU inside the headless Xfce/VNC container.
#
# Layer on top of accetto/ubuntu-vnc-xfce-firefox-g3: adds the GL/EGL loader (libglvnd), VirtualGL and
# a `firefox-gpu` launcher. Xvnc is a software X server, so Firefox alone cannot use the GPU; VirtualGL
# renders its OpenGL/EGL on the GPU (EGL back end, no X server on the GPU needed) and hands the finished
# frames to Xvnc. Run the container with the NVIDIA runtime and graphics capability.
ARG BASE_IMAGE=accetto/ubuntu-vnc-xfce-firefox-g3:latest
FROM ${BASE_IMAGE}

ARG VGL_VERSION=3.1.5
ARG VGL_SHA256=df3f7788ce41b182a47c0d298e5cd6d2d63579522cb41825970b7726e825485e

USER 0

RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl libegl1 libgl1 libglx0 libglu1-mesa libxv1 libxtst6 \
 && curl -fsSL -o /tmp/virtualgl.deb \
      "https://github.com/VirtualGL/virtualgl/releases/download/${VGL_VERSION}/virtualgl_${VGL_VERSION}_amd64.deb" \
 && echo "${VGL_SHA256}  /tmp/virtualgl.deb" | sha256sum -c - \
 && apt-get install -y --no-install-recommends /tmp/virtualgl.deb \
 && rm -f /tmp/virtualgl.deb \
 && rm -rf /var/lib/apt/lists/*

# glvnd needs to know the NVIDIA EGL vendor library (the NVIDIA runtime injects the library itself)
COPY 10_nvidia.json /usr/share/glvnd/egl_vendor.d/10_nvidia.json
COPY firefox-gpu /usr/local/bin/firefox-gpu
COPY gpu-prefs.js /usr/lib/firefox/defaults/pref/gpu-prefs.js
RUN chmod 0755 /usr/local/bin/firefox-gpu

# Ask the NVIDIA runtime for the graphics libraries (EGL/GL), not only compute/utility
ENV NVIDIA_DRIVER_CAPABILITIES=all

LABEL org.opencontainers.image.description="accetto/ubuntu-vnc-xfce-firefox-g3 + VirtualGL: Firefox rendered on the NVIDIA GPU"

USER 1001
