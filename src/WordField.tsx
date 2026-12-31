import { useEffect, useRef } from 'react'
import type { CSSProperties } from 'react'
import type { Layout, PlacedWord } from './layout/types'

type WordFieldProps = {
  layout: Layout
}

function wordStyle(word: PlacedWord, layout: Layout): CSSProperties {
  return {
    left: `${(word.x / layout.width) * 100}%`,
    top: `${(word.y / layout.height) * 100}%`,
    ['--word-size' as string]: String(word.size),
    ['--peak' as string]: String(word.peak / 255),
    ['--still' as string]: String(word.still / 255),
    ['--phase' as string]: String(word.phase),
    ['--drift' as string]: `${word.drift}px`,
    ['--dur' as string]: `${3.6 / word.speed}s`,
    ['--depth' as string]: String(0.35 + word.size / 80),
  }
}

export function WordField({ layout }: WordFieldProps) {
  const fieldRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const field = fieldRef.current
    if (!field) return
    const motion = window.matchMedia('(prefers-reduced-motion: reduce)')
    const fine = window.matchMedia('(pointer: fine)')
    if (motion.matches || !fine.matches) return

    let frame = 0
    const onMove = (event: PointerEvent) => {
      cancelAnimationFrame(frame)
      frame = requestAnimationFrame(() => {
        const x = (event.clientX / window.innerWidth - 0.5) * 2
        const y = (event.clientY / window.innerHeight - 0.5) * 2
        field.style.setProperty('--px', x.toFixed(3))
        field.style.setProperty('--py', y.toFixed(3))
      })
    }
    window.addEventListener('pointermove', onMove)
    return () => {
      cancelAnimationFrame(frame)
      window.removeEventListener('pointermove', onMove)
    }
  }, [])

  return (
    <div className="words" ref={fieldRef}>
      {layout.words.map((word) => (
        <span
          key={word.text}
          className={`word tone-${word.tone}`}
          style={wordStyle(word, layout)}
        >
          <span className="word-drift">{word.text}</span>
        </span>
      ))}
    </div>
  )
}
