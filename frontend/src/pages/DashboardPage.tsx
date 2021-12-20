import { useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts'
import { apiClient } from '../api/client'
import { useAuth } from '../context/AuthContext'

export const DashboardPage = () => {
  const { token } = useAuth()
  const [result, setResult] = useState<any>(null)

  const runPrediction = async () => {
    const { data } = await apiClient.post('/predictions', {
      lead_score: 78,
      engagement_level: 0.8,
      deal_size: 64000,
      touchpoints_last_30d: 12,
      response_time_hours: 5,
      meetings_booked: 4
    }, { headers: { Authorization: `Bearer ${token}` } })
    setResult(data)
  }

  const chartData = result ? Object.entries(result.shap_values).map(([k, v]) => ({ feature: k, impact: Number(v) })) : []

  return <div><h1>AI Revenue Intelligence Dashboard</h1><button onClick={runPrediction}>Run Prediction</button>{result && <><p>Close Probability: {result.close_probability.toFixed(2)}</p><p>Churn Risk: {result.churn_risk.toFixed(2)}</p><p>NBA: {result.next_best_action}</p><div style={{ width: '100%', height: 300 }}><ResponsiveContainer><BarChart data={chartData}><XAxis dataKey="feature" /><YAxis /><Tooltip /><Bar dataKey="impact" fill="#2563eb" /></BarChart></ResponsiveContainer></div></>}</div>
}
