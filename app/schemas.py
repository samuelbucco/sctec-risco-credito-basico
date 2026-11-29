"""Contratos de entrada e saída da API."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ClienteEntrada(BaseModel):
    """Dados da solicitação, antes da preparação pelo pipeline."""

    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    person_age: int = Field(ge=18, le=100, examples=[25])
    person_income: float = Field(gt=0, examples=[50000])
    person_home_ownership: Literal["RENT", "OWN", "MORTGAGE", "OTHER"] = Field(
        examples=["RENT"]
    )
    person_emp_length: float | None = Field(default=None, ge=0, examples=[3])
    loan_intent: Literal[
        "PERSONAL", "EDUCATION", "MEDICAL", "VENTURE",
        "HOMEIMPROVEMENT", "DEBTCONSOLIDATION",
    ] = Field(examples=["PERSONAL"])
    loan_grade: Literal["A", "B", "C", "D", "E", "F", "G"] = Field(examples=["B"])
    loan_amnt: float = Field(gt=0, examples=[10000])
    loan_int_rate: float | None = Field(default=None, gt=0, examples=[11])
    cb_person_default_on_file: Literal["Y", "N"] = Field(examples=["N"])
    cb_person_cred_hist_length: int = Field(ge=0, examples=[4])

    @model_validator(mode="after")
    def validar_tempo_emprego(self):
        if self.person_emp_length is not None and self.person_emp_length > self.person_age:
            raise ValueError("O tempo de emprego não pode ser maior que a idade.")
        return self


class PredicaoSaida(BaseModel):
    """Resultado da aplicação do modelo e do ponto de corte salvo."""

    probabilidade_inadimplencia: float = Field(ge=0, le=1)
    classe_prevista: Literal[0, 1]
    classificacao_risco: Literal["baixo", "alto"]
    threshold_aplicado: float = Field(ge=0, le=1)
    acao_recomendada: str
    versao_modelo: str
