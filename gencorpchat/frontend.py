"""Shell HTML local do GenCorpChat, sem dependências de rede."""

CHAT_HTML = """<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>GenCorpChat</title>
  <style>
    :root { color-scheme: light dark; font-family: system-ui, sans-serif; }
    body { max-width: 52rem; margin: 2rem auto; padding: 0 1rem; }
    textarea { width: 100%; min-height: 8rem; }
    button { padding: .6rem 1rem; }
    #status { min-height: 1.5rem; margin: 1rem 0; }
    #answer { white-space: pre-wrap; }
    .citation { margin: .5rem 0; }
  </style>
</head>
<body>
  <main>
    <h1>GenCorpChat</h1>
    <p>Consulta governada ao conhecimento corporativo.</p>
    <form id="chat-form">
      <label for="message">Pergunta</label>
      <textarea id="message" name="message" required></textarea>
      <label for="purpose">Finalidade</label>
      <input id="purpose" name="purpose" value="consulta" required>
      <button type="submit">Consultar</button>
    </form>
    <div id="status" role="status" aria-live="polite"></div>
    <section aria-labelledby="answer-title">
      <h2 id="answer-title">Resposta</h2>
      <p id="answer"></p>
      <p id="coverage"></p>
      <p id="truncation"></p>
      <h3>Citações</h3>
      <ul id="citations"></ul>
    </section>
  </main>
  <script>
    const form = document.getElementById('chat-form');
    const status = document.getElementById('status');
    const answer = document.getElementById('answer');
    const coverage = document.getElementById('coverage');
    const truncation = document.getElementById('truncation');
    const citations = document.getElementById('citations');
    const states = new Set(['ok', 'empty', 'unavailable', 'degraded']);

    function clearResult() {
      answer.textContent = '';
      coverage.textContent = '';
      truncation.textContent = '';
      citations.replaceChildren();
    }

    function renderResult(data) {
      clearResult();
      if (!states.has(data.state)) {
        status.textContent = 'Resposta inválida';
        return;
      }
      status.textContent = data.state;
      answer.textContent = data.answer || '';
      coverage.textContent = data.coverage ? 'Cobertura: ' + data.coverage.state : '';
      truncation.textContent = data.truncation && data.truncation.truncated
        ? 'Resultado truncado: ' + data.truncation.omitted + ' omitidos'
        : '';
      (Array.isArray(data.citations) ? data.citations : []).forEach((citation) => {
        const item = document.createElement('li');
        item.className = 'citation';
        item.textContent = typeof citation === 'string'
          ? citation
          : JSON.stringify(citation);
        citations.appendChild(item);
      });
    }

    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      status.textContent = 'Consultando';
      clearResult();
      const payload = {
        schema_version: 1,
        message: document.getElementById('message').value,
        purpose: document.getElementById('purpose').value
      };
      try {
        const response = await fetch('/api/mind-chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'X-Request-ID': crypto.randomUUID() },
          body: JSON.stringify(payload)
        });
        const data = await response.json();
        if (!response.ok) {
          status.textContent = data.error || 'Falha na consulta';
          return;
        }
        renderResult(data);
      } catch (error) {
        status.textContent = 'Serviço indisponível';
      }
    });
  </script>
</body>
</html>
"""
