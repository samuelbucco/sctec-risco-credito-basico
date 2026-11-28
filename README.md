# Risco de crédito — SCTec

Projeto avaliativo do curso **Integração de IA com Dados**, da etapa Aperfeiçoar do programa SCTec.

## Objetivo

Estimar a probabilidade de inadimplência de um cliente a partir dos dados de uma solicitação de empréstimo. A variável alvo é `loan_status`: `1` indica inadimplência e `0` indica pagamento em dia.

A análise também discutirá os custos de classificar um bom pagador como cliente de risco e de aprovar crédito para alguém que se tornará inadimplente. Os valores financeiros utilizados serão hipóteses didáticas explicitamente documentadas.

## Estado atual

Etapa 1: organização inicial. O projeto ainda não possui análise, modelo treinado ou API. As próximas etapas serão desenvolvidas e explicadas gradualmente.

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
| `requirements.txt` | Dependências, a definir quando prepararmos o ambiente. |

Os arquivos de implementação serão criados conforme chegarmos a cada etapa. Pastas vazias não são armazenadas pelo Git.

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

Ainda não há código para executar. As dependências e os comandos de instalação, execução do notebook e inicialização da API serão documentados nas etapas correspondentes.

As descobertas da análise, o dicionário de dados atualizado, os resultados dos modelos e o veredito serão acrescentados após os experimentos.

## Referências

- Roteiro da atividade: [PDF em docs](docs/SCTEC%20Aperfei%C3%A7oar.pdf).
- [Exemplo didático do professor](https://github.com/welingtonsouza-senai/churn-ml-producao): referência para organização, pipelines e API. A análise e os resultados deste projeto serão próprios.
- [Repositório deste projeto](https://github.com/samuelbucco/sctec-risco-credito-basico).

## Versionamento

O desenvolvimento será registrado em branches por etapa, com commits pequenos e mensagens semânticas. Antes de cada commit, todas as alterações, incluindo as realizadas pelo autor do projeto, serão revisadas.
