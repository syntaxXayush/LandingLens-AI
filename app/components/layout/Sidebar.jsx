'use client'
import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { LayoutDashboard, Sparkles, History, Settings, Plus, BookOpen, LifeBuoy } from 'lucide-react'
import { cn } from '@/lib/utils'
import { Logo } from './Logo'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'

const nav = [
  { href: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { href: '/dashboard/new', label: 'New Analysis', icon: Sparkles },
  { href: '/dashboard/history', label: 'History', icon: History },
  { href: '/dashboard/settings', label: 'Settings', icon: Settings },
]

export function Sidebar() {
  const pathname = usePathname()
  return (
    <aside className="hidden lg:flex w-64 shrink-0 flex-col border-r border-sidebar-border bg-sidebar text-sidebar-foreground">
      <div className="h-16 flex items-center px-5 border-b border-sidebar-border">
        <Logo />
      </div>
      <div className="px-3 pt-4">
        <Link href="/dashboard/new">
          <Button className="w-full h-9 justify-start gap-2 font-medium" size="sm">
            <Plus className="h-4 w-4" /> New Analysis
          </Button>
        </Link>
      </div>
      <nav className="flex-1 px-3 py-4 space-y-0.5">
        <p className="px-2 pb-2 text-[11px] uppercase tracking-wider text-muted-foreground font-medium">Workspace</p>
        {nav.map((item) => {
          const Icon = item.icon
          const active = pathname === item.href || (item.href !== '/dashboard' && pathname.startsWith(item.href))
          return (
            <Link key={item.href} href={item.href}
              className={cn(
                'flex items-center gap-2.5 px-2.5 py-2 rounded-md text-sm transition-colors',
                active
                  ? 'bg-sidebar-accent text-sidebar-accent-foreground font-medium'
                  : 'text-muted-foreground hover:bg-sidebar-accent/60 hover:text-sidebar-foreground'
              )}>
              <Icon className="h-4 w-4" />
              {item.label}
            </Link>
          )
        })}
        <div className="pt-6">
          <p className="px-2 pb-2 text-[11px] uppercase tracking-wider text-muted-foreground font-medium">Resources</p>
          <a className="flex items-center gap-2.5 px-2.5 py-2 rounded-md text-sm text-muted-foreground hover:bg-sidebar-accent/60 hover:text-sidebar-foreground" href="#">
            <BookOpen className="h-4 w-4" /> Documentation
          </a>
          <a className="flex items-center gap-2.5 px-2.5 py-2 rounded-md text-sm text-muted-foreground hover:bg-sidebar-accent/60 hover:text-sidebar-foreground" href="#">
            <LifeBuoy className="h-4 w-4" /> Support
          </a>
        </div>
      </nav>
      <div className="m-3 rounded-lg border border-sidebar-border bg-sidebar-accent/40 p-4">
        <div className="flex items-center gap-2">
          <Badge variant="secondary" className="bg-primary/10 text-primary border-primary/20">Pro</Badge>
          <p className="text-xs font-medium">Free trial</p>
        </div>
        <p className="text-xs text-muted-foreground mt-2 leading-relaxed">14 days remaining. Upgrade for unlimited analyses and team workspaces.</p>
        <Button size="sm" variant="outline" className="mt-3 w-full h-8">Upgrade</Button>
      </div>
    </aside>
  )
}
