'use client'
import { motion } from 'framer-motion'

const steps = [
  { n: '01', t: 'Paste your ad', d: 'Drop your ad copy, choose the platform, and link the landing page. Optional: upload a screenshot.' },
  { n: '02', t: 'AI runs the audit', d: 'We score 8 axes, surface evidence, and rank issues by priority and confidence.' },
  { n: '03', t: 'Ship the fix', d: 'Each finding includes the exact change, expected lift, and an experiment to prove it.' },
]

export function HowItWorks() {
  return (
    <section id="how" className="py-24 sm:py-32 border-t border-border">
      <div className="container max-w-6xl">
        <div className="max-w-2xl">
          <p className="text-xs uppercase tracking-wider text-primary font-medium">How it works</p>
          <h2 className="mt-3 text-3xl sm:text-4xl font-semibold tracking-tight">From paste to plan in three steps.</h2>
        </div>
        <div className="mt-14 grid md:grid-cols-3 gap-6">
          {steps.map((s, i) => (
            <motion.div key={s.n} initial={{ opacity: 0, y: 12 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.08 }}
              className="relative">
              <div className="font-mono text-sm text-muted-foreground">{s.n}</div>
              <h3 className="mt-3 text-xl font-semibold tracking-tight">{s.t}</h3>
              <p className="mt-2 text-muted-foreground leading-relaxed">{s.d}</p>
              {i < steps.length - 1 && <div className="hidden md:block absolute top-2 left-full -translate-x-1/2 w-12 h-px bg-border" />}
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
