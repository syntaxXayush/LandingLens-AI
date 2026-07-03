'use client'
import { Card } from '@/components/ui/card'
import { Progress } from '@/components/ui/progress'
import { motion } from 'framer-motion'

export function SectionCard({ item, index = 0 }) {
  const color = item.score >= 80 ? 'text-emerald-500' : item.score >= 60 ? 'text-primary' : item.score >= 40 ? 'text-amber-500' : 'text-rose-500'
  return (
    <motion.div initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: index * 0.03, duration: 0.35 }}>
      <Card className="p-4">
        <div className="flex items-start justify-between gap-3">
          <h4 className="font-medium text-sm">{item.name}</h4>
          <span className={`text-sm font-semibold tabular-nums ${color}`}>{item.score}</span>
        </div>
        <p className="text-xs text-muted-foreground mt-1.5 leading-relaxed line-clamp-2">{item.summary}</p>
        <Progress value={item.score} className="h-1 mt-3" />
      </Card>
    </motion.div>
  )
}
