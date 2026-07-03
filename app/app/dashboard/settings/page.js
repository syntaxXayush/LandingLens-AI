'use client'
import { useState, useEffect } from 'react'
import { useTheme } from 'next-themes'
import { toast } from 'sonner'
import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Switch } from '@/components/ui/switch'
import { Separator } from '@/components/ui/separator'
import { Badge } from '@/components/ui/badge'
import { settingsService } from '@/services/settingsService'
import { Moon, Sun, Monitor, Key, Building2, Bell, Sparkles, Lock } from 'lucide-react'

export default function SettingsPage() {
  const { theme, setTheme } = useTheme()
  const [data, setData] = useState(null)
  useEffect(() => { settingsService.get().then(setData) }, [])

  const save = async (patch) => {
    setData(d => ({ ...d, ...patch }))
    await settingsService.update(patch)
    toast.success('Saved', { description: 'Your preferences are up to date.' })
  }

  if (!data) return <div className="px-6 py-8 max-w-3xl mx-auto w-full"><div className="h-8 w-40 bg-muted rounded animate-pulse mb-6" /><div className="h-64 bg-muted rounded animate-pulse" /></div>

  return (
    <div className="px-6 py-8 max-w-3xl mx-auto w-full space-y-6">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">Settings</h1>
        <p className="text-muted-foreground text-sm mt-1">Manage your workspace, theme, and integration preferences.</p>
      </div>

      <Card className="p-6">
        <div className="flex items-center gap-2"><Building2 className="h-4 w-4 text-muted-foreground" /><h3 className="font-semibold tracking-tight">Workspace</h3></div>
        <Separator className="my-4" />
        <div className="space-y-4">
          <div className="space-y-1.5">
            <Label htmlFor="ws">Workspace name</Label>
            <div className="flex gap-2">
              <Input id="ws" defaultValue={data.workspaceName} onBlur={(e) => save({ workspaceName: e.target.value })} className="max-w-sm" />
              <Button variant="outline" size="sm">Rename</Button>
            </div>
          </div>
        </div>
      </Card>

      <Card className="p-6">
        <div className="flex items-center gap-2"><Sun className="h-4 w-4 text-muted-foreground" /><h3 className="font-semibold tracking-tight">Appearance</h3></div>
        <Separator className="my-4" />
        <div className="grid grid-cols-3 gap-3 max-w-md">
          {[{ v: 'light', l: 'Light', Icon: Sun }, { v: 'dark', l: 'Dark', Icon: Moon }, { v: 'system', l: 'System', Icon: Monitor }].map(({ v, l, Icon }) => (
            <button key={v} onClick={() => setTheme(v)}
              className={`rounded-lg border p-3 flex flex-col items-center gap-2 transition-colors ${theme === v ? 'border-primary bg-primary/5' : 'border-border hover:border-foreground/20'}`}>
              <Icon className="h-4 w-4" />
              <span className="text-xs font-medium">{l}</span>
            </button>
          ))}
        </div>
      </Card>

      <Card className="p-6">
        <div className="flex items-center gap-2"><Key className="h-4 w-4 text-muted-foreground" /><h3 className="font-semibold tracking-tight">API key</h3></div>
        <Separator className="my-4" />
        <div className="space-y-1.5">
          <Label htmlFor="key">LandingLens API key</Label>
          <Input id="key" type="password" placeholder="sk_live_…" disabled />
          <p className="text-xs text-muted-foreground inline-flex items-center gap-1.5"><Lock className="h-3 w-3" /> Generated automatically once the backend is connected.</p>
        </div>
      </Card>

      <Card className="p-6">
        <div className="flex items-center gap-2"><Bell className="h-4 w-4 text-muted-foreground" /><h3 className="font-semibold tracking-tight">Notifications</h3></div>
        <Separator className="my-4" />
        <div className="space-y-4">
          <Row title="Weekly digest" desc="Summary of all analyses and average lift across your workspace." checked={data.notifications.weeklyDigest} onChange={(v) => save({ notifications: { ...data.notifications, weeklyDigest: v } })} />
          <Row title="Product updates" desc="Release notes, new audit dimensions, and integrations." checked={data.notifications.productUpdates} onChange={(v) => save({ notifications: { ...data.notifications, productUpdates: v } })} />
        </div>
      </Card>

      <Card className="p-6 border-dashed bg-muted/30">
        <div className="flex items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-2"><Sparkles className="h-4 w-4 text-primary" /><h3 className="font-semibold tracking-tight">Coming soon</h3><Badge variant="outline" className="text-[10px]">Roadmap</Badge></div>
            <p className="text-sm text-muted-foreground mt-2 max-w-md">Slack alerts, Notion export, team roles, and competitor monitoring will live here.</p>
          </div>
          <Button variant="outline" size="sm" disabled>Join waitlist</Button>
        </div>
      </Card>
    </div>
  )
}

function Row({ title, desc, checked, onChange }) {
  return (
    <div className="flex items-start justify-between gap-4">
      <div className="min-w-0">
        <p className="text-sm font-medium">{title}</p>
        <p className="text-xs text-muted-foreground mt-0.5 max-w-md leading-relaxed">{desc}</p>
      </div>
      <Switch checked={checked} onCheckedChange={onChange} />
    </div>
  )
}
