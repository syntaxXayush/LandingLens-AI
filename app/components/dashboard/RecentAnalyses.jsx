'use client'
import Link from 'next/link'
import { Card } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { ArrowUpRight } from 'lucide-react'
import { STATUS_BADGE, AD_TYPES } from '@/constants'
import { formatDistanceToNow } from 'date-fns'

export function RecentAnalyses({ items = [] }) {
  return (
    <Card className="p-0 overflow-hidden">
      <div className="p-5 flex items-center justify-between border-b border-border">
        <div>
          <h3 className="font-semibold tracking-tight">Recent analyses</h3>
          <p className="text-xs text-muted-foreground mt-0.5">Latest reports from your workspace</p>
        </div>
        <Link href="/dashboard/history" className="text-xs font-medium text-primary inline-flex items-center gap-1 hover:underline">View all <ArrowUpRight className="h-3 w-3" /></Link>
      </div>
      <ul className="divide-y divide-border">
        {items.map((row) => {
          const adType = AD_TYPES.find(a => a.value === row.adType)
          const Status = STATUS_BADGE[row.status]
          return (
            <li key={row.id}>
              <Link href={`/dashboard/analysis/${row.id}`}
                className="flex items-center gap-4 p-4 hover:bg-muted/40 transition-colors">
                {adType?.icon && <div className="h-9 w-9 rounded-md bg-muted grid place-items-center shrink-0"><adType.icon className="h-4 w-4 text-muted-foreground" /></div>}
                <div className="min-w-0 flex-1">
                  <p className="font-medium text-sm truncate">{row.title}</p>
                  <p className="text-xs text-muted-foreground truncate">{row.url}</p>
                </div>
                <div className="hidden sm:block text-xs text-muted-foreground tabular-nums w-28 text-right">
                  {formatDistanceToNow(new Date(row.createdAt), { addSuffix: true })}
                </div>
                <Badge variant="outline" className={`${Status.className} text-[11px] font-medium`}>{Status.label}</Badge>
                <div className="w-14 text-right text-sm font-semibold tabular-nums">
                  {row.score ?? <span className="text-muted-foreground">—</span>}
                </div>
              </Link>
            </li>
          )
        })}
      </ul>
    </Card>
  )
}
