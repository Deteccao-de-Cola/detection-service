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
        # De cada par da matriz, guarda só os campos dos gráficos.
        # antes: {'user': 12, 'compared_with': 15, 'hamming_distance': 9,
        #         'jaccard_index': 0.82, 'user_aplicacoes': [...], ...}
        # depois: {'hamming_distance': 9, 'jaccard_index': 0.82, 'diff_entrega_segundos': 360}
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
        # Mesma regra de EntregaJaccardService._avg_diff_segundos_par:
        # compara cada área com a mesma área do outro aluno e tira a média.
        # Exemplo: COD 10:00 x 10:02 (120 s) e MAT 15:30 x 15:20 (600 s) -> 360 s

        # antes: [{'tipoProva': 'COD', 'dataHoraFim': '2025-09-19T10:02:00'}, ...]
        # depois: {'COD': '2025-09-19T10:02:00', ...}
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
