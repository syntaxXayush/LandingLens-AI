'use client'
import { Card } from '@/components/ui/card'
import { SCORE_AXES } from '@/lib/scores'
import { motion } from 'framer-motion'

export function ConversionScorecard({ scores }) {
  return (
    <Card className="p-6">
      <div className="flex items-center justify-between mb-1">
        <h3 className="font-semibold tracking-tight">Conversion scorecard</h3>
        <span className="text-[10px] uppercase tracking-wider text-muted-foreground font-mono">8 axes · 0–100</span>
      </div>
      <p className="text-xs text-muted-foreground mb-5">Quantified evaluation of every consistency dimension</p>
      <div className="grid sm:grid-cols-2 gap-x-6 gap-y-4">
        {SCORE_AXES.map(({ key, label }, idx) => {
          const v = scores[key]
          const color = v >= 80 ? 'bg-emerald-500' : v >= 60 ? 'bg-primary' : v >= 40 ? 'bg-amber-500' : 'bg-rose-500'
          const text = v >= 80 ? 'text-emerald-500' : v >= 60 ? 'text-primary' : v >= 40 ? 'text-amber-500' : 'text-rose-500'
          return (
            <div key={key}>
              <div className="flex items-baseline justify-between">
                <p className="text-sm text-muted-foreground">{label}</p>
                <span className={`text-sm font-semibold tabular-nums ${text}`}>{v}</span>
              </div>
              <div className="mt-1.5 h-1.5 rounded-full bg-muted overflow-hidden">
                <motion.div initial={{ width: 0 }} animate={{ width: `${v}%` }} transition={{ duration: 0.9, ease: 'easeOut', delay: idx * 0.04 }} className={`h-full ${color}`} />
              </div>
            </div>
          )
        })}
      </div>
    </Card>
  )
}
