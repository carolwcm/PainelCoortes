# src/routers/leito.py

from fastapi import APIRouter, Depends
from ..dependencies import get_leito_provider
from ..providers.interfaces.leito_provider_interface import LeitoProviderInterface
from ..controllers import leito_controller

router = APIRouter(
    prefix="/api/leitos",
    tags=["Monitoramento de Leitos"]
)

@router.get("")
async def obter_leitos(
    provider: LeitoProviderInterface = Depends(get_leito_provider)
):
    """Retorna os leitos e métricas para a tela de Coorte Microbiológico."""
    return await leito_controller.obter_dados_leitos(provider)
