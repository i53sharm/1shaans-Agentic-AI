import {
  Home,
  LayoutDashboard,
  MessageSquare,
  Sparkles,
  Wrench,
} from 'lucide-react'

type View = 'dashboard' | 'chat' | 'tools'

interface SidebarProps {
  activeView: View
  onViewChange: (view: View) => void
  modelName?: string
  dataSource?: string
}

const navItems: { id: View; label: string; icon: typeof Home }[] = [
  { id: 'dashboard', label: 'Listings', icon: LayoutDashboard },
  { id: 'chat', label: 'Agent Copilot', icon: MessageSquare },
  { id: 'tools', label: 'Tools', icon: Wrench },
]

export function Sidebar({ activeView, onViewChange, modelName, dataSource }: SidebarProps) {
  return (
    <aside className="w-64 shrink-0 flex flex-col border-r border-slate-800 bg-surface-950">
      <div className="p-6 border-b border-slate-800">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-brand-500/10 border border-brand-500/20 flex items-center justify-center">
            <Home className="w-5 h-5 text-brand-400" />
          </div>
          <div>
            <h1 className="font-semibold text-white text-sm">Listing Copilot</h1>
            <p className="text-xs text-slate-500">For real estate agents</p>
          </div>
        </div>
      </div>

      <nav className="flex-1 p-4 space-y-1">
        {navItems.map(({ id, label, icon: Icon }) => (
          <button
            key={id}
            onClick={() => onViewChange(id)}
            className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-medium transition-all duration-200 ${
              activeView === id
                ? 'bg-brand-500/10 text-brand-400 border border-brand-500/20'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50'
            }`}
          >
            <Icon className="w-4 h-4" />
            {label}
          </button>
        ))}
      </nav>

      <div className="p-4 border-t border-slate-800">
        <div className="glass-panel p-4 space-y-2">
          <div className="flex items-center gap-2 text-xs text-slate-400">
            <Sparkles className="w-3.5 h-3.5 text-brand-400" />
            {modelName || 'mistral'}
          </div>
          <p className="text-xs text-slate-500">
            Data: <span className="text-slate-300">{dataSource || 'mock'}</span>
          </p>
        </div>
      </div>
    </aside>
  )
}

export type { View }
