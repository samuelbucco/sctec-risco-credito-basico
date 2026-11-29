# Risco de crédito — SCTec

Projeto avaliativo do curso **Integração de IA com Dados**, da etapa Aperfeiçoar do programa SCTec.

## Objetivo

Neste projeto, meu objetivo é estimar a probabilidade de inadimplência de um cliente a partir dos dados de uma solicitação de empréstimo. A variável alvo é `loan_status`: `1` indica inadimplência e `0` indica pagamento em dia.

Também vou analisar os custos de classificar um bom pagador como cliente de risco e de aprovar crédito para alguém que se tornará inadimplente. Para essa análise, vou utilizar hipóteses financeiras didáticas e documentar os valores adotados.

## Estado atual

Concluí a análise, a modelagem, a avaliação final e a API local. Uso a Árvore de Decisão com profundidade 10 e ponto de corte 0,30, definidos pela validação, com o pipeline salvo em `models/modelo.joblib`. Revisei os requisitos técnicos e preparei o roteiro de apresentação ao final deste README. A gravação do vídeo e a submissão no AVA ainda estão pendentes.

## Organização

| Caminho | Finalidade |
| --- | --- |
| `docs/` | Roteiro original da atividade. |
| `data/raw/credit_risk_dataset.csv` | Base original, preservada sem alterações. |
| `notebooks/risco_credito.ipynb` | Notebook principal com análise, justificativas, treinamento e avaliação. |
| `src/features.py` | Função reutilizável para calcular o comprometimento de renda. |
| `models/modelo.joblib` | Pipeline vencedor ajustado e ponto de corte definido pela validação. |
| `app/schemas.py` | Contratos de entrada e saída da API com Pydantic. |
| `app/main.py` | API FastAPI com os endpoints `/health` e `/predict`. |
| `requirements.txt` | Dependências necessárias para a etapa atual. |

Concentrei a análise e os experimentos no notebook principal. Separei a função de atributo em `src/` e os contratos e endpoints da API em `app/`.

## Base de dados

Baixe o CSV disponibilizado na atividade:

