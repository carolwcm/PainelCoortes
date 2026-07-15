# src/providers/implementations/exame_sqlite_provider.py

from typing import List, Dict, Any
from ..interfaces.exame_provider_interface import ExameProviderInterface

class ExameMockProvider(ExameProviderInterface):
    async def obter_exames_monitoramento(self) -> List[Dict[str, Any]]:
        # Dados simulados com base exata na imagem de referência de exames
        return [
            {
                "prontuario": 13922687,
                "paciente": "MARTA BETANIA DA SILVA OLIVEIRA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 226386,
                "data_solicitacao": "17/04/2023 15:36:13",
                "data_liberacao": "24/04/2023 09:27:11",
                "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                "material_analise": "SANGUE",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 14199491,
                "paciente": "DANIELE HORACIO AGUIAR DA SILVA SEABRA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 162982,
                "data_solicitacao": "30/01/2023 20:27:57",
                "data_liberacao": "07/02/2023 08:29:10",
                "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                "material_analise": "SANGUE",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 14199491,
                "paciente": "DANIELE HORACIO AGUIAR DA SILVA SEABRA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 162982,
                "data_solicitacao": "30/01/2023 20:27:57",
                "data_liberacao": "07/02/2023 08:29:51",
                "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                "material_analise": "SANGUE",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 14515316,
                "paciente": "MANOEL DE MELO FILHO",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 91350,
                "data_solicitacao": "25/10/2022 20:58:12",
                "data_liberacao": "28/10/2022 14:43:52",
                "exame_solicitado": "UROCULTURA",
                "material_analise": "URINA POR JATO MEDIO",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 14517205,
                "paciente": "IVANISE GONZAGA DA SILVA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 110634,
                "data_solicitacao": "21/11/2022 13:41:24",
                "data_liberacao": "01/12/2022 09:31:45",
                "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                "material_analise": "SANGUE",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 14517205,
                "paciente": "IVANISE GONZAGA DA SILVA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 110634,
                "data_solicitacao": "21/11/2022 13:41:24",
                "data_liberacao": "01/12/2022 09:32:49",
                "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                "material_analise": "SANGUE",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 15524937,
                "paciente": "MARCIA MARIA DA SILVA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 258910,
                "data_solicitacao": "24/05/2023 12:48:04",
                "data_liberacao": "29/05/2023 11:23:11",
                "exame_solicitado": "UROCULTURA",
                "material_analise": "URINA POR JATO MEDIO",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 15524937,
                "paciente": "MARCIA MARIA DA SILVA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 260968,
                "data_solicitacao": "26/05/2023 12:07:21",
                "data_liberacao": "29/05/2023 10:59:01",
                "exame_solicitado": "UROCULTURA",
                "material_analise": "URINA POR JATO MEDIO",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 15524937,
                "paciente": "MARCIA MARIA DA SILVA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 267623,
                "data_solicitacao": "02/06/2023 16:17:13",
                "data_liberacao": "06/06/2023 11:27:01",
                "exame_solicitado": "UROCULTURA",
                "material_analise": "URINA POR JATO MEDIO",
                "microrganismo": None,
                "perfil_resistencia": None
            },
            {
                "prontuario": 15892029,
                "paciente": "JANDILENE MENDES DE ARAUJO SILVA",
                "unidade_solicitante": "10º NORTE",
                "solicitacao": 238693,
                "data_solicitacao": "02/05/2023 16:35:28",
                "data_liberacao": "07/05/2023 17:51:01",
                "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                "material_analise": "SANGUE",
                "microrganismo": None,
                "perfil_resistencia": None
            }
        ]
