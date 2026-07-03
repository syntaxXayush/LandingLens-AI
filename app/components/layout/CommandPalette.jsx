'use client'
import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import {
  CommandDialog, CommandEmpty, CommandGroup, CommandInput,
  CommandItem, CommandList, CommandSeparator, CommandShortcut
} from '@/components/ui/command'
import { LayoutDashboard, Sparkles, History, Settings, Sun, Moon, Home, FileText } from 'lucide-react'
import { useTheme } from 'next-themes'

export function CommandPalette() {
  const [open, setOpen] = useState(false)
  const router = useRouter()
  const { setTheme } = useTheme()

  useEffect(() => {
    const handler = (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault(); setOpen((o) => !o)
      }
    }
    window.addEventListener('keydown', handler)
    return () => window.removeEventListener('keydown', handler)
  }, [])

  const go = (path) => { setOpen(false); router.push(path) }

  return (
    <CommandDialog open={open} onOpenChange={setOpen}>
      <CommandInput placeholder="Type a command or search…" />
      <CommandList>
        <CommandEmpty>No results found.</CommandEmpty>
        <CommandGroup heading="Navigation">
          <CommandItem onSelect={() => go('/')}><Home className="mr-2 h-4 w-4" />Home<CommandShortcut>G H</CommandShortcut></CommandItem>
          <CommandItem onSelect={() => go('/dashboard')}><LayoutDashboard className="mr-2 h-4 w-4" />Dashboard<CommandShortcut>G D</CommandShortcut></CommandItem>
          <CommandItem onSelect={() => go('/dashboard/new')}><Sparkles className="mr-2 h-4 w-4" />New analysis<CommandShortcut>N</CommandShortcut></CommandItem>
          <CommandItem onSelect={() => go('/dashboard/history')}><History className="mr-2 h-4 w-4" />History</CommandItem>
          <CommandItem onSelect={() => go('/dashboard/settings')}><Settings className="mr-2 h-4 w-4" />Settings</CommandItem>
        </CommandGroup>
        <CommandSeparator />
        <CommandGroup heading="Actions">
          <CommandItem onSelect={() => go('/dashboard/analysis/an_8f3a92')}><FileText className="mr-2 h-4 w-4" />Open latest report</CommandItem>
        </CommandGroup>
        <CommandSeparator />
        <CommandGroup heading="Theme">
          <CommandItem onSelect={() => { setTheme('light'); setOpen(false) }}><Sun className="mr-2 h-4 w-4" />Light</CommandItem>
          <CommandItem onSelect={() => { setTheme('dark'); setOpen(false) }}><Moon className="mr-2 h-4 w-4" />Dark</CommandItem>
        </CommandGroup>
      </CommandList>
    </CommandDialog>
  )
}
