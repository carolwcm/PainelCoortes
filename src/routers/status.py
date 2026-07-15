# src/routers/status.py

from fastapi import APIRouter, Depends
from ..dependencies import get_status_provider
from ..providers.interfaces.status_provider_interface import StatusProviderInterface
from ..controllers import status_controller

router = APIRouter(
    prefix="/api/status",
    tags=["Monitoramento de Status"]
)

@router.get("")
async def obter_status(
    provider: StatusProviderInterface = Depends(get_status_provider)
):
    """Retorna os dados consolidado de status e leitos."""
    return await status_controller.obter_dados_status(provider)
