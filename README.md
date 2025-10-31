# arvore_binaria_python

# 🌳 Árvore Binária de Busca (BST) de Amigos e Familiares

Este projeto implementa uma Árvore Binária de Busca (BST) para armazenar informações de amigos e familiares (Nome e Idade). O objetivo principal é demonstrar o funcionamento de uma BST em Python, incluindo a lógica de inserção com critério duplo, percursos (travessias) e visualização gráfica usando a biblioteca `tkinter`.

O projeto atende aos requisitos de uma entrevista simulada para um cargo de diretoria, focando na organização e recuperação eficiente de dados.

## 🌟 Funcionalidades

* **Estrutura de Dados:** Implementação de uma Árvore Binária de Busca a partir do zero.
* **Nodos Personalizados:** Cada nó armazena o `Nome` e a `Idade` de uma pessoa.
* **Inserção com Critério Duplo:**
    * **Fator Primário:** A inserção na BST é baseada na **Idade**. Valores menores vão para a sub-árvore esquerda, e maiores para a direita.
    * **Fator Secundário:** Em caso de idades iguais, o **Nome** é usado como critério de desempate (Ordem alfabética).
* **Persistência de Dados:** Os dados da árvore são salvos em um arquivo `pessoas.json` após cada operação de inserção/remoção.
* **Percursos (Travessias):** Implementação dos percursos:
    * **Em Ordem (Inorder):** Retorna os dados em ordem crescente de Idade (e Nome, em caso de empate).
    * **Em Ordem Invertido (Decorder):** Retorna os dados em ordem decrescente.
    * **Pré-Ordem (Preorder)**
    * **Pós-Ordem (Postorder)**
    * **Por Largura (Level Order)**
* **Interface Gráfica (GUI):** Interface simples e intuitiva construída com `tkinter` para:
    * Inserir e Remover pessoas.
    * Visualizar a estrutura da árvore em tempo real.
    * Exibir os resultados dos percursos em uma área de texto dedicada.

## 🚀 Como Executar o Programa

### Pré-requisitos

O programa requer apenas a instalação padrão do Python (versão 3.x) e suas bibliotecas integradas (`json`, `os`, `tkinter`).

### Passos

1.  **Clone o repositório ou salve o código:**
    Salve o código Python em um arquivo chamado, por exemplo, `bst_app.py`.

2.  **Execute o script Python:**

    Abra o terminal ou prompt de comando, navegue até o diretório onde você salvou o arquivo e execute:

    ```bash
    python arvore_binaria_com_interface.py
    ```

3.  **Utilize a GUI:** A janela principal será aberta, permitindo que você insira os dados, visualize a árvore e execute os percursos.

## 💻 Estrutura do Código

O código é dividido em três seções principais:

### 1. Classes `Nodo` e `BST`

Contém a lógica central da estrutura de dados:

* **`class Nodo`:** Representa um nó da árvore, armazenando `nome`, `idade`, e ponteiros para os filhos esquerdo (`esq`) e direito (`dir`).
* **`class BST`:** Gerencia a árvore, contendo métodos essenciais:
    * `inserir`: Lógica de inserção com critério duplo.
    * `remover`: Lógica para remoção de um nó.
    * Métodos de Percurso: `inorder`, `preorder`, `postorder`, `inorder_invertido`, `largura`.
    * `desenhar`: Lógica recursiva para renderizar a árvore no canvas do Tkinter.

### 2. Funções de Arquivo

Gerenciam a persistência dos dados:

* `salvar_dados(lista)`: Salva a lista de pessoas no arquivo `pessoas.json`.
* `carregar_dados()`: Carrega a lista de pessoas do arquivo `pessoas.json` (se existir) na inicialização.
* `limpar_arquivo()`: Remove o arquivo JSON para começar uma nova árvore.

### 3. Classe `App` (Tkinter)

Gerencia a Interface Gráfica do Usuário:

* **`__init__`**: Inicializa a janela, carrega os dados existentes e constrói a BST.
* `inserir()`: Lê as entradas de nome/idade, insere na BST, salva os dados e atualiza o desenho.
* `remover()`: Remove a pessoa da BST, atualiza os dados e o desenho.
* `limpar_tudo()`: Reseta a árvore e o arquivo.
* `atualizar_canvas()`: Redesenha a árvore na tela.
* `mostrar_percurso(tipo)`: Executa o percurso selecionado e exibe o resultado na área de texto.

## 🎯 Exemplo de Inserção e Ordenação

Se inserirmos os seguintes dados:

| Nome | Idade |
| :--- | :---- |
| Carlos | 45 |
| Ana | 30 |
| Gabi | 30 |
| Bia | 25 |

O percurso **Em Ordem** garantirá a saída ordenada:

1.  Bia, 25
2.  Ana, 30 (Antes de Gabi, pois o nome é alfabeticamente menor)
3.  Gabi, 30
4.  Carlos, 45
