import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv
from datetime import datetime
from database import Database, execute_query, fetch_all, fetch_one

class SistemaVendas:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gerenciamento de Vendas/Estoque")
        self.root.geometry("1200x700")
        
        # Inicializar banco de dados
        self.db = Database()
        
        # Criar interface
        self.create_widgets()
        
        # Carregar dados iniciais
        self.carregar_clientes()
        self.carregar_produtos()
        self.carregar_vendas()
    
    def create_widgets(self):
        # Notebook (abas)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Abas
        self.aba_clientes = ttk.Frame(self.notebook)
        self.aba_produtos = ttk.Frame(self.notebook)
        self.aba_vendas = ttk.Frame(self.notebook)
        self.aba_relatorios = ttk.Frame(self.notebook)
        
        self.notebook.add(self.aba_clientes, text="Clientes")
        self.notebook.add(self.aba_produtos, text="Produtos")
        self.notebook.add(self.aba_vendas, text="Vendas")
        self.notebook.add(self.aba_relatorios, text="Relatórios")
        
        # Configurar cada aba
        self.configurar_aba_clientes()
        self.configurar_aba_produtos()
        self.configurar_aba_vendas()
        self.configurar_aba_relatorios()
    
    def configurar_aba_clientes(self):
        # Frame de formulário
        form_frame = ttk.LabelFrame(self.aba_clientes, text="Dados do Cliente")
        form_frame.pack(fill='x', padx=10, pady=5)
        
        # Campos do formulário
        ttk.Label(form_frame, text="CPF:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_cpf = ttk.Entry(form_frame)
        self.entry_cpf.grid(row=0, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Nome:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.entry_nome = ttk.Entry(form_frame, width=30)
        self.entry_nome.grid(row=0, column=3, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Telefone:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_telefone = ttk.Entry(form_frame)
        self.entry_telefone.grid(row=1, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Email:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.entry_email = ttk.Entry(form_frame, width=30)
        self.entry_email.grid(row=1, column=3, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Endereço:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_endereco = ttk.Entry(form_frame, width=50)
        self.entry_endereco.grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky='we')
        
        # Botões
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)
        
        ttk.Button(btn_frame, text="Adicionar", command=self.adicionar_cliente).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Atualizar", command=self.atualizar_cliente).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Excluir", command=self.excluir_cliente).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Limpar", command=self.limpar_campos_cliente).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Exportar CSV", command=self.exportar_clientes_csv).pack(side='left', padx=5)
        
        # Lista de clientes
        list_frame = ttk.LabelFrame(self.aba_clientes, text="Lista de Clientes")
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('CPF', 'Nome', 'Telefone', 'Email', 'Endereço')
        self.tree_clientes = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.tree_clientes.heading(col, text=col)
            self.tree_clientes.column(col, width=100)
        
        self.tree_clientes.column('Nome', width=150)
        self.tree_clientes.column('Email', width=150)
        self.tree_clientes.column('Endereço', width=200)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree_clientes.yview)
        self.tree_clientes.configure(yscrollcommand=scrollbar.set)
        
        self.tree_clientes.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind duplo clique
        self.tree_clientes.bind('<Double-1>', self.selecionar_cliente)
    
    def configurar_aba_produtos(self):
        # Frame de formulário
        form_frame = ttk.LabelFrame(self.aba_produtos, text="Dados do Produto")
        form_frame.pack(fill='x', padx=10, pady=5)
        
        # Campos do formulário
        ttk.Label(form_frame, text="Categoria:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_categoria = ttk.Entry(form_frame)
        self.entry_categoria.grid(row=0, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Marca:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.entry_marca = ttk.Entry(form_frame)
        self.entry_marca.grid(row=0, column=3, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Nome:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_nome_prod = ttk.Entry(form_frame, width=30)
        self.entry_nome_prod.grid(row=1, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Preço:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.entry_preco = ttk.Entry(form_frame)
        self.entry_preco.grid(row=1, column=3, padx=5, pady=5, sticky='we')
        
        ttk.Label(form_frame, text="Estoque:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_estoque = ttk.Entry(form_frame)
        self.entry_estoque.grid(row=2, column=1, padx=5, pady=5, sticky='we')
        
        # Botões
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)
        
        ttk.Button(btn_frame, text="Adicionar", command=self.adicionar_produto).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Atualizar", command=self.atualizar_produto).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Excluir", command=self.excluir_produto).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Limpar", command=self.limpar_campos_produto).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Exportar CSV", command=self.exportar_produtos_csv).pack(side='left', padx=5)
        
        # Lista de produtos
        list_frame = ttk.LabelFrame(self.aba_produtos, text="Lista de Produtos")
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Categoria', 'Marca', 'Nome', 'Preço', 'Estoque')
        self.tree_produtos = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.tree_produtos.heading(col, text=col)
            self.tree_produtos.column(col, width=80)
        
        self.tree_produtos.column('Nome', width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree_produtos.yview)
        self.tree_produtos.configure(yscrollcommand=scrollbar.set)
        
        self.tree_produtos.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind duplo clique
        self.tree_produtos.bind('<Double-1>', self.selecionar_produto)
    
    def configurar_aba_vendas(self):
        # Frame para nova venda
        venda_frame = ttk.LabelFrame(self.aba_vendas, text="Nova Venda")
        venda_frame.pack(fill='x', padx=10, pady=5)
        
        # Cliente
        ttk.Label(venda_frame, text="Cliente:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.combo_cliente = ttk.Combobox(venda_frame, state='readonly', width=40)
        self.combo_cliente.grid(row=0, column=1, padx=5, pady=5, sticky='we')
        
        # Produto
        ttk.Label(venda_frame, text="Produto:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.combo_produto = ttk.Combobox(venda_frame, state='readonly', width=40)
        self.combo_produto.grid(row=1, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(venda_frame, text="Quantidade:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.entry_quantidade = ttk.Entry(venda_frame, width=10)
        self.entry_quantidade.grid(row=1, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Button(venda_frame, text="Adicionar Item", command=self.adicionar_item_venda).grid(row=1, column=4, padx=5, pady=5)
        
        # Itens da venda
        itens_frame = ttk.LabelFrame(venda_frame, text="Itens da Venda")
        itens_frame.grid(row=2, column=0, columnspan=5, padx=5, pady=5, sticky='we')
        
        columns = ('Produto', 'Quantidade', 'Preço Unit.', 'Subtotal')
        self.tree_itens_venda = ttk.Treeview(itens_frame, columns=columns, show='headings', height=4)
        
        for col in columns:
            self.tree_itens_venda.heading(col, text=col)
            self.tree_itens_venda.column(col, width=100)
        
        self.tree_itens_venda.pack(fill='x', padx=5, pady=5)
        
        # Total
        ttk.Label(venda_frame, text="Total:").grid(row=3, column=3, padx=5, pady=5, sticky='e')
        self.label_total = ttk.Label(venda_frame, text="R$ 0,00", font=('Arial', 12, 'bold'))
        self.label_total.grid(row=3, column=4, padx=5, pady=5, sticky='w')
        
        # Botões venda
        btn_frame = ttk.Frame(venda_frame)
        btn_frame.grid(row=4, column=0, columnspan=5, pady=10)
        
        ttk.Button(btn_frame, text="Finalizar Venda", command=self.finalizar_venda).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Cancelar Venda", command=self.cancelar_venda).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Remover Item", command=self.remover_item_venda).pack(side='left', padx=5)
        
        # Lista de vendas
        list_frame = ttk.LabelFrame(self.aba_vendas, text="Histórico de Vendas")
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Data', 'Cliente', 'Total')
        self.tree_vendas = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.tree_vendas.heading(col, text=col)
            self.tree_vendas.column(col, width=100)
        
        self.tree_vendas.column('Cliente', width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree_vendas.yview)
        self.tree_vendas.configure(yscrollcommand=scrollbar.set)
        
        self.tree_vendas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Inicializar dados para venda
        self.itens_venda = []
        self.carregar_combos_venda()
    
    def configurar_aba_relatorios(self):
        # Frame de controles
        controls_frame = ttk.Frame(self.aba_relatorios)
        controls_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(controls_frame, text="Exportar Vendas CSV", 
                  command=self.exportar_vendas_csv).pack(side='left', padx=5)
        ttk.Button(controls_frame, text="Exportar Estoque CSV", 
                  command=self.exportar_estoque_csv).pack(side='left', padx=5)
        ttk.Button(controls_frame, text="Exportar Vendas Detalhe CSV", 
                  command=self.exportar_vendas_detalhe_csv).pack(side='left', padx=5)
        
        # Área de relatórios
        relatorio_frame = ttk.LabelFrame(self.aba_relatorios, text="Relatórios")
        relatorio_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.text_relatorio = tk.Text(relatorio_frame, height=20, width=100)
        scrollbar = ttk.Scrollbar(relatorio_frame, orient='vertical', command=self.text_relatorio.yview)
        self.text_relatorio.configure(yscrollcommand=scrollbar.set)
        
        self.text_relatorio.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Carregar relatório inicial
        self.gerar_relatorio_estoque()
    
    # Métodos para Clientes
    def carregar_clientes(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)
        
        clientes = fetch_all("SELECT * FROM clientes")
        for cliente in clientes:
            self.tree_clientes.insert('', 'end', values=cliente)
    
    def adicionar_cliente(self):
        cpf = self.entry_cpf.get()
        nome = self.entry_nome.get()
        telefone = self.entry_telefone.get()
        email = self.entry_email.get()
        endereco = self.entry_endereco.get()
        
        if not cpf or not nome:
            messagebox.showerror("Erro", "CPF e Nome são obrigatórios!")
            return
        
        try:
            execute_query('''
                INSERT INTO clientes (cpf, nome_cli, telefone, email, endereco)
                VALUES (?, ?, ?, ?, ?)
            ''', (cpf, nome, telefone, email, endereco))
            
            messagebox.showinfo("Sucesso", "Cliente adicionado com sucesso!")
            self.limpar_campos_cliente()
            self.carregar_clientes()
            self.carregar_combos_venda()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "CPF já cadastrado!")
    
    def atualizar_cliente(self):
        cpf = self.entry_cpf.get()
        nome = self.entry_nome.get()
        telefone = self.entry_telefone.get()
        email = self.entry_email.get()
        endereco = self.entry_endereco.get()
        
        if not cpf or not nome:
            messagebox.showerror("Erro", "Selecione um cliente para atualizar!")
            return
        
        execute_query('''
            UPDATE clientes 
            SET nome_cli=?, telefone=?, email=?, endereco=?
            WHERE cpf=?
        ''', (nome, telefone, email, endereco, cpf))
        
        messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!")
        self.limpar_campos_cliente()
        self.carregar_clientes()
        self.carregar_combos_venda()
    
    def excluir_cliente(self):
        selected = self.tree_clientes.selection()
        if not selected:
            messagebox.showerror("Erro", "Selecione um cliente para excluir!")
            return
        
        cpf = self.tree_clientes.item(selected[0])['values'][0]
        
        if messagebox.askyesno("Confirmação", f"Tem certeza que deseja excluir o cliente {cpf}?"):
            execute_query("DELETE FROM clientes WHERE cpf=?", (cpf,))
            messagebox.showinfo("Sucesso", "Cliente excluído com sucesso!")
            self.limpar_campos_cliente()
            self.carregar_clientes()
            self.carregar_combos_venda()
    
    def selecionar_cliente(self, event):
        selected = self.tree_clientes.selection()
        if selected:
            cliente = self.tree_clientes.item(selected[0])['values']
            self.entry_cpf.delete(0, 'end')
            self.entry_cpf.insert(0, cliente[0])
            self.entry_nome.delete(0, 'end')
            self.entry_nome.insert(0, cliente[1])
            self.entry_telefone.delete(0, 'end')
            self.entry_telefone.insert(0, cliente[2])
            self.entry_email.delete(0, 'end')
            self.entry_email.insert(0, cliente[3])
            self.entry_endereco.delete(0, 'end')
            self.entry_endereco.insert(0, cliente[4])
    
    def limpar_campos_cliente(self):
        self.entry_cpf.delete(0, 'end')
        self.entry_nome.delete(0, 'end')
        self.entry_telefone.delete(0, 'end')
        self.entry_email.delete(0, 'end')
        self.entry_endereco.delete(0, 'end')
    
    def exportar_clientes_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if filename:
            clientes = fetch_all("SELECT * FROM clientes")
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['cpf', 'nome_cli', 'telefone', 'email', 'endereco'])
                writer.writerows(clientes)
            messagebox.showinfo("Sucesso", "Clientes exportados com sucesso!")
    
    # Métodos para Produtos
    def carregar_produtos(self):
        for item in self.tree_produtos.get_children():
            self.tree_produtos.delete(item)
        
        produtos = fetch_all("SELECT * FROM produtos")
        for produto in produtos:
            self.tree_produtos.insert('', 'end', values=produto)
    
    def adicionar_produto(self):
        categoria = self.entry_categoria.get()
        marca = self.entry_marca.get()
        nome = self.entry_nome_prod.get()
        preco = self.entry_preco.get()
        estoque = self.entry_estoque.get()
        
        if not all([categoria, marca, nome, preco, estoque]):
            messagebox.showerror("Erro", "Todos os campos são obrigatórios!")
            return
        
        try:
            execute_query('''
                INSERT INTO produtos (categoria, marca, nome_prod, preco, estoque)
                VALUES (?, ?, ?, ?, ?)
            ''', (categoria, marca, nome, float(preco), int(estoque)))
            
            messagebox.showinfo("Sucesso", "Produto adicionado com sucesso!")
            self.limpar_campos_produto()
            self.carregar_produtos()
            self.carregar_combos_venda()
        except ValueError:
            messagebox.showerror("Erro", "Preço e Estoque devem ser números!")
    
    def atualizar_produto(self):
        selected = self.tree_produtos.selection()
        if not selected:
            messagebox.showerror("Erro", "Selecione um produto para atualizar!")
            return
        
        id_prod = self.tree_produtos.item(selected[0])['values'][0]
        categoria = self.entry_categoria.get()
        marca = self.entry_marca.get()
        nome = self.entry_nome_prod.get()
        preco = self.entry_preco.get()
        estoque = self.entry_estoque.get()
        
        if not all([categoria, marca, nome, preco, estoque]):
            messagebox.showerror("Erro", "Todos os campos são obrigatórios!")
            return
        
        try:
            execute_query('''
                UPDATE produtos 
                SET categoria=?, marca=?, nome_prod=?, preco=?, estoque=?
                WHERE id_prod=?
            ''', (categoria, marca, nome, float(preco), int(estoque), id_prod))
            
            messagebox.showinfo("Sucesso", "Produto atualizado com sucesso!")
            self.limpar_campos_produto()
            self.carregar_produtos()
            self.carregar_combos_venda()
        except ValueError:
            messagebox.showerror("Erro", "Preço e Estoque devem ser números!")
    
    def excluir_produto(self):
        selected = self.tree_produtos.selection()
        if not selected:
            messagebox.showerror("Erro", "Selecione um produto para excluir!")
            return
        
        id_prod = self.tree_produtos.item(selected[0])['values'][0]
        nome = self.tree_produtos.item(selected[0])['values'][3]
        
        if messagebox.askyesno("Confirmação", f"Tem certeza que deseja excluir o produto {nome}?"):
            execute_query("DELETE FROM produtos WHERE id_prod=?", (id_prod,))
            messagebox.showinfo("Sucesso", "Produto excluído com sucesso!")
            self.limpar_campos_produto()
            self.carregar_produtos()
            self.carregar_combos_venda()
    
    def selecionar_produto(self, event):
        selected = self.tree_produtos.selection()
        if selected:
            produto = self.tree_produtos.item(selected[0])['values']
            self.entry_categoria.delete(0, 'end')
            self.entry_categoria.insert(0, produto[1])
            self.entry_marca.delete(0, 'end')
            self.entry_marca.insert(0, produto[2])
            self.entry_nome_prod.delete(0, 'end')
            self.entry_nome_prod.insert(0, produto[3])
            self.entry_preco.delete(0, 'end')
            self.entry_preco.insert(0, produto[4])
            self.entry_estoque.delete(0, 'end')
            self.entry_estoque.insert(0, produto[5])
    
    def limpar_campos_produto(self):
        self.entry_categoria.delete(0, 'end')
        self.entry_marca.delete(0, 'end')
        self.entry_nome_prod.delete(0, 'end')
        self.entry_preco.delete(0, 'end')
        self.entry_estoque.delete(0, 'end')
    
    def exportar_produtos_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if filename:
            produtos = fetch_all("SELECT * FROM produtos")
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['id_prod', 'categoria', 'marca', 'nome_prod', 'preco', 'estoque'])
                writer.writerows(produtos)
            messagebox.showinfo("Sucesso", "Produtos exportados com sucesso!")
    
    # Métodos para Vendas
    def carregar_vendas(self):
        for item in self.tree_vendas.get_children():
            self.tree_vendas.delete(item)
        
        vendas = fetch_all('''
            SELECT v.id_venda, v.data_venda, c.nome_cli, v.valor_total
            FROM vendas v
            LEFT JOIN clientes c ON v.cpf = c.cpf
            ORDER BY v.data_venda DESC
        ''')
        for venda in vendas:
            self.tree_vendas.insert('', 'end', values=venda)
    
    def carregar_combos_venda(self):
        # Carregar clientes no combo
        clientes = fetch_all("SELECT cpf, nome_cli FROM clientes")
        self.combo_cliente['values'] = [f"{cpf} - {nome}" for cpf, nome in clientes]
        
        # Carregar produtos no combo
        produtos = fetch_all("SELECT id_prod, nome_prod, preco, estoque FROM produtos WHERE estoque > 0")
        self.combo_produto['values'] = [f"{id_prod} - {nome} (R$ {preco:.2f})" for id_prod, nome, preco, estoque in produtos]
    
    def adicionar_item_venda(self):
        produto_selecionado = self.combo_produto.get()
        quantidade = self.entry_quantidade.get()
        
        if not produto_selecionado or not quantidade:
            messagebox.showerror("Erro", "Selecione um produto e informe a quantidade!")
            return
        
        try:
            quantidade = int(quantidade)
            if quantidade <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número positivo!")
            return
        
        # Extrair ID do produto
        id_prod = int(produto_selecionado.split(' - ')[0])
        
        # Buscar dados do produto
        produto = fetch_one("SELECT nome_prod, preco, estoque FROM produtos WHERE id_prod=?", (id_prod,))
        
        if not produto:
            messagebox.showerror("Erro", "Produto não encontrado!")
            return
        
        nome_prod, preco, estoque = produto
        
        if quantidade > estoque:
            messagebox.showerror("Erro", f"Estoque insuficiente! Disponível: {estoque}")
            return
        
        # Calcular subtotal
        subtotal = preco * quantidade
        
        # Adicionar à lista de itens
        self.itens_venda.append({
            'id_prod': id_prod,
            'nome_prod': nome_prod,
            'quantidade': quantidade,
            'preco': preco,
            'subtotal': subtotal
        })
        
        # Atualizar treeview
        self.tree_itens_venda.insert('', 'end', values=(
            nome_prod, quantidade, f"R$ {preco:.2f}", f"R$ {subtotal:.2f}"
        ))
        
        # Atualizar total
        self.calcular_total_venda()
        
        # Limpar campos
        self.entry_quantidade.delete(0, 'end')
    
    def remover_item_venda(self):
        selected = self.tree_itens_venda.selection()
        if not selected:
            messagebox.showerror("Erro", "Selecione um item para remover!")
            return
        
        # Remover da lista
        index = self.tree_itens_venda.index(selected[0])
        if 0 <= index < len(self.itens_venda):
            self.itens_venda.pop(index)
        
        # Remover da treeview
        self.tree_itens_venda.delete(selected[0])
        
        # Atualizar total
        self.calcular_total_venda()
    
    def calcular_total_venda(self):
        total = sum(item['subtotal'] for item in self.itens_venda)
        self.label_total.config(text=f"R$ {total:.2f}")
        return total
    
    def finalizar_venda(self):
        if not self.itens_venda:
            messagebox.showerror("Erro", "Adicione itens à venda!")
            return
        
        cliente_selecionado = self.combo_cliente.get()
        cpf = cliente_selecionado.split(' - ')[0] if cliente_selecionado else None
        
        total = self.calcular_total_venda()
        
        try:
            conn = sqlite3.connect("sistema_vendas.db")
            cursor = conn.cursor()
            
            # Inserir venda com data atual
            data_venda = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            cursor.execute('''
                INSERT INTO vendas (cpf, data_venda, valor_total)
                VALUES (?, ?, ?)
            ''', (cpf, data_venda, total))
            
            id_venda = cursor.lastrowid
            
            # Inserir itens da venda e atualizar estoque
            for item in self.itens_venda:
                cursor.execute('''
                    INSERT INTO vendas_detalhe (id_venda, id_prod, quantidade, preco_unt, subtotal)
                    VALUES (?, ?, ?, ?, ?)
                ''', (id_venda, item['id_prod'], item['quantidade'], item['preco'], item['subtotal']))
                
                # Atualizar estoque
                cursor.execute('''
                    UPDATE produtos 
                    SET estoque = estoque - ?
                    WHERE id_prod = ?
                ''', (item['quantidade'], item['id_prod']))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Sucesso", f"Venda finalizada com sucesso! ID: {id_venda}")
            self.cancelar_venda()
            self.carregar_vendas()
            self.carregar_produtos()
            self.carregar_combos_venda()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao finalizar venda: {str(e)}")
    
    def cancelar_venda(self):
        self.itens_venda = []
        for item in self.tree_itens_venda.get_children():
            self.tree_itens_venda.delete(item)
        self.label_total.config(text="R$ 0,00")
        self.combo_cliente.set('')
        self.combo_produto.set('')
        self.entry_quantidade.delete(0, 'end')
    
    # Métodos para Relatórios
    def gerar_relatorio_estoque(self):
        produtos = fetch_all('''
            SELECT categoria, marca, nome_prod, preco, estoque 
            FROM produtos 
            ORDER BY categoria, nome_prod
        ''')
        
        self.text_relatorio.delete(1.0, 'end')
        self.text_relatorio.insert('end', "RELATÓRIO DE ESTOQUE\n")
        self.text_relatorio.insert('end', "=" * 50 + "\n\n")
        
        for produto in produtos:
            categoria, marca, nome, preco, estoque = produto
            self.text_relatorio.insert('end', 
                f"{categoria} | {marca} | {nome}\n"
                f"Preço: R$ {preco:.2f} | Estoque: {estoque}\n"
                f"{'-' * 40}\n"
            )
    
    def exportar_vendas_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if filename:
            vendas = fetch_all('''
                SELECT v.id_venda, v.cpf, v.data_venda, v.valor_total
                FROM vendas v
                ORDER BY v.data_venda DESC
            ''')
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['id_venda', 'cpf', 'data_venda', 'valor_total'])
                writer.writerows(vendas)
            messagebox.showinfo("Sucesso", "Vendas exportadas com sucesso!")
    
    def exportar_vendas_detalhe_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if filename:
            vendas_detalhe = fetch_all('''
                SELECT vd.id_detalhe, vd.id_venda, vd.id_prod, vd.quantidade, vd.preco_unt, vd.subtotal
                FROM vendas_detalhe vd
                ORDER BY vd.id_venda
            ''')
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['id_detalhe', 'id_venda', 'id_prod', 'quantidade', 'preco_unt', 'subtotal'])
                writer.writerows(vendas_detalhe)
            messagebox.showinfo("Sucesso", "Vendas detalhe exportadas com sucesso!")
    
    def exportar_estoque_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if filename:
            produtos = fetch_all("SELECT * FROM produtos")
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['id_prod', 'categoria', 'marca', 'nome_prod', 'preco', 'estoque'])
                writer.writerows(produtos)
            messagebox.showinfo("Sucesso", "Estoque exportado com sucesso!")

# CÓDIGO PRINCIPAL PARA EXECUTAR A APLICAÇÃO
if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaVendas(root)
    root.mainloop()