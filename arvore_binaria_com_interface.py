import json
import os
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext


# ---------- CLASSE NODO E ÁRVORE ----------
class Nodo:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.esq = None
        self.dir = None


class BST:
    def __init__(self):
        self.raiz = None

    # Inserção
    def inserir(self, nome, idade):
        self.raiz = self._inserir(self.raiz, nome, idade)

    def _inserir(self, nodo, nome, idade):
        if nodo is None:
            return Nodo(nome, idade)
        if idade < nodo.idade:
            nodo.esq = self._inserir(nodo.esq, nome, idade)
        elif idade > nodo.idade:
            nodo.dir = self._inserir(nodo.dir, nome, idade)
        else:
            if nome < nodo.nome:
                nodo.esq = self._inserir(nodo.esq, nome, idade)
            else:
                nodo.dir = self._inserir(nodo.dir, nome, idade)
        return nodo

    # Remoção
    def remover(self, nome, idade):
        self.raiz = self._remover(self.raiz, nome, idade)

    def _remover(self, nodo, nome, idade):
        if nodo is None:
            return None
        if idade < nodo.idade:
            nodo.esq = self._remover(nodo.esq, nome, idade)
        elif idade > nodo.idade:
            nodo.dir = self._remover(nodo.dir, nome, idade)
        else:
            if nome < nodo.nome:
                nodo.esq = self._remover(nodo.esq, nome, idade)
            elif nome > nodo.nome:
                nodo.dir = self._remover(nodo.dir, nome, idade)
            else:
                if nodo.esq is None:
                    return nodo.dir
                elif nodo.dir is None:
                    return nodo.esq
                temp = self._minimo(nodo.dir)
                nodo.nome, nodo.idade = temp.nome, temp.idade
                nodo.dir = self._remover(nodo.dir, temp.nome, temp.idade)
        return nodo

    def _minimo(self, nodo):
        while nodo and nodo.esq:
            nodo = nodo.esq
        return nodo

    # Percursos
    def inorder(self):
        resultado = []
        self._inorder(self.raiz, resultado)
        return resultado

    def _inorder(self, nodo, resultado):
        if nodo:
            self._inorder(nodo.esq, resultado)
            resultado.append((nodo.nome, nodo.idade))
            self._inorder(nodo.dir, resultado)

    def preorder(self):
        resultado = []
        self._preorder(self.raiz, resultado)
        return resultado

    def _preorder(self, nodo, resultado):
        if nodo:
            resultado.append((nodo.nome, nodo.idade))
            self._preorder(nodo.esq, resultado)
            self._preorder(nodo.dir, resultado)

    def postorder(self):
        resultado = []
        self._postorder(self.raiz, resultado)
        return resultado

    def _postorder(self, nodo, resultado):
        if nodo:
            self._postorder(nodo.esq, resultado)
            self._postorder(nodo.dir, resultado)
            resultado.append((nodo.nome, nodo.idade))

    def inorder_invertido(self):
        resultado = []
        self._inorder_invertido(self.raiz, resultado)
        return resultado

    def _inorder_invertido(self, nodo, resultado):
        if nodo:
            self._inorder_invertido(nodo.dir, resultado)
            resultado.append((nodo.nome, nodo.idade))
            self._inorder_invertido(nodo.esq, resultado)

    def largura(self):
        resultado = []
        if not self.raiz:
            return resultado
        fila = [self.raiz]
        while fila:
            atual = fila.pop(0)
            resultado.append((atual.nome, atual.idade))
            if atual.esq:
                fila.append(atual.esq)
            if atual.dir:
                fila.append(atual.dir)
        return resultado

    # Visualização gráfica
    def desenhar(self, canvas, x, y, nivel=0, dx=120):
        if self.raiz:
            self._desenhar_nodo(canvas, self.raiz, x, y, nivel, dx)

    def _desenhar_nodo(self, canvas, nodo, x, y, nivel, dx):
        if nodo is None:
            return
        r = 25
        canvas.create_oval(x - r, y - r, x + r, y + r, fill="#aee", outline="#333", width=2)
        canvas.create_text(x, y, text=f"{nodo.nome}\n{nodo.idade}", font=("Arial", 9))

        if nodo.esq:
            canvas.create_line(x, y + r, x - dx, y + 70 - r, fill="#444", width=2)
            self._desenhar_nodo(canvas, nodo.esq, x - dx, y + 70, nivel + 1, dx // 1.5)
        if nodo.dir:
            canvas.create_line(x, y + r, x + dx, y + 70 - r, fill="#444", width=2)
            self._desenhar_nodo(canvas, nodo.dir, x + dx, y + 70, nivel + 1, dx // 1.5)


# ---------- FUNÇÕES DE ARQUIVO ----------
ARQUIVO_JSON = "pessoas.json"

def salvar_dados(lista):
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)

def carregar_dados():
    if os.path.exists(ARQUIVO_JSON):
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def limpar_arquivo():
    if os.path.exists(ARQUIVO_JSON):
        os.remove(ARQUIVO_JSON)


# ---------- INTERFACE TKINTER ----------
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("🌳 Árvore Binária de Pessoas")
        self.root.geometry("950x700")

        self.arvore = BST()
        self.dados = carregar_dados()
        for nome, idade in self.dados:
            self.arvore.inserir(nome, idade)

        # ----- TOPO -----
        frame_top = ttk.Frame(root)
        frame_top.pack(pady=10)

        ttk.Label(frame_top, text="Nome:").grid(row=0, column=0)
        self.nome_entry = ttk.Entry(frame_top, width=20)
        self.nome_entry.grid(row=0, column=1, padx=5)

        ttk.Label(frame_top, text="Idade:").grid(row=0, column=2)
        self.idade_entry = ttk.Entry(frame_top, width=10)
        self.idade_entry.grid(row=0, column=3, padx=5)

        ttk.Button(frame_top, text="Inserir", command=self.inserir).grid(row=0, column=4, padx=5)
        ttk.Button(frame_top, text="Remover", command=self.remover).grid(row=0, column=5, padx=5)
        ttk.Button(frame_top, text="Limpar Tudo", command=self.limpar_tudo).grid(row=0, column=6, padx=5)

        # ----- CANVAS (Desenho da Árvore) -----
        self.canvas = tk.Canvas(root, bg="#eef", width=900, height=350)
        self.canvas.pack(pady=15)

        # ----- BOTÕES DE PERCURSO -----
        frame_botoes = ttk.Frame(root)
        frame_botoes.pack(pady=5)

        ttk.Button(frame_botoes, text="Em Ordem", command=lambda: self.mostrar_percurso("inorder")).grid(row=0, column=0, padx=5)
        ttk.Button(frame_botoes, text="Pré-Ordem", command=lambda: self.mostrar_percurso("preorder")).grid(row=0, column=1, padx=5)
        ttk.Button(frame_botoes, text="Pós-Ordem", command=lambda: self.mostrar_percurso("postorder")).grid(row=0, column=2, padx=5)
        ttk.Button(frame_botoes, text="Ordem Invertida", command=lambda: self.mostrar_percurso("invertido")).grid(row=0, column=3, padx=5)
        ttk.Button(frame_botoes, text="Largura", command=lambda: self.mostrar_percurso("largura")).grid(row=0, column=4, padx=5)

        # ----- ÁREA DE TEXTO -----
        self.text_area = scrolledtext.ScrolledText(root, height=10, width=100)
        self.text_area.pack()

        self.atualizar_canvas()

    # ====== FUNÇÕES ======
    def inserir(self):
        nome = self.nome_entry.get().strip()
        try:
            idade = int(self.idade_entry.get().strip())
        except ValueError:
            messagebox.showerror("Erro", "Idade deve ser número inteiro!")
            return
        if not nome:
            messagebox.showwarning("Atenção", "Nome não pode estar vazio!")
            return
        self.arvore.inserir(nome, idade)
        self.dados.append((nome, idade))
        salvar_dados(self.dados)
        self.atualizar_canvas()
        self.nome_entry.delete(0, tk.END)
        self.idade_entry.delete(0, tk.END)

    def remover(self):
        nome = self.nome_entry.get().strip()
        try:
            idade = int(self.idade_entry.get().strip())
        except ValueError:
            messagebox.showerror("Erro", "Idade deve ser número inteiro!")
            return
        self.arvore.remover(nome, idade)
        self.dados = [(n, i) for n, i in self.dados if not (n == nome and i == idade)]
        salvar_dados(self.dados)
        self.atualizar_canvas()

    def limpar_tudo(self):
        if messagebox.askyesno("Confirmação", "Tem certeza que deseja apagar toda a árvore e o arquivo?"):
            self.arvore = BST()
            self.dados = []
            limpar_arquivo()
            self.text_area.delete("1.0", tk.END)
            self.canvas.delete("all")

    def atualizar_canvas(self):
        self.canvas.delete("all")
        if self.arvore.raiz:
            self.arvore._desenhar_nodo(self.canvas, self.arvore.raiz, 450, 40, 0, 160)

    def mostrar_percurso(self, tipo):
        self.text_area.delete("1.0", tk.END)
        if tipo == "inorder":
            lista = self.arvore.inorder()
            titulo = "Em Ordem"
        elif tipo == "preorder":
            lista = self.arvore.preorder()
            titulo = "Pré-Ordem"
        elif tipo == "postorder":
            lista = self.arvore.postorder()
            titulo = "Pós-Ordem"
        elif tipo == "invertido":
            lista = self.arvore.inorder_invertido()
            titulo = "Em Ordem Invertida"
        elif tipo == "largura":
            lista = self.arvore.largura()
            titulo = "Por Largura"
        else:
            lista, titulo = [], ""

        self.text_area.insert(tk.END, f"===== {titulo.upper()} =====\n")
        for nome, idade in lista:
            self.text_area.insert(tk.END, f"NOME : {nome:<15} IDADE: {idade}\n")


# ---------- EXECUÇÃO PRINCIPAL ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
