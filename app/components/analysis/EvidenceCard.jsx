'use client'
import { useState } from 'react'
import { Card } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { ChevronDown, AlertCircle, TrendingUp, Lightbulb, ShieldCheck, ScanSearch, HelpCircle } from 'lucide-react'
import { PRIORITY } from '@/constants'
import { motion, AnimatePresence } from 'framer-motion'
import { cn } from '@/lib/utils'
import { Tooltip, TooltipContent, TooltipTrigger, TooltipProvider } from '@/components/ui/tooltip'
import { CopyButton } from '@/components/ui/copy-button'

const toneStyles = {
  destructive: 'bg-rose-500/10 text-rose-500 border-rose-500/20',
  warning: 'bg-amber-500/10 text-amber-600 dark:text-amber-500 border-amber-500/20',
  success: 'bg-emerald-500/10 text-emerald-600 dark:text-emerald-500 border-emerald-500/20',
}

export function EvidenceCard({ item, index = 0, defaultOpen = false }) {
  const [open, setOpen] = useState(defaultOpen)
  const p = PRIORITY[item.priority]
  return (
    <motion.div initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: index * 0.04, duration: 0.4 }}>
      <Card className="p-0 overflow-hidden hover:border-foreground/20 transition-colors">
        <button type="button" onClick={() => setOpen(o => !o)} className="w-full text-left p-5 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background">
          <div className="flex items-start justify-between gap-4">
            <div className="flex items-start gap-3 min-w-0">
              <div className="h-9 w-9 rounded-lg bg-muted grid place-items-center shrink-0"><AlertCircle className="h-4 w-4 text-muted-foreground" /></div>
              <div className="min-w-0">
                <h3 className="font-semibold tracking-tight text-[15px] leading-snug">{item.title}</h3>
                <p className="text-sm text-muted-foreground mt-1.5 leading-relaxed line-clamp-2">{item.problem}</p>
              </div>
            </div>
            <div className="flex items-center gap-2 shrink-0">
              <Badge variant="outline" className={cn('font-medium', toneStyles[p.tone])}>
                <span className={cn('mr-1.5 h-1.5 w-1.5 rounded-full', p.dot)} />{p.label}
              </Badge>
              <motion.div animate={{ rotate: open ? 180 : 0 }} transition={{ duration: 0.2 }} className="text-muted-foreground">
                <ChevronDown className="h-4 w-4" />
              </motion.div>
            </div>
          </div>
        </button>

        <AnimatePresence initial={false}>
          {open && (
            <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={{ duration: 0.25, ease: 'easeOut' }}>
              <div className="px-5 pb-5">
                <div className="grid sm:grid-cols-3 gap-3">
                  <Block icon={ScanSearch} title="Evidence" body={item.evidence} />
                  <Block icon={TrendingUp} title="Impact" body={item.impact} />
                  <Block icon={Lightbulb} title="Recommendation" body={item.recommendation} />
                </div>
                <div className="mt-4 flex items-center justify-between border-t border-border pt-4 flex-wrap gap-3">
                  <TooltipProvider delayDuration={150}>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <div className="inline-flex items-center gap-2 text-xs text-muted-foreground cursor-help">
                          <ShieldCheck className="h-3.5 w-3.5" /> Confidence
                          <span className="font-mono font-medium text-foreground">{item.confidence}%</span>
                          <HelpCircle className="h-3 w-3 opacity-60" />
                        </div>
                      </TooltipTrigger>
                      <TooltipContent className="max-w-xs text-xs leading-relaxed">{item.confidenceNote}</TooltipContent>
                    </Tooltip>
                  </TooltipProvider>
                  <div className="flex items-center gap-3">
                    <div className="h-1.5 w-32 rounded-full bg-muted overflow-hidden">
                      <div className="h-full bg-primary" style={{ width: `${item.confidence}%` }} />
                    </div>
                    <CopyButton value={`${item.title}\n\nRecommendation: ${item.recommendation}`} label="Copy finding" />
                  </div>
                </div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </Card>
    </motion.div>
  )
}

function Block({ icon: Icon, title, body }) {
  return (
    <div className="rounded-lg border border-border bg-muted/30 p-3.5">
      <div className="flex items-center gap-1.5 text-[11px] uppercase tracking-wider text-muted-foreground font-medium mb-1.5">
        <Icon className="h-3 w-3" /> {title}
      </div>
      <p className="text-[13px] leading-relaxed">{body}</p>
    </div>
  )
}
