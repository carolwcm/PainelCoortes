# src/providers/implementations/relatorio_sqlite_provider.py

from typing import Dict, Any
from ..interfaces.relatorio_provider_interface import RelatorioProviderInterface

class RelatorioMockProvider(RelatorioProviderInterface):
    async def obter_dados_relatorio(self) -> Dict[str, Any]:
        return {
            "relatorios": [
                {
                    "prontuario": "22323372",
                    "paciente": "RN JOYCICLEIDE JULIANA DA SILVA",
                    "unidade_funcional": "Neonatologia",
                    "data_admissao": "25/05/2026",
                    "tempo_internamento": 46,
                    "data_inicio_precaucao": "26/05/2026",
                    "data_termino_precaucao": "10/07/2026",
                    "perfil_resistencia": "--",
                    "tipo_precaucao": "P. PADRÃO",
                    "solicitacao": "258910",
                    "data_solicitacao": "24/05/2023 12:48:04",
                    "data_liberacao": "29/05/2023 11:23:11",
                    "exame_solicitado": "UROCULTURA",
                    "material_analise": "URINA POR JATO MEDIO",
                    "microrganismo": "--"
                },
                {
                    "prontuario": "22311799",
                    "paciente": "RN DANYELLE FERNANDA SILVA DE QUEIROZ",
                    "unidade_funcional": "Neonatologia",
                    "data_admissao": "09/05/2026",
                    "tempo_internamento": 62,
                    "data_inicio_precaucao": "10/05/2026",
                    "data_termino_precaucao": "15/07/2026",
                    "perfil_resistencia": "Burkholderia",
                    "tipo_precaucao": "P. CONTATO",
                    "solicitacao": "238693",
                    "data_solicitacao": "02/05/2023 16:35:28",
                    "data_liberacao": "07/05/2023 17:51:01",
                    "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                    "material_analise": "SANGUE",
                    "microrganismo": "Burkholderia cepacia"
                },
                {
                    "prontuario": "20772190",
                    "paciente": "MARTA BETANIA DA SILVA OLIVEIRA",
                    "unidade_funcional": "10º NORTE",
                    "data_admissao": "17/04/2023",
                    "tempo_internamento": 88,
                    "data_inicio_precaucao": "18/04/2023",
                    "data_termino_precaucao": "24/06/2023",
                    "perfil_resistencia": "Pseudomonas",
                    "tipo_precaucao": "P. CONTATO",
                    "solicitacao": "226386",
                    "data_solicitacao": "17/04/2023 15:36:13",
                    "data_liberacao": "24/04/2023 09:27:11",
                    "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                    "material_analise": "SANGUE",
                    "microrganismo": "Pseudomonas aeruginosa"
                },
                {
                    "prontuario": "22340905",
                    "paciente": "DANIELE HORACIO AGUIAR DA SILVA SEABRA",
                    "unidade_funcional": "10º NORTE",
                    "data_admissao": "30/01/2023",
                    "tempo_internamento": 12,
                    "data_inicio_precaucao": "31/01/2023",
                    "data_termino_precaucao": "07/02/2023",
                    "perfil_resistencia": "--",
                    "tipo_precaucao": "P. PADRÃO",
                    "solicitacao": "162982",
                    "data_solicitacao": "30/01/2023 20:27:57",
                    "data_liberacao": "07/02/2023 08:29:10",
                    "exame_solicitado": "HEMOCULTURA AERÓBICA E FUNGOS",
                    "material_analise": "SANGUE",
                    "microrganismo": "--"
                },
                {
                    "prontuario": "21519848",
                    "paciente": "MANOEL DE MELO FILHO",
                    "unidade_funcional": "10º NORTE",
                    "data_admissao": "25/10/2022",
                    "tempo_internamento": 34,
                    "data_inicio_precaucao": "26/10/2022",
                    "data_termino_precaucao": "28/11/2022",
                    "perfil_resistencia": "Pseudomonas",
                    "tipo_precaucao": "P. CONTATO/AEROSSOL",
                    "solicitacao": "91350",
                    "data_solicitacao": "25/10/2022 20:58:12",
                    "data_liberacao": "28/10/2022 14:43:52",
                    "exame_solicitado": "UROCULTURA",
                    "material_analise": "URINA POR JATO MEDIO",
                    "microrganismo": "Pseudomonas aeruginosa"
                }
            ]
        }
