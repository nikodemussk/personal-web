import { PLATE } from './content'
import type { LayoutKind } from './layout/types'

type FigureProps = {
  kind: LayoutKind
}

export function Figure({ kind }: FigureProps) {
  const src = `${import.meta.env.BASE_URL}${PLATE[kind]}`
  return (
    <div className="figure" aria-hidden="true">
      <img src={src} alt="" />
    </div>
  )
}
