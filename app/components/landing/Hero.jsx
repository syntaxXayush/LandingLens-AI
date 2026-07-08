'use client'
import Link from 'next/link'
import { motion } from 'framer-motion'
import { useEffect, useState } from 'react'
import { useTheme } from 'next-themes'
import { Button } from '@/components/ui/button'
import { ArrowRight, Play, Sparkles } from 'lucide-react'
import { DashboardPreview } from './DashboardPreview'
import DotField from './DotField'

export function Hero() {
  const { resolvedTheme } = useTheme()
  const [mounted, setMounted] = useState(false)

  useEffect(() => {
    setMounted(true)
  }, [])

  const isDark = mounted ? resolvedTheme === 'dark' : false
  const glowRadius = isDark ? 160 : 92
  const glowColor = isDark ? '#120F17' : 'rgba(148, 163, 184, 0.18)'
  const wrapperOpacity = isDark ? 'opacity-80' : 'opacity-55'

  return (
    <section className="relative overflow-hidden">
      <div className="absolute inset-0 grid-bg mask-fade-bottom opacity-50 pointer-events-none" />
      <div className="absolute -top-32 left-1/2 -translate-x-1/2 h-[400px] w-[800px] bg-primary/20 blur-[120px] rounded-full pointer-events-none" />
      <div className={`absolute inset-0 z-0 pointer-events-none ${wrapperOpacity}`}>
        <DotField
          dotRadius={1.5}
          dotSpacing={14}
          bulgeStrength={67}
          glowRadius={glowRadius}
          sparkle={false}
          waveAmplitude={0}
          cursorRadius={500}
          cursorForce={0.1}
          bulgeOnly
          gradientFrom="#A855F7"
          gradientTo="#B497CF"
          glowColor={glowColor}
        />
      </div>

      <div className="container max-w-6xl pt-20 pb-16 sm:pt-28 sm:pb-24 relative z-10">
        <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.6 }}
          className="flex justify-center mb-6">
          <div className="inline-flex items-center gap-2 rounded-full border border-border bg-muted/40 px-3 py-1 text-xs text-muted-foreground">
            <Sparkles className="h-3 w-3 text-primary" />
            New · AI-powered ad-to-landing audits
          </div>
        </motion.div>

        <motion.h1 initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7, delay: 0.05 }}
          className="text-center font-semibold tracking-tight text-balance text-4xl sm:text-6xl lg:text-7xl leading-[1.05]">
          Find why your ads<br />
          <span className="text-muted-foreground">don’t convert.</span>
        </motion.h1>

        <motion.p initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7, delay: 0.15 }}
          className="mx-auto mt-6 max-w-2xl text-center text-base sm:text-lg text-muted-foreground leading-relaxed text-balance">
          LandingLens AI inspects every promise in your ad against every pixel on your landing page — then ships you the exact fix, the expected lift, and the experiment to prove it.
        </motion.p>

        <motion.div initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.7, delay: 0.25 }}
          className="mt-9 flex flex-col sm:flex-row items-center justify-center gap-3">
          <Link href="/dashboard/new">
            <Button size="lg" className="h-11 px-5 gap-2 shadow-lg shadow-primary/20">
              Start analysis <ArrowRight className="h-4 w-4" />
            </Button>
          </Link>
          <Link href="/dashboard">
            <Button size="lg" variant="outline" className="h-11 px-5 gap-2">
              <Play className="h-4 w-4" /> View demo
            </Button>
          </Link>
        </motion.div>

        <motion.p initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.4 }}
          className="mt-5 text-center text-xs text-muted-foreground">No credit card · Free for first 5 analyses</motion.p>

        <div className="mt-16">
          <DashboardPreview />
        </div>
      </div>
    </section>
  )
}
