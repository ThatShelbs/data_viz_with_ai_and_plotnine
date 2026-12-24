#!/bin/sh
# Double-click this file (Mac) or run `sh start_jupyter.command` (Linux) to set up the course and open it in Jupyter.
# It installs uv if you don't have it, installs the course packages, and opens JupyterLab here.

cd "$(dirname "$0")" || exit 1

# 1. Install uv the first time only
if ! command -v uv >/dev/null 2>&1; then
    echo "uv is not installed yet. Installing it now, this only happens once..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
fi

# 2. Install or update the course packages
echo
echo "Installing the course packages..."
uv sync || { echo "Something went wrong installing the packages. Scroll up to see the error."; exit 1; }

# 3. Open JupyterLab in your browser
echo
echo "Opening Jupyter in your browser. Keep this window open while you work."
echo "When you're done, close this window (or press Ctrl+C) to shut Jupyter down."
echo
uv run jupyter lab
