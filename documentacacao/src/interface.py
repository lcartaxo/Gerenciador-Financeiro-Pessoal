import tkinter as tk
from tkinter import ttk, messagebox
from transacao import adicionar_transacao, listar_transacoes, calcular_saldo

def abrir_interface():
    janela = tk.Tk()
    janela.title("Gerenciador Financeiro Pessoal")
    janela.geometry("500x400")

    # Campos
    tk.Label(janela, text="Descrição:").pack()
    descricao = tk.Entry(janela, width=50)
    descricao.pack()

    tk.Label(janela, text="Valor:").pack()
    valor = tk.Entry(janela, width=20)
    valor.pack()

    tk.Label(janela, text="Tipo:").pack()
    tipo = ttk.Combobox(janela, values=["Receita", "Despesa"])
    tipo.pack()

    # Função para adicionar
    def adicionar():
        try:
            adicionar_transacao(descricao.get(), float(valor.get()), tipo.get())
            messagebox.showinfo("Sucesso", "Transação adicionada!")
            atualizar_lista()
            atualizar_saldo()
        except:
            messagebox.showerror("Erro", "Verifique os campos e tente novamente.")

    tk.Button(janela, text="Adicionar", command=adicionar).pack(pady=5)

    # Listagem
    lista = tk.Listbox(janela, width=70)
    lista.pack(pady=10)

    # Saldo
    saldo_label = tk.Label(janela, text="Saldo: R$ 0.00", font=("Arial", 12, "bold"))
    saldo_label.pack()

    def atualizar_lista():
        lista.delete(0, tk.END)
        for t in listar_transacoes():
            lista.insert(tk.END, f"{t[3]} - {t[1]}: R$ {t[2]} ({t[3]})")

    def atualizar_saldo():
        saldo = calcular_saldo()
        saldo_label.config(text=f"Saldo: R$ {saldo:.2f}")

    atualizar_lista()
    atualizar_saldo()

    janela.mainloop()
