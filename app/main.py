"""Carregamento do modelo e endpoints da API de risco de crédito."""

from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, Request

from app.schemas import ClienteEntrada, PredicaoSaida


# app/main.py fica um nível abaixo da raiz do projeto.
RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_MODELO = RAIZ / "models" / "modelo.joblib"


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not CAMINHO_MODELO.is_file():
        raise FileNotFoundError(
            "Execute o notebook até a exportação para gerar models/modelo.joblib."
        )

    # O pipeline já contém a função de src/features.py e os tratamentos ajustados.
    app.state.artefato = joblib.load(CAMINHO_MODELO)
    yield
    del app.state.artefato


app = FastAPI(
    title="API de Risco de Crédito — SCTec",
    description="Predição didática de inadimplência com pipeline e ponto de corte salvos.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health")
def verificar_saude(requisicao: Request):
    artefato = requisicao.app.state.artefato
    return {
        "status": "ok",
        "modelo": artefato["modelo_nome"],
        "configuracao": artefato["configuracao"],
        "threshold": artefato["threshold"],
        "versao": artefato["versao"],
    }


@app.post("/predict", response_model=PredicaoSaida)
def prever_inadimplencia(cliente: ClienteEntrada, requisicao: Request):
    artefato = requisicao.app.state.artefato
    entrada = pd.DataFrame([cliente.model_dump()])

    probabilidade = float(artefato["pipeline"].predict_proba(entrada)[0, 1])
    ponto_corte = float(artefato["threshold"])
    risco_alto = probabilidade >= ponto_corte

    return PredicaoSaida(
        probabilidade_inadimplencia=probabilidade,
        classe_prevista=int(risco_alto),
        classificacao_risco="alto" if risco_alto else "baixo",
        threshold_aplicado=ponto_corte,
        acao_recomendada=(
            "Não conceder crédito na simulação."
            if risco_alto else "Conceder crédito na simulação."
        ),
        versao_modelo=artefato["versao"],
    )
