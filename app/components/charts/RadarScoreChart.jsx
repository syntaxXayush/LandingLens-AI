'use client'
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer } from 'recharts'
import { scoreToRadarData } from '@/lib/scores'

export function RadarScoreChart({ scores = {}, height = 280 }) {
  const data = scoreToRadarData(scores)

  return (
    <ResponsiveContainer width="100%" height={height}>
      <RadarChart cx="50%" cy="50%" outerRadius="80%" data={data}>
        <PolarGrid stroke="hsl(var(--border))" />
        <PolarAngleAxis dataKey="subject" tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }} />
        <PolarRadiusAxis
          angle={90}
          domain={[0, 100]}
          allowDataOverflow={true}
          tick={false}
          axisLine={false}
          type="number"
        />
        <Radar
          name="Score"
          dataKey="score"
          stroke="hsl(var(--primary))"
          fill="hsl(var(--primary))"
          fillOpacity={0.25}
          strokeWidth={2}
          dot={{ r: 3, fill: 'hsl(var(--primary))' }}
          isAnimationActive={false}
        />
      </RadarChart>
    </ResponsiveContainer>
  )
}
