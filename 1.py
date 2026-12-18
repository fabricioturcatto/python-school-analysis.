import pandas as pd
import matplotlib.pyplot as plt

# 1. Criando a base de dados (simulada)
dados = {
    "Aluno": ["Ana", "Bruno", "Carla", "Diego", "Elena", "Felipe", "Gabriela", "Henrique"],
    "Matematica": [8.5, 5.0, 9.0, 6.5, 4.0, 7.5, 10.0, 6.0],
    "Portugues": [7.5, 6.0, 8.5, 5.5, 6.5, 8.0, 9.5, 5.0],
    "Ciencias": [9.0, 4.5, 9.5, 7.0, 5.0, 7.0, 9.0, 6.5]
}

df = pd.DataFrame(dados)

# 2. Calculando a média de cada aluno
df["Media"] = df[["Matematica", "Portugues", "Ciencias"]].mean(axis=1).round(2)

# 3. Identificando aprovados e reprovados (média >= 6.0)
df["Status"] = df["Media"].apply(lambda x: "Aprovado" if x >= 6.0 else "Reprovado")

# 4. Calculando porcentagens
total_alunos = len(df)
aprovados = len(df[df["Status"] == "Aprovado"])
reprovados = total_alunos - aprovados

pct_aprovados = (aprovados / total_alunos) * 100
pct_reprovados = (reprovados / total_alunos) * 100

print("=== RELATÓRIO DE DESEMPENHO ESCOLAR ===")
print(df)
print("\n--- Resumo da Turma ---")
print(f"Total de alunos: {total_alunos}")
print(f"Média geral da turma: {df['Media'].mean():.2f}")
print(f"Aprovados: {aprovados} ({pct_aprovados:.1f}%)")
print(f"Reprovados: {reprovados} ({pct_reprovados:.1f}%)")

# 5. Gerando gráficos com Matplotlib
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Gráfico 1: Média por aluno
cores = ["green" if s == "Aprovado" else "red" for s in df["Status"]]
ax1.bar(df["Aluno"], df["Media"], color=cores)
ax1.axhline(6.0, color="black", linestyle="--", label="Média Mínima (6.0)")
ax1.set_title("Média Final por Aluno")
ax1.set_ylabel("Nota")
ax1.set_ylim(0, 11)
ax1.legend()
ax1.tick_params(axis="x", rotation=45)

# Gráfico 2: Porcentagem de Aprovação
ax2.pie(
    [aprovados, reprovados],
    labels=["Aprovados", "Reprovados"],
    autopct="%1.1f%%",
    colors=["green", "red"],
    startangle=90
)
ax2.set_title("Taxa de Aprovação da Turma")

plt.tight_layout()
plt.savefig("grafico_desempenho.png")  # Salva a imagem para você pôr no README
plt.show()