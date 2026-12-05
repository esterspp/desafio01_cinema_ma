"""
Gera a base FICTÍCIA de sessões de cinema no Maranhão (jan-jun/2026).

Execute uma única vez:  python gerar_base.py
Saída: dados/sessoes_cinema_ma_original.csv  (NÃO edite esse arquivo depois)

A seed fixa garante que a mesma base seja gerada sempre.
Os "defeitos" (ausentes, duplicados, textos inconsistentes, erros de digitação)
são inseridos de propósito para que a etapa de limpeza tenha o que tratar.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
N = 1500

# ---------- cadastros fictícios ----------
cinemas = {  # cidade: (peso de sessões, cinemas fictícios, ajuste de ocupação, fator de preço)
    "São Luís":   (0.38, ["Cine Ilha Shopping", "Cine Litoral"], +0.05, 1.10),
    "Imperatriz": (0.22, ["Cine Tocantins"],                     +0.02, 1.00),
    "Caxias":     (0.10, ["Cine Princesa"],                      -0.02, 0.90),
    "Timon":      (0.08, ["Cine Timon Center"],                  -0.03, 0.90),
    "Açailândia": (0.08, ["Cine Vale"],                          -0.03, 0.90),
    "Bacabal":    (0.07, ["Cine Mearim"],                        -0.04, 0.85),
    "Santa Inês": (0.07, ["Cine Pindaré"],                       -0.04, 0.85),
}
filmes = [  # título fictício, gênero, nacional?
    ("Maré Alta", "Drama", True), ("O Boi de Zabumba", "Animação", True),
    ("Cais do Esquecimento", "Terror", True), ("Sete Léguas", "Ação", False),
    ("Aurora Elétrica", "Ficção científica", False), ("Dois Verões", "Romance", False),
    ("Bumba Meu Heroi", "Animação", True), ("Casa dos Ecos", "Terror", False),
    ("A Última Ladeira", "Comédia", True), ("Velocidade Máxima 9", "Ação", False),
    ("Ilha do Meio", "Documentário", True), ("Poeira de Estrelas", "Ficção científica", False),
    ("Meu Primo Rico", "Comédia", True), ("Reino das Cores", "Animação", False),
    ("Pétalas de Aço", "Drama", False), ("Noite no Casarão", "Terror", True),
]
generos_pop = {"Animação": 0.08, "Ação": 0.05, "Terror": 0.02, "Comédia": 0.03,
               "Romance": 0.00, "Drama": -0.04, "Ficção científica": 0.03, "Documentário": -0.08}

# ---------- datas e chuva ----------
datas = pd.date_range("2026-01-01", "2026-06-30")
cidade_lista = list(cinemas)
chuva = {}
for d in datas:
    p = 0.55 if d.month <= 4 else 0.25  # estação chuvosa no Maranhão: jan-abr
    for c in cidade_lista:
        chuva[(d, c)] = rng.random() < p

# mais sessões no fim de semana
peso_dia = np.array([1.0 if d.dayofweek < 4 else (1.6 if d.dayofweek == 4 else 2.2) for d in datas])
peso_dia /= peso_dia.sum()

pesos_cid = np.array([cinemas[c][0] for c in cidade_lista])
rows = []
for i in range(N):
    d = rng.choice(datas, p=peso_dia)
    d = pd.Timestamp(d)
    cidade = rng.choice(cidade_lista, p=pesos_cid / pesos_cid.sum())
    cinema = rng.choice(cinemas[cidade][1])
    titulo, genero, nacional = filmes[rng.integers(len(filmes))]
    fds = d.dayofweek >= 4  # sex, sáb, dom
    hora = int(rng.choice([14, 16, 18, 20, 22], p=[.14, .20, .22, .28, .16]))
    sala = rng.choice(["2D", "3D", "VIP"], p=[.65, .25, .10])
    dublado = rng.random() < (0.9 if genero == "Animação" else 0.45)
    cap = {"2D": rng.integers(110, 181), "3D": rng.integers(110, 161), "VIP": rng.integers(36, 61)}[sala]
    ch = chuva[(d, cidade)]

    ocup = (0.36 + 0.14 * fds + {14: -.05, 16: -.01, 18: .02, 20: .08, 22: -.03}[hora]
            + generos_pop[genero] + cinemas[cidade][2] + 0.07 * dublado
            + 0.04 * ch + 0.03 * nacional + rng.normal(0, 0.09))
    if genero == "Terror" and hora == 22:
        ocup += 0.06
    ocup = float(np.clip(ocup, 0.03, 1.0))
    vendidos = int(round(ocup * cap))

    preco = {"2D": 24, "3D": 32, "VIP": 55}[sala] * cinemas[cidade][3] + 4 * fds + rng.normal(0, 1.5)
    nota = np.clip(rng.normal(3.9 + (0.3 if genero in ("Drama", "Documentário") else 0) - 0.1 * (genero == "Terror"), 0.6), 1, 5)

    rows.append(dict(
        id_sessao=i + 1, data=d.strftime("%Y-%m-%d"), cidade=cidade, cinema=cinema,
        filme=titulo, genero=genero, producao_nacional="sim" if nacional else "não",
        idioma="dublado" if dublado else "legendado", tipo_sala=sala, horario=f"{hora}:00",
        capacidade_sala=int(cap), ingressos_vendidos=vendidos,
        preco_ingresso=round(preco, 2), chuva="sim" if ch else "não",
        nota_publico=round(float(nota), 1),
    ))

df = pd.DataFrame(rows)

# ---------- "sujeira" proposital ----------
idx = rng.choice(df.index, 45, replace=False);  df.loc[idx, "nota_publico"] = np.nan
idx = rng.choice(df.index, 30, replace=False);  df.loc[idx, "preco_ingresso"] = np.nan
idx = rng.choice(df.index, 25, replace=False);  df.loc[idx, "cidade"] = df.loc[idx, "cidade"].str.lower()
idx = rng.choice(df.index, 20, replace=False);  df.loc[idx, "cidade"] = df.loc[idx, "cidade"].str.upper().str.replace("Í", "I").str.replace("Â", "A") + " "
idx = rng.choice(df.index, 8, replace=False);   df.loc[idx, "ingressos_vendidos"] = df.loc[idx, "capacidade_sala"] + rng.integers(5, 40, 8)  # erro: vendeu mais que a lotação
idx = rng.choice(df.index, 4, replace=False);   df.loc[idx, "preco_ingresso"] = [240.0, 2.4, 0.0, 310.0]  # erros de digitação
dup = df.sample(18, random_state=1)
df = pd.concat([df, dup]).sample(frac=1, random_state=7).reset_index(drop=True)

df.to_csv("dados/sessoes_cinema_ma_original.csv", index=False, encoding="utf-8")
print(df.shape)
