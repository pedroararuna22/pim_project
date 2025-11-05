# ai_helper.py
# Recomendador simples por correspondência de palavras-chave
# Sem dependências externas: adequado para demonstrar uso de IA / heurística

TOPICOS = {
    "programação": ["Python tutorial", "Estruturas de Dados", "Algoritmos básicos"],
    "cibersegurança": ["Guia de senhas seguras", "Noções de firewall", "LGPD overview"],
    "redes": ["Modelo OSI", "Configuração de LAN", "Cliente-Servidor sockets"],
    "sustentabilidade": ["Relatórios digitais", "Redução do uso de papel", "Métricas de sustentabilidade"]
}

def recomendar(texto: str):
    texto_lower = texto.lower()
    recomendacoes = set()
    for chave, recs in TOPICOS.items():
        if chave in texto_lower:
            for r in recs:
                recomendacoes.add(r)
    # fallback: se nada bateu, sugerir tópicos gerais
    if not recomendacoes:
        for recs in TOPICOS.values():
            recomendacoes.add(recs[0])
    return list(recomendacoes)

if __name__ == "__main__":
    exemplo = "Preciso de ajuda com algoritmos e programação em Python para o trabalho."
    print("Recomendações:", recomendar(exemplo))
