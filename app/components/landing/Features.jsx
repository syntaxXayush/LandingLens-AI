'use client'
import { motion } from 'framer-motion'
import { Card } from '@/components/ui/card'
import { ScanSearch, Target, Beaker, Gauge, Layers, ShieldCheck } from 'lucide-react'

const features = [
  { icon: ScanSearch, title: 'Pixel-level evidence', desc: 'Every issue includes the exact ad-LP mismatch, screenshot evidence, and a confidence score.' },
  { icon: Target, title: 'Persona alignment', desc: 'Detects voice drift between ad targeting and landing copy across 12 buyer personas.' },
  { icon: Beaker, title: 'Experiment generator', desc: 'Auto-creates testable hypotheses with expected lift ranges, ready for your CRO tool.' },
  { icon: Gauge, title: '8-axis scoring', desc: 'Match, trust, offer, CTA, message, persona, objection, visual hierarchy — quantified.' },
  { icon: Layers, title: 'Multi-platform aware', desc: 'Trained on Google, Facebook, Instagram, LinkedIn, TikTok, and X creative conventions.' },
  { icon: ShieldCheck, title: 'Built for review', desc: 'Reports look like a senior CRO consultant wrote them. Share-ready in one click.' },
]

export function Features() {
  return (
    <section id="features" className="py-24 sm:py-32 border-t border-border">
      <div className="container max-w-6xl">
        <div className="max-w-2xl">
          <p className="text-xs uppercase tracking-wider text-primary font-medium">Capabilities</p>
          <h2 className="mt-3 text-3xl sm:text-4xl font-semibold tracking-tight text-balance">Everything a CRO consultant would catch — in 12 seconds.</h2>
          <p className="mt-4 text-muted-foreground leading-relaxed">LandingLens replaces the manual ad-LP audit you keep promising to do with one that runs the second you ship.</p>
        </div>
        <div className="mt-14 grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {features.map((f, i) => (
            <motion.div key={f.title} initial={{ opacity: 0, y: 12 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, margin: '-80px' }} transition={{ delay: i * 0.05, duration: 0.5 }}>
              <Card className="p-6 h-full hover:border-foreground/20 transition-colors">
                <div className="h-10 w-10 rounded-lg bg-primary/10 text-primary grid place-items-center">
                  <f.icon className="h-5 w-5" />
                </div>
                <h3 className="mt-5 font-semibold tracking-tight">{f.title}</h3>
                <p className="mt-1.5 text-sm text-muted-foreground leading-relaxed">{f.desc}</p>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
