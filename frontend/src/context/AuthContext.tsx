import { createContext, useContext, useMemo, useState } from 'react'

type AuthCtx = { token: string | null; setToken: (t: string | null) => void }
const AuthContext = createContext<AuthCtx>({ token: null, setToken: () => undefined })

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
  const [token, setToken] = useState<string | null>(localStorage.getItem('token'))
  const value = useMemo(
    () => ({
      token,
      setToken: (t: string | null) => {
        setToken(t)
        if (t) localStorage.setItem('token', t)
        else localStorage.removeItem('token')
      }
    }),
    [token]
  )
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => useContext(AuthContext)
