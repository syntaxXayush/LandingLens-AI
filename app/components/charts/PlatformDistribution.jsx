'use client'
import { Card } from '@/components/ui/card'
import { PieChart, Pie, Cell, ResponsiveContainer } from 'recharts'
import { Layers } from 'lucide-react'

export function PlatformDistribution({ data = [], height = 200 }) {
  const total = data.reduce((a, b) => a + b.value, 0)
  return (
    <Card className="p-6">
      <div className="flex items-center gap-2 mb-1"><Layers className="h-4 w-4 text-primary" /><h3 className="font-semibold tracking-tight">Platform mix</h3></div>
      <p className="text-xs text-muted-foreground mb-3">Analyses by ad platform</p>
      <div className="grid grid-cols-[1fr_1.2fr] gap-4 items-center">
        <div className="relative" style={{ height }}>
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie data={data} dataKey="value" innerRadius={50} outerRadius={75} paddingAngle={3} stroke="hsl(var(--background))" strokeWidth={2}>
                {data.map((d, i) => <Cell key={i} fill={d.fill} />)}
              </Pie>
            </PieChart>
          </ResponsiveContainer>
          <div className="absolute inset-0 grid place-items-center pointer-events-none">
            <div className="text-center">
              <div className="text-xl font-semibold tabular-nums">{total}</div>
              <div className="text-[10px] uppercase tracking-wider text-muted-foreground">Total</div>
            </div>
          </div>
        </div>
        <ul className="space-y-2">
          {data.map(d => (
            <li key={d.name} className="flex items-center justify-between gap-2 text-sm">
              <span className="inline-flex items-center gap-2 min-w-0">
                <span className="h-2 w-2 rounded-full shrink-0" style={{ background: d.fill }} />
                <span className="truncate text-muted-foreground">{d.name}</span>
              </span>
              <span className="font-semibold tabular-nums">{d.value}</span>
            </li>
          ))}
        </ul>
      </div>
    </Card>
  )
}
