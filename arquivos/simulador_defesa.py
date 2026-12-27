import time

# Banco de dados simulado
USUARIO_VALIDO = "admin"
SENHA_VALIDA = "S3nh@F0rt3!"

# Configurações de defesa (Blue Team)
MAX_TENTATIVAS = 3
TEMPO_BLOQUEIO = 10  # segundos

tentativas_falhas = {}
bloqueados = {}

def autenticar(ip_origem, usuario, senha):
    agora = time.time()

    # 1. Verifica se o IP está em quarentena (Rate Limiting / Fail2Ban)
    if ip_origem in bloqueados:
        if agora < bloqueados[ip_origem]:
            restante = int(bloqueados[ip_origem] - agora)
            return f"[BLOQUEADO] IP {ip_origem} em quarentena. Tente novamente em {restante}s."
        else:
            del bloqueados[ip_origem]
            tentativas_falhas[ip_origem] = 0

    # 2. Valida credenciais
    if usuario == USUARIO_VALIDO and senha == SENHA_VALIDA:
        tentativas_falhas[ip_origem] = 0
        return f"[SUCESSO] Login autorizado para '{usuario}'!"

    # 3. Registra falha e aplica bloqueio se atingir o limite
    tentativas_falhas[ip_origem] = tentativas_falhas.get(ip_origem, 0) + 1
    atual = tentativas_falhas[ip_origem]

    if atual >= MAX_TENTATIVAS:
        bloqueados[ip_origem] = agora + TEMPO_BLOQUEIO
        return f"[ALERTA DE SEGURANÇA] Múltiplas falhas ({atual}). IP {ip_origem} bloqueado por {TEMPO_BLOQUEIO}s!"

    return f"[FALHA] Credenciais inválidas. Tentativa {atual}/{MAX_TENTATIVAS}."

# --- Simulação de ataque vindo do Kali Linux ---
if __name__ == "__main__":
    ip_atacante = "192.168.56.101"
    wordlist_teste = ["123456", "admin", "password", "S3nh@F0rt3!"]

    print(f"Iniciando simulação de tentativas vindas de {ip_atacante}...\n")
    for senha in wordlist_teste:
        resultado = autenticar(ip_atacante, "admin", senha)
        print(f"Testando senha '{senha}' -> {resultado}")
        time.sleep(1)
