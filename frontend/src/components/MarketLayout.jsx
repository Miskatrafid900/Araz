import { useState } from 'react'
import { Link, NavLink, Outlet, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { useCart } from '../context/CartContext'

/* Public marketplace chrome: top nav with search, category link, auth state. */
export default function MarketLayout() {
  const { user, logout } = useAuth()
  const { count } = useCart()
  const navigate = useNavigate()
  const [q, setQ] = useState('')

  const onSearch = (e) => {
    e.preventDefault()
    navigate(`/products?search=${encodeURIComponent(q)}`)
  }

  const dashHref = { vendor: '/vendor', admin: '/admin', customer: null }[user?.role]

  return (
    <div className="min-h-screen bg-mist flex flex-col">
      <header className="sticky top-0 z-20 border-b border-line bg-paper/90 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center gap-4 px-4 py-3 sm:px-6">
          <Link to="/" className="text-xl font-extrabold tracking-tight text-ink">
            Araz
          </Link>
          <form onSubmit={onSearch} className="hidden flex-1 sm:block">
            <input
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder="Search products, stores…"
              className="w-full rounded-full border border-line bg-mist px-4 py-2 text-sm outline-none focus:border-teal"
            />
          </form>
          <nav className="flex items-center gap-3 text-sm">
            <NavLink to="/products" className="hidden text-ink hover:text-teal sm:block">
              Browse
            </NavLink>
            {dashHref && (
              <NavLink to={dashHref} className="font-medium text-teal">
                Dashboard
              </NavLink>
            )}
            {user?.role === 'customer' && (
              <NavLink to="/orders" className="hidden text-ink hover:text-teal sm:block">
                Orders
              </NavLink>
            )}
            {(!user || user.role === 'customer') && (
              <NavLink to="/cart" className="relative text-ink hover:text-teal" aria-label="Cart">
                Cart
                {count > 0 && (
                  <span className="absolute -right-3 -top-2 grid h-4 min-w-4 place-items-center rounded-full bg-teal px-1 text-[10px] font-semibold text-paper">
                    {count}
                  </span>
                )}
              </NavLink>
            )}
            {user ? (
              <button
                onClick={logout}
                className="rounded-full border border-ink px-4 py-1.5 text-ink transition hover:bg-ink hover:text-paper"
              >
                Log out
              </button>
            ) : (
              <>
                <Link to="/login" className="text-ink hover:text-teal">
                  Sign in
                </Link>
                <Link
                  to="/signup"
                  className="rounded-full bg-teal px-4 py-1.5 text-paper hover:opacity-90"
                >
                  Sign up
                </Link>
              </>
            )}
          </nav>
        </div>
      </header>

      <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6 sm:px-6">
        <Outlet />
      </main>

      <footer className="border-t border-line bg-paper">
        <div className="mx-auto max-w-6xl px-6 py-8 text-sm text-slate">
          <span className="font-bold text-ink">Araz</span> · Multi-vendor marketplace ·
          A university MVP.
        </div>
      </footer>
    </div>
  )
}
