# AVA1_PDA_UVA_Pratica2
Prática 2 da atividade acadêmica de programação de aplicações de alto desempenho

# Concorrência em Python: Condição de Corrida (*Race Condition*) e Exclusão Mútua (`Lock`)

Este projeto demonstra na prática o problema de **condição de corrida (*race condition*)** ao manipular recursos compartilhados entre múltiplas threads e como solucioná-lo utilizando **exclusão mútua** com `threading.Lock()`.

## 📋 Sobre o Código

O script simula **5 threads** tentando incrementar simultaneamente uma mesma variável global (`contador`) **1.200 vezes cada**. O resultado matematicamente esperado ao final é **6.000**.

Para tornar o conflito visível, uma pequena pausa (`ATRASO_DIDATICO`) é inserida entre a leitura e a escrita da variável, forçando a intercalação das threads pela CPU.

### Cenários Testados

* **Sem Proteção (`incrementar_sem_lock`):** Múltiplas threads leem o mesmo valor antigo antes que outra consiga atualizá-lo. Isso faz com que incrementos sejam sobrescritos e perdidos, gerando um resultado final imprevisível e menor que 6.000.
* **Com Proteção (`incrementar_com_lock`):** Utiliza o gerenciador de contexto `with lock:` para criar uma **seção crítica**. Apenas uma thread por vez pode ler e alterar o contador, garantindo o resultado exato de **6.000**.

## 🧠 Conceitos Abordados

* **Condição de Corrida (*Race Condition*):** Falha que ocorre quando o resultado depende da ordem imprevisível em que as threads acessam um dado compartilhado.
* **Seção Crítica:** Trecho de código que acessa um recurso compartilhado e não pode ser executado por mais de uma thread ao mesmo tempo.
* **Exclusão Mútua (Mutex):** Uso de `threading.Lock()` para bloquear e liberar o acesso de forma segura.
* **Diferença entre `join()` e `Lock`:** Enquanto `join()` apenas sincroniza o término das threads, o `Lock` coordena o acesso simultâneo aos dados durante a execução.

## 🚀 Como Executar

### Pré-requisitos
* **Python 3.x** instalado (utiliza apenas bibliotecas nativas: `threading` e `time`).

### Passo a passo
1. Salve o código em um arquivo local (ex: `recurso_compartilhado.py`).
2. Abra o terminal na pasta do arquivo e execute:

```bash
python recurso_compartilhado.py
```

## 📊 Saída Esperada

```text
=== PRÁTICA 2: RECURSO COMPARTILHADO ===
Threads: 5
Incrementos por thread: 1200
Resultado esperado: 6000

Sem Lock: 1482 (esperado: 6000)
Com Lock: 6000 (esperado: 6000)

Por que join() não resolve a condição de corrida?
Porque join() apenas aguarda o fim das threads; Lock controla o acesso.
Atenção: o valor sem Lock pode variar a cada execução.
```
*(Nota: O valor exibido em `Sem Lock` mudará a cada nova execução devido à natureza não determinística do escalonamento de threads).*
