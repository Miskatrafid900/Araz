import { Route, Routes } from 'react-router-dom'
import ProtectedRoute from './components/ProtectedRoute'
import Login from './pages/Login'
import Signup from './pages/Signup'
import VendorSignup from './pages/VendorSignup'
import Placeholder from './pages/Placeholder'

export default function App() {
  return (
    <Routes>
      {/* Public */}
      <Route path="/login" element={<Login />} />
      <Route path="/signup" element={<Signup />} />
      <Route path="/sell" element={<VendorSignup />} />

      {/* Customer marketplace (public browse comes in Phase 2) */}
      <Route
        path="/"
        element={<Placeholder title="Marketplace home" note="Customer storefront lands here. Browsing, cart and checkout arrive in later phases." />}
      />

      {/* Vendor */}
      <Route element={<ProtectedRoute roles={['vendor']} />}>
        <Route
          path="/vendor"
          element={<Placeholder title="Vendor dashboard" note="Product and order management arrive in Phase 2 and Phase 4." />}
        />
      </Route>

      {/* Admin */}
      <Route element={<ProtectedRoute roles={['admin']} />}>
        <Route
          path="/admin"
          element={<Placeholder title="Admin console" note="Vendor verification, bans, and the global dashboard arrive in Phase 2 and Phase 5." />}
        />
      </Route>

      <Route path="*" element={<Placeholder title="Page not found" note="This route doesn't exist yet." />} />
    </Routes>
  )
}
