'use client'
import { use } from 'react'
import Link from 'next/link'
import { useRouter } from 'next/navigation'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { motion } from 'framer-motion'
import { toast } from 'sonner'
import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Skeleton } from '@/components/ui/skeleton'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { ScoreCircle } from '@/components/analysis/ScoreCircle'
import { ExecutiveSummary } from '@/components/analysis/ExecutiveSummary'
import { StrengthsWeaknesses } from '@/components/analysis/StrengthsWeaknesses'
import { TopOpportunities } from '@/components/analysis/TopOpportunities'
import { PriorityMatrix } from '@/components/analysis/PriorityMatrix'
import { BeforeAfterCards } from '@/components/analysis/BeforeAfterCards'
import { ConversionScorecard } from '@/components/analysis/ConversionScorecard'
import { EvidenceCard } from '@/components/analysis/EvidenceCard'
import { RecommendationCard } from '@/components/analysis/RecommendationCard'
import { ExperimentCard } from '@/components/analysis/ExperimentCard'
import { SectionCard } from '@/components/analysis/SectionCard'
import { RadarScoreChart } from '@/components/charts/RadarScoreChart'
import { PriorityBarChart } from '@/components/charts/PriorityBarChart'
import { CopyButton } from '@/components/ui/copy-button'
import { analysisService } from '@/services/analysisService'
import { AD_TYPES } from '@/constants'
import { ArrowLeft, Download, Share2, Sparkles, ExternalLink, Clock, AlertTriangle, Trash2, Loader2 } from 'lucide-react'
import { format } from 'date-fns'

