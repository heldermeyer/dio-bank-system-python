# Sistema Bancário em Python (Desafio DIO)

Repositório dedicado à resolução do desafio "Criando um Sistema Bancário com Python" da plataforma DIO. Este projeto foi desenvolvido em três versões, demonstrando a evolução de um código procedural simples para uma arquitetura robusta e Orientada a Objetos (POO).

## A Evolução do Projeto

O objetivo deste repositório é apresentar não apenas a solução final, mas a jornada de refatoração e aprimoramento do código, aplicando diferentes paradigmas de programação em cada etapa.

---

### 📂 Versão 1: Lógica Procedural
**Localização:** `/01_versao_procedural`

A primeira versão implementa as funcionalidades bancárias essenciais (depósito, saque e extrato) utilizando uma abordagem puramente procedural. Toda a lógica está contida em um único escopo, com o fluxo controlado por laços de repetição e condicionais.

* **Conceitos Praticados:** Variáveis, constantes, tipos de dados, operadores e estruturas de controle (`if/elif/else`, `while`).

---

### 📂 Versão 2: Estruturação com Funções
**Localização:** `/02_versao_estruturada`

A segunda versão refatora o código original, aplicando os princípios da **Programação Estruturada**. Cada funcionalidade foi separada em sua própria função, melhorando a organização, a legibilidade e o reaproveitamento do código. Novas funcionalidades, como cadastro de usuários e contas, foram adicionadas.

* **Conceitos Praticados:** Modularidade lógica, criação de funções, passagem de argumentos (incluindo *positional-only* e *keyword-only*), retorno de valores e manipulação de estruturas de dados (listas e dicionários).

---

### 📂 Versão 3: Modelagem Orientada a Objetos (POO)
**Localização:** `/03_versao_poo`

A versão final reestrutura completamente o sistema utilizando os princípios da **Programação Orientada a Objetos**, criando uma solução escalável, segura e de fácil manutenção que espelha a arquitetura de sistemas de software reais.

* **Conceitos Praticados:**
    * **Classes e Objetos:** Modelagem de entidades do mundo real (`Cliente`, `Conta`, `Transacao`).
    * **Encapsulamento:** Proteção dos dados dos objetos (ex: `_saldo`).
    * **Herança:** Reutilização de código entre classes (`PessoaFisica` herda de `Cliente`).
    * **Polimorfismo:** Sobrescrita de métodos para comportamentos específicos (`.sacar()` da `ContaCorrente`).
    * **Abstração:** Criação de "contratos" com classes abstratas (`Transacao`).

---

## ✨ Funcionalidades da Versão Final

* Cadastro de múltiplos clientes (Pessoa Física).
* Criação de múltiplas contas por cliente.
* Operações de depósito e saque com regras de negócio (limites, saldo, etc.).
* Visualização de extrato detalhado com histórico completo de transações.

## 🛠️ Tecnologias e Padrões

* Python 3
* Programação Orientada a Objetos (POO)
* Controle de Versão com Git e GitHub
* Conventional Commits para um histórico de versionamento limpo

## 🚀 Como Executar

1.  Clone o repositório:
    ```bash
    git clone [https://github.com/seu-usuario/dio-bank-system-python.git](https://github.com/seu-usuario/dio-bank-system-python.git)
    ```
2.  Navegue até a pasta da versão desejada (ex: `03_versao_poo`):
    ```bash
    cd dio-bank-system-python/03_versao_poo/
    ```
3.  Execute o script principal:
    ```bash
    python main.py
    ```