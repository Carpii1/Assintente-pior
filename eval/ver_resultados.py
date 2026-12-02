import json
import os
import textwrap

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CENAS_JSON = os.path.join(BASE_DIR, "bateria_20_cenas.json")
LATENCIA_JSON = os.path.join(BASE_DIR, "benchmark_latencia_30.json")


def mostrar_20_cenarios():
    if not os.path.exists(CENAS_JSON):
        print(f"Arquivo não encontrado: {CENAS_JSON}")
        return

    with open(CENAS_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("=" * 80)
    print("  PIOR - BATERIA DE AVALIACAO (20 CENARIOS)".center(80))
    print("=" * 80)
    print(
        f"  Total: {data.get('total_cenas')} | "
        f"Acertos: {data.get('acertos')} | "
        f"Divergencias: {data.get('erros')} | "
        f"Taxa: {data.get('taxa_acerto_pct')}%"
    )
    print("=" * 80)

    for item in data.get("detalhes", []):
        cid = item.get("id", 0)
        tipo = item.get("tipo", "")
        pergunta = item.get("pergunta", "")
        esperado = item.get("palavra_chave_esperada", "")
        status = item.get("resultado", "")
        duracao = item.get("duracao_ms", 0)
        resposta = item.get("resposta_obtida", "")

        print(f"\n[{cid:02d}/20] ({tipo}) | {status} | {duracao} ms")
        print(f"  Pergunta : {pergunta}")
        print(f"  Esperado : {esperado}")
        wrapped = textwrap.wrap(resposta, width=76) or [""]
        print(f"  Resposta : {wrapped[0]}")
        for line in wrapped[1:]:
            print(f"             {line}")
    print("\n" + "=" * 80)


def mostrar_30_latencias():
    if not os.path.exists(LATENCIA_JSON):
        print(f"Arquivo não encontrado: {LATENCIA_JSON}")
        return

    with open(LATENCIA_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("\n" + "=" * 80)
    print("  PIOR - BENCHMARK DE LATENCIA (30 INTERACOES)".center(80))
    print("=" * 80)
    print(
        f"  Total: {data.get('total_testes')} | "
        f"Sucessos: {data.get('sucessos')} | "
        f"Media Servidor: {data.get('latencia_media_servidor_ms')} ms | "
        f"Media Total: {data.get('roundtrip_medio_ms')} ms"
    )
    print(
        f"  Minima: {data.get('latencia_min_ms')} ms | "
        f"Maxima: {data.get('latencia_max_ms')} ms"
    )
    print("-" * 80)
    print(f"  {'#':>2} | {'Servidor (ms)':>13} | {'Total (ms)':>10} | {'Status':<10} | Prompt")
    print("-" * 80)

    for item in data.get("dados", []):
        it = item.get("iteracao", 0)
        srv = item.get("latencia_servidor_ms", 0)
        tot = item.get("tempo_total_roundtrip_ms", 0)
        st = item.get("status", "")
        pr = item.get("prompt", "")
        print(f"  {it:02d} | {srv:13} | {tot:10} | {st:<10} | {pr}")
    print("=" * 80)


if __name__ == "__main__":
    mostrar_20_cenarios()
    mostrar_30_latencias()
