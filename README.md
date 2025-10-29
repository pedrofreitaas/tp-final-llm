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

curl -fsSL https://ollama.com/install.sh | sh
ollama --version

ollama pull llama3.2
ollama pull mxbai-embed-large
OLLAMA_HOST=127.0.0.1:11434 ollama serve
```

### Examplos de requisição ao `ollama`:

#### Inferência
```curl
curl http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama3.2",
    "prompt": "Explique brevemente o que é RAG em 2 frases."
  }'
```
### Embed
```curl
curl http://localhost:11434/api/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mxbai-embed-large",
    "prompt": "Hello world!"
  }'
```