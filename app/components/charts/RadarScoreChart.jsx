'use client'
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, ResponsiveContainer } from 'recharts'

export function RadarScoreChart({ scores = {}, height = 280 }) {
  const data = [
    { key: 'Match', value: scores.matchScore },
    { key: 'Trust', value: scores.trustScore },
    { key: 'Offer', value: scores.offerScore },
    { key: 'Message', value: scores.messageConsistency },
    { key: 'CTA', value: scores.ctaConsistency },
    { key: 'Persona', value: scores.personaMatch },
    { key: 'Objection', value: scores.objectionHandling },
    { key: 'Visual', value: scores.visualHierarchy },
  ]
  return (
    <ResponsiveContainer width="100%" height={height}>
      <RadarChart data={data} margin={{ top: 8, right: 24, bottom: 8, left: 24 }}>
        <PolarGrid stroke="hsl(var(--border))" />
        <PolarAngleAxis dataKey="key" tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }} />
        <Radar dataKey="value" stroke="hsl(var(--primary))" fill="hsl(var(--primary))" fillOpacity={0.25} strokeWidth={2} dot={{ r: 3, fill: 'hsl(var(--primary))' }} />
      </RadarChart>
    </ResponsiveContainer>
  )
}
