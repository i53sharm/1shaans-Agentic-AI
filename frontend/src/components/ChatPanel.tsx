import { useState, useRef, useEffect } from 'react'
import { Send, Loader2, Trash2, Sparkles } from 'lucide-react'
import { api } from '../api/client'
import type { ChatMessage } from '../types'
import { MessageBubble } from './MessageBubble'

const SUGGESTIONS = [
  'Find 2-bed condos under $850k in Toronto',
  'Run comps and pricing strategy for LST-1002',
  'Which listings are stale and need price cuts?',
  'Match a buyer with $1.2M budget wanting 3+ beds',
  'How is the Toronto market right now?',
  'Summarize our active inventory',
]

interface ChatPanelProps {
  initialQuestion?: string
  onQuestionConsumed?: () => void
}

export function ChatPanel({ initialQuestion, onQuestionConsumed }: ChatPanelProps) {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: 'assistant',
        content:
          "Hi — I'm your listing copilot. Ask for comps, pricing strategy, buyer matches, market context, or stale-listing outreach. Try \"Comps for LST-1002\" or \"2-bed condos under $850k\".",
    },
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const bottomRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  useEffect(() => {
    if (initialQuestion) {
      sendMessage(initialQuestion)
      onQuestionConsumed?.()
    }
  }, [initialQuestion])

  async function sendMessage(text: string) {
    const trimmed = text.trim()
    if (!trimmed || loading) return

    const userMessage: ChatMessage = { role: 'user', content: trimmed }
    setMessages((prev) => [...prev, userMessage])
    setInput('')
    setLoading(true)

    try {
      const history = messages
        .filter((m) => m.role === 'user' || m.role === 'assistant')
        .map((m) => ({ role: m.role, content: m.content }))

      const result = await api.chat(trimmed, history)

      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          content: result.response,
          toolExecutions: result.tool_executions,
          plan: result.plan,
          metadata: result.metadata,
        },
      ])
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          content: `Sorry, I encountered an error: ${err instanceof Error ? err.message : 'Unknown error'}. Make sure the backend and Ollama are running.`,
        },
      ])
    } finally {
      setLoading(false)
    }
  }

  function handleClear() {
    setMessages([
      {
        role: 'assistant',
        content: 'Conversation cleared. Ask about listings, comps, or buyers.',
      },
    ])
  }

  return (
    <div className="flex flex-col h-full">
      <div className="flex items-center justify-between px-8 py-5 border-b border-slate-800">
        <div>
          <h2 className="text-xl font-bold text-white flex items-center gap-2">
            <Sparkles className="w-5 h-5 text-brand-400" />
            Agent Copilot
          </h2>
          <p className="text-xs text-slate-500 mt-0.5">
            Comps, pricing, buyer matching, stale-listing outreach
          </p>
        </div>
        <button
          onClick={handleClear}
          className="flex items-center gap-2 px-3 py-2 text-xs text-slate-500 hover:text-slate-300 rounded-lg hover:bg-slate-800/50 transition-colors"
        >
          <Trash2 className="w-3.5 h-3.5" />
          Clear
        </button>
      </div>

      <div className="flex-1 overflow-y-auto px-8 py-6 space-y-6">
        {messages.map((msg, i) => (
          <MessageBubble key={i} message={msg} />
        ))}

        {loading && (
          <div className="flex items-center gap-3 text-sm text-slate-500 animate-fade-in">
            <Loader2 className="w-4 h-4 animate-spin text-brand-400" />
            Planning, executing tools, and analyzing...
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {messages.length <= 1 && (
        <div className="px-8 pb-4">
          <div className="flex flex-wrap gap-2">
            {SUGGESTIONS.map((s) => (
              <button
                key={s}
                onClick={() => sendMessage(s)}
                className="text-xs px-3 py-2 rounded-full border border-slate-800 text-slate-400 hover:text-brand-400 hover:border-brand-500/30 transition-colors"
              >
                {s}
              </button>
            ))}
          </div>
        </div>
      )}

      <div className="px-8 py-5 border-t border-slate-800">
        <form
          onSubmit={(e) => {
            e.preventDefault()
            sendMessage(input)
          }}
          className="flex gap-3"
        >
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about listings, comps, buyers, market..."
            disabled={loading}
            className="flex-1 bg-surface-900 border border-slate-800 rounded-xl px-4 py-3 text-sm text-slate-200 placeholder:text-slate-600 focus:outline-none focus:border-brand-500/50 focus:ring-1 focus:ring-brand-500/20 transition-all disabled:opacity-50"
          />
          <button
            type="submit"
            disabled={loading || !input.trim()}
            className="px-5 py-3 bg-brand-500 hover:bg-brand-600 disabled:opacity-40 disabled:cursor-not-allowed rounded-xl transition-colors flex items-center gap-2 text-sm font-medium text-white"
          >
            <Send className="w-4 h-4" />
          </button>
        </form>
      </div>
    </div>
  )
}
