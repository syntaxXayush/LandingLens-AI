'use client'
import { Card } from '@/components/ui/card'
import { ArrowUpRight, ArrowDownRight } from 'lucide-react'
import { cn } from '@/lib/utils'
import { motion } from 'framer-motion'

export function StatCard({ label, value, delta, suffix = '', icon: Icon, index = 0 }) {
  const positive = delta >= 0
  return (
    <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: index * 0.06, duration: 0.4, ease: 'easeOut' }}>
      <Card className="p-5 border-border/60 hover:border-border transition-colors">
        <div className="flex items-center justify-between">
          <p className="text-sm text-muted-foreground font-medium">{label}</p>
          {Icon && <div className="h-8 w-8 rounded-lg bg-muted grid place-items-center"><Icon className="h-4 w-4 text-muted-foreground" /></div>}
        </div>
        <div className="mt-3 flex items-baseline gap-2">
          <span className="text-3xl font-semibold tracking-tight tabular-nums">{value}{suffix}</span>
        </div>
        {typeof delta === 'number' && (
          <div className={cn('mt-2 inline-flex items-center gap-1 text-xs font-medium', positive ? 'text-emerald-500' : 'text-rose-500')}>
            {positive ? <ArrowUpRight className="h-3.5 w-3.5" /> : <ArrowDownRight className="h-3.5 w-3.5" />}
            {positive ? '+' : ''}{delta}{suffix} <span className="text-muted-foreground font-normal">vs last week</span>
          </div>
        )}
      </Card>
    </motion.div>
  )
}
