import { useWindowVirtualizer } from '@tanstack/react-virtual';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import type { CardGroup, CardView, Collection } from '../../lib/types';
import { CardTile } from './CardTile';

interface Props {
  groups: CardGroup[];
  collection?: Collection;
  onOpen: (g: CardGroup) => void;
  onToggle: (v: CardView) => void;
}

/** Proporzioni della carta (63×88 mm) + spazio per numero, nome, rarità e chip */
const CARD_RATIO = 88 / 63;
const TILE_EXTRA = 104;

/**
 * Griglia della galleria virtualizzata: nel DOM ci sono solo le righe visibili
 * (più qualcuna di scorta), così anche i set da 200+ carte scorrono fluidi.
 */
export function CardGrid({ groups, collection, onOpen, onToggle }: Props) {
  const ref = useRef<HTMLDivElement>(null);
  const [width, setWidth] = useState(0);
  const [wide, setWide] = useState(() => typeof window !== 'undefined' && window.innerWidth >= 640);
  const [offset, setOffset] = useState(0);
  // animazione di entrata solo al primo caricamento, non mentre si scorre
  const [intro, setIntro] = useState(true);
  useEffect(() => {
    const t = setTimeout(() => setIntro(false), 1300);
    return () => clearTimeout(t);
  }, []);

  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    const measure = () => {
      setWidth(el.clientWidth);
      setWide(window.innerWidth >= 640);
      setOffset(el.getBoundingClientRect().top + window.scrollY);
    };
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    ro.observe(document.body);
    return () => ro.disconnect();
  }, []);

  const minCol = wide ? 178 : 150;
  const colGap = wide ? 24 : 20;
  const rowGap = wide ? 36 : 28;
  const cols = Math.max(1, Math.floor((width + colGap) / (minCol + colGap)));
  const rows = Math.ceil(groups.length / cols);
  const tileW = width ? (width - (cols - 1) * colGap) / cols : minCol;

  const virtualizer = useWindowVirtualizer({
    count: rows,
    estimateSize: () => Math.round(tileW * CARD_RATIO + TILE_EXTRA),
    overscan: 3,
    gap: rowGap,
    scrollMargin: offset,
  });

  // se cambiano colonne o larghezza, le altezze stimate vanno rifatte
  useEffect(() => virtualizer.measure(), [cols, tileW, virtualizer]);

  return (
    <div ref={ref} className="relative" style={{ height: virtualizer.getTotalSize() }}>
      {virtualizer.getVirtualItems().map((row) => (
        <div
          key={row.key}
          data-index={row.index}
          ref={virtualizer.measureElement}
          className="card-row absolute inset-x-0 top-0 grid"
          style={{ transform: `translateY(${row.start - virtualizer.options.scrollMargin}px)`, gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))`, columnGap: colGap }}
        >
          {groups.slice(row.index * cols, row.index * cols + cols).map((g, i) => (
            <CardTile key={g.key} group={g} index={row.index * cols + i} intro={intro} collection={collection} onOpen={onOpen} onToggle={onToggle} />
          ))}
        </div>
      ))}
    </div>
  );
}
