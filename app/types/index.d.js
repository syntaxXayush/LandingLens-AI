// jsconfig.json picks this up so `import { ... } from '@/types'` resolves cleanly
// even though the file only contains JSDoc typedefs (no runtime exports).
//
// Mirror file kept in sync with /app/types/index.js so the entry path remains
// `@/types` (no /index needed).
export * from './index'
