import os
import sys
import matplotlib.pyplot as plt
import pandas as pd

ficheiro_csv = input("Caminho do CSV: ").strip().strip('"')

dados = None
for enc in ("utf-8", "latin1"):
    for sep in (";", ","):
        try:
            df_teste = pd.read_csv(ficheiro_csv, encoding=enc, sep=sep)
            if df_teste.shape[1] > 1:
                dados = df_teste
                break
        except UnicodeDecodeError:
            break
        except FileNotFoundError:
            print("Erro: ficheiro nao encontrado.")
            sys.exit()
        except Exception:
            pass
    if dados is not None:
        break

if dados is None:
    print("Erro: nao foi possivel ler o CSV.")
    sys.exit()

def resolver_coluna(valor, colunas):
    valor = valor.strip()
    if valor == "":
        return colunas[0]
    if valor.isdigit():
        idx = int(valor)
        if 0 <= idx < len(colunas):
            return colunas[idx]
    for c in colunas:
        if c.strip().lower() == valor.lower():
            return c
    raise KeyError(valor)

print("\nColunas detetadas:")
for i, col in enumerate(dados.columns):
    print(f"  [{i}] {repr(col)}")

print("\nPrimeiras 3 linhas:")
print(dados.head(3).to_string(index=False))

print("\nModo: 1 = Filtro simples | 2 = PIB (D = C + I + G + X - M)")
modo = input("Escolhe (1 ou 2) [1]: ").strip() or "1"

try:
    col_tempo = resolver_coluna(
        input(f"Coluna de tempo/ano [{dados.columns[0]}]: "),
        list(dados.columns),
    )
except KeyError as e:
    print("Erro na coluna de tempo:", e)
    sys.exit()

ano_txt = input("A partir de que ano? [2015]: ").strip() or "2015"
try:
    ano_min = int(ano_txt)
except ValueError:
    print("Erro: o ano tem de ser um numero.")
    sys.exit()

dados = dados.copy()
dados["_ano"] = pd.to_numeric(dados[col_tempo].astype(str).str.slice(0, 4), errors="coerce")
dados_ano = dados[dados["_ano"] >= ano_min].copy()

if modo == "2":
    try:
        c_col = resolver_coluna(input("  Consumo (C): "), list(dados.columns))
        i_col = resolver_coluna(input("  Investimento (I): "), list(dados.columns))
        g_col = resolver_coluna(input("  Gastos G: "), list(dados.columns))
        x_col = resolver_coluna(input("  Exportacoes (X): "), list(dados.columns))
        m_col = resolver_coluna(input("  Importacoes (M): "), list(dados.columns))

        for col in (c_col, i_col, g_col, x_col, m_col):
            dados_ano[col] = pd.to_numeric(dados_ano[col], errors="coerce")

        dados_ano["Despesa_D"] = (
            dados_ano[c_col] + dados_ano[i_col] + dados_ano[g_col] + dados_ano[x_col] - dados_ano[m_col]
        )
        resultado = dados_ano[[col_tempo, "Despesa_D"]]
        y_col = "Despesa_D"
        csv_out = "pib_despesa.csv"
        png_out = "pib_despesa.png"
    except KeyError as e:
        print("Erro: coluna nao existe:", e)
        sys.exit()
else:
    try:
        y_col = resolver_coluna(input("Coluna de valores (nome ou numero): "), list(dados.columns))
        resultado = dados_ano[[col_tempo, y_col]].copy()
        resultado[y_col] = pd.to_numeric(resultado[y_col], errors="coerce")
        csv_out = "filtrado.csv"
        png_out = "grafico.png"
    except KeyError as e:
        print("Erro: coluna nao existe:", e)
        sys.exit()

pasta_csv = os.path.dirname(os.path.abspath(ficheiro_csv))
pasta_downloads = os.path.join(os.path.expanduser("~"), "Downloads")
pasta_saida = pasta_csv if os.path.isdir(pasta_csv) else (pasta_downloads if os.path.isdir(pasta_downloads) else os.getcwd())
os.makedirs(pasta_saida, exist_ok=True)

caminho_csv_out = os.path.join(pasta_saida, csv_out)
caminho_png_out = os.path.join(pasta_saida, png_out)

resultado.to_csv(caminho_csv_out, index=False)

tipo = input("Grafico (linhas / barras) [linhas]: ").strip().lower() or "linhas"
plt.figure(figsize=(8, 4))
if tipo == "barras":
    plt.bar(resultado[col_tempo].astype(str), resultado[y_col])
else:
    plt.plot(resultado[col_tempo].astype(str), resultado[y_col], marker="o")

plt.xticks(rotation=45, ha="right")
plt.xlabel(col_tempo)
plt.ylabel(y_col)
plt.title(f"{y_col} por {col_tempo}")
plt.tight_layout()
plt.savefig(caminho_png_out)
plt.close()

print(f"\nPronto! Guardado: {caminho_csv_out} e {caminho_png_out}")