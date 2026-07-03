'use client'
import { Card } from '@/components/ui/card'
import { Area, AreaChart, ResponsiveContainer, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts'
import { TrendingUp } from 'lucide-react'

function TipBox({ active, payload, label }) {
  if (!active || !payload?.length) return null
  return (
    <div className="rounded-md border border-border bg-popover px-3 py-2 text-xs shadow-md">
      <p className="text-muted-foreground mb-1">{label}</p>
      <p className="font-mono">Analyses <span className="text-foreground">{payload[0]?.value}</span></p>
      <p className="font-mono">Avg score <span className="text-foreground">{payload[1]?.value}</span></p>
    </div>
  )
}

export function TrendChart({ data = [], height = 260 }) {
  return (
    <Card className="p-6">
      <div className="flex items-center justify-between mb-1">
        <div className="flex items-center gap-2">
          <TrendingUp className="h-4 w-4 text-primary" />
          <h3 className="font-semibold tracking-tight">Analysis trends</h3>
        </div>
        <span className="text-[11px] text-muted-foreground font-mono">last 14 days</span>
      </div>
      <p className="text-xs text-muted-foreground mb-4">Volume vs. average match score</p>
      <ResponsiveContainer width="100%" height={height}>
        <AreaChart data={data} margin={{ top: 6, right: 6, bottom: 0, left: -20 }}>
          <defs>
            <linearGradient id="gradA" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="hsl(var(--primary))" stopOpacity={0.35} />
              <stop offset="100%" stopColor="hsl(var(--primary))" stopOpacity={0} />
            </linearGradient>
            <linearGradient id="gradB" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="hsl(var(--chart-2))" stopOpacity={0.25} />
              <stop offset="100%" stopColor="hsl(var(--chart-2))" stopOpacity={0} />
            </linearGradient>
          </defs>
          <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" vertical={false} />
          <XAxis dataKey="day" tick={{ fontSize: 10, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} tickLine={false} interval={1} />
          <YAxis tick={{ fontSize: 10, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} tickLine={false} />
          <Tooltip content={<TipBox />} cursor={{ stroke: 'hsl(var(--border))' }} />
          <Area type="monotone" dataKey="analyses" stroke="hsl(var(--primary))" strokeWidth={2} fill="url(#gradA)" />
          <Area type="monotone" dataKey="score" stroke="hsl(var(--chart-2))" strokeWidth={2} fill="url(#gradB)" />
        </AreaChart>
      </ResponsiveContainer>
    </Card>
  )
}
