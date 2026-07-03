import { create } from 'zustand'

export const useAnalysisStore = create((set) => ({
  draft: { adType: 'google', adCopy: '', landingUrl: '', competitorUrl: '', screenshot: null },
  setDraft: (patch) => set((s) => ({ draft: { ...s.draft, ...patch } })),
  resetDraft: () => set({ draft: { adType: 'google', adCopy: '', landingUrl: '', competitorUrl: '', screenshot: null } }),
}))
