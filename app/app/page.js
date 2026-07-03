import { MarketingNav } from '@/components/landing/MarketingNav'
import { Hero } from '@/components/landing/Hero'
import { Logos } from '@/components/landing/Logos'
import { Features } from '@/components/landing/Features'
import { HowItWorks } from '@/components/landing/HowItWorks'
import { Testimonials } from '@/components/landing/Testimonials'
import { FAQ } from '@/components/landing/FAQ'
import { CTASection } from '@/components/landing/CTASection'
import { Footer } from '@/components/landing/Footer'

const App = () => (
  <div className="min-h-screen flex flex-col">
    <MarketingNav />
    <main className="flex-1">
      <Hero />
      <Logos />
      <Features />
      <HowItWorks />
      <Testimonials />
      <FAQ />
      <CTASection />
    </main>
    <Footer />
  </div>
)

export default App