[Base de risco de crédito no Google Drive](https://drive.google.com/file/d/1R4WCMc_56lv3fMaDalUBAz5jSxeZOcwI/view)

Salve-o como `data/raw/credit_risk_dataset.csv`, criando as pastas se necessário. Preserve o conteúdo original. O CSV ficará fora do versionamento; cada pessoa deverá baixá-lo pelo link acima.

O notebook usará `pathlib.Path` para procurar esse arquivo na pasta de execução e nas pastas superiores. Assim, poderá ser executado pela raiz do projeto ou por `notebooks/`. Depois de encontrar a raiz, os demais caminhos serão montados a partir dela.

## Etapas do projeto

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
- Usar o teste apenas na avaliação final, sem usá-lo para ajustar as escolhas.
- Reutilizar a mesma regra de criação de atributos no treinamento e na API.

## Execução

Uso Python 3.13 e um ambiente virtual `.venv` para manter as dependências deste projeto separadas das demais instalações do computador. Uso pandas para os dados, matplotlib para os gráficos, scikit-learn para os pipelines e classificadores, joblib para o artefato e ipykernel para o notebook. Para a API, uso FastAPI, Pydantic e Uvicorn. O `requirements.txt` registra as versões utilizadas.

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

## Execução da API local

Na raiz do projeto, ativo o ambiente e inicio o servidor:

```bash
source .venv/bin/activate
python -m uvicorn app.main:app --reload
```

`app.main:app` aponta para o objeto `app` do arquivo `app/main.py`. Uvicorn executa o servidor; `--reload` reinicia o processo quando altero o código durante o desenvolvimento. Para encerrar, uso `Ctrl+C` no terminal.

O artefato `models/modelo.joblib` precisa estar disponível. Ele está versionado; para gerá-lo novamente, executo o notebook até a exportação. Para servir previsões, a API carrega o artefato e os módulos do projeto, sem precisar ler o CSV ou executar o notebook.

Uso os seguintes endereços:

- [GET /health](http://127.0.0.1:8000/health): informa o estado da API, o modelo carregado, a configuração, o corte e a versão.
- [Swagger UI](http://127.0.0.1:8000/docs): documentação interativa para executar `POST /predict`.

No Swagger, abro **POST /predict**, seleciono **Try it out**, informo o JSON e clico em **Execute**. Posso usar este exemplo:

```json
{
  "person_age": 25,
  "person_income": 50000,
  "person_home_ownership": "RENT",
  "person_emp_length": 3,
  "loan_intent": "PERSONAL",
  "loan_grade": "B",
  "loan_amnt": 10000,
  "loan_int_rate": 11,
  "cb_person_default_on_file": "N",
  "cb_person_cred_hist_length": 4
}
```

Com o artefato atual, obtive esta resposta HTTP 200:

```json
{
  "probabilidade_inadimplencia": 0.2570267061807601,
  "classe_prevista": 0,
  "classificacao_risco": "baixo",
  "threshold_aplicado": 0.3,
  "acao_recomendada": "Conceder crédito na simulação.",
  "versao_modelo": "1.0.0"
}
```

A probabilidade é a estimativa do modelo, entre 0 e 1. Com `probabilidade >= threshold`, a classe prevista é 1 e o risco é alto; abaixo do corte, a classe é 0 e o risco é baixo. As ações representam a política do exercício, com os custos hipotéticos documentados na avaliação financeira.

## Organização e validação da API

Em `app/schemas.py`, defini `ClienteEntrada` e `PredicaoSaida` com Pydantic. Os campos conservam os nomes da base para facilitar a ligação com o pipeline. Uso as categorias listadas no Swagger, mantendo a grafia original. As validações incluem:

- Idade inteira entre 18 e 100 anos, conforme o recorte do projeto.
- Renda e valor do empréstimo obrigatórios e positivos; números infinitos e `NaN` são rejeitados.
- Tempo de emprego não negativo e menor ou igual à idade, quando informado.
- Taxa de juros positiva, quando informada, e tempo de histórico de crédito inteiro não negativo.
- Tempo de emprego e taxa de juros opcionais: posso omiti-los ou enviar `null`; o pipeline aplica as medianas aprendidas no treino.
- Rejeição de campos extras. Envio apenas os dez campos de entrada; o pipeline calcula `comprometimento_renda`. O alvo `loan_status` e a coluna substituída `loan_percent_income` não fazem parte da requisição.

Entradas inválidas recebem HTTP **422**, com a descrição dos problemas em `detail`. Para conferir, posso repetir o exemplo com `person_income` igual a zero ou com `person_emp_length` maior que `person_age`.

Em `app/main.py`, usei `lifespan` para carregar o artefato uma vez na inicialização. Guardo-o em `app.state`, onde os endpoints podem acessá-lo. Localizo a raiz com `Path(__file__).resolve().parents[1]`, pois `main.py` fica dentro de `app/`, e monto o caminho do modelo a partir dela. Se o artefato estiver ausente, a inicialização informa como gerá-lo.

No `/predict`, `model_dump()` transforma a entrada validada em um dicionário; pandas cria uma tabela com uma linha. O pipeline calcula o atributo, aplica os tratamentos já ajustados e estima a probabilidade. Comparo essa probabilidade com o corte salvo e monto a resposta conforme `PredicaoSaida`. A API aplica o modelo pronto, sem ajustar transformações ou treinar novamente.

Verifiquei os endpoints com um servidor Uvicorn temporário e requisições HTTP reais: saúde, Swagger, respostas das duas classes, campos opcionais, equivalência ao artefato e rejeição de 17 entradas inválidas. O servidor de verificação foi encerrado; uso os comandos acima para iniciar minha própria sessão.

## Principais descobertas da análise exploratória

Encontrei 32.581 registros e 12 colunas. A variável alvo contém 25.473 casos de pagamento em dia (78,18%) e 7.108 de inadimplência (21,82%). A classe de inadimplência é minoritária; vou considerar esse desbalanceamento nas etapas de treinamento e avaliação.

No notebook, registrei três figuras: distribuição do alvo, histogramas do valor e da taxa do empréstimo e boxplots de idade e tempo de emprego. Identifiquei:

- 165 linhas duplicadas na base original, removidas na etapa de limpeza.
- 895 valores ausentes em `person_emp_length` (2,75%) e 3.116 em `loan_int_rate` (9,56%).
- Idade máxima de 144 anos e tempo de emprego máximo de 123 anos, valores suspeitos investigados no recorte de qualidade descrito abaixo.
- Assimetria à direita no valor do empréstimo: média de aproximadamente 9.589 e mediana de 8.000, nas unidades da base.

Se eu previsse pagamento em dia para todos os registros, acertaria 78,18% da base sem identificar nenhum inadimplente. Por isso, vou avaliar recall e F1 da classe de inadimplência e os custos dos erros, além de comparar os modelos.

Essas descobertas descrevem a base original. Os procedimentos de limpeza e separação estão registrados a seguir; usei o teste somente após fixar as escolhas pela validação.

## Limpeza e separação

Removi as 165 duplicadas antes da divisão. Adotei o recorte didático de idade entre 18 e 100 anos, inclusive, e excluí tempos de emprego negativos ou maiores que a idade. O limite etário é uma hipótese de escopo deste projeto, não uma regra universal. Sem uma fonte para corrigir os valores suspeitos, excluí cinco registros com idades de 123 ou 144 anos e dois com tempo de emprego maior que a idade. A API valida o mesmo escopo.

Restaram 32.409 registros elegíveis. Usei separação estratificada com `random_state=42`:

| Conjunto | Registros | Percentual aproximado da base elegível | Finalidade |
| --- | --- | --- | --- |
| Treino | 20.741 | 64% | Ajustar as transformações e os modelos. |
| Validação | 5.186 | 16% | Escolher configurações e ponto de corte. |
| Teste | 6.482 | 20% | Avaliar as escolhas finais. |

Reservei primeiro 20% para teste; depois, separei 20% dos 80% restantes para validação. A proporção de inadimplência ficou próxima de 21,87% nos três conjuntos.

No treino, o tempo de emprego tem média de 4,79, mediana de 4 e assimetria de 1,23. Escolhi a mediana para reduzir a influência da cauda à direita. Para a taxa de juros, a média de 11,05 e a mediana de 10,99 são próximas; a média também seria uma alternativa razoável. Mantive a mediana como estratégia numérica única, simples e menos sensível a extremos. Implementei o preenchimento dentro dos pipelines, aprendendo as estatísticas somente no treino. Os DataFrames de entrada preservam os nulos; as matrizes transformadas não os apresentam.

Calculei limites interquartis apenas no treino como diagnóstico. Vou manter os demais valores extremos, sem clipping nem remoção estatística: valores raros não são necessariamente erros. Vou considerar sua influência ao comparar Regressão Logística, com escalonamento, e Árvore de Decisão. O DataFrame original e o CSV foram preservados.

## Atributo e preparação

Implementei `criar_comprometimento_renda` em `src/features.py`, com a fórmula `(loan_amnt / person_income) * 100`. A função exige renda e valor do empréstimo preenchidos e positivos, evitando divisão por zero, e retorna uma cópia dos dados com o novo atributo. Essas duas entradas já estão completas e positivas na base. O percentual representa o valor total do empréstimo em relação à renda informada, não uma prestação mensal.

Substituí `loan_percent_income` por `comprometimento_renda` nas entradas selecionadas pelo preparador, pois representam aproximadamente a mesma informação. A função é chamada dentro do pipeline por um `FunctionTransformer`, garantindo a mesma regra no treino e na API.

Usei `ColumnTransformer` para separar o tratamento das colunas:

- Numéricas: imputação pela mediana e `StandardScaler` apenas na preparação para Regressão Logística.
- Categóricas: imputação pela categoria mais frequente e `OneHotEncoder(handle_unknown="ignore")`. Não há nulos categóricos na base atual; a imputação cobre ausências futuras.

Criei preparações independentes para as duas famílias. Conferi ambas com `fit_transform` somente no treino e `transform` na validação. Na modelagem, montei um pipeline completo e novo com preparação e classificador para cada experimento, usando `class_weight="balanced"` nos estimadores. O teste foi usado na avaliação final, após a escolha dos modelos e cortes.

## Comparação de modelos e overfitting

Comparei Regressão Logística com `C` em `[0.01, 0.1, 1, 10]` e Árvore de Decisão com `max_depth` em `[3, 5, 10, None]`. Cada experimento foi ajustado somente no treino, incluindo as transformações e os pesos de classe. Mantive o ponto de corte em 0,50 nesta etapa.

Escolhi uma configuração por família pelo maior F1 da classe de inadimplência na validação. Usei ROC-AUC de validação para desempate e, em empate completo, a primeira configuração na ordem definida, mais restrita. Os dois selecionados foram:

| Família e configuração | F1 treino | F1 validação | Recall validação | ROC-AUC validação |
| --- | --- | --- | --- | --- |
| Regressão Logística, `C=0.1` | 0,6450 | 0,6552 | 0,7716 | 0,8708 |
| Árvore de Decisão, `max_depth=10` | 0,8066 | 0,7565 | 0,7478 | 0,8949 |

Na regressão, aumentar `C` além de 0,1 não melhorou o F1 de validação. As diferenças entre as três configurações menos restritas são pequenas, sem um distanciamento crescente entre treino e validação.

Na árvore, o F1 de validação aumentou até a profundidade 10. Nessa configuração, a diferença de F1 entre treino e validação foi de aproximadamente 0,0501. A árvore sem limite atingiu F1 de 1,0000 no treino, mas caiu para 0,7475 na validação, evidenciando overfitting. Por isso, selecionei a profundidade 10, que obteve o melhor F1 de validação, em vez de escolher pelo treino perfeito.

A árvore selecionada teve melhor F1 e ROC-AUC de validação, enquanto a regressão teve recall maior no corte 0,50. Depois dessa seleção por família, comparei custos e pontos de corte na validação para definir o campeão. A tabela de treino versus teste das oito configurações está no notebook, no corte 0,50, sem reajuste da seleção por esses resultados. A comparação usa uma única divisão estratificada, sem validação cruzada.

## Avaliação financeira e veredito

Adotei custos hipotéticos de **R$ 1.000 por falso positivo** (oportunidade perdida ao negar crédito a um bom pagador) e **R$ 5.000 por falso negativo** (perda ao aprovar um inadimplente). Considerei custo de erro zero nos acertos. A base não contém os custos das operações; essa simulação simplificada não representa lucro real, recuperação de dívida ou perda calculada por empréstimo.

Avaliei cortes de 0,10 a 0,90, em passos de 0,10, nos dois modelos selecionados. Escolhi pelo menor custo de validação; em empate, maior F1 e depois menor corte. O resultado foi **Árvore de Decisão com `max_depth=10` e corte 0,30**, com custo simulado de R$ 1.644.000 na validação. A melhor decisão da regressão ficou no corte 0,50, com custo de R$ 1.957.000 no mesmo conjunto.

Na árvore, mudar o corte de 0,50 para 0,30 reduziu os falsos negativos de 286 para 233 e aumentou os falsos positivos de 260 para 479. Evitar 53 falsos negativos reduziu R$ 265.000 de custo; os 219 falsos positivos adicionais acrescentaram R$ 219.000. O saldo foi uma redução simulada de R$ 46.000. Aceitei a queda do F1 de 0,7565 para 0,7168 porque o recall aumentou de 0,7478 para 0,7945 e o custo total diminuiu.

O corte foi ajustado entre os valores avaliados, usando somente a validação. Isso é uma decisão operacional, não uma calibração estatística das probabilidades. A escolha depende dos custos assumidos e pode mudar em outra amostra ou hipótese financeira.

## Avaliação final no teste

Depois de fixar modelo e cortes, avaliei os dois selecionados nos mesmos 6.482 registros de teste:

| Modelo | Corte | F1 da classe 1 | Recall da classe 1 | ROC-AUC | Custo simulado |
| --- | --- | --- | --- | --- | --- |
| Árvore de Decisão, profundidade 10 | 0,30 | 0,7173 | 0,8124 | 0,9039 | R$ 1.972.000 |
| Regressão Logística, `C=0.1` | 0,50 | 0,6423 | 0,7863 | 0,8739 | R$ 2.454.000 |

A árvore identificou 1.152 dos 1.418 inadimplentes. Registrou 266 falsos negativos, 642 falsos positivos e 4.422 verdadeiros negativos. A regressão registrou 303 falsos negativos e 939 falsos positivos. Os relatórios completos de classificação e as duas matrizes de confusão estão no notebook.

Sob os mesmos custos, aprovar todos no teste resultaria em R$ 7.090.000 de custo simulado; negar todos resultaria em R$ 5.064.000. São referências didáticas, sem comprovação de economia real.

A comparação no corte 0,50 confirmou o diagnóstico de overfitting da árvore sem limite: F1 de 1,0000 no treino e 0,7568 no teste. Na profundidade 10, os valores foram 0,8066 e 0,7689. Essas métricas do corte inicial diferem das métricas operacionais do corte 0,30 e não foram usadas para refazer as escolhas.

## Artefato para a API

Salvei o mesmo pipeline avaliado, ajustado nos 20.741 registros de treino, em `models/modelo.joblib`, junto com `threshold=0.30`, nome, configuração e versão. O notebook monta o caminho com `raiz / "models" / "modelo.joblib"`.

A API carrega esse artefato e aplica `probabilidade >= threshold` para classificar risco. O arquivo depende das bibliotecas do `requirements.txt` e do módulo `src/features.py`. Verifiquei seu carregamento e suas previsões em um processo Python novo.

## Dicionário de dados

| Coluna | Descrição | Uso na preparação |
| --- | --- | --- |
| `person_age` | Idade, em anos. | Numérica; recorte de 18 a 100 anos. |
| `person_income` | Renda informada na base. | Numérica; entrada do cálculo do novo atributo. |
| `person_home_ownership` | Categoria de situação de moradia. | Categórica. |
| `person_emp_length` | Tempo de emprego, em anos. | Numérica; mediana nos valores ausentes. |
| `loan_intent` | Finalidade declarada do empréstimo. | Categórica. |
| `loan_grade` | Categoria de classificação do empréstimo. | Categórica. |
| `loan_amnt` | Valor total do empréstimo. | Numérica; entrada do cálculo do novo atributo. |
| `loan_int_rate` | Taxa de juros em percentual. | Numérica; mediana nos valores ausentes. |
| `loan_status` | Alvo: 0 para pagamento em dia e 1 para inadimplência. | Separada das entradas. |
| `loan_percent_income` | Razão aproximada entre valor do empréstimo e renda, em fração. | Substituída pelo novo atributo. |
| `cb_person_default_on_file` | Indicador de inadimplência registrada no histórico. | Categórica. |
| `cb_person_cred_hist_length` | Tempo de histórico de crédito, em anos. | Numérica. |
| `comprometimento_renda` | `(loan_amnt / person_income) * 100`. | Nova numérica, em percentual. |

O roteiro não especifica moeda nem periodicidade da renda; mantenho as unidades informadas na base. Considero o indicador de inadimplência histórica disponível no momento da solicitação. Essa é uma hipótese de uso: sem datas no arquivo, não consigo verificar a ordem temporal dos registros. Em uma aplicação real, seria necessário confirmar essa disponibilidade para evitar informação posterior ao evento previsto.

## Revisão dos requisitos

| Exigência do roteiro | Evidência no projeto |
| --- | --- |
| Estatísticas, pelo menos três gráficos e diagnóstico da EDA | Seções 1 e 2 do notebook, com saídas e interpretações. |
| Duplicadas, nulos e outliers com justificativas | Seção 3; imputação executada nos pipelines da seção 4. |
| Atributo obrigatório reutilizado no treino e na API | `src/features.py`, chamado pelo pipeline completo salvo. |
| Separação estratificada, preparação segura e desbalanceamento | Seções 3 a 5; estatísticas e pesos aprendidos somente no treino. |
| Duas famílias com quatro configurações de complexidade cada | Seção 5, com oito pipelines independentes. |
| Diagnóstico de overfitting e comparação de treino e teste | Curvas na seção 5 e tabela final das oito configurações na seção 6. |
| Relatórios completos e matrizes dos dois selecionados | Seção 6, após definir as decisões pela validação. |
| Custos dos erros, avaliação do corte e veredito | Seção 6 e resumo executivo neste README. |
| Pipeline campeão e corte serializados | `models/modelo.joblib`. |
| API com Pydantic, `/health` e `/predict` | `app/schemas.py` e `app/main.py`; verificação com HTTP real. |
| Dependências, dicionário e instruções de execução | `requirements.txt` e este README. |

Usei validação dentro dos 80% de desenvolvimento para escolher configurações e cortes. Depois de fixar as escolhas, apresentei também a tabela de treino e teste exigida pelo roteiro. Assim, mantive o teste fora das decisões de ajuste. Os experimentos e as verificações de execução foram realizados nas etapas correspondentes; esta revisão conferiu sua presença e coerência.

## Roteiro da apresentação em vídeo

Planejei uma apresentação de **6min40s**, com 20 segundos de margem para o limite de sete minutos. Vou usar as falas como guia, ensaiar e adaptá-las ao que consigo explicar com clareza.

Antes de gravar, deixo o notebook com as saídas já executadas, o terminal com Uvicorn rodando e o navegador em `http://127.0.0.1:8000/docs`. Mantenho o JSON de exemplo deste README pronto para copiar. A demonstração da API será executada durante a gravação.

| Tempo | O que mostro | Fala de apoio |
| --- | --- | --- |
| 0:00–0:40 | Objetivo no README e estrutura do projeto. | “Escolhi risco de crédito para prever inadimplência. O alvo é `loan_status`: 1 indica inadimplência e 0 indica pagamento em dia. Quero identificar clientes de risco considerando o custo de negar um bom pagador e de aprovar um inadimplente.” |
| 0:40–2:00 | EDA, barras do alvo, diagnóstico de nulos e boxplots. | “A base original tem 32.581 registros e 12 colunas, com 21,82% de inadimplência. Encontrei 165 duplicadas e nulos em tempo de emprego e taxa de juros. Removi as duplicadas e sete registros pelo recorte de qualidade documentado. Mantive os demais extremos, pois um valor raro não é necessariamente um erro.” |
| 2:00–2:50 | Separação, `src/features.py` e construção do pipeline. | “Reservei 20% para teste e separei validação dentro dos 80% restantes. Escolhi a mediana usando o treino, principalmente pela assimetria do tempo de emprego. O pipeline aprende imputação, categorias e escala somente no treino. A função de comprometimento de renda é reutilizada na API, verifica as entradas e impede divisão por zero. Usei pesos de classe para o desbalanceamento.” |
| 2:50–4:05 | Tabela e curvas da seção 5; tabela de treino e teste da seção 6. | “Comparei quatro valores de `C` na Regressão Logística e quatro profundidades na árvore. Escolhi uma configuração por família pelo F1 de validação. A árvore sem limite atingiu F1 de 1 no treino, mas 0,7568 no teste: isso evidencia overfitting. A profundidade 10 generalizou melhor nessa comparação. As escolhas foram feitas antes de consultar o teste.” |
| 4:05–5:20 | Curva de custo, decisão campeã e matriz de confusão. | “Assumi custos didáticos de mil reais por falso positivo e cinco mil por falso negativo. A validação selecionou a árvore de profundidade 10 com corte 0,30. Reduzir o corte aumentou a identificação de inadimplentes e os alertas sobre bons pagadores, mas reduziu o custo simulado. No teste, identifiquei 1.152 de 1.418 inadimplentes, com recall de 81,24%. Restaram 266 falsos negativos e 642 falsos positivos. Esses custos são hipóteses, não economia real comprovada.” |
| 5:20–6:40 | Terminal com Uvicorn, contratos e requisição no Swagger. | “A API carrega o pipeline e o corte salvos na inicialização. O Pydantic valida as entradas. Vou consultar `/health` e executar `/predict` com este JSON. A resposta traz probabilidade, classe, risco, corte e ação da simulação. O novo atributo e os tratamentos são aplicados pelo mesmo pipeline usado na avaliação.” |

Na demonstração, executo primeiro `/health`; em seguida, uso **Try it out** e **Execute** em `/predict`. Destaco a resposta HTTP 200 e o corte 0,30. Se houver tempo, repito com renda zero para mostrar a rejeição HTTP 422. Encerro até 6min40s, sem executar novamente o treinamento durante o vídeo.

## Entrega no AVA

- Repositório: [sctec-risco-credito-basico](https://github.com/samuelbucco/sctec-risco-credito-basico).
- Vídeo: gravação e publicação pendentes.
- Prazo indicado no roteiro: **30/11/2026**.

Antes da submissão, vou:

- [ ] Gravar a tela, cobrindo os cinco tópicos e a requisição real da API, em até sete minutos.
- [ ] Publicar o vídeo no YouTube como não listado ou no Google Drive com acesso de leitor.
- [ ] Conferir se o professor consegue abrir o repositório e o vídeo.
- [ ] Submeter os dois links na atividade Projeto Avaliativo Final do AVA.

## Referências

- Roteiro da atividade: [PDF em docs](docs/SCTEC%20Aperfei%C3%A7oar.pdf).
- [Exemplo didático do professor](https://github.com/welingtonsouza-senai/churn-ml-producao): referência para organização, pipelines e API. A análise e os resultados deste projeto serão próprios.
- [Repositório deste projeto](https://github.com/samuelbucco/sctec-risco-credito-basico).

## Versionamento

Vou registrar o desenvolvimento em branches por etapa, com commits pequenos e mensagens semânticas. Antes de cada commit, vou revisar todas as alterações para manter o histórico coerente com a evolução do projeto.
