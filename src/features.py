"""Criação de atributos usada no notebook e na API."""

import pandas as pd


def criar_comprometimento_renda(dados: pd.DataFrame) -> pd.DataFrame:
    """Adiciona a razão percentual entre o empréstimo e a renda informada.

    As duas entradas do cálculo devem estar preenchidas e ser positivas.
    A função não aprende estatísticas nem modifica o DataFrame recebido.
    """
    colunas_calculo = dados[["loan_amnt", "person_income"]]

    if colunas_calculo.isna().any().any():
        raise ValueError("Preencha loan_amnt e person_income para calcular o comprometimento de renda.")

    if (colunas_calculo <= 0).any().any():
        raise ValueError("loan_amnt e person_income devem ser maiores que zero.")

    resultado = dados.copy()
    resultado["comprometimento_renda"] = (
        resultado["loan_amnt"] / resultado["person_income"] * 100
    )

    return resultado
