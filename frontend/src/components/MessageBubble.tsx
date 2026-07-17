import ReactMarkdown from 'react-markdown'
import { Bot, User } from 'lucide-react'
import type { ChatMessage } from '../types'
import { ToolExecutionView } from './ToolExecutionView'

interface MessageBubbleProps {
  message: ChatMessage
}

export function MessageBubble({ message }: MessageBubbleProps) {
  const isUser = message.role === 'user'

  return (
    <div className={`flex gap-3 animate-fade-in ${isUser ? 'flex-row-reverse' : ''}`}>
      <div
        className={`w-8 h-8 rounded-lg flex items-center justify-center shrink-0 ${
          isUser
            ? 'bg-brand-500/10 border border-brand-500/20'
            : 'bg-slate-800 border border-slate-700'
        }`}
      >
        {isUser ? (
          <User className="w-4 h-4 text-brand-400" />
        ) : (
          <Bot className="w-4 h-4 text-slate-400" />
        )}
      </div>

      <div className={`flex-1 max-w-[85%] ${isUser ? 'text-right' : ''}`}>
        <div
          className={`inline-block rounded-2xl px-4 py-3 text-sm leading-relaxed ${
            isUser
              ? 'bg-brand-500/10 border border-brand-500/20 text-slate-200'
              : 'bg-surface-900 border border-slate-800 text-slate-300'
          }`}
        >
          {isUser ? (
            <p>{message.content}</p>
          ) : (
            <div className="prose prose-invert prose-sm max-w-none prose-p:my-1 prose-ul:my-1 prose-li:my-0">
              <ReactMarkdown>{message.content}</ReactMarkdown>
            </div>
          )}
        </div>

        {!isUser && message.toolExecutions && message.toolExecutions.length > 0 && (
          <ToolExecutionView
            executions={message.toolExecutions}
            plan={message.plan}
          />
        )}

        {!isUser && message.metadata?.elapsed_ms != null && (
          <p className="text-[10px] text-slate-600 mt-1.5 ml-1">
            {(Number(message.metadata.elapsed_ms) / 1000).toFixed(1)}s
          </p>
        )}
      </div>
    </div>
  )
}
