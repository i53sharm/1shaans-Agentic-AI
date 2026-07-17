import { CheckCircle2, Clock, XCircle, ChevronDown, ChevronRight } from 'lucide-react'
import { useState } from 'react'
import type { ToolExecution } from '../types'

interface ToolExecutionViewProps {
  executions: ToolExecution[]
  plan?: Record<string, unknown>
}

export function ToolExecutionView({ executions, plan }: ToolExecutionViewProps) {
  const [expanded, setExpanded] = useState(true)

  if (!executions.length) return null

  const planningMethod = (plan?.planning_method as string) || 'unknown'

  return (
    <div className="mt-3 border border-slate-800 rounded-xl overflow-hidden bg-surface-950/50">
      <button
        onClick={() => setExpanded(!expanded)}
        className="w-full flex items-center justify-between px-4 py-2.5 text-xs text-slate-400 hover:text-slate-300 transition-colors"
      >
        <span className="flex items-center gap-2">
          {expanded ? <ChevronDown className="w-3.5 h-3.5" /> : <ChevronRight className="w-3.5 h-3.5" />}
          {executions.length} tool{executions.length !== 1 ? 's' : ''} executed
          <span className="text-slate-600">·</span>
          <span className="text-brand-400/70">{planningMethod} planning</span>
        </span>
        <span className="text-slate-600">
          {executions.reduce((sum, t) => sum + t.duration_ms, 0)}ms
        </span>
      </button>

      {expanded && (
        <div className="px-4 pb-3 space-y-2">
          {executions.map((exec, i) => (
            <div
              key={i}
              className="flex items-start gap-3 p-3 rounded-lg bg-surface-900/80 border border-slate-800/50"
            >
              {exec.success ? (
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
              ) : (
                <XCircle className="w-4 h-4 text-red-400 shrink-0 mt-0.5" />
              )}
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2">
                  <code className="text-xs font-mono text-brand-400">{exec.tool}</code>
                  <span className="flex items-center gap-1 text-[10px] text-slate-600">
                    <Clock className="w-3 h-3" />
                    {exec.duration_ms}ms
                  </span>
                </div>
                {Object.keys(exec.params).length > 0 && (
                  <p className="text-[11px] text-slate-500 mt-1 font-mono truncate">
                    {JSON.stringify(exec.params)}
                  </p>
                )}
                {exec.error && (
                  <p className="text-[11px] text-red-400 mt-1">{exec.error}</p>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
