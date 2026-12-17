from flask_smorest import Blueprint
from src.services.analise_geral_service import AnaliseGeralService
from src.schemas import AnaliseGeralResponseSchema

analise_geral = Blueprint(
    "analise_geral", __name__,
    description="Pares (Hamming e Jaccard) de todas as provas já analisadas, para os gráficos agregados da dashboard"
)


@analise_geral.route('/', methods=['GET'])
@analise_geral.response(200, AnaliseGeralResponseSchema)
def obter_analise_geral():
    analises = AnaliseGeralService.buscar_analises()
    pares = AnaliseGeralService.filtrar_pares(analises)

    return {
        'provas_analisadas': len(analises),
        'total_pares': len(pares),
        'pares': pares,
    }
