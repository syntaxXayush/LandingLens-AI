import Link from 'next/link'
import { Logo } from '@/components/layout/Logo'

export function Footer() {
  return (
    <footer className="border-t border-border">
      <div className="container max-w-6xl py-12 grid sm:grid-cols-2 md:grid-cols-4 gap-8">
        <div className="space-y-3">
          <Logo />
          <p className="text-sm text-muted-foreground leading-relaxed max-w-xs">AI-powered ad-to-landing-page consistency audits for growth teams that ship fast.</p>
        </div>
        <FooterCol title="Product" links={[['Dashboard', '/dashboard'], ['New analysis', '/dashboard/new'], ['History', '/dashboard/history']]} />
        <FooterCol title="Company" links={[['About', '#'], ['Careers', '#'], ['Contact', '#']]} />
        <FooterCol title="Legal" links={[['Privacy', '#'], ['Terms', '#'], ['Security', '#']]} />
      </div>
      <div className="border-t border-border">
        <div className="container max-w-6xl py-5 flex items-center justify-between text-xs text-muted-foreground">
          <span>© {new Date().getFullYear()} LandingLens AI · Crafted for growth teams.</span>
          <span className="font-mono">v0.1.0</span>
        </div>
      </div>
    </footer>
  )
}

function FooterCol({ title, links }) {
  return (
    <div>
      <p className="text-sm font-medium">{title}</p>
      <ul className="mt-3 space-y-2">
        {links.map(([l, h]) => (
          <li key={l}><Link href={h} className="text-sm text-muted-foreground hover:text-foreground transition-colors">{l}</Link></li>
        ))}
      </ul>
    </div>
  )
}
