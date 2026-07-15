# src/routers/relatorio.py

from fastapi import APIRouter, Depends
from ..dependencies import get_relatorio_provider
from ..providers.interfaces.relatorio_provider_interface import RelatorioProviderInterface
from ..controllers import relatorio_controller

router = APIRouter(
    prefix="/api/relatorios",
    tags=["Relatórios de Monitoramento"]
)

@router.get("")
async def obter_relatorios(
    provider: RelatorioProviderInterface = Depends(get_relatorio_provider)
):
    """Retorna os dados dos relatórios de monitoramento de coortes."""
    return await relatorio_controller.obter_dados_relatorio(provider)
