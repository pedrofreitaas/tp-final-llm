# Setup

```bash
# ubuntu linux
sudo apt update
sudo apt install -y python3 python3-pip python3-venv

# python3 point to python
sudo ln -s /usr/bin/python3 /usr/local/bin/python

# install uv (package manager)
curl -LsSf https://astral.sh/uv/install.sh | sh
# source terminal (depends on bash, zsh...)

uv --version
python --version

uv venv venv
uv pip install requirements.txt

source .venv/bin/activate
# run python code
deactivate # finish work
```