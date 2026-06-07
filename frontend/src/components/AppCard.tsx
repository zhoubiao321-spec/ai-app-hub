import { AIApp } from '../types'
import { visitApp } from '../hooks/useApi'

export default function AppCard({ app }: { app: AIApp }) {
  const tagList = app.tags ? app.tags.split(',').map(t => t.trim()).filter(Boolean) : []

  function handleClick() {
    visitApp(app.id).catch(() => {})
  }

  return (
    <a
      href={app.url}
      target="_blank"
      rel="noopener noreferrer"
      onClick={handleClick}
      className="block p-4 bg-white rounded-xl border border-gray-100 hover:border-primary-300 hover:shadow-md transition-all group"
    >
      <div className="flex items-start gap-3">
        <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-primary-100 to-primary-50 flex items-center justify-center flex-shrink-0 text-primary-600 font-bold text-lg">
          {app.name.charAt(0)}
        </div>
        <div className="min-w-0 flex-1">
          <div className="flex items-center gap-2">
            <h3 className="font-semibold text-gray-900 group-hover:text-primary-600 transition-colors truncate">
              {app.name}
            </h3>
            {app.provider && (
              <span className="text-xs text-gray-400 flex-shrink-0">{app.provider}</span>
            )}
          </div>
          <p className="text-sm text-gray-500 mt-0.5 line-clamp-2">{app.description}</p>
          {tagList.length > 0 && (
            <div className="flex flex-wrap gap-1 mt-2">
              {tagList.slice(0, 4).map(tag => (
                <span key={tag} className="text-xs px-2 py-0.5 bg-gray-100 text-gray-500 rounded-full">
                  {tag}
                </span>
              ))}
            </div>
          )}
          {app.api_available === 1 && (
            <span className="inline-block mt-2 text-xs text-green-600">API可用</span>
          )}
        </div>
      </div>
    </a>
  )
}
