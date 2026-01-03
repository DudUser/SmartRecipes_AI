from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def gerar_receita(ingredientes: list) -> str | None:
    """
    Retorna receita gerada pela OpenAI ou None se a IA estiver indisponível
    """

    if not client.api_key:
        print("OPENAI_API_KEY não configurada")
        return None

    prompt = f"""
Crie uma receita simples e bem explicada usando apenas os seguintes ingredientes:
{', '.join(ingredientes)}

Estruture a resposta com:
- Nome da receita
- Ingredientes
- Modo de preparo
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        # 🔒 Falha controlada (quota, rede, etc)
        print("IA indisponível:", e)
        return None
