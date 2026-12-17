from src.controllers.home_controller import home
from src.controllers.respostas_controller import respostas
from src.controllers.jaccard_controller import jaccard
# Damerau-Levenshtein desativado
# from src.controllers.damerau_levenshtein_controller import damerau_levenshtein
from src.controllers.comparison_controller import comparison
from src.controllers.importacao_controller import importacao
from src.controllers.entrega_jaccard_controller import entrega_jaccard
from src.controllers.analise_geral_controller import analise_geral

blueprints = [
    (home, "/api/"),
    (respostas, "/api/respostas"),
    (jaccard, "/api/jaccard"),
    # (damerau_levenshtein, "/api/damerau_levenshtein"),
    (comparison, "/api/comparison"),
    (importacao, "/api/importacao"),
    (entrega_jaccard, "/api/entrega-jaccard"),
    (analise_geral, "/api/analise-geral"),
]
