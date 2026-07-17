import { Wrench } from 'lucide-react'
import type { ToolSchema } from '../types'

interface ToolsViewProps {
  tools: ToolSchema[]
  loading: boolean
}

export function ToolsView({ tools, loading }: ToolsViewProps) {
  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin" />
      </div>
    )
  }

  return (
    <div className="p-8 space-y-6 overflow-y-auto h-full">
      <div>
        <h2 className="text-2xl font-bold text-white flex items-center gap-2">
          <Wrench className="w-6 h-6 text-brand-400" />
          Agent Tools
        </h2>
        <p className="text-slate-500 mt-1">
          {tools.length} specialized tools the AI agent can call autonomously
        </p>
      </div>

      <div className="grid gap-4">
        {tools.map((tool) => {
          const props = (tool.parameters as { properties?: Record<string, { type?: string; enum?: string[]; default?: unknown }> }).properties || {}
          const paramEntries = Object.entries(props)

          return (
            <div key={tool.name} className="glass-panel p-5">
              <code className="text-sm font-mono text-brand-400">{tool.name}</code>
              <p className="text-sm text-slate-400 mt-2">{tool.description}</p>

              {paramEntries.length > 0 && (
                <div className="mt-4 flex flex-wrap gap-2">
                  {paramEntries.map(([name, schema]) => (
                    <span
                      key={name}
                      className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-surface-950 border border-slate-800 text-xs font-mono text-slate-400"
                    >
                      {name}
                      {schema.enum && (
                        <span className="text-slate-600">
                          ({schema.enum.slice(0, 2).join('|')}...)
                        </span>
                      )}
                    </span>
                  ))}
                </div>
              )}
            </div>
          )
        })}
      </div>
    </div>
  )
}
