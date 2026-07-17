import { useCallback, useEffect, useState } from 'react'
import { api } from './api/client'
import type { InventorySummary, Listing, MarketOverview, ToolSchema } from './types'
import { Sidebar, type View } from './components/Sidebar'
import { Dashboard } from './components/Dashboard'
import { ChatPanel } from './components/ChatPanel'
import { ToolsView } from './components/ToolsView'

export default function App() {
  const [view, setView] = useState<View>('dashboard')
  const [listings, setListings] = useState<Listing[]>([])
  const [market, setMarket] = useState<MarketOverview | null>(null)
  const [inventory, setInventory] = useState<InventorySummary | null>(null)
  const [tools, setTools] = useState<ToolSchema[]>([])
  const [modelName, setModelName] = useState('mistral')
  const [dataSource, setDataSource] = useState('mock')
  const [loading, setLoading] = useState(true)
  const [pendingQuestion, setPendingQuestion] = useState<string | undefined>()

  useEffect(() => {
    async function load() {
      try {
        const [healthRes, listingsRes, marketRes, inventoryRes, toolsRes] = await Promise.all([
          api.health(),
          api.getListings(),
          api.getMarket('Toronto'),
          api.getInventory(),
          api.getTools(),
        ])
        setModelName(healthRes.model)
        setDataSource(healthRes.data_source || listingsRes.source || 'mock')
        setListings(listingsRes.listings)
        setMarket(marketRes)
        setInventory(inventoryRes)
        setTools(toolsRes.tools)
      } catch {
        // Backend may not be running
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [])

  const handleAskQuestion = useCallback((question: string) => {
    setPendingQuestion(question)
    setView('chat')
  }, [])

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar
        activeView={view}
        onViewChange={setView}
        modelName={modelName}
        dataSource={dataSource}
      />

      <main className="flex-1 overflow-hidden bg-surface-950">
        {view === 'dashboard' && (
          <Dashboard
            listings={listings}
            market={market}
            inventory={inventory}
            loading={loading}
            onAskQuestion={handleAskQuestion}
          />
        )}
        {view === 'chat' && (
          <ChatPanel
            initialQuestion={pendingQuestion}
            onQuestionConsumed={() => setPendingQuestion(undefined)}
          />
        )}
        {view === 'tools' && <ToolsView tools={tools} loading={loading} />}
      </main>
    </div>
  )
}
