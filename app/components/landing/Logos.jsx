'use client'
import { motion } from 'framer-motion'

const logos = ['Acme', 'Northwind', 'Globex', 'Initech', 'Hooli', 'Stark', 'Wayne', 'Umbrella']

export function Logos() {
  return (
    <section className="border-y border-border bg-muted/30">
      <div className="container max-w-6xl py-10">
        <p className="text-center text-xs uppercase tracking-wider text-muted-foreground font-medium">Trusted by growth teams at</p>
        <div className="mt-6 grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-y-6 gap-x-4 items-center">
          {logos.map((l, i) => (
            <motion.div key={l} initial={{ opacity: 0 }} whileInView={{ opacity: 0.6 }} viewport={{ once: true }} transition={{ delay: i * 0.04 }}
              whileHover={{ opacity: 1 }}
              className="text-center font-semibold tracking-tight text-muted-foreground text-lg">{l}</motion.div>
          ))}
        </div>
      </div>
    </section>
  )
}
