'use client'
import { Card } from '@/components/ui/card'
import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, ResponsiveContainer, ZAxis, Cell, ReferenceLine, Tooltip } from 'recharts'
import { Grid2X2 } from 'lucide-react'

const color = { high: 'hsl(var(--destructive))', medium: 'hsl(var(--warning))', low: 'hsl(var(--success))' }

function TooltipBox({ active, payload }) {
  if (!active || !payload?.length) return null
  const d = payload[0].payload
  return (
    <div className="rounded-md border border-border bg-popover px-3 py-2 text-xs shadow-md">
      <p className="font-medium mb-1">{d.label}</p>
      <p className="text-muted-foreground">Effort <span className="font-mono text-foreground">{d.effort}</span> · Impact <span className="font-mono text-foreground">{d.impact}</span></p>
    </div>
  )
}

export function PriorityMatrix({ data = [], height = 320 }) {
  return (
    <Card className="p-6">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="h-7 w-7 rounded-md bg-muted grid place-items-center"><Grid2X2 className="h-4 w-4 text-muted-foreground" /></div>
          <div>
            <h3 className="font-semibold tracking-tight">Priority matrix</h3>
            <p className="text-xs text-muted-foreground mt-0.5">Impact vs. effort — top-left wins first</p>
          </div>
        </div>
        <div className="flex items-center gap-3 text-[11px] text-muted-foreground">
          <span className="inline-flex items-center gap-1.5"><span className="h-2 w-2 rounded-full bg-rose-500" /> High</span>
          <span className="inline-flex items-center gap-1.5"><span className="h-2 w-2 rounded-full bg-amber-500" /> Medium</span>
          <span className="inline-flex items-center gap-1.5"><span className="h-2 w-2 rounded-full bg-emerald-500" /> Low</span>
        </div>
      </div>
      <div className="mt-4 relative" style={{ height }}>
        <div className="absolute inset-0 grid grid-cols-2 grid-rows-2 pointer-events-none">
          <div className="border-r border-b border-dashed border-border/60 grid place-items-center"><span className="text-[10px] uppercase tracking-wider text-muted-foreground/70 font-mono">Quick wins</span></div>
          <div className="border-b border-dashed border-border/60 grid place-items-center"><span className="text-[10px] uppercase tracking-wider text-muted-foreground/70 font-mono">Big bets</span></div>
          <div className="border-r border-dashed border-border/60 grid place-items-center"><span className="text-[10px] uppercase tracking-wider text-muted-foreground/70 font-mono">Skip</span></div>
          <div className="grid place-items-center"><span className="text-[10px] uppercase tracking-wider text-muted-foreground/70 font-mono">Long haul</span></div>
        </div>
        <ResponsiveContainer width="100%" height="100%">
          <ScatterChart margin={{ top: 8, right: 24, bottom: 24, left: 12 }}>
            <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="2 4" />
            <XAxis type="number" dataKey="effort" domain={[0, 100]} name="Effort" tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} tickLine={false}
              label={{ value: 'Effort →', position: 'insideBottomRight', offset: -6, fill: 'hsl(var(--muted-foreground))', fontSize: 11 }} />
            <YAxis type="number" dataKey="impact" domain={[0, 100]} name="Impact" tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }} axisLine={false} tickLine={false}
              label={{ value: 'Impact →', angle: -90, position: 'insideTopLeft', offset: 12, fill: 'hsl(var(--muted-foreground))', fontSize: 11 }} />
            <ZAxis range={[120, 240]} />
            <ReferenceLine x={50} stroke="hsl(var(--border))" strokeDasharray="4 4" />
            <ReferenceLine y={50} stroke="hsl(var(--border))" strokeDasharray="4 4" />
            <Tooltip content={<TooltipBox />} cursor={{ stroke: 'hsl(var(--primary))', strokeOpacity: 0.2 }} />
            <Scatter data={data}>
              {data.map((d, i) => <Cell key={i} fill={color[d.type]} stroke={color[d.type]} fillOpacity={0.7} />)}
            </Scatter>
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    </Card>
  )
}
