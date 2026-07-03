'use client'
import { useQuery } from '@tanstack/react-query'
import Link from 'next/link'
import { motion } from 'framer-motion'
import { StatCard } from '@/components/dashboard/StatCard'
import { RecentAnalyses } from '@/components/dashboard/RecentAnalyses'
import { ActivityTimeline } from '@/components/dashboard/ActivityTimeline'
import { TrendChart } from '@/components/charts/TrendChart'
import { PlatformDistribution } from '@/components/charts/PlatformDistribution'
import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Skeleton } from '@/components/ui/skeleton'
import { historyService } from '@/services/historyService'
import { FileText, AlertTriangle, TrendingUp, Plus, BarChart3, ArrowUpRight } from 'lucide-react'

export default function DashboardPage() {
  const { data: stats } = useQuery({ queryKey: ['stats'], queryFn: historyService.stats })
  const { data: history, isLoading } = useQuery({ queryKey: ['history-recent'], queryFn: () => historyService.list({ pageSize: 5 }) })
  const { data: trends } = useQuery({ queryKey: ['trends'], queryFn: historyService.trends })
  const { data: dist } = useQuery({ queryKey: ['platform-dist'], queryFn: historyService.platformDistribution })
  const { data: activity } = useQuery({ queryKey: ['activity'], queryFn: historyService.activity })

  return (
    <div className="px-6 py-8 max-w-7xl mx-auto w-full space-y-8">
      <div className="flex flex-col sm:flex-row sm:items-end sm:justify-between gap-4">
        <div>
          <motion.h1 initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} className="text-2xl font-semibold tracking-tight">Good afternoon, Acme</motion.h1>
          <p className="text-muted-foreground text-sm mt-1">Here’s what’s happening across your ad-landing audits today.</p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" size="sm" className="gap-1.5"><kbd className="font-mono text-[10px] px-1 rounded border border-border">⌘K</kbd>Quick actions</Button>
          <Link href="/dashboard/new"><Button className="gap-2"><Plus className="h-4 w-4" /> New analysis</Button></Link>
        </div>
      </div>

      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {stats ? (
          <>
            <StatCard index={0} label="Total analyses" value={stats.totalAnalyses} delta={stats.weeklyDelta.totalAnalyses} icon={FileText} />
            <StatCard index={1} label="Average score" value={stats.avgScore} delta={stats.weeklyDelta.avgScore} icon={BarChart3} />
            <StatCard index={2} label="High-priority issues" value={stats.highPriorityIssues} delta={stats.weeklyDelta.highPriorityIssues} icon={AlertTriangle} />
            <StatCard index={3} label="Expected lift" value={stats.expectedLift} suffix="%" delta={stats.weeklyDelta.expectedLift} icon={TrendingUp} />
          </>
        ) : Array.from({ length: 4 }).map((_, i) => <Skeleton key={i} className="h-[124px] rounded-xl" />)}
      </div>

      <div className="grid lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">{trends ? <TrendChart data={trends} /> : <Skeleton className="h-[340px] rounded-xl" />}</div>
        <div>{dist ? <PlatformDistribution data={dist} /> : <Skeleton className="h-[340px] rounded-xl" />}</div>
      </div>

      <div className="grid lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          {isLoading
            ? <Card className="p-6"><Skeleton className="h-6 w-40 mb-4" />{[1,2,3,4].map(i=><Skeleton key={i} className="h-12 w-full my-2"/>)}</Card>
            : <RecentAnalyses items={history?.rows ?? []} />}
        </div>
        {activity ? <ActivityTimeline items={activity} /> : <Skeleton className="h-[400px] rounded-xl" />}
      </div>

      <Card className="p-6 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 border-dashed bg-muted/20">
        <div>
          <h4 className="font-medium">Need help interpreting a report?</h4>
          <p className="text-sm text-muted-foreground mt-1">Open the docs to learn how the 8-axis scoring model works.</p>
        </div>
        <Button variant="outline" className="gap-2 self-start sm:self-auto">Read documentation <ArrowUpRight className="h-4 w-4" /></Button>
      </Card>
    </div>
  )
}
