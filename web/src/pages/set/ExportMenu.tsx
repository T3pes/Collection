import * as Menu from '@radix-ui/react-dropdown-menu';
import { ChevronDown, ClipboardCopy, Download, FileSpreadsheet, ListOrdered } from 'lucide-react';
import { exportCsv, exportExcel, exportNumericList, numericList } from '../../lib/export';
import type { CardView } from '../../lib/types';
import { useToast } from '../../ui/components';

interface Props {
  cards: CardView[];
  /** cosa si sta esportando, es. "mancanti", "possedute" */
  label: string;
  title: string;
  baseName: string;
  rarity: (r: string | null) => string;
}

/** Menu "Esporta" (Radix): CSV, Excel, lista numerica, copia negli appunti */
export function ExportMenu({ cards, label, title, baseName, rarity }: Props) {
  const toast = useToast();

  const items = [
    { icon: Download, text: 'CSV', hint: 'Excel, Google Sheets', act: () => exportCsv(cards, baseName, rarity) },
    { icon: FileSpreadsheet, text: 'Excel', hint: 'file .xls', act: () => exportExcel(cards, baseName, rarity) },
    { icon: ListOrdered, text: 'Lista numerica', hint: 'numeri per rarità e versione (.txt)', act: () => exportNumericList(cards, title, baseName, rarity) },
    {
      icon: ClipboardCopy,
      text: 'Copia lista',
      hint: 'da incollare in chat o annunci',
      act: async () => {
        try {
          await navigator.clipboard.writeText(numericList(cards, title, rarity));
          toast({ text: 'Lista copiata negli appunti' });
        } catch {
          toast({ text: 'Copia non riuscita', tone: 'error' });
        }
      },
    },
  ];

  return (
    <Menu.Root modal={false}>
      <Menu.Trigger
        disabled={!cards.length}
        className="group flex h-10 shrink-0 items-center gap-2 whitespace-nowrap rounded-full border border-ink/10 bg-ink/5 px-4 text-sm font-semibold text-ink/85 outline-none transition hover:bg-ink/10 focus-visible:ring-2 focus-visible:ring-accent/60 disabled:pointer-events-none disabled:opacity-40 data-[state=open]:bg-ink/10"
      >
        <Download className="size-4" /> Esporta {label}
        <span className="rounded-full bg-ink/10 px-1.5 text-[10px] tabular-nums">{cards.length}</span>
        <ChevronDown className="size-4 transition group-data-[state=open]:rotate-180" />
      </Menu.Trigger>
      <Menu.Portal>
        <Menu.Content align="end" sideOffset={8} collisionPadding={8} className="menu-content w-64">
          {items.map(({ icon: Icon, text, hint, act }) => (
            <Menu.Item key={text} onSelect={() => void act()} className="menu-item gap-3 py-2.5">
              <Icon className="size-4 shrink-0 text-accent" />
              <span>
                <span className="block text-sm font-semibold">{text}</span>
                <span className="block text-xs text-ink/50">{hint}</span>
              </span>
            </Menu.Item>
          ))}
        </Menu.Content>
      </Menu.Portal>
    </Menu.Root>
  );
}
