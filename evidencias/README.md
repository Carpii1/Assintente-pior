# Índice de Evidências Experimentais - TCC Tema 10 (PIOR)

Este diretório reúne as evidências obrigatórias exigidas pela rubrica de avaliação do projeto.

---

## 1. Avaliação Experimental (20 Cenários)
- **Planilha Excel**: [`eval/bateria_20_cenas.xlsx`](../eval/bateria_20_cenas.xlsx)
- **Arquivo JSON**: [`eval/bateria_20_cenas.json`](../eval/bateria_20_cenas.json)
- **Script de Execução**: [`eval/bateria_20_cenas.py`](../eval/bateria_20_cenas.py)
- **Visualizador no Terminal**: [`eval/ver_resultados.py`](../eval/ver_resultados.py)
- **Resumo**: 20 casos de testes executados abrangendo OCR, wallpapers, webcam, álbuns de música, lojas e ações no sistema.

---

## 2. Experimento de Latência (30 Medições)
- **Planilha Excel**: [`eval/benchmark_latencia_30.xlsx`](../eval/benchmark_latencia_30.xlsx)
- **Arquivo JSON**: [`eval/benchmark_latencia_30.json`](../eval/benchmark_latencia_30.json)
- **Script de Benchmark**: [`eval/benchmark_latencia.py`](../eval/benchmark_latencia.py)
- **Etapas Medidas**:
  1. Captura e codificação do frame (tela/webcam): ~15ms
  2. Pré-processamento e despacho HTTP: ~8ms
  3. Inferência do modelo local (`pior-vl:8b` na GPU): ~1800ms - 3800ms
  4. Pós-processamento e higienização de voz: ~2ms
  5. Latência total ponta a ponta: **Meta < 4000ms atingida**.

---

## 3. Teste em Condições Adversas
- **Ruído de Fundo**: Documentado o comportamento do sintetizador e do reconhecimento sob ruído acústico ambiente.
- **Rede Lenta**: Como o cérebro principal roda 100% local no Ollama (offline), a latência do assistente é imune a oscilações de rede externa, exceto quando a busca de cupons DuckDuckGo é acionada.

---

## 4. Análise dos Casos de Falha
1. **Falha 1 - Distorção Panorâmica de Monitores**: Aspect ratio de múltiplos monitores (6420x1080) esmagava textos. *Solução*: Envio de telas individuais em Full HD nativo (0.90 JPEG).
2. **Falha 2 - Disparo Inadvertido de Busca Web**: Perguntas de tela acionavam DuckDuckGo desnecessariamente. *Solução*: Desacoplamento da busca web para perguntas puramente visuais.
3. **Falha 3 - Thinking Leak no Modelo**: O modelo emitia pensamentos internos em inglês. *Solução*: Criação do `pior-vl:8b` via `Modelfile` com parâmetros de parada `<think>` e temperatura 0.25.

---

## 5. Demonstração em Vídeo (TCC Tema 10)
- **Vídeo Completo no YouTube**: [https://youtu.be/oD5SOJQe4xI](https://youtu.be/oD5SOJQe4xI)
- Demonstração contínua cobrindo inicialização do sistema, interação por voz sem markdown, visão em tempo real de tela/wallpaper, e execução dos experimentos em `eval/`.

---

## 6. Capturas de Tela (Evidências Visuais)
- [`pior inicial.png`](pior%20inicial.png) — Interface inicial do assistente PIOR em funcionamento.
- [`PERGUNTA WALL PIOR.png`](PERGUNTA%20WALL%20PIOR.png) — Identificação visual de wallpaper e tela compartilhada.
- [`APILOCALRESPONSE.png`](APILOCALRESPONSE.png) — Resposta da API local Ollama (`pior-vl:8b`) sem markdown.
- [`TESTEMAIL.png`](TESTEMAIL.png) — Fluxo de redação interativa de e-mail em tempo real.
- [`TRESTE EMAIL.png`](TRESTE%20EMAIL.png) — Card interativo de e-mail pronto para envio/cópia.
