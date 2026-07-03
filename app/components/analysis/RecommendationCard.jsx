'use client'
import { Card } from '@/components/ui/card'
import { Sparkles, TrendingUp } from 'lucide-react'
import { motion } from 'framer-motion'

export function RecommendationCard({ item, index = 0 }) {
  return (
    <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: index * 0.05, duration: 0.4 }}>
      <Card className="p-5 h-full flex flex-col">
        <div className="flex items-center gap-2 text-[11px] uppercase tracking-wider text-muted-foreground font-medium">
          <Sparkles className="h-3 w-3 text-primary" /> Recommendation
        </div>
        <h4 className="mt-2 font-semibold tracking-tight">{item.problem}</h4>
        <p className="text-sm text-muted-foreground mt-1.5 leading-relaxed">{item.why}</p>
        <div className="mt-4 rounded-lg border border-border bg-muted/30 p-3">
          <p className="text-[11px] uppercase tracking-wider text-muted-foreground font-medium mb-1">Suggested fix</p>
          <p className="text-sm leading-relaxed">{item.fix}</p>
        </div>
        <div className="mt-4 flex items-center justify-between border-t border-border pt-3 text-xs">
          <span className="inline-flex items-center gap-1.5 text-emerald-500 font-medium"><TrendingUp className="h-3.5 w-3.5" />{item.expectedLift}</span>
          <span className="text-muted-foreground">{item.confidence}% confidence</span>
        </div>
      </Card>
    </motion.div>
  )
}
