import './globals.css'
import { GeistSans } from 'geist/font/sans'
import { GeistMono } from 'geist/font/mono'
import { Providers } from './providers'

export const metadata = {
  title: 'LandingLens AI — Find why your ads don\u2019t convert',
  description: 'AI-powered ad-to-landing-page consistency analysis. Get actionable evidence, scores, and experiments that lift conversion.',
  icons: { icon: '/favicon.ico' },
}

export default function RootLayout({ children }) {
  return (
    <html lang="en" suppressHydrationWarning className={`${GeistSans.variable} ${GeistMono.variable}`}>
      <body className="font-sans bg-background text-foreground">
        <Providers>{children}</Providers>
      </body>
    </html>
  )
}
