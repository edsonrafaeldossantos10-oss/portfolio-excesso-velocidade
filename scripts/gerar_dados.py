"""Gera a base FICTÍCIA de eventos de excesso de velocidade.

Nenhum dado aqui é real: empresa, motoristas, placas e eventos são inventados.
A semente fixa garante que o arquivo saia sempre igual.
"""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(2026)

MOTORISTAS = [
    "Adriano Pereira", "Bruno Carvalho", "Carlos Menezes", "Diego Ramos",
    "Eduardo Lima", "Fábio Nogueira", "Gilson Teixeira", "Hélio Batista",
    "Igor Fernandes", "João Rocha", "Leandro Moraes", "Marcos Vieira",
    "Nilton Souza", "Otávio Prado", "Paulo Medeiros", "Rafael Duarte",
    "Sérgio Campos", "Tiago Moreira", "Valter Ribeiro", "Wagner Pacheco",
]
OPERACOES = {
    "Contêiner Porto": ["SP-160 Imigrantes", "SP-150 Anchieta", "SP-055 Rio-Santos"],
    "Contêiner Rio": ["BR-116 Dutra", "BR-040 Rio-Juiz de Fora", "BR-393"],
    "Granel Agrícola": ["BR-381 Fernão Dias", "MG-050", "BR-265"],
    "Caçamba": ["BR-381 Fernão Dias", "MG-167", "BR-491"],
}
LIMITES = [60, 80, 80, 90]  # limite da via (km/h)

# Perfil de risco por motorista: poucos concentram a maior parte dos eventos
PESO = {m: random.choice([1, 1, 1, 2, 2, 3, 5, 8]) for m in MOTORISTAS}
OPER_MOT = {m: random.choice(list(OPERACOES)) for m in MOTORISTAS}
PLACA_MOT = {}
for m in MOTORISTAS:
    letras = "".join(random.choice("ABCDEFGHJKLMNPRSTUVWXYZ") for _ in range(3))
    PLACA_MOT[m] = f"{letras}{random.randint(1,9)}{random.choice('ABCDEFGHJ')}{random.randint(10,99)}"

# Volume por mês: sobe até março e cai depois que o painel entra em uso (abril)
VOLUME_MES = {1: 310, 2: 335, 3: 360, 4: 290, 5: 230, 6: 190}

eventos = []
for mes, qtd in VOLUME_MES.items():
    for _ in range(qtd):
        mot = random.choices(MOTORISTAS, weights=[PESO[m] for m in MOTORISTAS])[0]
        oper = OPER_MOT[mot]
        limite = random.choice(LIMITES)
        excesso = round(random.expovariate(1 / 9) + 1)
        if mes >= 4:  # efeito do acompanhamento: menos excessos graves
            excesso = max(1, round(excesso * 0.8))
        excesso = min(excesso, 48)
        dia = random.randint(1, 28)
        hora = random.choices(range(24), weights=[3,3,4,4,5,6,6,5,4,3,3,3,3,3,3,4,5,6,6,5,4,4,3,3])[0]
        dt = datetime(2026, mes, dia, hora, random.randint(0, 59))
        eventos.append({
            "data": dt.strftime("%Y-%m-%d %H:%M"),
            "motorista": mot,
            "placa": PLACA_MOT[mot],
            "operacao": oper,
            "via": random.choice(OPERACOES[oper]),
            "limite": limite,
            "velocidade": limite + excesso,
            "carregado": random.random() < 0.55,
        })

eventos.sort(key=lambda e: e["data"])
saida = Path(__file__).resolve().parent.parent / "dados" / "eventos_ficticios.json"
saida.write_text(json.dumps(eventos, ensure_ascii=False, indent=0), encoding="utf-8")
print(f"{len(eventos)} eventos gravados em {saida}")
