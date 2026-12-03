import threading  # Módulo padrão para trabalhar com múltiplas threads (linhas de execução).
import time       # Módulo usado aqui para simular pausas curtas e forçar intercalação entre threads.


NUM_THREADS = 5             # Quantidade de threads rodando simultaneamente.
INCREMENTOS_POR_THREAD = 1200  # Quantas vezes cada thread tentará somar 1 ao contador.
ATRASO_DIDATICO = 0.00002 # Pequena pausa para aumentar a chance de conflito entre threads.

contador = 0              # Variável global compartilhada entre todas as threads (recurso crítico).
lock = threading.Lock()   # Objeto de bloqueio (mutex): garante acesso exclusivo a um trecho de código.


def incrementar_sem_lock():
    """ERRO proposital: a operação ler-modificar-escrever não é protegida."""
    global contador  # Indica que vamos alterar a variável global 'contador' (e não criar uma local).
    for _ in range(INCREMENTOS_POR_THREAD):
        # 1. LEITURA: várias threads podem ler o mesmo 'contador' antes de qualquer uma salvar.
        valor_antigo = contador
        # 2. PAUSA: libera a CPU/intercala threads; outra thread pode ler o mesmo valor antigo.
        time.sleep(ATRASO_DIDATICO)
        # 3. ESCRITA: sobrescreve 'contador' com base no valor antigo, perdendo somas de outras threads.
        contador = valor_antigo + 1


def incrementar_com_lock():
    """CORRETO: apenas uma thread altera o contador de cada vez."""
    global contador
    for _ in range(INCREMENTOS_POR_THREAD):
        # 'with lock:' adquire o cadeado antes de entrar e o libera automaticamente ao sair do bloco,
        # mesmo que ocorra alguma exceção no meio.
        with lock:
            # Seção crítica: só a thread que está com o 'lock' executa estas 3 linhas por vez.
            valor_antigo = contador
            time.sleep(ATRASO_DIDATICO)  # Outras threads esperam na fila até este bloco terminar.
            contador = valor_antigo + 1


def executar_teste(funcao):
    global contador
    contador = 0  # Reseta o contador antes de cada simulação para o teste começar limpo.

    # Cria 5 objetos Thread apontando para a função escolhida ('incrementar_sem_lock' ou 'incrementar_com_lock').
    threads = [
        threading.Thread(target=funcao, name=f"Thread-{i + 1}")
        for i in range(NUM_THREADS)
    ]

    # Inicia todas as threads (elas passam a concorrer pela execução).
    for thread in threads:
        thread.start()

    # Aguarda todas as threads terminarem antes de ler o resultado final.
    for thread in threads:
        thread.join()

    return contador


def main():
    esperado = NUM_THREADS * INCREMENTOS_POR_THREAD  # 5 * 1200 = 6000.
    print("\n=== PRÁTICA 2: RECURSO COMPARTILHADO ===")
    print(f"Threads: {NUM_THREADS}")
    print(f"Incrementos por thread: {INCREMENTOS_POR_THREAD}")
    print(f"Resultado esperado: {esperado}\n")

    # Executa o cenário problemático (condição de corrida).
    sem_protecao = executar_teste(incrementar_sem_lock)
    print(f"Sem Lock: {sem_protecao} (esperado: {esperado})")

    # Executa o cenário seguro (com exclusão mútua via Lock).
    com_protecao = executar_teste(incrementar_com_lock)
    print(f"Com Lock: {com_protecao} (esperado: {esperado})")

    print("\nPor que join() não resolve a condição de corrida?")
    print("Porque join() apenas aguarda o fim das threads; Lock controla o acesso.")
    print("Atenção: o valor sem Lock pode variar a cada execução.")


# Garante que main() só rode se este arquivo for executado diretamente (não quando importado).
if __name__ == "__main__":
    main()