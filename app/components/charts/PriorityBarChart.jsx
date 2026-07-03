'use client'
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, XAxis, YAxis, Cell } from 'recharts'

export function PriorityBarChart({ evidence = [], height = 220 }) {
  const counts = { High: 0, Medium: 0, Low: 0 }
  evidence.forEach(e => { counts[e.priority === 'high' ? 'High' : e.priority === 'medium' ? 'Medium' : 'Low']++ })
  const data = [
    { name: 'High', value: counts.High, fill: 'hsl(var(--destructive))' },
    { name: 'Medium', value: counts.Medium, fill: 'hsl(var(--warning))' },
    { name: 'Low', value: counts.Low, fill: 'hsl(var(--success))' },
  ]
  return (
    <ResponsiveContainer width="100%" height={height}>
      <BarChart data={data} margin={{ top: 8, right: 8, bottom: 4, left: -16 }}>
        <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" vertical={false} />
        <XAxis dataKey="name" tick={{ fontSize: 12, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} tickLine={false} />
        <YAxis tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} tickLine={false} allowDecimals={false} />
        <Bar dataKey="value" radius={[6, 6, 0, 0]}>
          {data.map((d, i) => <Cell key={i} fill={d.fill} />)}
        </Bar>
      </BarChart>
    </ResponsiveContainer>
  )
}
