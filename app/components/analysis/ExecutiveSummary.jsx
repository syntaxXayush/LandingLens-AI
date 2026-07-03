'use client'
import { Card } from '@/components/ui/card'
import { Sparkles, ChevronRight } from 'lucide-react'
import { motion } from 'framer-motion'
import { CopyButton } from '@/components/ui/copy-button'

export function ExecutiveSummary({ summary, overall }) {
  return (
    <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5 }}>
      <Card className="p-6 border-primary/20 bg-gradient-to-br from-primary/5 via-card to-card relative overflow-hidden">
        <div className="absolute -top-12 -right-12 h-48 w-48 bg-primary/10 blur-3xl rounded-full pointer-events-none" />
        <div className="flex items-start justify-between gap-4 relative">
          <div className="flex items-center gap-2">
            <div className="h-8 w-8 rounded-lg bg-primary/15 text-primary grid place-items-center">
              <Sparkles className="h-4 w-4" />
            </div>
            <div>
              <p className="text-[11px] uppercase tracking-wider text-primary font-medium">Executive summary</p>
              <h3 className="font-semibold tracking-tight">AI-generated overview</h3>
            </div>
          </div>
          <CopyButton value={summary} label="Copy summary" />
        </div>
        <p className="mt-5 text-[15px] leading-relaxed text-foreground/90 max-w-3xl">{summary}</p>
        <div className="mt-5 inline-flex items-center gap-2 text-xs text-muted-foreground">
          <span className="font-mono">{overall}/100</span>
          <ChevronRight className="h-3 w-3" /> <span>composite ad↔LP consistency score</span>
        </div>
      </Card>
    </motion.div>
  )
}
