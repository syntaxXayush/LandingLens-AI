'use client'
import Link from 'next/link'
import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Card } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Skeleton } from '@/components/ui/skeleton'
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { historyService } from '@/services/historyService'
import { AD_TYPES, STATUS_BADGE } from '@/constants'
import { Search, ChevronLeft, ChevronRight, Plus, FileSearch } from 'lucide-react'
import { formatDistanceToNow } from 'date-fns'

export default function HistoryPage() {
  const [query, setQuery] = useState('')
  const [status, setStatus] = useState('all')
  const [page, setPage] = useState(1)
  const { data, isLoading } = useQuery({
    queryKey: ['history', query, status, page],
    queryFn: () => historyService.list({ query, status, page, pageSize: 8 })
  })
  const totalPages = data ? Math.max(1, Math.ceil(data.total / data.pageSize)) : 1

  return (
    <div className="px-6 py-8 max-w-7xl mx-auto w-full space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">Analysis history</h1>
          <p className="text-muted-foreground text-sm mt-1">Search, filter, and revisit every audit run by your team.</p>
        </div>
        <Link href="/dashboard/new"><Button className="gap-2"><Plus className="h-4 w-4" /> New analysis</Button></Link>
      </div>

      <Card className="p-0 overflow-hidden">
        <div className="p-4 border-b border-border flex flex-col sm:flex-row gap-3 sm:items-center sm:justify-between">
          <div className="relative flex-1 max-w-md">
            <Search className="h-4 w-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" />
            <Input value={query} onChange={e => { setPage(1); setQuery(e.target.value) }} placeholder="Search by URL or title…" className="h-9 pl-9 bg-muted/30 border-transparent" />
          </div>
          <Select value={status} onValueChange={(v) => { setPage(1); setStatus(v) }}>
            <SelectTrigger className="h-9 w-44"><SelectValue /></SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All statuses</SelectItem>
              <SelectItem value="completed">Completed</SelectItem>
              <SelectItem value="processing">Processing</SelectItem>
              <SelectItem value="failed">Failed</SelectItem>
            </SelectContent>
          </Select>
        </div>

        <Table>
          <TableHeader>
            <TableRow className="hover:bg-transparent">
              <TableHead>Title</TableHead>
              <TableHead>Platform</TableHead>
              <TableHead>Status</TableHead>
              <TableHead className="text-right">Score</TableHead>
              <TableHead className="text-right">Created</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {isLoading && Array.from({ length: 6 }).map((_, i) => (
              <TableRow key={i}><TableCell colSpan={5}><Skeleton className="h-8 w-full" /></TableCell></TableRow>
            ))}
            {!isLoading && data?.rows.length === 0 && (
              <TableRow><TableCell colSpan={5}>
                <div className="py-12 grid place-items-center text-center">
                  <div className="h-10 w-10 rounded-lg bg-muted grid place-items-center mb-3"><FileSearch className="h-5 w-5 text-muted-foreground" /></div>
                  <p className="text-sm font-medium">No analyses match your filters</p>
                  <p className="text-xs text-muted-foreground mt-1">Try clearing the search or status filter.</p>
                </div>
              </TableCell></TableRow>
            )}
            {!isLoading && data?.rows.map((r) => {
              const ad = AD_TYPES.find(a => a.value === r.adType)
              const s = STATUS_BADGE[r.status]
              return (
                <TableRow key={r.id} className="cursor-pointer">
                  <TableCell>
                    <Link href={`/dashboard/analysis/${r.id}`} className="block">
                      <p className="font-medium text-sm">{r.title}</p>
                      <p className="text-xs text-muted-foreground">{r.url}</p>
                    </Link>
                  </TableCell>
                  <TableCell>
                    {ad && <span className="inline-flex items-center gap-1.5 text-sm text-muted-foreground"><ad.icon className="h-3.5 w-3.5" /> {ad.label}</span>}
                  </TableCell>
                  <TableCell><Badge variant="outline" className={s.className}>{s.label}</Badge></TableCell>
                  <TableCell className="text-right tabular-nums font-semibold">{r.score ?? <span className="text-muted-foreground font-normal">—</span>}</TableCell>
                  <TableCell className="text-right text-sm text-muted-foreground">{formatDistanceToNow(new Date(r.createdAt), { addSuffix: true })}</TableCell>
                </TableRow>
              )
            })}
          </TableBody>
        </Table>

        <div className="p-4 border-t border-border flex items-center justify-between text-xs text-muted-foreground">
          <span>{data ? `${data.total} total` : '—'}</span>
          <div className="flex items-center gap-2">
            <Button variant="outline" size="icon" className="h-8 w-8" disabled={page <= 1} onClick={() => setPage(p => p - 1)}><ChevronLeft className="h-3.5 w-3.5" /></Button>
            <span className="tabular-nums">Page {page} / {totalPages}</span>
            <Button variant="outline" size="icon" className="h-8 w-8" disabled={page >= totalPages} onClick={() => setPage(p => p + 1)}><ChevronRight className="h-3.5 w-3.5" /></Button>
          </div>
        </div>
      </Card>
    </div>
  )
}
