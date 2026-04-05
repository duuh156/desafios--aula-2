import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

# Configurações visuais
plt.rcParams['figure.figsize'] = (10, 5)
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.spines.right'] = False

print("✅ Bibliotecas importadas com sucesso!")

# ── Criação do Dataset ───────────────────────────────
np.random.seed(42)

produtos = {
    "Dom Casmurro":       ("Literatura", 35.90),
    "O Pequeno Príncipe": ("Infantil",   29.90),
    "Sapiens":             ("Ciências",   54.90),
    "Python para Dados":  ("Tecnologia", 89.90),
    "Clean Code":         ("Tecnologia", 95.00),
    "Harry Potter Vol.1": ("Fantasia",   49.90),
    "Atomic Habits":      ("Autoajuda",  44.90),
    "A Arte da Guerra":   ("Filosofia",  32.00),
    "Cosmos":             ("Ciências",   62.50),
    "Cem Anos de Solidão":("Literatura", 39.90),
}

vendedores = ["Ana Lima", "Carlos Mendes", "Bruno Costa", "Fernanda Rocha"]
regioes    = ["Sudeste", "Sul", "Nordeste", "Norte", "Centro-Oeste"]
datas      = pd.date_range("2024-01-01", "2024-06-30", periods=50)

nomes_prod = np.random.choice(list(produtos.keys()), 50)

dados = {
    "id_venda":   range(1, 51),
    "data":       datas.strftime("%Y-%m-%d"),
    "produto":    nomes_prod,
    "categoria":  [produtos[p][0] for p in nomes_prod],
    "quantidade": np.random.randint(1, 6, 50),
    "preco_unit": [produtos[p][1] for p in nomes_prod],
    "vendedor":   np.random.choice(vendedores, 50),
    "regiao":     np.random.choice(regioes, 50),
}

df = pd.DataFrame(dados)
df["total_venda"] = df["quantidade"] * df["preco_unit"]
df.to_csv("vendas_livraria.csv", index=False)

print(f"✅ Dataset criado! Shape: {df.shape}")

# ── Exploração Inicial ───────────────────────────────
df = pd.read_csv("vendas_livraria.csv")
print("═" * 45)
print("📋 INFORMAÇÕES DO DATASET")
print("═" * 45)
print(f"Linhas:   {df.shape[0]}")
print(f"Colunas:  {df.shape[1]}")

# ── Análise de Vendas (Base) ─────────────────────────
total = df["total_venda"].sum()
print(f"\n💰 Faturamento Total: R$ {total:,.2f}")

cat_fat = df.groupby("categoria")["total_venda"].sum().sort_values(ascending=False)
vend_rank = df.groupby("vendedor")["total_venda"].sum().sort_values(ascending=False)

# ── Resolução dos Desafios Extras ────────────────────

# D1: Evolução do faturamento mês a mês
print("\n" + "═" * 45)
print("🎯 DESAFIO 1: Faturamento Mensal")
df['data'] = pd.to_datetime(df['data'])
df['mes'] = df['data'].dt.month
faturamento_mensal = df.groupby('mes')['total_venda'].sum()
print(faturamento_mensal.apply(lambda x: f"R$ {x:,.2f}"))

# D3: Maior Ticket Médio
print("\n" + "═" * 45)
print("🎯 DESAFIO 3: Ticket Médio por Vendedor")
ticket_medio = df.groupby('vendedor')['total_venda'].mean().sort_values(ascending=False)
print(ticket_medio.apply(lambda x: f"R$ {x:,.2f}"))
print(f"🏆 Maior ticket médio: {ticket_medio.index[0]}")

# D4: Categorias que dominam vendas de alto valor
print("\n" + "═" * 45)
print("🎯 DESAFIO 4: Categorias Dominantes em Vendas > R$ 200")
vendas_altas = df[df['total_venda'] > 200]
print(vendas_altas['categoria'].value_counts())

# D5: Inserir e tratar valores nulos
print("\n" + "═" * 45)
print("🎯 DESAFIO 5: Tratamento de Nulos")
linhas_nulas = pd.DataFrame([{"id_venda": np.nan, "produto": np.nan, "total_venda": np.nan}] * 5)
df_com_nulos = pd.concat([df, linhas_nulas], ignore_index=True)
print(f"Total de nulos antes do tratamento:\n{df_com_nulos[['id_venda', 'total_venda']].isnull().sum()}\n")

df_tratado = df_com_nulos.dropna(subset=['total_venda'])
print("✅ Valores nulos tratados (linhas excluídas com dropna)!")
print(f"Linhas no dataset final: {len(df_tratado)}")


# ── Visualizações (Base + Desafio 2) ─────────────────
print("\nGerando os gráficos... (Feche a primeira janela de gráficos para ver a segunda!)")

# Gráfico 1: Dashboard Original
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Dashboard: Livraria 2024", fontsize=14, fontweight="bold", y=1.02)

ax1 = axes[0]
cores = ["#e84b1a" if i==0 else "#c8bfaa" for i in range(len(cat_fat))]
ax1.barh(cat_fat.index, cat_fat.values, color=cores)
ax1.set_title("Faturamento por Categoria", fontweight="bold")
ax1.set_xlabel("Receita (R$)")

ax2 = axes[1]
ax2.bar(vend_rank.index, vend_rank.values, color=["#1a6ee8","#4a90e8","#8ab8f0","#c8d8f0"])
ax2.set_title("Ranking de Vendedores", fontweight="bold")
ax2.set_ylabel("Total Vendido (R$)")
ax2.tick_params(axis="x", rotation=15)

ax3 = axes[2]
reg_total = df.groupby("regiao")["total_venda"].sum()
ax3.pie(reg_total, labels=reg_total.index, autopct="%1.1f%%", colors=["#e84b1a","#1a6ee8","#c9a84c","#28a745","#6f42c1"], startangle=90, wedgeprops={"edgecolor":"white", "linewidth":2})
ax3.set_title("Participação por Região", fontweight="bold")

plt.tight_layout()
plt.show() # O CÓDIGO PAUSA AQUI. VOCÊ PRECISA FECHAR A JANELA DO GRÁFICO PARA CONTINUAR.

# Gráfico 2: Desafio 2 (Tendência de Vendas)
plt.figure(figsize=(10, 5))
plt.plot(faturamento_mensal.index, faturamento_mensal.values, marker='o', color='#1a6ee8', linewidth=2)
plt.title("Tendência de Vendas (Faturamento Mensal)", fontweight="bold")
plt.xlabel("Mês")
plt.ylabel("Faturamento Total (R$)")
plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(lambda y, _: f"R${y/1000:.0f}k"))
plt.tight_layout()
plt.show()