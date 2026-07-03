import Link from 'next/link'
import { cn } from '@/lib/utils'

export function Logo({ className, href = '/' }) {
  return (
    <Link href={href} className={cn('flex items-center gap-2 group', className)}>
      <div className="relative h-7 w-7 rounded-md bg-gradient-to-br from-primary to-blue-700 grid place-items-center shadow-sm shadow-primary/30">
        <div className="absolute inset-[3px] rounded-[5px] border border-white/30" />
        <div className="h-1.5 w-1.5 rounded-full bg-white" />
      </div>
      <span className="font-semibold tracking-tight text-[15px]">LandingLens<span className="text-primary"> AI</span></span>
    </Link>
  )
}
