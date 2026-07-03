'use client'
import { motion } from 'framer-motion'
import { cn } from '@/lib/utils'

export function ScoreCircle({ value = 0, size = 180, strokeWidth = 12, label = 'Overall match', tone }) {
  const radius = (size - strokeWidth) / 2
  const circumference = 2 * Math.PI * radius
  const dash = circumference * (value / 100)
  const color = tone || (value >= 80 ? 'text-emerald-500' : value >= 60 ? 'text-primary' : value >= 40 ? 'text-amber-500' : 'text-rose-500')
  return (
    <div className="relative inline-flex flex-col items-center justify-center" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90">
        <circle cx={size / 2} cy={size / 2} r={radius} strokeWidth={strokeWidth} className="stroke-muted fill-none" />
        <motion.circle
          cx={size / 2} cy={size / 2} r={radius} strokeWidth={strokeWidth} strokeLinecap="round"
          className={cn('fill-none', color)} stroke="currentColor"
          strokeDasharray={`${dash} ${circumference}`}
          initial={{ strokeDasharray: `0 ${circumference}` }}
          animate={{ strokeDasharray: `${dash} ${circumference}` }}
          transition={{ duration: 1.1, ease: [0.22, 1, 0.36, 1] }}
        />
      </svg>
      <div className="absolute inset-0 grid place-items-center">
        <div className="text-center">
          <div className="text-4xl font-semibold tracking-tight tabular-nums">{value}</div>
          <div className="text-[11px] uppercase tracking-wider text-muted-foreground mt-1">{label}</div>
        </div>
      </div>
    </div>
  )
}
