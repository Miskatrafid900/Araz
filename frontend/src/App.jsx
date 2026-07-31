import { Route, Routes } from 'react-router-dom'
import ProtectedRoute from './components/ProtectedRoute'
import MarketLayout from './components/MarketLayout'
import Login from './pages/Login'
import Signup from './pages/Signup'
import VendorSignup from './pages/VendorSignup'
import Home from './pages/Home'
import Products from './pages/Products'
import ProductDetail from './pages/ProductDetail'
import Placeholder from './pages/Placeholder'
import VendorProducts from './pages/vendor/VendorProducts'
import VendorSettings from './pages/vendor/VendorSettings'
import AdminVendors from './pages/admin/AdminVendors'
import AdminUsers from './pages/admin/AdminUsers'

export default function App() {
  return (
    <Routes>
      {/* Auth (no chrome) */}
      <Route path="/login" element={<Login />} />
      <Route path="/signup" element={<Signup />} />
      <Route path="/sell" element={<VendorSignup />} />

      {/* Public marketplace */}
      <Route element={<MarketLayout />}>
        <Route path="/" element={<Home />} />
        <Route path="/products" element={<Products />} />
        <Route path="/products/:slug" element={<ProductDetail />} />
        <Route
          path="/store/:id"
          element={<Placeholder title="Seller storefront" note="The full storefront with reviews arrives in Phase 3." />}
        />
      </Route>

      {/* Vendor */}
      <Route element={<ProtectedRoute roles={['vendor']} />}>
        <Route path="/vendor" element={<VendorProducts />} />
        <Route path="/vendor/settings" element={<VendorSettings />} />
      </Route>

      {/* Admin */}
      <Route element={<ProtectedRoute roles={['admin']} />}>
        <Route path="/admin" element={<AdminVendors />} />
        <Route path="/admin/users" element={<AdminUsers />} />
      </Route>

      <Route path="*" element={<Placeholder title="Page not found" note="This route doesn't exist." />} />
    </Routes>
  )
}
