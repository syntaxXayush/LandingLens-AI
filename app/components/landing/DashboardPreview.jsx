'use client'
import { motion } from 'framer-motion'
import { Card } from '@/components/ui/card'
import { Sparkles, Target, AlertCircle, TrendingUp } from 'lucide-react'

export function DashboardPreview() {
  return (
    <motion.div initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.8, ease: [0.22, 1, 0.36, 1], delay: 0.2 }}
      className="relative mx-auto max-w-5xl">
      <div className="absolute -inset-8 bg-gradient-to-tr from-primary/15 via-blue-500/10 to-purple-500/10 blur-3xl rounded-[2rem] -z-10" />
      <Card className="overflow-hidden border-border/80 shadow-2xl shadow-black/20">
        <div className="h-9 border-b border-border bg-muted/40 flex items-center px-4 gap-2">
          <div className="flex gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-rose-500/70" />
            <span className="h-2.5 w-2.5 rounded-full bg-amber-500/70" />
            <span className="h-2.5 w-2.5 rounded-full bg-emerald-500/70" />
          </div>
          <div className="flex-1 grid place-items-center">
            <div className="h-5 w-72 rounded-md bg-muted text-[10px] text-muted-foreground grid place-items-center font-mono">app.landinglens.ai/analysis/an_8f3a92</div>
          </div>
        </div>
        <div className="grid grid-cols-12 gap-0">
          <div className="col-span-3 border-r border-border bg-sidebar/60 p-4 space-y-1.5">
            <div className="flex items-center gap-2 mb-3">
              <div className="h-6 w-6 rounded-md bg-primary/20" />
              <div className="h-3 w-20 rounded bg-muted" />
            </div>
            {['Dashboard', 'New Analysis', 'History', 'Settings'].map((l, i) => (
              <div key={l} className={`flex items-center gap-2 p-1.5 rounded-md ${i === 1 ? 'bg-accent' : ''}`}>
                <div className="h-3.5 w-3.5 rounded bg-muted" />
                <div className="h-2.5 w-20 rounded bg-muted" />
              </div>
            ))}
          </div>
          <div className="col-span-9 p-5 space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <div className="h-4 w-48 rounded bg-muted mb-2" />
                <div className="h-2.5 w-32 rounded bg-muted/70" />
              </div>
              <div className="flex gap-2">
                <div className="h-7 w-20 rounded-md bg-muted" />
                <div className="h-7 w-24 rounded-md bg-primary/80" />
              </div>
            </div>
            <div className="grid grid-cols-3 gap-3">
              {[{i: Target, v: 72, l: 'Match'}, {i: AlertCircle, v: 5, l: 'Issues'}, {i: TrendingUp, v: 22, l: 'Lift %'}].map(({ i: Ic, v, l }, idx) => (
                <motion.div key={l} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.5 + idx * 0.1 }}
                  className="rounded-lg border border-border bg-card p-3">
                  <div className="flex items-center justify-between">
                    <div className="h-7 w-7 rounded-md bg-muted grid place-items-center"><Ic className="h-3.5 w-3.5 text-muted-foreground" /></div>
                    <span className="text-[9px] text-emerald-500 font-medium">+12%</span>
                  </div>
                  <div className="mt-2 text-xl font-semibold tabular-nums">{v}</div>
                  <div className="text-[10px] text-muted-foreground">{l}</div>
                </motion.div>
              ))}
            </div>
            <div className="grid grid-cols-2 gap-3">
              <div className="rounded-lg border border-border bg-card p-4">
                <div className="flex items-center gap-2 mb-3">
                  <Sparkles className="h-3.5 w-3.5 text-primary" />
                  <div className="h-2.5 w-28 rounded bg-muted" />
                </div>
                <div className="space-y-2">
                  {[92, 64, 78, 51].map((w, i) => (
                    <div key={i} className="flex items-center gap-2">
                      <div className="h-2 w-2 rounded-full bg-primary" />
                      <div className="flex-1 h-1.5 rounded-full bg-muted overflow-hidden">
                        <motion.div initial={{ width: 0 }} animate={{ width: `${w}%` }} transition={{ delay: 0.7 + i * 0.1, duration: 0.8 }} className="h-full bg-primary" />
                      </div>
                      <div className="text-[10px] tabular-nums text-muted-foreground w-7 text-right">{w}</div>
                    </div>
                  ))}
                </div>
              </div>
              <div className="rounded-lg border border-border bg-card p-4 space-y-2">
                {['High · CTA verb mismatch', 'Medium · No social proof ATF', 'Low · Visual hierarchy'].map((t, i) => (
                  <motion.div key={i} initial={{ opacity: 0, x: 6 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.8 + i * 0.08 }}
                    className="flex items-start gap-2 p-2 rounded-md hover:bg-accent/40">
                    <div className={`h-1.5 w-1.5 rounded-full mt-1.5 ${['bg-rose-500', 'bg-amber-500', 'bg-emerald-500'][i]}`} />
                    <div className="flex-1">
                      <div className="text-[11px] font-medium">{t}</div>
                      <div className="mt-1 h-1.5 w-full rounded-full bg-muted" />
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </Card>
    </motion.div>
  )
}
