import { useEffect, useState } from 'react'
import { Figure } from './Figure'
import { Masthead } from './Masthead'
import { WordField } from './WordField'
import { LAYOUTS, layoutKindFromViewport } from './layout/pick'
import type { LayoutKind } from './layout/types'

function readKind(): LayoutKind {
  return layoutKindFromViewport(window.innerWidth, window.innerHeight)
}

export function App() {
  const [kind, setKind] = useState<LayoutKind>(readKind)

  useEffect(() => {
    const update = () => setKind(readKind())
    window.addEventListener('resize', update)
    return () => window.removeEventListener('resize', update)
  }, [])

  const layout = LAYOUTS[kind]

  return (
    <div className="site" data-layout={kind}>
      <Figure kind={kind} />
      <WordField layout={layout} />
      <Masthead />
    </div>
  )
}
