import pandas as pd
import matplotlib.pyplot as plt

# 1. Registro de receitas e despesas do mês
movimentacoes = [
    {"Data": "2026-11-01", "Descricao": "Salário / Bolsa", "Categoria": "Renda", "Tipo": "Receita", "Valor": 2200.00},
    {"Data": "2026-11-03", "Descricao": "Freelance", "Categoria": "Renda Extra", "Tipo": "Receita", "Valor": 450.00},
    {"Data": "2026-11-05", "Descricao": "Supermercado", "Categoria": "Alimentação", "Tipo": "Despesa", "Valor": 480.50},
    {"Data": "2026-11-07", "Descricao": "Conta de Internet", "Categoria": "Moradia", "Tipo": "Despesa", "Valor": 120.00},
    {"Data": "2026-11-10", "Descricao": "Uber / Transporte", "Categoria": "Transporte", "Tipo": "Despesa", "Valor": 165.00},
    {"Data": "2026-11-12", "Descricao": "Streaming / Jogos", "Categoria": "Lazer", "Tipo": "Despesa", "Valor": 95.00},
    {"Data": "2026-11-15", "Descricao": "Restaurante", "Categoria": "Alimentação", "Tipo": "Despesa", "Valor": 130.00},
    {"Data": "2026-11-20", "Descricao": "Curso Online", "Categoria": "Educação", "Tipo": "Despesa", "Valor": 89.90},
    {"Data": "2026-11-25", "Descricao": "Cinema", "Categoria": "Lazer", "Tipo": "Despesa", "Valor": 75.00},
]

df = pd.DataFrame(movimentacoes)

# 2. Calculando totais e saldo mensal
total_receitas = df[df["Tipo"] == "Receita"]["Valor"].sum()
total_despesas = df[df["Tipo"] == "Despesa"]["Valor"].sum()
saldo_mensal = total_receitas - total_despesas

# 3. Separando gastos por categoria
despesas = df[df["Tipo"] == "Despesa"]
gastos_por_categoria = despesas.groupby("Categoria")["Valor"].sum().sort_values(ascending=False)

print("=== RESUMO FINANCEIRO MENSAL ===")
print(f"Total de Receitas: R$ {total_receitas:.2f}")
print(f"Total de Despesas: R$ {total_despesas:.2f}")
print(f"Saldo Final:       R$ {saldo_mensal:.2f}")
print("\n--- Gastos por Categoria ---")
print(gastos_por_categoria)

# 4. Gerando gráfico de gastos
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Gráfico de barras por categoria
gastos_por_categoria.plot(kind="bar", color="steelblue", ax=ax1)
ax1.set_title("Despesas por Categoria (R$)")
ax1.set_ylabel("Valor (R$)")
ax1.tick_params(axis="x", rotation=45)

# Comparativo Receitas x Despesas
ax2.bar(["Receitas", "Despesas"], [total_receitas, total_despesas], color=["green", "tomato"])
ax2.set_title("Receitas vs Despesas")
ax2.set_ylabel("Valor (R$)")

plt.tight_layout()
plt.savefig("grafico_financeiro.png")
plt.show()