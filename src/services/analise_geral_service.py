import json
from datetime import datetime
from src.models.respostas_lake import db


class AnaliseGeralService:

    @staticmethod
    def buscar_analises():
        # Só provas que já foram analisadas
        linhas = db.session.execute(
            db.text("SELECT ultimaAnalise FROM PROVA WHERE ultimaAnalise IS NOT NULL")
        ).fetchall()

        analises = []
        for linha in linhas:
            analises.append(json.loads(linha.ultimaAnalise))
        return analises

    @staticmethod
    def filtrar_pares(analises):

        pares = []
        for analise in analises:
            for item in analise['comparison_matrix']:
                pares.append({
                    'hamming_distance': item.get('hamming_distance'),
                    'jaccard_index': item.get('jaccard_index'),
                    'diff_entrega_segundos': AnaliseGeralService._diff_entrega_segundos(
                        item.get('user_aplicacoes', []),
                        item.get('compared_aplicacoes', []),
                    ),
                })
        return pares

    @staticmethod
    def _diff_entrega_segundos(aplicacoes_aluno1, aplicacoes_aluno2):
        fim_por_area_aluno2 = {}
        for aplicacao in aplicacoes_aluno2:
            fim_por_area_aluno2[aplicacao['tipoProva']] = aplicacao['dataHoraFim']

        diferencas = []
        for aplicacao in aplicacoes_aluno1:
            fim_aluno1 = aplicacao['dataHoraFim']
            fim_aluno2 = fim_por_area_aluno2.get(aplicacao['tipoProva'])

            # área que o outro aluno não fez, ou sem horário de entrega
            if fim_aluno1 is None or fim_aluno2 is None:
                continue

            diferenca = datetime.fromisoformat(fim_aluno1) - datetime.fromisoformat(fim_aluno2)
            diferencas.append(abs(diferenca.total_seconds()))

        if len(diferencas) == 0:
            return None
        return round(sum(diferencas) / len(diferencas))
