export default function RecipeResult({ recipe }) {
  if (!recipe) return null

  return (
    <section className="section bd-container">
      <h2 className="section-title-center">🍽️ Receita Gerada</h2>

      <div className="decoration__container bd-grid">
        <div className="decoration__data">
          <h3 className="decoration__title">Resultado</h3>

          <pre
            style={{
              whiteSpace: "pre-wrap",
              textAlign: "left",
              fontFamily: "inherit",
              color: "var(--text-color)"
            }}
          >
            {recipe}
          </pre>
        </div>
      </div>
    </section>
  )
}
