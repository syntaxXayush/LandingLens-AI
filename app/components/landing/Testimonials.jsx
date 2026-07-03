'use client'
import { Card } from '@/components/ui/card'
import { Avatar, AvatarFallback } from '@/components/ui/avatar'
import { Quote, Star } from 'lucide-react'
import { motion } from 'framer-motion'

const testimonials = [
  { quote: 'LandingLens caught two ad-LP mismatches our team had been arguing about for weeks. Fixed them in an afternoon and our cost-per-signup dropped 19%.', name: 'Sasha Khoury', role: 'Head of Growth, Northwind', initials: 'SK' },
  { quote: 'It’s like having a senior CRO consultant on retainer that ships findings the second a campaign goes live. The experiment generator alone pays for itself.', name: 'Marcus Lin', role: 'VP Marketing, Globex', initials: 'ML' },
  { quote: 'The reports look like something a $400/hr agency would deliver. Our exec team asks for them by name now.', name: 'Priya Reddy', role: 'Director of Demand Gen, Initech', initials: 'PR' },
]

export function Testimonials() {
  return (
    <section className="py-24 sm:py-32 border-t border-border">
      <div className="container max-w-6xl">
        <div className="max-w-2xl mx-auto text-center">
          <p className="text-xs uppercase tracking-wider text-primary font-medium">Loved by growth teams</p>
          <h2 className="mt-3 text-3xl sm:text-4xl font-semibold tracking-tight">Reports your CMO will actually read.</h2>
        </div>
        <div className="mt-14 grid md:grid-cols-3 gap-5">
          {testimonials.map((t, i) => (
            <motion.div key={i} initial={{ opacity: 0, y: 10 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, margin: '-80px' }} transition={{ delay: i * 0.06, duration: 0.5 }}>
              <Card className="p-6 h-full flex flex-col">
                <Quote className="h-5 w-5 text-primary/60" />
                <div className="flex gap-0.5 mt-3 mb-3">
                  {Array.from({ length: 5 }).map((_, k) => <Star key={k} className="h-3.5 w-3.5 fill-amber-500 text-amber-500" />)}
                </div>
                <p className="text-[15px] leading-relaxed text-foreground/90 flex-1">“{t.quote}”</p>
                <div className="mt-5 flex items-center gap-3 pt-4 border-t border-border">
                  <Avatar className="h-9 w-9"><AvatarFallback className="bg-primary/15 text-primary text-xs">{t.initials}</AvatarFallback></Avatar>
                  <div className="min-w-0">
                    <p className="text-sm font-medium truncate">{t.name}</p>
                    <p className="text-xs text-muted-foreground truncate">{t.role}</p>
                  </div>
                </div>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
