# Base image for the DevHQ repo environment ("Ortamı dene").
# Built on the host by the operator (network allowed), then referenced by tag
# in DevHQ, because DevHQ environment containers run without network.
#   docker build -t devhq-smoke-python:3.13-1 -f devhq/environment.Dockerfile .
FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
COPY requirements-dev.txt /tmp/requirements-dev.txt
RUN python -m pip install --no-cache-dir -r /tmp/requirements-dev.txt && rm /tmp/requirements-dev.txt
