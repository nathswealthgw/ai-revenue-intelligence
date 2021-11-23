import { Route, Routes, Navigate } from 'react-router-dom'
import { LoginPage } from './pages/LoginPage'
import { DashboardPage } from './pages/DashboardPage'
import { AuthProvider, useAuth } from './context/AuthContext'

const PrivateRoute = ({ children }: { children: JSX.Element }) => {
  const { token } = useAuth()
  return token ? children : <Navigate to="/login" replace />
}

const AppRoutes = () => (
  <Routes>
    <Route path="/login" element={<LoginPage />} />
    <Route path="/" element={<PrivateRoute><DashboardPage /></PrivateRoute>} />
  </Routes>
)

export const App = () => (
  <AuthProvider>
    <AppRoutes />
  </AuthProvider>
)
