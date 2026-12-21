# Monitoramento de Excesso de Velocidade

Painel para o gestor de frota acompanhar os excessos de velocidade dos caminhões e decidir **com quem conversar primeiro**.

> **Todos os dados são fictícios.** A empresa ("Transportadora Modelo"), os motoristas, as placas e os eventos foram gerados por um script. Nenhum dado real de empresa ou pessoa está neste repositório.

![Painel de excesso de velocidade](print.png)

**[Abrir o painel no navegador](https://edsonrafaeldossantos10-oss.github.io/portfolio-excesso-velocidade/)** · funciona no computador e no celular

---

## O problema

Numa transportadora, o rastreador registra centenas de eventos de excesso de velocidade por mês. Em planilha, isso vira uma lista enorme que ninguém lê, e três perguntas ficam sem resposta:

1. A situação está melhorando ou piorando?
2. Quais motoristas concentram os eventos?
3. Quais eventos são graves de verdade e pedem ação no mesmo dia?

## A solução

Um painel de arquivo único (HTML), que abre em qualquer navegador sem instalar nada:

- **Resumo automático** no topo, escrito a partir dos dados: compara trimestres, aponta a concentração nos motoristas e conta os eventos graves.
- **Quatro indicadores** que levam a uma decisão: total de eventos, eventos graves (mais de 20 km/h acima do limite), motoristas com 3 ou mais eventos graves e a maior velocidade registrada.
- **Faixas de gravidade com cores de semáforo**: leve (até 10 km/h), moderado (11 a 20) e grave (acima de 20).
- **Tudo é filtrável**: clicar em um mês, motorista, operação ou faixa filtra o painel inteiro. A tabela pode ser ordenada por qualquer coluna e exportada em CSV.

## O resultado (no cenário fictício)

- De abril a junho houve **29,4% menos eventos** do que de janeiro a março, depois que o acompanhamento começou.
- **3 motoristas concentram 36,6%** dos eventos, então uma conversa direcionada tem mais efeito do que um aviso geral.
- **14 motoristas** têm 3 ou mais eventos graves: é a lista de prioridade do gestor.

## Como foi feito

| Etapa | Ferramenta |
|---|---|
| Geração da base fictícia | Python (`scripts/gerar_dados.py`) |
| Conferência dos números | Python + pandas |
| Painel | HTML, CSS e JavaScript puro, Chart.js 4 e chartjs-plugin-datalabels |
| Teste visual | Playwright (prints em 1920×1080, 1366×768 e celular) |

Na versão real que inspirou este projeto, os eventos vinham do sistema de rastreamento e o painel era atualizado automaticamente todos os dias, com envio por e-mail para os gestores.

## Estrutura

```
index.html                  painel pronto (dados embutidos)
dados/eventos_ficticios.json  base fictícia (1.715 eventos, jan–jun/2026)
scripts/gerar_dados.py      gera a base fictícia
scripts/template.html       modelo do painel
scripts/montar_html.py      junta o modelo com a base e gera o index.html
```

Para gerar de novo:

```bash
python3 scripts/gerar_dados.py
python3 scripts/montar_html.py
```

## Autor

**Edson Rafael dos Santos**, analista de dados com experiência em logística e transporte rodoviário de cargas (indicadores, controladoria, frota e desenvolvimento de apps).
