# Risco de crédito — SCTec

Projeto avaliativo do curso **Integração de IA com Dados**, da etapa Aperfeiçoar do programa SCTec.

## Objetivo

Neste projeto, meu objetivo é estimar a probabilidade de inadimplência de um cliente a partir dos dados de uma solicitação de empréstimo. A variável alvo é `loan_status`: `1` indica inadimplência e `0` indica pagamento em dia.

Também vou analisar os custos de classificar um bom pagador como cliente de risco e de aprovar crédito para alguém que se tornará inadimplente. Para essa análise, vou utilizar hipóteses financeiras didáticas e documentar os valores adotados.

## Estado atual

Concluí a leitura, a análise exploratória, o recorte de qualidade e a separação em treino, validação e teste. Defini o tratamento dos nulos e dos demais outliers. Ainda vou implementar a imputação no pipeline, criar a variável de comprometimento de renda, treinar os modelos e construir a API.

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

Uso Python 3.13 e um ambiente virtual `.venv` para manter as dependências deste projeto separadas das demais instalações do computador. Uso pandas para os dados, matplotlib para os gráficos, scikit-learn para a separação dos conjuntos e ipykernel para executar o notebook. Nas próximas etapas, scikit-learn também será usado nos pipelines e modelos. O `requirements.txt` registra as versões utilizadas.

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

## Principais descobertas da análise exploratória

Encontrei 32.581 registros e 12 colunas. A variável alvo contém 25.473 casos de pagamento em dia (78,18%) e 7.108 de inadimplência (21,82%). A classe de inadimplência é minoritária; vou considerar esse desbalanceamento nas etapas de treinamento e avaliação.

No notebook, registrei três figuras: distribuição do alvo, histogramas do valor e da taxa do empréstimo e boxplots de idade e tempo de emprego. Identifiquei:

- 165 linhas duplicadas na base original, removidas na etapa de limpeza.
- 895 valores ausentes em `person_emp_length` (2,75%) e 3.116 em `loan_int_rate` (9,56%).
- Idade máxima de 144 anos e tempo de emprego máximo de 123 anos, valores suspeitos investigados no recorte de qualidade descrito abaixo.
- Assimetria à direita no valor do empréstimo: média de aproximadamente 9.589 e mediana de 8.000, nas unidades da base.

Se eu previsse pagamento em dia para todos os registros, acertaria 78,18% da base sem identificar nenhum inadimplente. Por isso, vou avaliar recall e F1 da classe de inadimplência e os custos dos erros, além de comparar os modelos.

Essas descobertas descrevem a base original. Os procedimentos de limpeza e separação estão registrados a seguir; o teste ficará reservado para a avaliação final.

## Limpeza e separação

Removi as 165 duplicadas antes da divisão. Adotei o recorte didático de idade entre 18 e 100 anos, inclusive, e excluí tempos de emprego negativos ou maiores que a idade. O limite etário é uma hipótese de escopo deste projeto, não uma regra universal. Sem uma fonte para corrigir os valores suspeitos, excluí cinco registros com idades de 123 ou 144 anos e dois com tempo de emprego maior que a idade. A futura API deverá respeitar o mesmo escopo.

Restaram 32.409 registros elegíveis. Usei separação estratificada com `random_state=42`:

| Conjunto | Registros | Percentual aproximado da base elegível | Finalidade |
| --- | --- | --- | --- |
| Treino | 20.741 | 64% | Ajustar as transformações e os modelos. |
| Validação | 5.186 | 16% | Escolher configurações e ponto de corte. |
| Teste | 6.482 | 20% | Avaliar as escolhas finais. |

Reservei primeiro 20% para teste; depois, separei 20% dos 80% restantes para validação. A proporção de inadimplência ficou próxima de 21,87% nos três conjuntos.

No treino, o tempo de emprego tem média de 4,79, mediana de 4 e assimetria de 1,23. Escolhi a mediana para reduzir a influência da cauda à direita. Para a taxa de juros, a média de 11,05 e a mediana de 10,99 são próximas; a média também seria uma alternativa razoável. Mantive a mediana como estratégia numérica única, simples e menos sensível a extremos. O preenchimento será implementado dentro do pipeline, com estatísticas aprendidas somente no treino de cada experimento. Os nulos ainda não foram preenchidos.

Calculei limites interquartis apenas no treino como diagnóstico. Vou manter os demais valores extremos, sem clipping nem remoção estatística: valores raros não são necessariamente erros. Vou considerar sua influência ao comparar Regressão Logística, com escalonamento, e Árvore de Decisão. O DataFrame original e o CSV foram preservados.

Após as próximas etapas, vou acrescentar o dicionário de dados atualizado, os resultados dos modelos e a justificativa da minha escolha final.

## Referências

- Roteiro da atividade: [PDF em docs](docs/SCTEC%20Aperfei%C3%A7oar.pdf).
- [Exemplo didático do professor](https://github.com/welingtonsouza-senai/churn-ml-producao): referência para organização, pipelines e API. A análise e os resultados deste projeto serão próprios.
- [Repositório deste projeto](https://github.com/samuelbucco/sctec-risco-credito-basico).

## Versionamento

Vou registrar o desenvolvimento em branches por etapa, com commits pequenos e mensagens semânticas. Antes de cada commit, vou revisar todas as alterações para manter o histórico coerente com a evolução do projeto.
