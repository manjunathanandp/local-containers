FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHON_VERSION=3.12.0 \
    PYENV_ROOT=/root/.pyenv \
    PATH=/root/.pyenv/shims:/root/.pyenv/bin:$PATH

# Install dependencies for building Python
RUN apt-get update && apt-get install -y \
    build-essential curl git libssl-dev zlib1g-dev \
    libbz2-dev libreadline-dev libsqlite3-dev wget \
    llvm libncurses5-dev libncursesw5-dev xz-utils tk-dev \
    libffi-dev liblzma-dev python3-venv python3-pip openjdk-17-jdk \
    iputils-ping netcat-traditional \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Install pyenv
RUN curl https://pyenv.run | bash

# Install desired Python version via pyenv
RUN pyenv install $PYTHON_VERSION && pyenv global $PYTHON_VERSION

WORKDIR /workspace

CMD ["tail", "-f", "/dev/null"]
