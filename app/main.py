from fastapi import FastAPI, HTTPException

from app.schemas.registro_foco import RegistroFocoCreate, DiagnosticoResponse
from app.services import calcular_media_foco, gerar_feedback_diagnostico

app = FastAPI(
    title="Log de Performance API",
    description="API para registro e consulta de logs de performance",
    version="0.1.0",
)

# Banco de dados em memória para persistência simples
registros_foco: list[RegistroFocoCreate] = []


@app.get("/")
def root():
    return {"message": "Log de Performance API"}


@app.post("/registro-foco", status_code=201)
def registrar_foco(registro: RegistroFocoCreate):
    """
    Recebe e armazena um registro de foco.
    """
    registros_foco.append(registro)
    return {
        "mensagem": "Registro de foco salvo com sucesso",
        "registro": registro,
    }


@app.get("/diagnostico-produtividade", response_model=DiagnosticoResponse)
def diagnostico_produtividade():
    """
    Retorna um diagnóstico de produtividade com base nos registros de foco armazenados.
    Inclui média de foco, tempo total focado e feedback inteligente.
    """
    if not registros_foco:
        raise HTTPException(
            status_code=404,
            detail="Nenhum registro de foco encontrado. Registre pelo menos uma sessão de foco primeiro.",
        )

    niveis_foco = [r.nivel_foco for r in registros_foco]
    media_foco = calcular_media_foco(niveis_foco)
    total_minutos = sum(r.tempo_minutos for r in registros_foco)

    feedback = gerar_feedback_diagnostico(media_foco)

    # Determinar a categoria mais frequente
    categorias = [r.categoria for r in registros_foco if r.categoria is not None]
    categoria_mais_frequente = None
    if categorias:
        categoria_mais_frequente = max(set(categorias), key=categorias.count)

    return DiagnosticoResponse(
        total_registros=len(registros_foco),
        media_foco=round(media_foco, 2),
        total_minutos=total_minutos,
        categoria_mais_frequente=categoria_mais_frequente,
        diagnostico=feedback,
    )
