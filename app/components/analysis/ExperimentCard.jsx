'use client'
import { Card } from '@/components/ui/card'
import { Beaker } from 'lucide-react'
import { motion } from 'framer-motion'

export function ExperimentCard({ item, index = 0 }) {
  return (
    <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: index * 0.05, duration: 0.4 }}>
      <Card className="p-5 h-full flex flex-col">
        <div className="flex items-center gap-2 text-[11px] uppercase tracking-wider text-muted-foreground font-medium">
          <Beaker className="h-3 w-3 text-primary" /> Experiment
        </div>
        <h4 className="mt-2 font-semibold tracking-tight leading-snug">{item.hypothesis}</h4>
        <p className="text-sm text-muted-foreground mt-1.5 leading-relaxed">{item.variation}</p>
        <div className="mt-auto pt-4 grid grid-cols-2 gap-3 text-xs">
          <div className="rounded-md border border-border bg-muted/30 p-2.5">
            <p className="text-[10px] uppercase tracking-wider text-muted-foreground">Metric</p>
            <p className="font-medium mt-0.5">{item.metric}</p>
          </div>
          <div className="rounded-md border border-border bg-emerald-500/5 p-2.5">
            <p className="text-[10px] uppercase tracking-wider text-muted-foreground">Expected lift</p>
            <p className="font-medium mt-0.5 text-emerald-500">{item.expectedLift}</p>
          </div>
        </div>
      </Card>
    </motion.div>
  )
}
