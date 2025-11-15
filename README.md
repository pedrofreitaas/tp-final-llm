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
ollama pull qwen2.5:7b # so se for rodar a llm score na evaluation
OLLAMA_HOST=127.0.0.1:11434 ollama serve
```

### Como popular banco vetorial?
Configure as variáveis de ambiente no arquivo `.env`:

Estando no ambiente virtual python, adicione:

1. urls no arquivo `urls.txt`, uma por linha.
- rode "src/docling/url-to-md.py" para converter as urls em markdown no diretório `markdown/`.

2. pdfs no diretório `pdfs/`.

3. markdowns no diretório `markdown/`.

Então,  rode o script:

```bash
python populate.py
```

### Como rodar inferencia?
1. Verifique possíveis mocks no arquivo 'inference.py'. 

1.1. Desative/ative conforme necessário.

2. Tenha o banco vetorial populado.

3. Tenha as perguntas em "questions/questions.jsonl".

4. Rode o script:
```bash
python inference.py
```

5. Isso vai produzir um arquivo "results/results.json" com as respostas.

5.1. as respostas são para os k=25,50,100 e as técnicas de r.a.g: "default", "rerank mmr", "rerank max mins" e rerank "max means".

### Como rodar avaliação?

Verifique possíveis mocks no arquivo 'src/evaluation/metrics/llm_metrics.py'.

Comente a função "add_llm_scores(results)" se não quiser rodar a avaliação com LLM (pode demorar).

1. Tenha o arquivo "results/results.json" produzido na seção anterior.

1.1. Desative/ative conforme necessário.

2. Rode o script:
```bash
python evaluate.py
```

3. Isso vai produzir um arquivo "results/results-enhanced.json" com as métricas de avaliação.

3.1. Rogue-l, cossine similiraty com os embeds da inferencia, média das duas anteriores e llm score com qwen 2.5.

### Exemplos de requisição ao `ollama`:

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