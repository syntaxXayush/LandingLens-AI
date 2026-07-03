'use client'
import Link from 'next/link'
import { Button } from '@/components/ui/button'
import { ArrowRight, Sparkles } from 'lucide-react'
import { motion } from 'framer-motion'

export function CTASection() {
  return (
    <section className="py-24 sm:py-32 border-t border-border">
      <div className="container max-w-5xl">
        <motion.div initial={{ opacity: 0, y: 12 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ duration: 0.6 }}
          className="relative overflow-hidden rounded-2xl border border-border bg-gradient-to-br from-primary/10 via-card to-card p-10 sm:p-14">
          <div className="absolute -top-24 right-0 h-64 w-64 bg-primary/25 blur-3xl rounded-full pointer-events-none" />
          <div className="absolute inset-0 grid-bg mask-fade-bottom opacity-30 pointer-events-none" />
          <div className="relative max-w-2xl">
            <div className="inline-flex items-center gap-2 rounded-full border border-border bg-background/60 px-3 py-1 text-xs text-muted-foreground">
              <Sparkles className="h-3 w-3 text-primary" /> Free for first 5 analyses
            </div>
            <h2 className="mt-5 text-3xl sm:text-4xl font-semibold tracking-tight text-balance">Stop launching ads to landing pages that fight them.</h2>
            <p className="mt-4 text-muted-foreground leading-relaxed text-balance">Run an audit, ship the fix, prove the lift — in under 15 minutes.</p>
            <div className="mt-7 flex flex-col sm:flex-row gap-3">
              <Link href="/dashboard/new"><Button size="lg" className="h-11 px-5 gap-2 shadow-lg shadow-primary/20">Start free analysis <ArrowRight className="h-4 w-4" /></Button></Link>
              <Link href="/dashboard"><Button size="lg" variant="outline" className="h-11 px-5">View live demo</Button></Link>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  )
}
