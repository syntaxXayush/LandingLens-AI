'use client'
import { useCallback, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useForm, Controller } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { z } from 'zod'
import { motion } from 'framer-motion'
import { toast } from 'sonner'
import { useMutation } from '@tanstack/react-query'
import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { Label } from '@/components/ui/label'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { AD_TYPES } from '@/constants'
import { analysisService } from '@/services/analysisService'
import { Sparkles, UploadCloud, X, Link2, ArrowRight, Loader2 } from 'lucide-react'

const schema = z.object({
  adType: z.string().min(1),
  adCopy: z.string().optional(),
  landingUrl: z.string().url('Please enter a valid URL'),
  competitorUrl: z.string().url().optional().or(z.literal('')),
  screenshot: z.any().optional(),
}).superRefine((data, ctx) => {
  if (!data.adCopy && !data.screenshot) {
    ctx.addIssue({
      code: z.ZodIssueCode.custom,
      message: 'You must provide at least one of ad copy or a screenshot.',
      path: ['adCopy'],
    })
  }
})

export default function NewAnalysisPage() {
  const router = useRouter()
  
  const { register, control, handleSubmit, formState: { errors }, watch, setValue } = useForm({
    resolver: zodResolver(schema),
    defaultValues: { adType: 'google', adCopy: '', landingUrl: '', competitorUrl: '', screenshot: null },
  })
  const adCopy = watch('adCopy') ?? ''
  const file = watch('screenshot')

  const onDrop = useCallback((e) => {
    e.preventDefault()
    const f = e.dataTransfer?.files?.[0]
    if (f) setValue('screenshot', f, { shouldValidate: true })
  }, [setValue])

  const mutation = useMutation({
    mutationFn: analysisService.create,
    onSuccess: (res) => {
      toast.success('Analysis ready', { description: 'Your report is generated.' })
      router.push(`/dashboard/analysis/${res.id}`)
    },
    onError: (err) => {
      toast.error('Something went wrong', { description: err.message })
    }
  })

  const onSubmit = (values) => {
    mutation.mutate(values)
  }

  return (
    <div className="px-6 py-8 max-w-4xl mx-auto w-full">
      <motion.div initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }}>
        <p className="text-xs uppercase tracking-wider text-primary font-medium">New analysis</p>
        <h1 className="mt-2 text-2xl sm:text-3xl font-semibold tracking-tight">Audit an ad against a landing page</h1>
        <p className="text-muted-foreground text-sm mt-2 max-w-xl">Paste your ad copy, link the landing page, and we’ll surface every mismatch — with evidence, expected lift, and an experiment to ship.</p>
      </motion.div>

      <form onSubmit={handleSubmit(onSubmit)} className="mt-8 space-y-6">
        <Card className="p-6 space-y-5">
          <div className="grid sm:grid-cols-2 gap-5">
            <div className="space-y-2">
              <Label>Ad platform</Label>
              <Controller name="adType" control={control} render={({ field }) => (
                <Select value={field.value} onValueChange={field.onChange}>
                  <SelectTrigger className="h-10"><SelectValue /></SelectTrigger>
                  <SelectContent>
                    {AD_TYPES.map(a => (
                      <SelectItem key={a.value} value={a.value}>
                        <span className="inline-flex items-center gap-2"><a.icon className="h-3.5 w-3.5" />{a.label}</span>
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              )} />
            </div>
            <div className="space-y-2">
              <Label htmlFor="landingUrl">Landing page URL</Label>
              <div className="relative">
                <Link2 className="h-4 w-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" />
                <Input id="landingUrl" placeholder="https://yoursite.com/pricing" className="h-10 pl-9" {...register('landingUrl')} />
              </div>
              {errors.landingUrl && <p className="text-xs text-rose-500">{errors.landingUrl.message}</p>}
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <Label htmlFor="adCopy">Ad copy</Label>
              <span className="text-[11px] text-muted-foreground tabular-nums">{adCopy.length} / 600</span>
            </div>
            <Textarea id="adCopy" rows={5} placeholder="Paste your ad headline, description, and CTA — exactly as it runs." className="resize-none" maxLength={600} {...register('adCopy')} />
            {errors.adCopy && <p className="text-xs text-rose-500">{errors.adCopy.message}</p>}
          </div>

          <div className="space-y-2">
            <Label htmlFor="competitorUrl">Competitor URL <span className="text-muted-foreground font-normal">(optional)</span></Label>
            <Input id="competitorUrl" placeholder="https://competitor.com" className="h-10" {...register('competitorUrl')} />
          </div>
        </Card>

        <Card className="p-6">
          <Label className="mb-3 block">Screenshot upload <span className="text-muted-foreground font-normal">(optional)</span></Label>
          <div onDragOver={(e) => e.preventDefault()} onDrop={onDrop}
            className="relative rounded-xl border border-dashed border-border bg-muted/20 px-6 py-10 text-center hover:border-foreground/30 transition-colors">
            <input type="file" accept="image/*" onChange={(e) => {
              const f = e.target.files?.[0]
              if (f) setValue('screenshot', f, { shouldValidate: true })
            }} className="absolute inset-0 opacity-0 cursor-pointer" />
            {file ? (
              <div className="flex items-center justify-center gap-3">
                <div className="h-10 w-10 rounded-md bg-primary/10 grid place-items-center"><UploadCloud className="h-5 w-5 text-primary" /></div>
                <div className="text-left">
                  <p className="text-sm font-medium">{file.name}</p>
                  <p className="text-xs text-muted-foreground">{(file.size / 1024).toFixed(1)} KB</p>
                </div>
                <Button type="button" variant="ghost" size="icon" className="h-8 w-8 ml-2 relative z-10" onClick={(e) => { e.preventDefault(); setValue('screenshot', null, { shouldValidate: true }) }}>
                  <X className="h-4 w-4" />
                </Button>
              </div>
            ) : (
              <>
                <div className="mx-auto h-12 w-12 rounded-lg bg-muted grid place-items-center"><UploadCloud className="h-5 w-5 text-muted-foreground" /></div>
                <p className="mt-3 text-sm font-medium">Drop landing page screenshot</p>
                <p className="text-xs text-muted-foreground mt-1">PNG, JPG up to 10MB · we’ll capture visual hierarchy</p>
              </>
            )}
          </div>
        </Card>

        <div className="flex items-center justify-between">
          <p className="text-xs text-muted-foreground inline-flex items-center gap-2">
            <Sparkles className="h-3.5 w-3.5 text-primary" /> Average run takes ~12 seconds
          </p>
          <Button type="submit" size="lg" disabled={mutation.isPending} className="h-11 px-5 gap-2">
            {mutation.isPending ? <><Loader2 className="h-4 w-4 animate-spin" /> Analyzing…</> : <>Run analysis <ArrowRight className="h-4 w-4" /></>}
          </Button>
        </div>
      </form>
    </div>
  )
}
