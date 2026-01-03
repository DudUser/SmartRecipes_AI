export default function Header() {
  return (
    <header className="l-header">
      <nav className="nav bd-container">
        <a href="#" className="nav__logo">SmartRecipes AI</a>

        <div className="nav__menu">
          <ul className="nav__list">
            <li className="nav__item">
              <a href="#home" className="nav__link active-link">Início</a>
            </li>
            <li className="nav__item">
              <a href="#recipes" className="nav__link">Receitas</a>
            </li>
          </ul>
        </div>
      </nav>
    </header>
  )
}
