import Link from 'next/link'
import { Button } from '@/components/ui/button'
import { ArrowLeft, Search } from 'lucide-react'

export default function NotFound() {
  return (
    <div className="min-h-screen grid place-items-center px-6">
      <div className="text-center max-w-md">
        <div className="mx-auto h-14 w-14 rounded-xl border border-border bg-muted/40 grid place-items-center mb-6">
          <Search className="h-6 w-6 text-muted-foreground" />
        </div>
        <p className="font-mono text-xs text-muted-foreground">404 · Not found</p>
        <h1 className="mt-3 text-3xl font-semibold tracking-tight">This page doesn’t exist.</h1>
        <p className="mt-3 text-muted-foreground leading-relaxed">The link may be broken, or the page may have been moved.</p>
        <div className="mt-7 flex items-center justify-center gap-3">
          <Link href="/"><Button variant="outline" className="gap-2"><ArrowLeft className="h-4 w-4" /> Home</Button></Link>
          <Link href="/dashboard"><Button>Go to dashboard</Button></Link>
        </div>
      </div>
    </div>
  )
}
