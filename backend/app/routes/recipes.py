from fastapi import APIRouter
from app.schemas.recipe_schema import RecipeRequest
from app.services.ai_service import gerar_receita

router = APIRouter(prefix="/recipes", tags=["Recipes"])

@router.post("/generate")
def generate_recipe(data: RecipeRequest):
    receita = gerar_receita(data.ingredients)

    if receita:
        return {
            "recipe": receita,
            "source": "openai"
        }

    # fallback automático
    receita_mock = f"""
🍽️ Receita Simulada (IA indisponível)

Ingredientes:
{', '.join(data.ingredients)}

Modo de preparo:
1. Misture todos os ingredientes
2. Leve ao fogo médio por 20 minutos
3. Ajuste temperos a gosto
4. Sirva quente
    """

    return {
        "recipe": receita_mock,
        "source": "mock",
        "warning": "IA indisponível no momento"
    }