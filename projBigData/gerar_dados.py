import sqlite3
from faker import Faker
import random
from datetime import datetime, timedelta

# Configurar Faker para português
fake = Faker('pt_BR')

class GeradorDadosPetShop:
    def __init__(self, db_name="sistema_vendas.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        
        # Bairros de Niterói, RJ
        self.bairros_niteroi = [
            "Icaraí", "Santa Rosa", "São Francisco", "Ingá", "Charitas",
            "Jurujuba", "Pé Pequeno", "Centro", "Fátima", "Largo da Batalha",
            "Gragoatá", "Boavista", "Viradouro", "Vital Brazil", "São Domingos",
            "Badu", "Engenhoca", "Tenente Jardim", "Cubango", "Barreto",
            "Maria Paula", "Sapê", "Baldeador", "Caramujo", "Maceió",
            "Itaipu", "Piratininga", "Camboinhas", "Itacoatiara", "Maravista",
            "Jacaré", "Rio do Ouro", "Vila Progresso", "Fonseca", "Ilha da Conceição"
        ]
        
        # Definir categorias, marcas e produtos específicos para pet shop
        self.categorias = [
            "Ração",
            "Brinquedos", 
            "Medicamentos",
            "Higiene",
            "Acessórios",
            "Petiscos"
        ]
        
        self.marcas = {
            "Ração": ["Royal Canin", "Premier", "Purina", "Pedigree", "Whiskas", "Golden", "Magnus"],
            "Brinquedos": ["PetGames", "Bichinho Feliz", "PetToy", "Animal Play"],
            "Medicamentos": ["Vetnil", "Agener União", "Zoetis", "Merial"],
            "Higiene": ["PetClean", "Sanol", "Dog Show", "Cat Beauty"],
            "Acessórios": ["PetStyle", "Animal Comfort", "PetHome", "DogWalker"],
            "Petiscos": ["Pedigree", "Whiskas", "Friskies", "Doguito"]
        }
        
        # Produtos mais realistas e específicos para pet shop
        self.produtos_base = {
            "Ração": [
                "Ração Premium Cães Adultos Raças Pequenas",
                "Ração Super Premium Filhotes Raças Grandes", 
                "Ração Light para Cães Adultos",
                "Ração Medicamentosa Urinária Gatos",
                "Ração Senior Cães 7+ Anos",
                "Ração Premium Gatos Castrados",
                "Ração Filhotes Raças Médias",
                "Ração Hipersensibilidade Skin Care",
                "Ração Premium Poodles e Maltês",
                "Ração Gatos Sênior 11+ Anos"
            ],
            "Brinquedos": [
                "Bolinha com Guizo para Gatos",
                "Osso de Borracha Mastigável",
                "Ratinho de Pelúcia com Catnip",
                "Varinha com Penas Coloridas",
                "Corda Nó Marinheiro Cães",
                "Brinquedo Interativo Dispensa Petiscos",
                "Arranhador Vertical para Gatos",
                "Frisbee Resistente Cães",
                "Brinquedo Dental com Textura",
                "Bolinha Que Pula Sozinha"
            ],
            "Medicamentos": [
                "Vermífugo para Cães até 10kg",
                "Antipulgas e Carrapatos Mensal",
                "Vitamina para Pelagem e Pele",
                "Shampoo Medicamentoso Antifúngico",
                "Spray para Otite e Limpeza Auricular",
                "Suplemento Articular Condroitina",
                "Coleira Antiparasitária 8 Meses",
                "Pomada Cicatrizante para Feridas",
                "Comprimido para Ansiedade",
                "Suplemento Renal para Gatos"
            ],
            "Higiene": [
                "Shampoo Hidratante Cães Pelos Longos",
                "Condicionador Desembaraçante Gatos",
                "Cortador de Unhas Profissional",
                "Escova FURminator Deshedding",
                "Tapete Higiênico Super Absorvente",
                "Desodorante Ambiental Neutro",
                "Lenço Umedecido Limpeza Diária",
                "Perfume Colônia Suave",
                "Kit Banho Seco Espuma",
                "Creme Dental e Escova Dental"
            ],
            "Acessórios": [
                "Coleira de Nylon Antipulgas",
                "Guia Retrátil 5 Metros",
                "Cama Ortopédica Antialérgica",
                "Comedouro Elevado Inox",
                "Bebedouro Automático 2L",
                "Caixa Transporte Aeronáutica",
                "Roupinha de Lã para Inverno",
                "Capinha de Chuva Impermeável",
                "Casa de Madeira para Cães",
                "Arranhador Horizontal para Gatos"
            ],
            "Petiscos": [
                "Biscoito Dental para Cães",
                "Snack de Frango Desidratado",
                "Petisco para Gatos com Atum",
                "Osso de Couro Natural",
                "Tablete de Vitaminas Mastigável",
                "Paste de Malt para Gatos",
                "Bifinho de Carne Bovino",
                "Biscoito de Arroz para Filhotes",
                "Snack de Peixe para Gatos",
                "Petisco Funcional Probiótico"
            ]
        }
    
    def gerar_cpf(self):
        """Gera um CPF válido"""
        return fake.cpf()
    
    def gerar_telefone_brasileiro(self):
        """Gera telefone brasileiro realista"""
        # DDDs do Rio de Janeiro
        ddd_rj = ["21", "22"]
        ddd = random.choice(ddd_rj)
        
        # Formato: (XX) 9XXXX-XXXX para celular ou (XX) XXXX-XXXX para fixo
        if random.random() > 0.3:  # 70% celular
            numero = f"9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
        else:  # 30% fixo
            numero = f"{random.randint(2000, 9999)}-{random.randint(1000, 9999)}"
        
        return f"({ddd}) {numero}"
    
    def gerar_endereco_niteroi(self):
        """Gera endereço realista de Niterói, RJ"""
        bairro = random.choice(self.bairros_niteroi)
        
        # Tipos de logradouro comuns
        logradouros = ["Rua", "Avenida", "Travessa", "Praça", "Alameda", "Largo"]
        logradouro = random.choice(logradouros)
        
        # Nomes de ruas reais de Niterói
        nomes_ruas = [
            "São João", "Santa Rosa", "Mário Alves", "Presidente Backer", "Almirante Tamandaré",
            "General Castrioto", "Coronel Moreira César", "Doutor March", "Professor Lara Vilela",
            "Doutor Paulo César", "Jornalista Sady de Andrade", "Doutor Luiz Palmier",
            "Manoel Francisco", "Desembargador Lima Castro", "Júlio Fonseca", "Gavião Peixoto",
            "Visconde de Uruguai", "Amaral Peixoto", "Nóbrega", "Orestes", "Mendes Tóvaro"
        ]
        nome_rua = random.choice(nomes_ruas)
        
        numero = random.randint(1, 1500)
        complemento = random.choice([
            "", 
            f"Apto {random.randint(1, 200)}", 
            f"Casa {random.randint(1, 10)}", 
            "Sobrado", 
            "Bloco " + random.choice(["A", "B", "C"]),
            "Fundos",
            "Loja " + str(random.randint(1, 10))
        ])
        
        endereco = f"{logradouro} {nome_rua}, {numero}"
        if complemento:
            endereco += f" - {complemento}"
        endereco += f", {bairro}, Niterói - RJ, CEP: 24{random.randint(100, 999)}-{random.randint(100, 999)}"
        
        return endereco
    
    def gerar_clientes(self, quantidade=50):
        """Gera clientes falsos"""
        print("Gerando clientes...")
        
        clientes = []
        cpfs_gerados = set()
        
        for _ in range(quantidade):
            while True:
                cpf = self.gerar_cpf()
                if cpf not in cpfs_gerados:
                    cpfs_gerados.add(cpf)
                    break
            
            nome = fake.name()
            telefone = self.gerar_telefone_brasileiro()
            email = fake.email()
            endereco = self.gerar_endereco_niteroi()
            
            clientes.append((cpf, nome, telefone, email, endereco))
        
        # Inserir no banco
        self.cursor.executemany('''
            INSERT OR IGNORE INTO clientes (cpf, nome_cli, telefone, email, endereco)
            VALUES (?, ?, ?, ?, ?)
        ''', clientes)
        
        self.conn.commit()
        print(f"{quantidade} clientes gerados com sucesso!")
    
    def gerar_produtos(self, quantidade=70):
        """Gera produtos falsos para pet shop"""
        print("Gerando produtos...")
        
        produtos = []
        produtos_gerados = set()
        
        while len(produtos) < quantidade:
            categoria = random.choice(self.categorias)
            marca = random.choice(self.marcas[categoria])
            nome_base = random.choice(self.produtos_base[categoria])
            
            # Criar variações mais realistas
            variacoes = {
                "Ração": ["1kg", "3kg", "10kg", "15kg", "20kg"],
                "Brinquedos": ["Pequeno", "Médio", "Grande", "Extra Grande"],
                "Medicamentos": ["30ml", "60ml", "120ml", "10 comprimidos", "20 comprimidos"],
                "Higiene": ["250ml", "500ml", "1L", "12 unidades", "24 unidades"],
                "Acessórios": ["P", "M", "G", "GG", "Único"],
                "Petiscos": ["50g", "100g", "200g", "500g", "1kg"]
            }
            
            variacao = random.choice(variacoes[categoria])
            nome_prod = f"{nome_base} - {variacao}"
            
            # Verificar se já foi gerado
            if nome_prod in produtos_gerados:
                continue
                
            produtos_gerados.add(nome_prod)
            
            # Preços mais realistas por categoria e tamanho
            precos_base = {
                "Ração": {
                    "1kg": (15, 40),
                    "3kg": (35, 80),
                    "10kg": (80, 180),
                    "15kg": (120, 250),
                    "20kg": (150, 300)
                },
                "Brinquedos": {
                    "Pequeno": (8, 25),
                    "Médio": (15, 45),
                    "Grande": (25, 70),
                    "Extra Grande": (40, 100)
                },
                "Medicamentos": {
                    "30ml": (12, 35),
                    "60ml": (20, 50),
                    "120ml": (35, 80),
                    "10 comprimidos": (15, 40),
                    "20 comprimidos": (25, 60)
                },
                "Higiene": {
                    "250ml": (8, 20),
                    "500ml": (15, 35),
                    "1L": (25, 55),
                    "12 unidades": (18, 40),
                    "24 unidades": (30, 65)
                },
                "Acessórios": {
                    "P": (10, 30),
                    "M": (20, 50),
                    "G": (30, 80),
                    "GG": (45, 120),
                    "Único": (15, 200)
                },
                "Petiscos": {
                    "50g": (5, 12),
                    "100g": (8, 20),
                    "200g": (15, 35),
                    "500g": (25, 55),
                    "1kg": (40, 85)
                }
            }
            
            preco_min, preco_max = precos_base[categoria][variacao]
            preco = round(random.uniform(preco_min, preco_max), 2)
            estoque = random.randint(5, 50)
            
            produtos.append((categoria, marca, nome_prod, preco, estoque))
        
        # Inserir no banco
        self.cursor.executemany('''
            INSERT INTO produtos (categoria, marca, nome_prod, preco, estoque)
            VALUES (?, ?, ?, ?, ?)
        ''', produtos)
        
        self.conn.commit()
        print(f"{quantidade} produtos gerados com sucesso!")
    
    def gerar_vendas(self, quantidade=750):
        """Gera vendas falsas"""
        print("Gerando vendas...")
        
        # Buscar clientes e produtos existentes
        self.cursor.execute("SELECT cpf FROM clientes")
        clientes = [row[0] for row in self.cursor.fetchall()]
        
        self.cursor.execute("SELECT id_prod, preco, estoque FROM produtos")
        produtos_db = self.cursor.fetchall()
        produtos = {row[0]: {'preco': row[1], 'estoque': row[2]} for row in produtos_db}
        produtos_ids = list(produtos.keys())
        
        if not clientes or not produtos_ids:
            print("Erro: É necessário gerar clientes e produtos primeiro!")
            return
        
        vendas_geradas = 0
        
        for i in range(quantidade):
            try:
                # Data aleatória nos últimos 12 meses com distribuição realista
                # Mais vendas nos meses recentes
                days_ago = int(random.triangular(1, 365, 30))  # Média de 30 dias
                data_venda = datetime.now() - timedelta(days=days_ago)
                data_venda_str = data_venda.strftime('%Y-%m-%d %H:%M:%S')
                
                # Escolher cliente (80% com cliente cadastrado, 20% sem)
                cpf_cliente = random.choice(clientes) if random.random() > 0.2 else None
                
                # Gerar itens da venda (distribuição realista)
                num_itens = random.choices([1, 2, 3, 4, 5], weights=[0.3, 0.4, 0.2, 0.08, 0.02])[0]
                itens_venda = []
                valor_total = 0
                
                produtos_venda = random.sample(produtos_ids, min(num_itens, len(produtos_ids)))
                
                for id_prod in produtos_venda:
                    # Quantidades mais realistas
                    quantidade = random.choices([1, 2, 3, 4], weights=[0.6, 0.3, 0.08, 0.02])[0]
                    preco_unitario = produtos[id_prod]['preco']
                    subtotal = round(preco_unitario * quantidade, 2)
                    
                    itens_venda.append({
                        'id_prod': id_prod,
                        'quantidade': quantidade,
                        'preco_unitario': preco_unitario,
                        'subtotal': subtotal
                    })
                    
                    valor_total += subtotal
                
                valor_total = round(valor_total, 2)
                
                # Inserir venda
                self.cursor.execute('''
                    INSERT INTO vendas (cpf, data_venda, valor_total)
                    VALUES (?, ?, ?)
                ''', (cpf_cliente, data_venda_str, valor_total))
                
                id_venda = self.cursor.lastrowid
                
                # Inserir itens da venda
                for item in itens_venda:
                    self.cursor.execute('''
                        INSERT INTO vendas_detalhe (id_venda, id_prod, quantidade, preco_unt, subtotal)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (id_venda, item['id_prod'], item['quantidade'], 
                          item['preco_unitario'], item['subtotal']))
                
                vendas_geradas += 1
                
                # Progresso a cada 100 vendas
                if vendas_geradas % 100 == 0:
                    print(f"  {vendas_geradas} vendas geradas...")
                
            except Exception as e:
                print(f"Erro ao gerar venda {i}: {e}")
                continue
        
        self.conn.commit()
        print(f"{vendas_geradas} vendas geradas com sucesso!")
    
    def limpar_dados_existentes(self):
        """Limpa todos os dados existentes das tabelas"""
        print("Limpando dados existentes...")
        
        # Desativar chaves estrangeiras temporariamente
        self.cursor.execute("PRAGMA foreign_keys = OFF")
        
        # Limpar tabelas na ordem correta (devido às FKs)
        self.cursor.execute("DELETE FROM vendas_detalhe")
        self.cursor.execute("DELETE FROM vendas")
        self.cursor.execute("DELETE FROM produtos")
        self.cursor.execute("DELETE FROM clientes")
        
        # Reativar chaves estrangeiras
        self.cursor.execute("PRAGMA foreign_keys = ON")
        
        # Resetar autoincrement
        self.cursor.execute("DELETE FROM sqlite_sequence")
        
        self.conn.commit()
        print("Dados existentes limpos com sucesso!")
    
    def gerar_todos_dados(self, num_clientes=50, num_produtos=70, num_vendas=750):
        """Gera todos os dados do sistema"""
        print("Iniciando geração de dados para o Pet Shop...")
        
        self.limpar_dados_existentes()
        self.gerar_clientes(num_clientes)
        self.gerar_produtos(num_produtos)
        self.gerar_vendas(num_vendas)
        
        print("\n" + "="*50)
        print("GERAÇÃO DE DADOS CONCLUÍDA!")
        print("="*50)
        
        # Mostrar estatísticas
        self.mostrar_estatisticas()
    
    def mostrar_estatisticas(self):
        """Mostra estatísticas dos dados gerados"""
        print("\nESTATÍSTICAS:")
        
        # Contar registros
        self.cursor.execute("SELECT COUNT(*) FROM clientes")
        total_clientes = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM produtos")
        total_produtos = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM vendas")
        total_vendas = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM vendas_detalhe")
        total_itens = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT SUM(valor_total) FROM vendas")
        faturamento_total = self.cursor.fetchone()[0] or 0
        
        print(f"📊 Clientes cadastrados: {total_clientes}")
        print(f"📦 Produtos no estoque: {total_produtos}")
        print(f"💰 Vendas realizadas: {total_vendas}")
        print(f"🛒 Itens vendidos: {total_itens}")
        print(f"💵 Faturamento total: R$ {faturamento_total:,.2f}")
        
        # Média por venda
        if total_vendas > 0:
            media_venda = faturamento_total / total_vendas
            print(f"📈 Ticket médio: R$ {media_venda:.2f}")
        
        # Produtos por categoria
        print("\n🏷️  PRODUTOS POR CATEGORIA:")
        self.cursor.execute('''
            SELECT categoria, COUNT(*) as total 
            FROM produtos 
            GROUP BY categoria 
            ORDER BY total DESC
        ''')
        for categoria, total in self.cursor.fetchall():
            print(f"  {categoria}: {total} produtos")
        
        # Vendas por mês
        print("\n📅 VENDAS DOS ÚLTIMOS 6 MESES:")
        self.cursor.execute('''
            SELECT strftime('%Y-%m', data_venda) as mes,
                   COUNT(*) as total_vendas,
                   SUM(valor_total) as faturamento_mes
            FROM vendas 
            WHERE data_venda >= date('now', '-6 months')
            GROUP BY mes
            ORDER BY mes DESC
        ''')
        for mes, total_vendas, faturamento in self.cursor.fetchall():
            print(f"  {mes}: {total_vendas} vendas - R$ {faturamento:,.2f}")
    
    def fechar_conexao(self):
        """Fecha a conexão com o banco"""
        self.conn.close()

# Função principal
def main():
    print("🐕 GERADOR DE DADOS FALSOS - PET SHOP NITERÓI 🐈")
    print("=" * 55)
    
    try:
        # Criar instância do gerador
        gerador = GeradorDadosPetShop()
        
        # Gerar todos os dados
        gerador.gerar_todos_dados(
            num_clientes=50,
            num_produtos=70,
            num_vendas=750
        )
        
        # Fechar conexão
        gerador.fechar_conexao()
        
        print("\n✅ Dados gerados com sucesso! Agora execute o main.py para usar o sistema.")
        
    except Exception as e:
        print(f"❌ Erro durante a geração de dados: {e}")

if __name__ == "__main__":
    main()