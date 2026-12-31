export type LayoutKind = 'desktop' | 'phone'
export type Tone = 'light' | 'dark' | 'muted'
export type Speed = 1 | 2

export type PlacedWord = {
  readonly text: string
  readonly x: number
  readonly y: number
  readonly size: number
  readonly tone: Tone
  readonly still: number
  readonly peak: number
  readonly phase: number
  readonly speed: Speed
  readonly drift: number
}

export type Layout = {
  readonly kind: LayoutKind
  readonly width: number
  readonly height: number
  readonly words: readonly PlacedWord[]
}
