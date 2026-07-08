'use client'
import { Card } from '@/components/ui/card'
import { ArrowRight, TrendingUp } from 'lucide-react'
import { motion } from 'framer-motion'

export function BeforeAfterCards({ items = [] }) {
  if (items.length === 0) return null
  return (
    <Card className="p-6">
      <div className="flex items-center justify-between mb-5">
        <div>
          <h3 className="font-semibold tracking-tight">Before → After</h3>
          <p className="text-xs text-muted-foreground mt-0.5">Side-by-side comparison of recommended changes</p>
        </div>
      </div>
      <div className="space-y-3">
        {items.map((b, i) => (
          <motion.div key={b.id} initial={{ opacity: 0, y: 4 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}
            className="rounded-lg border border-border bg-muted/20 overflow-hidden">
            <div className="px-4 py-2.5 border-b border-border flex items-center justify-between">
              <span className="text-xs uppercase tracking-wider text-muted-foreground font-medium">{b.label}</span>
              <span className="text-xs font-medium text-emerald-500 inline-flex items-center gap-1"><TrendingUp className="h-3 w-3" /> {b.lift}</span>
            </div>
            <div className="grid sm:grid-cols-[1fr_auto_1fr] items-center">
              <div className="p-4">
                <p className="text-[10px] uppercase tracking-wider text-muted-foreground mb-1.5 font-medium">Before</p>
                <p className="text-sm font-mono text-muted-foreground line-through decoration-rose-500/40">{b.before}</p>
              </div>
              <div className="hidden sm:flex h-full items-center justify-center px-2">
                <div className="h-6 w-6 rounded-full border border-border bg-card grid place-items-center"><ArrowRight className="h-3 w-3 text-primary" /></div>
              </div>
              <div className="p-4 border-t sm:border-t-0 sm:border-l border-border bg-emerald-500/5">
                <p className="text-[10px] uppercase tracking-wider text-muted-foreground mb-1.5 font-medium">After</p>
                <p className="text-sm font-mono text-foreground">{b.after}</p>
              </div>
            </div>
          </motion.div>
        ))}
      </div>
    </Card>
  )
}
