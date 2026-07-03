'use client'
import { Card } from '@/components/ui/card'
import { CheckCircle2, AlertTriangle } from 'lucide-react'
import { motion } from 'framer-motion'

export function StrengthsWeaknesses({ strengths = [], weaknesses = [] }) {
  return (
    <div className="grid md:grid-cols-2 gap-4">
      <Card className="p-5">
        <div className="flex items-center gap-2 mb-4">
          <div className="h-7 w-7 rounded-md bg-emerald-500/10 text-emerald-500 grid place-items-center"><CheckCircle2 className="h-4 w-4" /></div>
          <h3 className="font-semibold tracking-tight">Strengths</h3>
        </div>
        <ul className="space-y-3">
          {strengths.map((s, i) => (
            <motion.li key={s.id} initial={{ opacity: 0, x: -6 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.05 }}
              className="flex items-start gap-3">
              <div className="mt-1 h-1.5 w-1.5 rounded-full bg-emerald-500 shrink-0" />
              <div className="min-w-0">
                <p className="text-sm font-medium">{s.title}</p>
                <p className="text-xs text-muted-foreground mt-0.5 leading-relaxed">{s.detail}</p>
              </div>
            </motion.li>
          ))}
        </ul>
      </Card>
      <Card className="p-5">
        <div className="flex items-center gap-2 mb-4">
          <div className="h-7 w-7 rounded-md bg-rose-500/10 text-rose-500 grid place-items-center"><AlertTriangle className="h-4 w-4" /></div>
          <h3 className="font-semibold tracking-tight">Weaknesses</h3>
        </div>
        <ul className="space-y-3">
          {weaknesses.map((w, i) => (
            <motion.li key={w.id} initial={{ opacity: 0, x: -6 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.05 }}
              className="flex items-start gap-3">
              <div className="mt-1 h-1.5 w-1.5 rounded-full bg-rose-500 shrink-0" />
              <div className="min-w-0">
                <p className="text-sm font-medium">{w.title}</p>
                <p className="text-xs text-muted-foreground mt-0.5 leading-relaxed">{w.detail}</p>
              </div>
            </motion.li>
          ))}
        </ul>
      </Card>
    </div>
  )
}
