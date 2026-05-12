from pydantic import BaseModel, Field, field_validator
from typing import Optional


class RegistroFocoCreate(BaseModel):
    nivel_foco: int = Field(..., description="Nível de foco entre 1 e 5")
    tempo_minutos: int = Field(..., description="Tempo dedicado em minutos")
    comentario: str = Field(..., min_length=1, description="Comentário sobre o período de foco")
    categoria: Optional[str] = Field(None, description="Categoria do foco (ex: coding, reunião, estudo)")

    @field_validator("nivel_foco")
    @classmethod
    def validar_nivel_foco(cls, v: int) -> int:
        if v < 1 or v > 5:
            raise ValueError("nivel_foco deve estar entre 1 e 5")
        return v


class DiagnosticoResponse(BaseModel):
    total_registros: int = Field(..., description="Número total de registros analisados")
    media_foco: float = Field(..., description="Média do nível de foco")
    total_minutos: int = Field(..., description="Total de minutos registrados")
    categoria_mais_frequente: Optional[str] = Field(None, description="Categoria com mais registros")
    diagnostico: str = Field(..., description="Resumo do diagnóstico de performance")
