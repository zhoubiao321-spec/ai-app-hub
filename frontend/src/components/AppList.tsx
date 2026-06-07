import { useEffect, useState, useRef, useCallback } from 'react'
import { AIApp } from '../types'
import { fetchApps, fetchCategories } from '../hooks/useApi'
import AppCard from './AppCard'

function Skeleton() {
  return (
    <div className="p-4 bg-white rounded-xl border border-gray-100 animate-pulse">
      <div className="flex items-start gap-3">
        <div className="w-10 h-10 rounded-lg bg-gray-200 flex-shrink-0" />
        <div className="flex-1 space-y-2">
          <div className="h-4 bg-gray-200 rounded w-1/3" />
          <div className="h-3 bg-gray-200 rounded w-full" />
          <div className="h-3 bg-gray-200 rounded w-2/3" />
        </div>
      </div>
    </div>
  )
}

export default function AppList() {
  const [apps, setApps] = useState<AIApp[]>([])
  const [categories, setCategories] = useState<string[]>([])
  const [activeCategory, setActiveCategory] = useState<string>('')
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const debounceRef = useRef<ReturnType<typeof setTimeout>>()

  useEffect(() => {
    fetchCategories()
      .then(setCategories)
      .catch(() => {})
  }, [])

  const loadApps = useCallback(async (query?: string, cat?: string) => {
    setLoading(true)
    setError('')
    try {
      const data = await fetchApps(cat || undefined, query || undefined)
      setApps(data)
    } catch {
      setError('加载失败，请确保后端服务已启动')
      setApps([])
    }
    setLoading(false)
  }, [])

  useEffect(() => {
    loadApps(search, activeCategory)
  }, [activeCategory, loadApps])

  function handleSearchInput(value: string) {
    setSearch(value)
    if (debounceRef.current) clearTimeout(debounceRef.current)
    debounceRef.current = setTimeout(() => {
      loadApps(value, activeCategory)
    }, 300)
  }

  return (
    <div className="p-4">
      <div className="flex gap-2 mb-4">
        <input
          type="text"
          placeholder="搜索AI应用..."
          value={search}
          onChange={e => handleSearchInput(e.target.value)}
          className="flex-1 px-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:border-primary-400 text-sm"
        />
      </div>

      <div className="flex gap-2 mb-4 overflow-x-auto pb-2 scrollbar-thin">
        <button
          onClick={() => setActiveCategory('')}
          className={`px-3 py-1.5 rounded-full text-sm whitespace-nowrap transition-colors flex-shrink-0 ${
            activeCategory === '' ? 'bg-primary-500 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
          }`}
        >
          全部
        </button>
        {categories.map(cat => (
          <button
            key={cat}
            onClick={() => setActiveCategory(cat)}
            className={`px-3 py-1.5 rounded-full text-sm whitespace-nowrap transition-colors flex-shrink-0 ${
              activeCategory === cat ? 'bg-primary-500 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {error ? (
        <div className="text-center py-8">
          <p className="text-red-400 text-sm mb-2">{error}</p>
          <button
            onClick={() => loadApps(search, activeCategory)}
            className="text-sm text-primary-500 hover:underline"
          >
            重试
          </button>
        </div>
      ) : loading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {Array.from({ length: 6 }).map((_, i) => (
            <Skeleton key={i} />
          ))}
        </div>
      ) : apps.length === 0 ? (
        <div className="text-center py-8">
          <div className="text-4xl mb-3 text-gray-300">
            <svg className="w-12 h-12 mx-auto" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
            </svg>
          </div>
          <p className="text-gray-400 text-sm mb-1">
            {search || activeCategory ? '没有匹配的AI应用' : '暂无AI应用数据'}
          </p>
          {!search && !activeCategory && (
            <p className="text-gray-400 text-sm">
              请先在{' '}
              <span className="text-primary-500 font-medium">智能对话</span> 中发送
              <code className="mx-1 px-1.5 py-0.5 bg-gray-100 text-primary-500 rounded text-xs">初始化数据</code>
            </p>
          )}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {apps.map(app => (
            <AppCard key={app.id} app={app} />
          ))}
        </div>
      )}
    </div>
  )
}
