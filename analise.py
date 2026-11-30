from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DADOS = ROOT / "dados"
GRAFICOS = ROOT / "graficos"
GRAFICOS.mkdir(exist_ok=True)

def carregar(nome):
    arquivo = DADOS / nome
    if not arquivo.exists():
        raise FileNotFoundError(f"Exporte {nome} do FreeSQL e salve na pasta dados.")
    df = pd.read_csv(arquivo, encoding="utf-8-sig")
    df.columns = [str(c).strip().upper() for c in df.columns]
    if "SALARY" not in df.columns:
        raise ValueError(f"A coluna SALARY não existe em {nome}.")
    df["SALARY"] = pd.to_numeric(df["SALARY"], errors="coerce")
    return df.dropna(subset=["SALARY"])

def estatisticas(df, titulo):
    s = df["SALARY"]
    print(f"\\n{titulo}")
    print("Quantidade:", s.count())
    print("Média:", round(s.mean(), 2))
    print("Mediana:", round(s.median(), 2))
    print("Mínimo:", round(s.min(), 2))
    print("Máximo:", round(s.max(), 2))

def main():
    q1 = carregar("query_01.csv")
    q2 = carregar("query_02.csv")
    estatisticas(q1, "QUERY 1 — Salários por departamento e cargo")
    estatisticas(q2, "QUERY 2 — Funcionários por região")

    plt.figure(figsize=(9, 5))
    plt.hist(q1["SALARY"], bins=15, edgecolor="black")
    plt.title("Distribuição dos salários")
    plt.xlabel("Salário")
    plt.ylabel("Quantidade de funcionários")
    plt.tight_layout()
    plt.savefig(GRAFICOS / "histograma_salarios.png", dpi=300)
    plt.close()

    if "DEPARTMENT_NAME" in q1.columns:
        dados = q1.dropna(subset=["DEPARTMENT_NAME"])
        if not dados.empty:
            grupos = [dados.loc[dados["DEPARTMENT_NAME"] == d, "SALARY"].values
                      for d in dados["DEPARTMENT_NAME"].unique()]
            plt.figure(figsize=(11, 6))
            plt.boxplot(grupos, labels=list(dados["DEPARTMENT_NAME"].unique()),
                        vert=False)
            plt.title("Distribuição salarial por departamento")
            plt.xlabel("Salário")
            plt.tight_layout()
            plt.savefig(GRAFICOS / "boxplot_departamentos.png", dpi=300)
            plt.close()

    if "REGION_NAME" in q2.columns:
        resumo = q2.dropna(subset=["REGION_NAME"]).groupby("REGION_NAME")["SALARY"].agg(
            ["count", "mean", "median", "min", "max"])
        resumo.to_csv(DADOS / "resumo_por_regiao.csv", encoding="utf-8-sig")
        print("\\nResumo por região:")
        print(resumo.round(2))

    q1a = q1["SALARY"]
    q1v, q3v = q1a.quantile(.25), q1a.quantile(.75)
    iqr = q3v - q1v
    outliers = q1[(q1["SALARY"] < q1v - 1.5 * iqr) |
                  (q1["SALARY"] > q3v + 1.5 * iqr)]
    print("\\nPossíveis outliers:", len(outliers))
    print("Percentual de outliers:", round(len(outliers) / len(q1) * 100, 2), "%")
    outliers.to_csv(DADOS / "possiveis_outliers.csv", index=False,
                    encoding="utf-8-sig")
    print("\\nAnálise concluída. Gráficos salvos na pasta graficos.")

if __name__ == "__main__":
    main()
