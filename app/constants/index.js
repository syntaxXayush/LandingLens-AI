import { Globe, Facebook, Instagram, Linkedin, Music2, Twitter } from 'lucide-react'

export const AD_TYPES = [
  { value: 'google', label: 'Google Ads', icon: Globe },
  { value: 'facebook', label: 'Facebook Ads', icon: Facebook },
  { value: 'instagram', label: 'Instagram Ads', icon: Instagram },
  { value: 'linkedin', label: 'LinkedIn Ads', icon: Linkedin },
  { value: 'tiktok', label: 'TikTok Ads', icon: Music2 },
  { value: 'x', label: 'X (Twitter) Ads', icon: Twitter },
]

export const PRIORITY = {
  high: { label: 'High', tone: 'destructive', dot: 'bg-rose-500' },
  medium: { label: 'Medium', tone: 'warning', dot: 'bg-amber-500' },
  low: { label: 'Low', tone: 'success', dot: 'bg-emerald-500' },
}

export const SCORE_KEYS = [
  { key: 'matchScore', label: 'Match Score' },
  { key: 'trustScore', label: 'Trust Score' },
  { key: 'offerScore', label: 'Offer Score' },
  { key: 'messageConsistency', label: 'Message Consistency' },
  { key: 'ctaConsistency', label: 'CTA Consistency' },
  { key: 'personaMatch', label: 'Persona Match' },
  { key: 'objectionHandling', label: 'Objection Handling' },
  { key: 'visualHierarchy', label: 'Visual Hierarchy' },
]

export const STATUS_BADGE = {
  completed: { label: 'Completed', className: 'bg-emerald-500/10 text-emerald-500 border-emerald-500/20' },
  processing: { label: 'Processing', className: 'bg-blue-500/10 text-blue-500 border-blue-500/20' },
  failed: { label: 'Failed', className: 'bg-rose-500/10 text-rose-500 border-rose-500/20' },
  draft: { label: 'Draft', className: 'bg-zinc-500/10 text-zinc-400 border-zinc-500/20' },
}
