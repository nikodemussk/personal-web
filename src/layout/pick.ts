import { desktopLayout } from './desktopLayout'
import { phoneLayout } from './phoneLayout'
import type { Layout, LayoutKind } from './types'

export const LAYOUTS: Record<LayoutKind, Layout> = {
  desktop: desktopLayout,
  phone: phoneLayout,
}

export function layoutKindFromViewport(width: number, height: number): LayoutKind {
  return height > width || width < 800 ? 'phone' : 'desktop'
}
