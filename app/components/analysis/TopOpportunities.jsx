'use client'
import { Card } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { motion } from 'framer-motion'
import { Zap, ArrowUpRight } from 'lucide-react'
import { cn } from '@/lib/utils'

const effortColor = { Low: 'bg-emerald-500/10 text-emerald-500 border-emerald-500/20', Medium: 'bg-amber-500/10 text-amber-500 border-amber-500/20', High: 'bg-rose-500/10 text-rose-500 border-rose-500/20' }

export function TopOpportunities({ items = [] }) {
  return (
    <Card className="p-6">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="h-7 w-7 rounded-md bg-primary/10 text-primary grid place-items-center"><Zap className="h-4 w-4" /></div>
          <div>
            <h3 className="font-semibold tracking-tight">Top 5 opportunities</h3>
            <p className="text-xs text-muted-foreground mt-0.5">Ranked by expected lift and confidence</p>
          </div>
        </div>
      </div>
      <ol className="mt-5 divide-y divide-border">
        {items.map((o, i) => (
          <motion.li key={o.id} initial={{ opacity: 0, y: 4 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.04 }}
            className="py-3.5 flex items-center gap-4">
            <div className="font-mono text-xs text-muted-foreground w-6 tabular-nums">{(i + 1).toString().padStart(2, '0')}</div>
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium truncate">{o.title}</p>
              <p className="text-xs text-muted-foreground mt-0.5 tabular-nums">{o.confidence}% confidence</p>
            </div>
            <Badge variant="outline" className={cn('font-medium', effortColor[o.effort])}>{o.effort} effort</Badge>
            <div className="text-sm font-semibold text-emerald-500 inline-flex items-center gap-1 w-28 justify-end tabular-nums">
              <ArrowUpRight className="h-3.5 w-3.5" /> {o.impact}
            </div>
          </motion.li>
        ))}
      </ol>
    </Card>
  )
}
