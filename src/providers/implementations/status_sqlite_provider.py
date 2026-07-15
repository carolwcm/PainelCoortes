# src/providers/implementations/status_sqlite_provider.py

from typing import Dict, Any
from ..interfaces.status_provider_interface import StatusProviderInterface

class StatusMockProvider(StatusProviderInterface):
    async def obter_status_monitoramento(self) -> Dict[str, Any]:
        # Dados simulados com base exata na imagem de referência de status
        return {
            "taxa_ocupacao_global": 78.01,
            "taxa_ocupacao_operacional": 79.37,
            "metricas": {
                "pacientes": 227,
                "leitos_cadastrados": 291,
                "leitos_operacionais": 283,
                "leitos_extras": 5
            },
            "distribuicao_status": [
                {"status": "OCUPADO", "quantidade": 227, "cor": "#1E90FF"},
                {"status": "DESOCUPADO", "quantidade": 40, "cor": "#000080"},
                {"status": "PRECAUÇÃO CONTATO", "quantidade": 11, "cor": "#FF4500"},
                {"status": "RESERVADO", "quantidade": 4, "cor": "#800080"},
                {"status": "BLOQUEIO RADIATIVO", "quantidade": 2, "cor": "#FF69B4"},
                {"status": "DESATIVADO", "quantidade": 2, "cor": "#A9A9A9"},
                {"status": "MANUTENCAO", "quantidade": 3, "cor": "#008000"},
                {"status": "LIMPEZA", "quantidade": 1, "cor": "#228B22"},
                {"status": "PATOLOGIA", "quantidade": 1, "cor": "#008080"},
                {"status": "PRECAUÇÃO RESPIRATÓRIA", "quantidade": 0, "cor": "#E6A23C"}
            ],
            "leitos_detalhe": [
                {"enfermaria": "11º NORTE", "leito": "1101A", "prontuario": 20772190},
                {"enfermaria": "11º NORTE", "leito": "1101B", "prontuario": 22340905},
                {"enfermaria": "11º NORTE", "leito": "1103A", "prontuario": 22339836},
                {"enfermaria": "11º NORTE", "leito": "1103B", "prontuario": 22267264},
                {"enfermaria": "11º NORTE", "leito": "1105A", "prontuario": 21519848},
                {"enfermaria": "11º NORTE", "leito": "1105B", "prontuario": 22071153},
                {"enfermaria": "11º NORTE", "leito": "1107A", "prontuario": 22277339},
                {"enfermaria": "11º NORTE", "leito": "1107B", "prontuario": 22344337},
                {"enfermaria": "11º NORTE", "leito": "1109A", "prontuario": 19250596},
                {"enfermaria": "11º NORTE", "leito": "1109B", "prontuario": 15198716},
                {"enfermaria": "11º NORTE", "leito": "1111A", "prontuario": 19302348},
                {"enfermaria": "11º NORTE", "leito": "1111B", "prontuario": 21078985}
            ]
        }
