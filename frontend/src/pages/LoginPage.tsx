import { FormEvent, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { apiClient } from '../api/client'
import { useAuth } from '../context/AuthContext'

export const LoginPage = () => {
  const [email, setEmail] = useState('admin@revenue.ai')
  const [password, setPassword] = useState('Admin123!')
  const [error, setError] = useState('')
  const { setToken } = useAuth()
  const navigate = useNavigate()

  const submit = async (e: FormEvent) => {
    e.preventDefault()
    try {
      const { data } = await apiClient.post('/auth/login', { email, password })
      setToken(data.access_token)
      navigate('/')
    } catch {
      setError('Login failed')
    }
  }

  return <form onSubmit={submit}><h2>Revenue AI Login</h2><input value={email} onChange={e=>setEmail(e.target.value)} /><input type="password" value={password} onChange={e=>setPassword(e.target.value)} /><button>Sign in</button>{error}</form>
}
