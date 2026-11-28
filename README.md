# Risco de crédito — SCTec

Projeto avaliativo do curso **Integração de IA com Dados**, da etapa Aperfeiçoar do programa SCTec.

## Objetivo

Neste projeto, meu objetivo é estimar a probabilidade de inadimplência de um cliente a partir dos dados de uma solicitação de empréstimo. A variável alvo é `loan_status`: `1` indica inadimplência e `0` indica pagamento em dia.

Também vou analisar os custos de classificar um bom pagador como cliente de risco e de aprovar crédito para alguém que se tornará inadimplente. Para essa análise, vou utilizar hipóteses financeiras didáticas e documentar os valores adotados.

## Estado atual

Concluí a organização inicial e a leitura da base no notebook principal. Conferi as dimensões, os tipos, o resumo estatístico e a distribuição da variável alvo. Ainda vou aprofundar a análise com gráficos, definir a limpeza, treinar os modelos e construir a API.

## Organização prevista

| Caminho | Finalidade |
| --- | --- |
| `docs/` | Roteiro original da atividade. |
| `data/raw/credit_risk_dataset.csv` | Base original, preservada sem alterações. |
| `notebooks/risco_credito.ipynb` | Notebook principal com análise, justificativas, treinamento e avaliação. |
| `src/features.py` | Função reutilizável para calcular o comprometimento de renda. |
| `models/modelo.joblib` | Pipeline vencedor e ponto de corte, gerados após a avaliação. |
| `app/schemas.py` | Contratos de entrada e saída da API com Pydantic. |
| `app/main.py` | API FastAPI com os endpoints `/health` e `/predict`. |
| `requirements.txt` | Dependências necessárias para a etapa atual. |

Vou criar os arquivos de implementação conforme avançar nas etapas. Pastas vazias não são armazenadas pelo Git.

## Base de dados

Baixe o CSV disponibilizado na atividade:

[Base de risco de crédito no Google Drive](https://drive.google.com/file/d/1R4WCMc_56lv3fMaDalUBAz5jSxeZOcwI/view)

Salve-o como `data/raw/credit_risk_dataset.csv`, criando as pastas se necessário. Preserve o conteúdo original. O CSV ficará fora do versionamento; cada pessoa deverá baixá-lo pelo link acima.

O notebook usará `pathlib.Path` para procurar esse arquivo na pasta de execução e nas pastas superiores. Assim, poderá ser executado pela raiz do projeto ou por `notebooks/`. Depois de encontrar a raiz, os demais caminhos serão montados a partir dela.

## Etapas planejadas

1. Organizar o projeto e iniciar o versionamento.
2. Ler a base e compreender as colunas e a variável alvo.
3. Produzir a análise exploratória com pelo menos três gráficos e interpretações próprias.
4. Tratar duplicadas, separar os dados e justificar o tratamento de nulos e outliers.
5. Criar `comprometimento_renda` e preparar os pipelines.
6. Comparar Regressão Logística e Árvore de Decisão, com quatro configurações por família.
7. Avaliar os erros e seus custos, definir o ponto de corte e salvar o pipeline vencedor.
8. Construir a API, concluir a documentação e preparar o vídeo de até sete minutos.

## Cuidados com a avaliação

- Remover duplicadas antes da separação para evitar a presença do mesmo registro no treino e no teste.
- Reservar 20% dos dados para teste, com separação estratificada, antes de aprender estatísticas de transformação.
- Separar uma validação dentro dos 80% restantes para escolher configurações e ponto de corte.
- Aprender imputação, codificação e escala apenas nos dados de treino de cada experimento.
- Tratar o desbalanceamento com pesos de classe durante o treinamento.
- Preservar o teste para a avaliação final, sem usá-lo para ajustar as escolhas.
- Reutilizar a mesma regra de criação de atributos no treinamento e na API.

## Execução

Uso Python 3.13 e um ambiente virtual `.venv` para manter as dependências deste projeto separadas das demais instalações do computador. Nesta etapa, preciso de pandas para ler os dados e ipykernel para executar o notebook. O `requirements.txt` registra as versões utilizadas; vou acrescentar outras bibliotecas quando forem necessárias.

Na raiz do projeto, pelo terminal do VS Code, preparo o ambiente com:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Esses comandos são para macOS/Linux. Neste ambiente de desenvolvimento, a `.venv` já foi criada e as dependências já foram instaladas.

Para executar o notebook:

1. Salvo a base em `data/raw/credit_risk_dataset.csv`, conforme as instruções acima.
2. Abro `notebooks/risco_credito.ipynb` no VS Code, com as extensões Python e Jupyter da Microsoft instaladas.
3. No seletor de kernel, escolho **Ambientes Python** e o Python da pasta `.venv`. Se ele não aparecer, uso **Selecionar outro kernel** e procuro esse ambiente.
4. Executo as células de cima para baixo. Posso usar **Executar Tudo** ou estudar uma célula por vez.

O kernel é o processo Python que executa as células. Selecionar a `.venv` garante que o notebook use as bibliotecas instaladas para este projeto.

## Leitura inicial da base

Encontrei 32.581 registros e 12 colunas. A variável alvo contém 25.473 casos de pagamento em dia (78,18%) e 7.108 de inadimplência (21,82%). A classe de inadimplência é minoritária; vou considerar esse desbalanceamento nas etapas de treinamento e avaliação.

Após os experimentos, vou acrescentar as descobertas da análise, o dicionário de dados atualizado, os resultados dos modelos e a justificativa da minha escolha final.

## Referências

- Roteiro da atividade: [PDF em docs](docs/SCTEC%20Aperfei%C3%A7oar.pdf).
- [Exemplo didático do professor](https://github.com/welingtonsouza-senai/churn-ml-producao): referência para organização, pipelines e API. A análise e os resultados deste projeto serão próprios.
- [Repositório deste projeto](https://github.com/samuelbucco/sctec-risco-credito-basico).

## Versionamento

Vou registrar o desenvolvimento em branches por etapa, com commits pequenos e mensagens semânticas. Antes de cada commit, vou revisar todas as alterações para manter o histórico coerente com a evolução do projeto.
