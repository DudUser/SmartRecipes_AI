import { useState } from "react"
import axios from "axios"
import RecipeResult from "./RecipeResult"

export default function RecipeForm() {
  const [ingredients, setIngredients] = useState("")
  const [recipe, setRecipe] = useState("")

  const handleSubmit = async (e) => {
    e.preventDefault()

    const response = await axios.post("http://localhost:8000/recipes/generate", {
      ingredients: ingredients.split(",")
    })

    setRecipe(response.data.recipe)
  }

  return (
    <>
      <section className="home section" id="home">
        <div className="home__container bd-container bd-grid">
          <div>
            <h1 className="home__title">Crie receitas com IA</h1>
            <p className="home__description">
              Informe os ingredientes e gere uma receita automaticamente
            </p>

            <form onSubmit={handleSubmit} className="send__direction">
              <input
                className="send__input"
                placeholder="Ex: arroz, frango, alho"
                value={ingredients}
                onChange={(e) => setIngredients(e.target.value)}
              />
              <button className="button">Gerar</button>
            </form>
          </div>
        </div>
      </section>

      <RecipeResult recipe={recipe} />
    </>
  )
}
