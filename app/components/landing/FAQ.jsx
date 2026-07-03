'use client'
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from '@/components/ui/accordion'

const faqs = [
  { q: 'How accurate is the AI analysis?', a: 'Findings include a confidence score and pixel-level evidence. In benchmark tests against senior CRO consultants, top-priority issues matched 89% of the time.' },
  { q: 'Which ad platforms are supported?', a: 'Google, Facebook, Instagram, LinkedIn, TikTok, and X. The audit adapts to each platform’s creative conventions and click intent patterns.' },
  { q: 'Do you need access to my landing page?', a: 'Just a public URL. We render the page in a sandboxed browser to capture both content and visual hierarchy.' },
  { q: 'Can I export the report?', a: 'Yes — PDF, Notion, and shared link. Comments and team assignments are coming soon.' },
  { q: 'Is my ad data private?', a: 'We never train on customer data, and you can purge any analysis from your workspace at any time.' },
]

export function FAQ() {
  return (
    <section id="faq" className="py-24 sm:py-32 border-t border-border">
      <div className="container max-w-3xl">
        <div className="text-center">
          <p className="text-xs uppercase tracking-wider text-primary font-medium">FAQ</p>
          <h2 className="mt-3 text-3xl sm:text-4xl font-semibold tracking-tight">Common questions</h2>
        </div>
        <Accordion type="single" collapsible className="mt-10 divide-y divide-border border-y border-border">
          {faqs.map((f, i) => (
            <AccordionItem key={i} value={`f${i}`} className="border-0">
              <AccordionTrigger className="py-5 text-left font-medium hover:no-underline">{f.q}</AccordionTrigger>
              <AccordionContent className="pb-5 text-muted-foreground leading-relaxed">{f.a}</AccordionContent>
            </AccordionItem>
          ))}
        </Accordion>
      </div>
    </section>
  )
}
