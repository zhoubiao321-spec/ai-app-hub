import { useState } from 'react'
import ChatWindow from './components/ChatWindow'
import AppList from './components/AppList'

type Tab = 'chat' | 'apps'

function App() {
  const [activeTab, setActiveTab] = useState<Tab>('chat')

  return (
    <div className="h-screen flex flex-col bg-gray-50">
      <header className="bg-white border-b border-gray-100 px-4 py-3 flex items-center justify-between flex-shrink-0">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary-500 to-primary-700 flex items-center justify-center text-white font-bold text-sm">
            AI
          </div>
          <div>
            <h1 className="font-bold text-gray-900 text-base">AI应用枢纽</h1>
            <p className="text-xs text-gray-400">智能路由你的需求</p>
          </div>
        </div>
        <nav className="flex bg-gray-100 rounded-lg p-0.5">
          <button
            onClick={() => setActiveTab('chat')}
            className={`px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${
              activeTab === 'chat' ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-500 hover:text-gray-700'
            }`}
          >
            💬 智能对话
          </button>
          <button
            onClick={() => setActiveTab('apps')}
            className={`px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${
              activeTab === 'apps' ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-500 hover:text-gray-700'
            }`}
          >
            📦 AI应用库
          </button>
        </nav>
      </header>

      <main className="flex-1 overflow-hidden">
        {activeTab === 'chat' ? <ChatWindow /> : <AppList />}
      </main>
    </div>
  )
}

export default App
