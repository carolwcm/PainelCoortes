# src/routers/exame.py

from fastapi import APIRouter, Depends
from ..dependencies import get_exame_provider
from ..providers.interfaces.exame_provider_interface import ExameProviderInterface
from ..controllers import exame_controller

router = APIRouter(
    prefix="/api/exames",
    tags=["Monitoramento de Exames"]
)

@router.get("")
async def obter_exames(
    provider: ExameProviderInterface = Depends(get_exame_provider)
):
    """Retorna os exames para a tela de Coorte Microbiológica."""
    return await exame_controller.obter_dados_exames(provider)
