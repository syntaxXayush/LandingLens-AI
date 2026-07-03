'use client'
import { Card } from '@/components/ui/card'
import { Activity, Check, Beaker, Sparkles, Settings, Download } from 'lucide-react'
import { motion } from 'framer-motion'

const iconMap = { check: Check, beaker: Beaker, sparkles: Sparkles, settings: Settings, download: Download }

export function ActivityTimeline({ items = [] }) {
  return (
    <Card className="p-6">
      <div className="flex items-center gap-2 mb-1"><Activity className="h-4 w-4 text-primary" /><h3 className="font-semibold tracking-tight">Recent activity</h3></div>
      <p className="text-xs text-muted-foreground mb-5">What’s happening across your workspace</p>
      <ol className="relative">
        <span className="absolute left-[15px] top-1.5 bottom-1.5 w-px bg-border" aria-hidden />
        {items.map((a, i) => {
          const Icon = iconMap[a.icon] || Sparkles
          return (
            <motion.li key={a.id} initial={{ opacity: 0, x: -4 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.05 }}
              className="relative pl-10 py-2.5">
              <span className="absolute left-0 top-2 h-8 w-8 rounded-full border border-border bg-card grid place-items-center">
                <Icon className="h-3.5 w-3.5 text-muted-foreground" />
              </span>
              <p className="text-sm"><span className="font-medium">{a.actor}</span> <span className="text-muted-foreground">{a.action}</span> <span className="font-medium">{a.target}</span></p>
              <p className="text-xs text-muted-foreground mt-0.5">{a.time}</p>
            </motion.li>
          )
        })}
      </ol>
    </Card>
  )
}
