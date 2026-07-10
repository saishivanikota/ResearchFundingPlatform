import { NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const links = [
  { to: '/dashboard', label: 'Dashboard' },
  { to: '/profile', label: 'Profile' },
  { to: '/publications', label: 'Publications' },
  { to: '/patents', label: 'Patents' },
]

export default function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  function handleLogout() {
    logout()
    navigate('/login')
  }

  return (
    <nav className="bg-white border-b border-slate-200 px-6 py-3 flex items-center justify-between">
      <div className="flex items-center gap-8">
        <span className="font-semibold text-slate-800">Innovation Intelligence Platform</span>
        <div className="flex gap-4">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              className={({ isActive }) =>
                `text-sm font-medium ${isActive ? 'text-blue-600' : 'text-slate-500 hover:text-slate-800'}`
              }
            >
              {link.label}
            </NavLink>
          ))}
        </div>
      </div>
      <div className="flex items-center gap-4">
        {user && (
          <span className="text-sm text-slate-500">
            {user.full_name} <span className="text-slate-400">({user.role})</span>
          </span>
        )}
        <button
          onClick={handleLogout}
          className="text-sm font-medium text-slate-500 hover:text-red-600"
        >
          Logout
        </button>
      </div>
    </nav>
  )
}
