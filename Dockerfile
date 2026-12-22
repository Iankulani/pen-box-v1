# ============================================================================
# pen-Box-v1 Dockerfile - Alpine Linux based
# ============================================================================
# Build:  docker build -t pen-box-v1:latest .
# Run:    docker run -it --rm --cap-add=NET_ADMIN --cap-add=NET_RAW pen-box-v1:latest
# ============================================================================

FROM alpine:3.19

LABEL maintainer="Security Research Team"
LABEL version="1.0.0"
LABEL description="pen-Box-v1: Advanced Cybersecurity Threat Detection & Analysis Tool"
LABEL org.opencontainers.image.title="pen-Box-v1"
LABEL org.opencontainers.image.version="1.0.0"
LABEL org.opencontainers.image.license="MIT"

# ============================================================================
# Environment Variables
# ============================================================================
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    TZ=UTC

# ============================================================================
# Install System Dependencies
# ============================================================================
RUN apk add --no-cache \
    # Python and pip
    python3 \
    py3-pip \
    # Build tools for Python packages
    gcc \
    g++ \
    musl-dev \
    python3-dev \
    # Network tools
    iputils \
    net-tools \
    curl \
    wget \
    # SSL/TLS
    openssl \
    ca-certificates \
    # Graphics libraries
    freetype-dev \
    libpng-dev \
    # Git for cloning (if needed)
    git \
    bash \
    # For proper terminal colors
    ncurses \
    # For ping and network diagnostics
    iputils-ping \
    traceroute \
    # For proper timezone handling
    tzdata \
    # Security tools
    nmap \
    whois \
    bind-tools \
    # Clean up
    && rm -rf /var/cache/apk/*

# ============================================================================
# Create Application User
# ============================================================================
RUN addgroup -g 1000 penbox && \
    adduser -u 1000 -G penbox -s /bin/bash -D penbox

# ============================================================================
# Set Working Directory
# ============================================================================
WORKDIR /app

# ============================================================================
# Copy Requirements First (for better layer caching)
# ============================================================================
COPY requirements.txt /app/requirements.txt

# ============================================================================
# Install Python Dependencies
# ============================================================================
RUN pip3 install --no-cache-dir --upgrade pip setuptools wheel && \
    pip3 install --no-cache-dir -r /app/requirements.txt && \
    pip3 install --no-cache-dir --upgrade urllib3

# ============================================================================
# Copy Application Files
# ============================================================================
COPY pen_box_v1.py /app/pen_box_v1.py
COPY requirements-check.py /app/requirements-check.py
COPY test-commands.py /app/test-commands.py
COPY .gitlab-ci.yml /app/.gitlab-ci.yml
COPY secrect.yml /app/secrect.yml

# ============================================================================
# Create Directories and Set Permissions
# ============================================================================
RUN mkdir -p \
    /app/.penbox \
    /app/.penbox/threat_intel \
    /app/.penbox/webapp \
    /app/penbox_reports \
    /app/penbox_reports/scans \
    /app/penbox_reports/blocked \
    /app/penbox_reports/graphics \
    /app/penbox_temp && \
    chown -R penbox:penbox /app && \
    chmod +x /app/pen_box_v1.py /app/requirements-check.py /app/test-commands.py

# ============================================================================
# Switch to Non-Root User
# ============================================================================
USER penbox

# ============================================================================
# Healthcheck
# ============================================================================
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python3 /app/requirements-check.py || exit 1

# ============================================================================
# Expose Ports
# ============================================================================
# Web application port (if enabled)
EXPOSE 8080

# ============================================================================
# Default Command
# ============================================================================
# Run in interactive mode by default
ENTRYPOINT ["python3", "/app/pen_box_v1.py"]
CMD ["--interactive"]

# ============================================================================
# Usage Examples:
# ============================================================================
# Interactive mode:
#   docker run -it --rm --cap-add=NET_ADMIN --cap-add=NET_RAW pen-box-v1
#
# Analyze specific IP:
#   docker run --rm --cap-add=NET_ADMIN --cap-add=NET_RAW \
#     pen-box-v1 --analyze 8.8.8.8
#
# Run tests:
#   docker run --rm pen-box-v1 --test
#
# With persistent data:
#   docker run -it --rm --cap-add=NET_ADMIN --cap-add=NET_RAW \
#     -v $(pwd)/data:/app/.penbox \
#     -v $(pwd)/reports:/app/penbox_reports \
#     pen-box-v1
#
# With Discord integration:
#   docker run -it --rm --cap-add=NET_ADMIN --cap-add=NET_RAW \
#     -e DISCORD_TOKEN=your_token \
#     -e DISCORD_CHANNEL_ID=your_channel \
#     pen-box-v1 --discord
#
# ============================================================================