export default function AnalysisResultPage({ params }) {
  const { id } = use(params)
  const router = useRouter()
  const queryClient = useQueryClient()
  
  const { data, isLoading, isError, error } = useQuery({ queryKey: ['analysis', id], queryFn: () => analysisService.getById(id), retry: 1 })
  
  const deleteMutation = useMutation({
    mutationFn: analysisService.delete,
    onSuccess: () => {
      toast.success('Analysis deleted')
      queryClient.invalidateQueries(['history-recent'])
      queryClient.invalidateQueries(['stats'])
      router.push('/dashboard/history')
    },
    onError: (err) => toast.error('Failed to delete', { description: err.message })
  })

  const regenerateMutation = useMutation({
    mutationFn: analysisService.regenerateExperiments,
    onSuccess: (newExperiments) => {
      toast.success('Experiments regenerated')
      // Update the cache directly so the UI updates
      queryClient.setQueryData(['analysis', id], (old) => {
        if (!old) return old
        return { ...old, experiments: newExperiments }
      })
    },
    onError: (err) => toast.error('Regeneration failed', { description: err.message })
  })

  if (isLoading) return <LoadingState />
  if (isError) return (
    <div className="px-6 py-8 max-w-7xl mx-auto w-full">
      <Card className="p-10 text-center flex flex-col items-center max-w-lg mx-auto">
        <AlertTriangle className="h-10 w-10 text-rose-500 mb-4" />
        <h2 className="text-xl font-semibold tracking-tight">Analysis unavailable</h2>
        <p className="text-muted-foreground mt-2">{error?.message || 'Could not load analysis data.'}</p>
        <Button className="mt-6 gap-2" variant="outline" onClick={() => window.location.href = '/dashboard/history'}><ArrowLeft className="h-4 w-4" /> Back to history</Button>
      </Card>
    </div>
  )
  if (!data) return null

  const ad = AD_TYPES.find(a => a.value === data.adType)

  return (
    <div className="px-6 py-8 max-w-7xl mx-auto w-full space-y-8">
      {/* Header */}
      <motion.div initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} className="flex flex-col sm:flex-row sm:items-end sm:justify-between gap-4">
        <div className="min-w-0">
          <Link href="/dashboard/history" className="text-xs text-muted-foreground hover:text-foreground inline-flex items-center gap-1.5 transition-colors">
            <ArrowLeft className="h-3 w-3" /> Back to history
          </Link>
          <div className="mt-2 flex flex-wrap items-center gap-2">
            {ad && <Badge variant="outline" className="gap-1.5"><ad.icon className="h-3 w-3" />{ad.label}</Badge>}
            <Badge variant="outline" className="gap-1.5 bg-emerald-500/10 text-emerald-500 border-emerald-500/20">Completed</Badge>
            <span className="text-xs text-muted-foreground inline-flex items-center gap-1"><Clock className="h-3 w-3" /> {format(new Date(data.createdAt), 'MMM d, yyyy · h:mm a')}</span>
          </div>
          <h1 className="mt-3 text-2xl sm:text-3xl font-semibold tracking-tight truncate">Analysis #{data.id.slice(-6)}</h1>
          <div className="mt-1 inline-flex items-center gap-1">
            <a href={data.landingUrl} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground transition-colors">
              {data.landingUrl} <ExternalLink className="h-3 w-3" />
            </a>
            <CopyButton value={data.landingUrl} label="Copy URL" />
          </div>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" size="sm" className="gap-1.5" disabled={deleteMutation.isPending} onClick={() => deleteMutation.mutate(id)}>
            {deleteMutation.isPending ? <Loader2 className="h-3.5 w-3.5 animate-spin" /> : <Trash2 className="h-3.5 w-3.5 text-rose-500" />} 
            <span className={deleteMutation.isPending ? "" : "text-rose-500"}>Delete</span>
          </Button>
          <Button variant="outline" size="sm" className="gap-1.5"><Share2 className="h-3.5 w-3.5" /> Share</Button>
          <Button size="sm" className="gap-1.5"><Download className="h-3.5 w-3.5" /> Export PDF</Button>
        </div>
      </motion.div>

      {/* Executive Summary */}
      <ExecutiveSummary summary={data.executiveSummary} overall={data.overall} />

      {/* Overall + scores */}
      <div className="grid lg:grid-cols-3 gap-6">
        <Card className="p-6 flex flex-col items-center justify-center">
          <ScoreCircle value={data.overall} size={200} />
          <p className="mt-3 text-sm text-muted-foreground text-center max-w-[220px] leading-relaxed">Composite of 8 scoring axes across ad ↔ landing page consistency.</p>
        </Card>
        <div className="lg:col-span-2"><ConversionScorecard scores={data.scores} /></div>
      </div>

      {/* Strengths & weaknesses */}
      <StrengthsWeaknesses strengths={data.strengths} weaknesses={data.weaknesses} />

      {/* Top opportunities */}
      <TopOpportunities items={data.opportunities} />

      {/* Priority matrix + Charts */}
      <div className="grid lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2"><PriorityMatrix data={data.matrix} /></div>
        <Card className="p-6">
          <h3 className="font-semibold tracking-tight">Issue priority</h3>
          <p className="text-xs text-muted-foreground mt-0.5">Count of findings by severity</p>
          <PriorityBarChart evidence={data.evidence} />
        </Card>
      </div>

      <Card className="p-6">
        <h3 className="font-semibold tracking-tight">Multi-axis radar</h3>
        <p className="text-xs text-muted-foreground mt-0.5">Alignment across every consistency dimension</p>
        <RadarScoreChart scores={data.scores} height={300} />
      </Card>

      {/* Before / After */}
      <BeforeAfterCards items={data.beforeAfter} />

      {/* Tabs */}
      <Tabs defaultValue="evidence" className="space-y-6">
        <TabsList className="bg-muted/40">
          <TabsTrigger value="evidence">Evidence</TabsTrigger>
          <TabsTrigger value="sections">Sections</TabsTrigger>
          <TabsTrigger value="recommendations">Recommendations</TabsTrigger>
          <TabsTrigger value="experiments">Experiments</TabsTrigger>
        </TabsList>

        <TabsContent value="evidence" className="space-y-3">
          {data.evidence.map((e, i) => <EvidenceCard key={e.id} item={e} index={i} defaultOpen={i === 0} />)}
        </TabsContent>

        <TabsContent value="sections">
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {data.sections.map((s, i) => <SectionCard key={s.name} item={s} index={i} />)}
          </div>
        </TabsContent>

        <TabsContent value="recommendations">
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {data.recommendations.map((r, i) => <RecommendationCard key={r.id} item={r} index={i} />)}
          </div>
        </TabsContent>

        <TabsContent value="experiments">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h3 className="font-semibold tracking-tight">Recommended experiments</h3>
              <p className="text-sm text-muted-foreground mt-0.5">Hypotheses generated from the highest-priority findings</p>
            </div>
            <Button variant="outline" size="sm" className="gap-1.5" disabled={regenerateMutation.isPending} onClick={() => regenerateMutation.mutate(id)}>
              {regenerateMutation.isPending ? <Loader2 className="h-3.5 w-3.5 animate-spin" /> : <Sparkles className="h-3.5 w-3.5" />} 
              Regenerate
            </Button>
          </div>
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {data.experiments.map((x, i) => <ExperimentCard key={x.id} item={x} index={i} />)}
          </div>
        </TabsContent>
      </Tabs>
    </div>
  )
}

function LoadingState() {
  return (
    <div className="px-6 py-8 max-w-7xl mx-auto w-full space-y-6">
      <Skeleton className="h-6 w-32" />
      <Skeleton className="h-10 w-72" />
      <Skeleton className="h-40" />
      <div className="grid lg:grid-cols-3 gap-6">
        <Skeleton className="h-64" />
        <Skeleton className="h-64 lg:col-span-2" />
      </div>
      <div className="grid md:grid-cols-2 gap-4">
        <Skeleton className="h-48" />
        <Skeleton className="h-48" />
      </div>
      <Skeleton className="h-80" />
      <Skeleton className="h-96" />
    </div>
  )
}
